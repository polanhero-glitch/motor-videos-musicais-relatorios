#!/usr/bin/env python3
"""Testes automatizados do contrato de erro (CONTRATO-ERRO.md).

Cada teste registra comando, exit code, stdout e stderr em
resultados_testes.json e resultados_testes.log (nesta pasta).
Sai 0 somente se todos os testes passarem.

Fontes/helpers falsos e copias truncadas sao gerados em fixtures/
(dentro desta pasta, descartaveis) a partir da fonte real do experimento;
nada fora desta pasta e modificado.
"""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
WRAPPER = AQUI / "hb_shape_seguro.py"
HELPER_REAL = AQUI.parents[1] / "scripts" / "hb_shape"
FONTE = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
FIX = AQUI / "fixtures"
FIX.mkdir(exist_ok=True)

resultados = []


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def tsv(*linhas):
    return "\n".join("\t".join(str(c) for c in l) for l in linhas) + "\n"


def rodar(nome, descricao, args, entrada, esperado_exit,
          checar=None, esperado_stdout_vazio=None):
    cmd = [sys.executable, str(WRAPPER), *args]
    proc = subprocess.run(cmd, input=entrada, capture_output=True, text=True)
    ok = proc.returncode == esperado_exit
    if esperado_stdout_vazio is True:
        ok = ok and proc.stdout == ""
    if esperado_stdout_vazio is False:
        ok = ok and proc.stdout.strip() != ""
    detalhe_checagem = ""
    if checar is not None:
        try:
            detalhe_checagem = checar(proc) or ""
        except AssertionError as e:
            ok = False
            detalhe_checagem = f"FALHOU checagem: {e}"
    reg = {
        "teste": nome, "descricao": descricao,
        "comando": " ".join(cmd) + "  <<EOF\n" + entrada + "EOF",
        "exit_code": proc.returncode, "exit_esperado": esperado_exit,
        "stdout": proc.stdout, "stderr": proc.stderr,
        "checagem": detalhe_checagem,
        "resultado": "PASS" if ok else "FAIL",
    }
    resultados.append(reg)
    print(f"[{'PASS' if ok else 'FAIL'}] {nome}: exit={proc.returncode} "
          f"(esperado {esperado_exit}) {detalhe_checagem}")
    return proc


def erro_tipo(proc):
    return json.loads(proc.stderr.strip().splitlines()[-1])["erro_tipo"]


def espera_tipo(tipo):
    def f(proc):
        real = erro_tipo(proc)
        assert real == tipo, f"erro_tipo={real!r} != {tipo!r}"
        return f"erro_tipo={real}"
    return f


# --- fixtures: fonte truncada descartavel + helpers falsos -----------------
fonte_bytes = Path(FONTE).read_bytes()
trunc_4096 = FIX / "notosans_truncada_4096.ttf"
trunc_4096.write_bytes(fonte_bytes[:4096])
trunc_65536 = FIX / "notosans_truncada_65536.ttf"
trunc_65536.write_bytes(fonte_bytes[:65536])
ausente = str(FIX / "fonte_inexistente.ttf")

# Helper falso: parte de uma saida valida real e injeta o defeito pedido
# via variavel de ambiente FAKE_MODO. Assim o resto do JSON e legitimo e
# so o defeito sob teste pode causar a rejeicao.
fake = FIX / "helper_falso.py"
fake.write_text(f'''#!/usr/bin/env python3
import json, os, subprocess, sys
modo = os.environ["FAKE_MODO"]
entrada = sys.stdin.read()
proc = subprocess.run([{str(HELPER_REAL)!r}], input=entrada,
                      capture_output=True, text=True)
linhas = [l for l in proc.stdout.split("\\n") if l]
if modo == "json_incompleto":
    print(linhas[0][: len(linhas[0]) // 2])          # corta no meio
elif modo == "campo_ausente":
    obj = json.loads(linhas[0]); del obj["glyphs"]; print(json.dumps(obj))
elif modo == "campo_glifo_ausente":
    obj = json.loads(linhas[0]); del obj["glyphs"][0]["x_advance"]
    print(json.dumps(obj))
elif modo == "glyph_zero":
    obj = json.loads(linhas[0]); obj["glyphs"][1]["glyph_id"] = 0
    print(json.dumps(obj))
elif modo == "sem_saida":
    pass                                             # exit 0, nenhuma linha
elif modo == "saida_extra":
    print(linhas[0]); print(linhas[0])               # 2 resultados p/ 1 entrada
elif modo == "id_trocado":
    obj = json.loads(linhas[0]); obj["id"] = "outro_id"; print(json.dumps(obj))
elif modo == "stderr_e_exit0":
    print(linhas[0]); print("linha invalida nf=3", file=sys.stderr)
elif modo == "exit_nao_zero":
    print(linhas[0]); sys.exit(7)
else:
    raise SystemExit(f"modo desconhecido {{modo}}")
''')
fake.chmod(0o755)


def com_fake(modo):
    # O wrapper nao repassa env ao helper de forma especial; subprocess
    # herda o ambiente, entao basta exportar FAKE_MODO neste processo.
    import os
    os.environ["FAKE_MODO"] = modo
    return ["--helper", str(fake)]


BOA = ("ok1", FONTE, 100, "-", 0, "coração")

# 1. Entrada valida ---------------------------------------------------------
def checa_valida(proc):
    obj = json.loads(proc.stdout)
    assert obj["id"] == "ok1" and len(obj["glyphs"]) == 7
    assert all(g["glyph_id"] > 0 for g in obj["glyphs"])
    return (f"1 linha JSON, 7 glifos, glyph_ids="
            f"{[g['glyph_id'] for g in obj['glyphs']]}, "
            f"total_x_advance={obj['total_x_advance']}")

rodar("01_entrada_valida", "entrada valida -> exit 0, JSON validado em stdout",
      [], tsv(BOA), 0, checa_valida, esperado_stdout_vazio=False)

# 2. Fonte ausente (helper real devolve {"error":...} com exit 0) -----------
rodar("02_fonte_ausente", "fonte ausente -> exit nao-zero, erro associado",
      [], tsv(("miss", ausente, 100, "-", 0, "coração")), 3,
      espera_tipo("helper_reportou_erro"), esperado_stdout_vazio=True)

# 3a. Fonte truncada 4096 (FT_New_Face falha) -------------------------------
rodar("03a_fonte_truncada_4096", "copia truncada 4096B -> FT falha -> rejeitada",
      [], tsv(("trunc", str(trunc_4096), 100, "-", 0, "coração")), 3,
      espera_tipo("helper_reportou_erro"), esperado_stdout_vazio=True)

# 3b. Fonte truncada 65536 (carrega degradada: contornos vazios) ------------
rodar("03b_fonte_truncada_65536_degradada",
      "copia truncada 65536B carrega degradada (helper exit 0, JSON completo) "
      "-> rejeitada por contorno vazio inesperado",
      [], tsv(("trunc2", str(trunc_65536), 100, "-", 0, "coração")), 4,
      espera_tipo("contorno_vazio_inesperado"), esperado_stdout_vazio=True)

# 3c. Fonte truncada 65536 com pin sha256 da original -----------------------
rodar("03c_fonte_truncada_com_pin_sha256",
      "mesma truncada com --font-sha256 da fonte integra -> hash divergente",
      ["--font-sha256", f"{trunc_65536}={sha(FONTE)}"],
      tsv(("trunc3", str(trunc_65536), 100, "-", 0, "coração")), 3,
      espera_tipo("fonte_hash_divergente"), esperado_stdout_vazio=True)

# 3d. Pin correto na fonte integra nao bloqueia -----------------------------
rodar("03d_pin_sha256_correto", "pin correto -> exit 0",
      ["--font-sha256", f"{FONTE}={sha(FONTE)}"],
      tsv(BOA), 0, checa_valida, esperado_stdout_vazio=False)

# 4. JSON incompleto simulado ----------------------------------------------
rodar("04_json_incompleto_simulado", "helper falso corta o JSON no meio",
      com_fake("json_incompleto"), tsv(BOA), 4,
      espera_tipo("json_incompleto_ou_invalido"), esperado_stdout_vazio=True)

# 5. Campo ausente simulado (topo e glifo) ----------------------------------
rodar("05a_campo_ausente_simulado", "helper falso remove campo glyphs",
      com_fake("campo_ausente"), tsv(BOA), 4,
      espera_tipo("campo_ausente"), esperado_stdout_vazio=True)
rodar("05b_campo_glifo_ausente_simulado", "helper falso remove glyphs[0].x_advance",
      com_fake("campo_glifo_ausente"), tsv(BOA), 4,
      espera_tipo("campo_ausente"), esperado_stdout_vazio=True)

# 6. Glyph ID 0 inesperado: simulado e real (U+E000 sem cobertura) ----------
rodar("06a_glyph_zero_simulado", "helper falso zera glyphs[1].glyph_id",
      com_fake("glyph_zero"), tsv(BOA), 4,
      espera_tipo("glyph_id_zero_inesperado"), esperado_stdout_vazio=True)
rodar("06b_glyph_zero_real_sem_cobertura",
      "texto real com U+E000 (sem cobertura na Noto Sans) -> .notdef rejeitado",
      [], tsv(("g0", FONTE, 100, "-", 0, "A\ue000B")), 4,
      espera_tipo("glyph_id_zero_inesperado"), esperado_stdout_vazio=True)

# 7. Lote com uma linha ruim entre boas (saida atomica) ---------------------
def checa_lote(proc):
    err = json.loads(proc.stderr.strip())
    assert err["linha"] == 2 and err["id"] == "ruim", err
    assert err["font"] == ausente and err["texto"] == "manhã", err
    assert proc.stdout == "", "stdout devia estar vazio (atomico)"
    return "erro associado a linha 2/id=ruim; stdout vazio apesar de 2 linhas boas"

rodar("07_lote_uma_ruim_entre_boas",
      "lote boa+ruim+boa -> exit nao-zero, nenhuma saida parcial",
      [], tsv(("boa1", FONTE, 100, "-", 0, "coração"),
              ("ruim", ausente, 100, "-", 0, "manhã"),
              ("boa2", FONTE, 100, "-", 0, "açaí")), 3,
      checa_lote, esperado_stdout_vazio=True)

# 8. Extras: contagem, id, stderr, exit do helper, entrada ------------------
rodar("08a_sem_saida_simulado", "helper exit 0 sem nenhuma linha",
      com_fake("sem_saida"), tsv(BOA), 4,
      espera_tipo("contagem_resultados_divergente"), esperado_stdout_vazio=True)
rodar("08b_saida_extra_simulada", "helper devolve 2 linhas p/ 1 entrada",
      com_fake("saida_extra"), tsv(BOA), 4,
      espera_tipo("contagem_resultados_divergente"), esperado_stdout_vazio=True)
rodar("08c_id_trocado_simulado", "resultado com id de outra entrada",
      com_fake("id_trocado"), tsv(BOA), 4,
      espera_tipo("campo_divergente_da_entrada"), esperado_stdout_vazio=True)
rodar("08d_stderr_com_exit0_simulado",
      "helper avisa em stderr e sai 0 (comportamento real p/ linha invalida)",
      com_fake("stderr_e_exit0"), tsv(BOA), 3,
      espera_tipo("helper_stderr_nao_vazio"), esperado_stdout_vazio=True)
rodar("08e_helper_exit_nao_zero_simulado",
      "helper sai 7 mesmo com JSON valido -> rejeitado",
      com_fake("exit_nao_zero"), tsv(BOA), 3,
      espera_tipo("helper_exit_nao_zero"), esperado_stdout_vazio=True)
rodar("08f_entrada_malformada", "TSV com campos faltando nao chega ao helper",
      [], "so\tdois\tcampos\n", 2,
      espera_tipo("entrada_malformada"), esperado_stdout_vazio=True)
rodar("08g_entrada_vazia", "stdin vazio nao e sucesso vacuo",
      [], "", 2, espera_tipo("entrada_vazia"), esperado_stdout_vazio=True)
rodar("08h_id_duplicado", "ids repetidos no lote sao rejeitados",
      [], tsv(BOA, BOA), 2,
      espera_tipo("id_duplicado"), esperado_stdout_vazio=True)

# 9. Anti-falso-positivo: espaco tem contorno vazio legitimo; features/cl2 --
rodar("09a_texto_com_espaco_valido",
      "'a b': glifo space sem contorno e legitimo, nao pode ser rejeitado",
      [], tsv(("sp", FONTE, 100, "-", 0, "a b")), 0,
      lambda p: f"glyph_ids={[g['glyph_id'] for g in json.loads(p.stdout)['glyphs']]}",
      esperado_stdout_vazio=False)
rodar("09b_features_e_cluster_level_2",
      "features liga=1,kern=1 e cluster_level=2 ecoados e validados",
      [], tsv(("ft", FONTE, 100, "liga=1,kern=1", 2, "fi coração")), 0,
      lambda p: f"glyph_ids={[g['glyph_id'] for g in json.loads(p.stdout)['glyphs']]}",
      esperado_stdout_vazio=False)

# --- registro ---------------------------------------------------------------
meta = {
    "wrapper": str(WRAPPER), "helper_real": str(HELPER_REAL),
    "helper_real_sha256": sha(HELPER_REAL),
    "helper_fonte_c_sha256": sha(HELPER_REAL.with_suffix(".c")),
    "fonte": FONTE, "fonte_sha256": sha(FONTE),
    "fonte_bytes": len(fonte_bytes),
    "fixtures": {str(p): {"bytes": p.stat().st_size, "sha256": sha(p)}
                 for p in (trunc_4096, trunc_65536, fake)},
    "total": len(resultados),
    "pass": sum(r["resultado"] == "PASS" for r in resultados),
    "fail": sum(r["resultado"] == "FAIL" for r in resultados),
}
(AQUI / "resultados_testes.json").write_text(
    json.dumps({"meta": meta, "testes": resultados},
               ensure_ascii=False, indent=1), encoding="utf-8")
with open(AQUI / "resultados_testes.log", "w", encoding="utf-8") as f:
    f.write(json.dumps(meta, ensure_ascii=False, indent=1) + "\n")
    for r in resultados:
        f.write(f"\n=== {r['teste']} [{r['resultado']}] {r['descricao']}\n"
                f"$ {r['comando']}\nexit_code={r['exit_code']} "
                f"(esperado {r['exit_esperado']})\n"
                f"--- stdout ---\n{r['stdout'] or '(vazio)'}\n"
                f"--- stderr ---\n{r['stderr'] or '(vazio)'}\n"
                f"checagem: {r['checagem']}\n")
print(f"\n{meta['pass']}/{meta['total']} PASS; registro em "
      f"resultados_testes.json/.log")
sys.exit(0 if meta["fail"] == 0 else 1)
