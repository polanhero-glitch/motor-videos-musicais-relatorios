#!/usr/bin/env python3
"""Wrapper com contrato robusto de erro em volta do helper hb_shape.

Motivo (parecer2.md secao 4.2): o helper imprime {"error":"FT_New_Face"}
mas termina com exit code 0, e tambem descarta linha invalida so com aviso
em stderr. Um chamador que so olha o exit code trata erro como sucesso.

Este wrapper e a unica porta de entrada permitida pelo contrato:

  entrada (stdin, TSV, mesmo formato do helper):
      id \\t font \\t size_px \\t features \\t cluster_level \\t texto_utf8
  saida de sucesso (stdout): exatamente uma linha JSON validada por entrada,
      na mesma ordem, e SOMENTE se TODAS as entradas forem validas
      (saida atomica: em qualquer falha, stdout fica vazio).
  saida de falha (stderr): uma linha JSON por falha, associando
      linha/id/font/texto ao erro. stdout vazio.
  exit codes: 0 sucesso | 2 entrada/uso invalido | 3 falha do helper/fonte
      | 4 resposta do helper invalida.

Uso:
  hb_shape_seguro.py [--helper CAMINHO] [--timeout SEG]
                     [--font-sha256 CAMINHO=HEX]...  < entradas.tsv

--font-sha256 fixa o hash esperado de uma fonte (defesa autoritativa contra
fonte truncada/corrompida que ainda carrega degradada; sem pin, vale a
heuristica de contorno vazio descrita em CONTRATO-ERRO.md).
"""
import argparse
import hashlib
import json
import subprocess
import sys
import unicodedata
from pathlib import Path

EXIT_OK = 0
EXIT_ENTRADA = 2
EXIT_HELPER = 3
EXIT_RESPOSTA = 4

HELPER_PADRAO = Path(__file__).resolve().parents[2] / "scripts" / "hb_shape"

CAMPOS_TOPO = {
    "id": str, "font": str, "size_px": int, "features": str,
    "cluster_level": int, "direction": str, "script": str,
    "language": str, "scale": int, "unit": str, "upem": int,
    "has_fvar": bool, "hb_version": str, "ft_version": str,
    "total_x_advance": int, "glyphs": list,
}
CAMPOS_GLIFO = {
    "visual_index": int, "glyph_id": int, "glyph_name": str,
    "cluster_byte": int, "x_advance": int, "y_advance": int,
    "x_offset": int, "y_offset": int, "abs_x": int, "abs_y": int,
    "unsafe_to_break": bool, "outline_points": int,
    "outline_contours": int,
}  # "extents" tratado a parte: null ou objeto com 4 ints


def eh_int(v):
    return isinstance(v, int) and not isinstance(v, bool)


def tipo_ok(v, t):
    if t is int:
        return eh_int(v)
    if t is bool:
        return isinstance(v, bool)
    return isinstance(v, t)


class Falha(Exception):
    def __init__(self, exit_code, tipo, detalhe, entrada=None):
        super().__init__(detalhe)
        self.exit_code = exit_code
        self.tipo = tipo
        self.detalhe = detalhe
        self.entrada = entrada


def emitir_falha(f):
    reg = {"ok": False, "erro_tipo": f.tipo, "detalhe": f.detalhe}
    if f.entrada is not None:
        reg.update({
            "linha": f.entrada["linha"], "id": f.entrada["id"],
            "font": f.entrada["font"], "texto": f.entrada["texto"],
        })
    print(json.dumps(reg, ensure_ascii=False), file=sys.stderr)


def parse_entradas(bruto):
    linhas = [l for l in bruto.split("\n")]
    # Ultima linha vazia = newline final, nao e entrada. Linha vazia no meio
    # e entrada invalida (nao pode ser ignorada em silencio).
    if linhas and linhas[-1] == "":
        linhas.pop()
    if not linhas:
        raise Falha(EXIT_ENTRADA, "entrada_vazia",
                    "nenhuma entrada: sucesso vacuo nao e permitido")
    entradas, ids = [], set()
    for i, linha in enumerate(linhas, 1):
        linha = linha.rstrip("\r")
        partes = linha.split("\t", 5)
        if len(partes) < 6:
            raise Falha(EXIT_ENTRADA, "entrada_malformada",
                        f"linha {i}: esperados 6 campos TSV, vieram {len(partes)}: {linha!r}")
        id_, font, size_s, feats, cl_s, texto = partes
        ent = {"linha": i, "id": id_, "font": font, "features": feats,
               "texto": texto, "bruta": linha}
        if not id_ or not font or not texto:
            raise Falha(EXIT_ENTRADA, "entrada_malformada",
                        f"linha {i}: id/font/texto nao podem ser vazios", ent)
        if id_ in ids:
            raise Falha(EXIT_ENTRADA, "id_duplicado",
                        f"linha {i}: id {id_!r} repetido; associacao resultado<->entrada ficaria ambigua", ent)
        ids.add(id_)
        try:
            ent["size_px"] = int(size_s)
            ent["cluster_level"] = int(cl_s)
        except ValueError:
            raise Falha(EXIT_ENTRADA, "entrada_malformada",
                        f"linha {i}: size_px/cluster_level nao numericos: {size_s!r}/{cl_s!r}", ent)
        if ent["size_px"] <= 0 or ent["cluster_level"] not in (0, 1, 2):
            raise Falha(EXIT_ENTRADA, "entrada_malformada",
                        f"linha {i}: size_px deve ser >0 e cluster_level em 0..2", ent)
        entradas.append(ent)
    return entradas


def conferir_pins(entradas, pins):
    for ent in entradas:
        esperado = pins.get(ent["font"])
        if esperado is None:
            continue
        p = Path(ent["font"])
        if not p.is_file():
            raise Falha(EXIT_HELPER, "fonte_ausente",
                        f"fonte nao existe: {ent['font']}", ent)
        real = hashlib.sha256(p.read_bytes()).hexdigest()
        if real != esperado.lower():
            raise Falha(EXIT_HELPER, "fonte_hash_divergente",
                        f"sha256 da fonte {real} != pin {esperado.lower()} "
                        f"(fonte truncada/corrompida/trocada)", ent)


def validar_glifos(ent, obj):
    texto_bytes = ent["texto"].encode("utf-8")
    glifos = obj["glyphs"]
    if not glifos:
        raise Falha(EXIT_RESPOSTA, "glyphs_vazio",
                    "glyphs vazio para texto nao vazio", ent)
    # Fatia de texto de cada cluster, para a heuristica de contorno vazio.
    clusters = sorted({g.get("cluster_byte") for g in glifos
                       if isinstance(g, dict) and eh_int(g.get("cluster_byte"))})
    fatia = {}
    for j, c in enumerate(clusters):
        fim = clusters[j + 1] if j + 1 < len(clusters) else len(texto_bytes)
        fatia[c] = texto_bytes[c:fim].decode("utf-8", "replace")
    ax = ay = 0
    for idx, g in enumerate(glifos):
        if not isinstance(g, dict):
            raise Falha(EXIT_RESPOSTA, "glifo_invalido",
                        f"glyphs[{idx}] nao e objeto", ent)
        for campo, t in CAMPOS_GLIFO.items():
            if campo not in g:
                raise Falha(EXIT_RESPOSTA, "campo_ausente",
                            f"glyphs[{idx}].{campo} ausente", ent)
            if not tipo_ok(g[campo], t):
                raise Falha(EXIT_RESPOSTA, "campo_tipo_invalido",
                            f"glyphs[{idx}].{campo}={g[campo]!r} nao e {t.__name__}", ent)
        if "extents" not in g:
            raise Falha(EXIT_RESPOSTA, "campo_ausente",
                        f"glyphs[{idx}].extents ausente", ent)
        ext = g["extents"]
        if ext is not None:
            if not isinstance(ext, dict) or any(
                    not eh_int(ext.get(k)) for k in
                    ("x_bearing", "y_bearing", "width", "height")):
                raise Falha(EXIT_RESPOSTA, "campo_tipo_invalido",
                            f"glyphs[{idx}].extents invalido: {ext!r}", ent)
        if g["visual_index"] != idx:
            raise Falha(EXIT_RESPOSTA, "visual_index_divergente",
                        f"glyphs[{idx}].visual_index={g['visual_index']}", ent)
        if g["glyph_id"] == 0:
            raise Falha(EXIT_RESPOSTA, "glyph_id_zero_inesperado",
                        f"glyphs[{idx}] glyph_id=0 (.notdef) cluster_byte="
                        f"{g['cluster_byte']} fatia={fatia.get(g['cluster_byte'])!r}: "
                        f"caractere sem cobertura na fonte", ent)
        if g["glyph_id"] < 0:
            raise Falha(EXIT_RESPOSTA, "glyph_id_invalido",
                        f"glyphs[{idx}].glyph_id={g['glyph_id']}", ent)
        if not (0 <= g["cluster_byte"] < len(texto_bytes)):
            raise Falha(EXIT_RESPOSTA, "cluster_fora_do_texto",
                        f"glyphs[{idx}].cluster_byte={g['cluster_byte']} fora de "
                        f"0..{len(texto_bytes)-1}", ent)
        if g["outline_points"] < 0 or g["outline_contours"] < 0:
            raise Falha(EXIT_RESPOSTA, "contorno_nao_carregado",
                        f"glyphs[{idx}] outline_points={g['outline_points']} "
                        f"outline_contours={g['outline_contours']} (FT_Load_Glyph falhou)", ent)
        # Heuristica anti-degradacao: fonte truncada que ainda carrega
        # devolve contorno vazio e extents zerados para glifos visiveis.
        # Espaco/formatacao/marca combinante isolada podem ser vazios de
        # verdade; qualquer outro caractere visivel, nao.
        trecho = fatia.get(g["cluster_byte"], "")
        so_invisivel = trecho and all(
            ch.isspace() or unicodedata.category(ch) in ("Mn", "Me", "Cf", "Zs", "Zl", "Zp")
            for ch in trecho)
        ext_vazio = ext is None or (ext["width"] == 0 and ext["height"] == 0)
        if g["outline_points"] == 0 and ext_vazio and not so_invisivel:
            raise Falha(EXIT_RESPOSTA, "contorno_vazio_inesperado",
                        f"glyphs[{idx}] (glyph_id={g['glyph_id']}, fatia={trecho!r}) "
                        f"sem contorno nem extents: fonte degradada/truncada provavel", ent)
        if g["abs_x"] != ax + g["x_offset"] or g["abs_y"] != ay + g["y_offset"]:
            raise Falha(EXIT_RESPOSTA, "posicao_absoluta_divergente",
                        f"glyphs[{idx}] abs=({g['abs_x']},{g['abs_y']}) esperado "
                        f"({ax + g['x_offset']},{ay + g['y_offset']})", ent)
        ax += g["x_advance"]
        ay += g["y_advance"]
    if ax != obj["total_x_advance"]:
        raise Falha(EXIT_RESPOSTA, "total_advance_divergente",
                    f"soma x_advance={ax} != total_x_advance={obj['total_x_advance']}", ent)


def validar_resultado(ent, linha_saida):
    try:
        obj = json.loads(linha_saida)
    except json.JSONDecodeError as e:
        raise Falha(EXIT_RESPOSTA, "json_incompleto_ou_invalido",
                    f"JSON nao parseavel ({e}): {linha_saida[:200]!r}", ent)
    if not isinstance(obj, dict):
        raise Falha(EXIT_RESPOSTA, "resultado_nao_objeto",
                    f"resultado nao e objeto JSON: {linha_saida[:200]!r}", ent)
    if "error" in obj:
        raise Falha(EXIT_HELPER, "helper_reportou_erro",
                    f"helper devolveu error={obj['error']!r} (exit code dele e "
                    f"ignorado; erro nunca e sucesso)", ent)
    for campo, t in CAMPOS_TOPO.items():
        if campo not in obj:
            raise Falha(EXIT_RESPOSTA, "campo_ausente",
                        f"campo {campo!r} ausente no resultado", ent)
        if not tipo_ok(obj[campo], t):
            raise Falha(EXIT_RESPOSTA, "campo_tipo_invalido",
                        f"campo {campo}={obj[campo]!r} nao e {t.__name__}", ent)
    esperado = {"id": ent["id"], "font": ent["font"],
                "size_px": ent["size_px"], "features": ent["features"],
                "cluster_level": ent["cluster_level"],
                "scale": ent["size_px"] * 64, "unit": "1/64px",
                "direction": "ltr", "script": "Latn", "language": "pt"}
    for campo, valor in esperado.items():
        if obj[campo] != valor:
            raise Falha(EXIT_RESPOSTA, "campo_divergente_da_entrada",
                        f"campo {campo}={obj[campo]!r} != entrada {valor!r}", ent)
    if obj["upem"] <= 0 or not obj["hb_version"] or not obj["ft_version"]:
        raise Falha(EXIT_RESPOSTA, "campo_invalido",
                    f"upem/hb_version/ft_version invalidos: {obj['upem']!r}/"
                    f"{obj['hb_version']!r}/{obj['ft_version']!r}", ent)
    validar_glifos(ent, obj)
    return obj


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--helper", default=str(HELPER_PADRAO),
                    help="caminho do helper hb_shape (padrao: scripts/hb_shape do experimento)")
    ap.add_argument("--timeout", type=float, default=60.0)
    ap.add_argument("--font-sha256", action="append", default=[],
                    metavar="CAMINHO=HEX", help="pin de sha256 da fonte (repetivel)")
    args = ap.parse_args(argv)

    pins = {}
    for item in args.font_sha256:
        if "=" not in item:
            print(json.dumps({"ok": False, "erro_tipo": "uso_invalido",
                              "detalhe": f"--font-sha256 sem '=': {item!r}"}),
                  file=sys.stderr)
            return EXIT_ENTRADA
        caminho, hexv = item.rsplit("=", 1)
        pins[caminho] = hexv

    try:
        entradas = parse_entradas(sys.stdin.read())
        conferir_pins(entradas, pins)

        payload = "\n".join(e["bruta"] for e in entradas) + "\n"
        try:
            proc = subprocess.run([args.helper], input=payload,
                                  capture_output=True, text=True,
                                  timeout=args.timeout)
        except FileNotFoundError:
            raise Falha(EXIT_HELPER, "helper_ausente",
                        f"helper nao encontrado/executavel: {args.helper}")
        except subprocess.TimeoutExpired:
            raise Falha(EXIT_HELPER, "helper_timeout",
                        f"helper nao respondeu em {args.timeout}s para "
                        f"{len(entradas)} entrada(s)")

        if proc.returncode != 0:
            raise Falha(EXIT_HELPER, "helper_exit_nao_zero",
                        f"helper exit={proc.returncode} stderr={proc.stderr.strip()[:500]!r}")
        if proc.stderr.strip():
            # O helper avisa em stderr e segue (ex.: linha descartada).
            # Pelo contrato, qualquer stderr e falha, nunca aviso ignoravel.
            raise Falha(EXIT_HELPER, "helper_stderr_nao_vazio",
                        f"helper escreveu em stderr com exit 0: {proc.stderr.strip()[:500]!r}")

        saidas = proc.stdout.split("\n")
        if saidas and saidas[-1] == "":
            saidas.pop()
        if len(saidas) != len(entradas):
            # Associa: ids que faltam/sobram em relacao as entradas.
            ids_saida = []
            for s in saidas:
                try:
                    ids_saida.append(json.loads(s).get("id"))
                except Exception:
                    ids_saida.append(None)
            faltam = [e for e in entradas if e["id"] not in ids_saida]
            detalhe = (f"esperado exatamente 1 resultado por entrada: "
                       f"{len(entradas)} entrada(s), {len(saidas)} linha(s) de saida; "
                       f"ids_saida={ids_saida!r}")
            raise Falha(EXIT_RESPOSTA, "contagem_resultados_divergente",
                        detalhe, faltam[0] if faltam else entradas[0])

        validadas = []
        for ent, linha_saida in zip(entradas, saidas):
            validar_resultado(ent, linha_saida)
            validadas.append(linha_saida)
    except Falha as f:
        emitir_falha(f)
        return f.exit_code

    # So chega aqui com todas validadas: saida atomica.
    sys.stdout.write("\n".join(validadas) + "\n")
    return EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
