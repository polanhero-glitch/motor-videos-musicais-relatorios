#!/usr/bin/env python3
"""Frente A Exp2: inventario tipografico. Somente leitura fora da pasta isolada."""
import os, sys, json, hashlib, struct, subprocess, unicodedata, re, glob
from pathlib import Path
from collections import Counter, defaultdict

BASE = Path.home()/"workspace/motor-validacao/experimento-2"
LOG = BASE/"logs"; INV = BASE/"inventario"; DADOS = BASE/"dados"
for d in (LOG, INV, DADOS): d.mkdir(parents=True, exist_ok=True)
HOME = Path.home()

def run(cmd, timeout=60):
    try:
        p = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=timeout)
        return p.returncode, (p.stdout or "") + (("\n[stderr]\n"+p.stderr) if p.stderr else "")
    except Exception as e:
        return -1, f"ERRO: {e}"

def log_cmd(name, cmds):
    out = []
    for c in cmds:
        rc, o = run(c)
        out.append(f"$ {c}\n[exit {rc}]\n{o.rstrip()}\n")
    (LOG/name).write_text("\n".join(out), encoding="utf-8")
    return "\n".join(out)

# ---------------- corpus (plano E2 §7.1-7.2, linhas 808-1410) ----------------
palavras_acentos = ["coração","manhã","açaí","açúcar","ônibus","avô","avó","pãozinho","história","saudade","você","também","órfão","índice"]
folha = "ÁÉÎÕÜ ÇÃÕ ÀÈÌÒÙ"
frases = ["meu coração não aguenta","a manhã de açúcar e café","você também vai voltar"]
# frase longa: plano nao fixa texto; registrar como nao fixada
kerning = ["AV","To","Va","Yo","r.","Tô","AVENIDA","Tom","Valsa"]
ligaduras = ["fi","fl","ffi","filho","flor","ofício","aflição"]
silabas = {"saudade":["sau","da","de"],"coração":["co","ra","ção"],
           "história":None,"rua":None,"pãozinho":None,"açaí":None,
           "chuva":None,"filho":None,"manhã":None,"quero":None,"água":None}
# None = plano cita palavra mas nao traz silabificacao esperada
contraformas = ["a","e","s","o","ç","ã","coração","saudade","açaí"]
pontuacao = ["d'água","— coração!","coração…"]
combinantes = [
 {"descricao":"c + cedilha combinante U+0327","base":"c","marcas":["U+0327"],"exemplo_nfd":"c\u0327","equivalente_nfc":"ç"},
 {"descricao":"a + til combinante U+0303","base":"a","marcas":["U+0303"],"exemplo_nfd":"a\u0303","equivalente_nfc":"ã"},
 {"descricao":"a + agudo combinante U+0301","base":"a","marcas":["U+0301"],"exemplo_nfd":"a\u0301","equivalente_nfc":"á"},
 {"descricao":"o + circunflexo combinante U+0302","base":"o","marcas":["U+0302"],"exemplo_nfd":"o\u0302","equivalente_nfc":"ô"},
 {"descricao":"u + trema combinante U+0308 (lingüiça, prova de cobertura)","base":"u","marcas":["U+0308"],"exemplo_nfd":"u\u0308","equivalente_nfc":"ü","palavra":"lingüiça"},
 {"descricao":"maiuscula A + til combinante U+0303 (estresse)","base":"A","marcas":["U+0303"],"exemplo_nfd":"A\u0303","equivalente_nfc":"Ã"},
]
def forms(s):
    return {"nfc": unicodedata.normalize("NFC", s),
            "nfd": unicodedata.normalize("NFD", s),
            "codepoints_nfc": [f"U+{ord(c):04X}" for c in unicodedata.normalize("NFC",s)],
            "codepoints_nfd": [f"U+{ord(c):04X}" for c in unicodedata.normalize("NFD",s)]}
corpus = {
 "fonte": "PLANO-ETAPA-2-VALIDACAO-PRATICA.md, Experimento 2 §7.1-7.2 (linhas 808-1410 lidas)",
 "acentos_e_cedilha": [dict(palavra=w, **forms(w)) for w in palavras_acentos],
 "folha_cobertura": dict(texto=folha, **forms(folha)),
 "frases_leitura": [dict(frase=f, **forms(f)) for f in frases],
 "frase_longa": {"texto": None, "nota": "plano exige 'frase longa que quase preenche a largura segura' mas nao fixa o texto"},
 "pares_kerning": kerning,
 "ligaduras": ligaduras,
 "silabas_esperadas": silabas,
 "nota_silabas": "so saudade (sau-da-de) e coracao (co-ra-cao) vem silabificadas no plano; demais palavras citadas sem silabificacao",
 "contraformas_criticas": contraformas,
 "pontuacao": pontuacao + ["aspas (plano cita sem fixar caracteres)","parenteses (idem)","hifen de silaba quando o roteiro usar (idem)"],
 "combinantes": combinantes,
 "casos_estresse": ["dois diacriticos empilhados (plano cita, sem exemplo fixo)","combinante apos ligadura potencial (sem exemplo fixo)","entrada sem normalizacao de proposito; politica a declarar"],
 "criterio_visual": "pre-composto e combinante indistinguiveis em repouso e solidarios sob rotacao/escala/stagger (plano §7.2)",
}
(DADOS/"corpus.json").write_text(json.dumps(corpus, ensure_ascii=False, indent=1), encoding="utf-8")

# codepoints do corpus p/ cobertura (NFC + combinantes)
corpus_cps = set()
for w in palavras_acentos+frases+kerning+ligaduras+contraformas+pontuacao+[folha,"lingüiça"]:
    for c in unicodedata.normalize("NFC", w): corpus_cps.add(ord(c))
for cp in [0x0327,0x0303,0x0301,0x0302,0x0308]: corpus_cps.add(cp)
corpus_cps.discard(0x20)

# ---------------- ambiente ----------------
chrome = HOME/"workspace/tools/mpb-tools/browsers/chrome/linux-158.0.8127.107/chrome-linux64/chrome"
env_cmds = [
 "date -Is; uname -a; cat /etc/os-release | head -5",
 "python3 --version; which python3 gcc g++ cc clang pkg-config fc-list fc-match hb-shape hb-view otfinfo ttx google-chrome chromium chromium-browser 2>&1",
 "gcc --version | head -1; g++ --version | head -1; clang --version | head -1",
 "pkg-config --modversion harfbuzz harfbuzz-cairo harfbuzz-gobject harfbuzz-icu harfbuzz-subset freetype2 pango pangocairo cairo fontconfig 2>&1",
 "pkg-config --cflags --libs harfbuzz freetype2 pango cairo 2>&1",
 "ls /usr/include/harfbuzz/hb.h /usr/include/harfbuzz/hb-ft.h /usr/include/freetype2/freetype/freetype.h /usr/include/freetype2/freetype/ftmm.h /usr/include/pango-1.0/pango/pango.h /usr/include/cairo/cairo.h 2>&1",
 "grep -E 'HB_VERSION_STRING|#define HB_VERSION_' /usr/include/harfbuzz/hb-version.h 2>/dev/null; grep -E 'FREETYPE_(MAJOR|MINOR|PATCH)' /usr/include/freetype2/freetype/freetype.h | head -5",
 "ldconfig -p | grep -E 'libharfbuzz|libfreetype|libpango|libcairo|libfontconfig|libraqm|libfribidi' ",
 "dpkg -l 2>/dev/null | grep -iE 'harfbuzz|freetype|pango|cairo|fontconfig|raqm' | awk '{print $2, $3}'",
 "python3 -c \"import PIL; from PIL import features; print('Pillow',PIL.__version__); print({f:features.check(f) for f in ['raqm','freetype2','harfbuzz','fribidi','libjpeg_turbo']}); print('raqm',features.version('raqm'),'freetype2',features.version('freetype2'),'harfbuzz',features.version('harfbuzz'))\"",
 "python3 -c \"import fontTools; print('fontTools',fontTools.version)\" 2>&1; python3 -c \"import uharfbuzz; print('uharfbuzz',uharfbuzz.__version__)\" 2>&1; python3 -c \"import gi; print('PyGObject ok')\" 2>&1; python3 -c \"import cairo; print('pycairo',cairo.version)\" 2>&1; python3 -c \"import freetype; print('freetype-py ok')\" 2>&1",
 f"ls -l '{chrome}' 2>&1; '{chrome}' --version 2>&1 | head -2",
 "ls ~/workspace/tools/chrome/ 2>&1; fc-list | wc -l; fc-match 'Noto Sans'; fc-match 'DejaVu Sans'",
 "ls /usr/lib/x86_64-linux-gnu/libharfbuzz* /usr/lib/x86_64-linux-gnu/libfreetype* /usr/lib/x86_64-linux-gnu/libpango* /usr/lib/x86_64-linux-gnu/libcairo.so* /usr/lib/x86_64-linux-gnu/libraqm* 2>&1",
 "which pango-view pango-list pango-segmentation; pango-view --version 2>&1 | head -2; ls /usr/bin/hb-* /usr/bin/otfinfo 2>&1",
 "for v in ~/workspace/tools/gatuno-venv/bin/python ~/workspace/tools/mpb-tools/venv/bin/python ~/workspace/mpb-projeto/.tools/rembgvenv/bin/python; do echo \"== $v\"; $v -c \"import PIL; from PIL import features; print('Pillow',PIL.__version__,'raqm',features.check('raqm'),features.version('raqm'))\" 2>&1 | tail -1; $v -c \"import fontTools; print('fontTools',fontTools.version)\" 2>&1 | tail -1; $v -c \"import uharfbuzz; print('uharfbuzz ok')\" 2>&1 | tail -1; done",
]
env_log = log_cmd("ambiente-comandos.log", env_cmds)

# ---------------- varredura de fontes ----------------
EXTS = {".ttf",".otf",".ttc",".woff",".woff2"}
roots = [HOME/"workspace", Path("/usr/share/fonts"), Path("/usr/local/share/fonts"), HOME/".fonts", HOME/".local/share/fonts"]
# nao varrer a propria pasta isolada (sem fontes la, mas por principio)
skip = str(BASE)
files = []
for root in roots:
    if not root.exists(): continue
    for dirpath, dirnames, filenames in os.walk(root):
        if dirpath.startswith(skip): dirnames[:] = []; continue
        for fn in filenames:
            if Path(fn).suffix.lower() in EXTS:
                files.append(Path(dirpath)/fn)
files = sorted(set(files))
print(f"fontes encontradas: {len(files)}", flush=True)

def sha256(p):
    h = hashlib.sha256()
    with open(p,"rb") as f:
        for chunk in iter(lambda: f.read(1<<20), b""): h.update(chunk)
    return h.hexdigest()

def sfnt_tables(p):
    """Tabelas do 1o font (ttf/otf/ttc) por leitura binaria; woff/woff2 -> None."""
    try:
        with open(p,"rb") as f: head = f.read(64)
        if len(head) < 12: return None, "arquivo curto"
        tag = head[:4]
        if tag in (b"wOFF", b"wOF2"): return None, tag.decode()
        offset = 0
        if tag == b"ttcf":
            offset = struct.unpack(">I", head[12:16])[0]
            with open(p,"rb") as f:
                f.seek(offset); head = f.read(12)
        num = struct.unpack(">H", head[4:6])[0]
        with open(p,"rb") as f:
            f.seek(offset+12); recs = f.read(num*16)
        tables = [recs[i*16:i*16+4].decode("latin1") for i in range(num)]
        return tables, tag.decode("latin1")
    except Exception as e:
        return None, f"erro: {e}"

inventory = []
for i, p in enumerate(files):
    tables, fmt = sfnt_tables(p)
    inventory.append({"caminho": str(p), "bytes": p.stat().st_size,
                      "sha256": sha256(p), "formato": fmt, "tabelas": tables,
                      "variavel_binario": bool(tables and "fvar" in tables)})
    if i % 500 == 0: print(i, flush=True)

# woff/woff2: fvar via fontTools (lazy)
from fontTools.ttLib import TTFont
woff = [e for e in inventory if e["formato"] in ("wOFF","wOF2")]
for e in woff:
    try:
        f = TTFont(e["caminho"], lazy=True, fontNumber=0)
        e["tabelas"] = sorted(f.keys()); e["variavel_binario"] = "fvar" in f
        f.close()
    except Exception as ex:
        e["erro_fonttools"] = str(ex)[:200]
print(f"woff/woff2 inspecionados: {len(woff)}", flush=True)

variaveis = [e for e in inventory if e["variavel_binario"]]
(LOG/"varredura-fontes.log").write_text(
    f"raizes: {[str(r) for r in roots]}\ntotal arquivos de fonte: {len(inventory)}\n"
    f"por formato: {dict(Counter(e['formato'] for e in inventory))}\n"
    f"variaveis (fvar): {len(variaveis)}\n"
    + "\n".join(e["caminho"] for e in variaveis) + "\n", encoding="utf-8")

# ---------------- detalhe das candidatas ----------------
def license_evidence(p: Path):
    """So conta arquivo vizinho cujo conteudo menciona fonte/OFL (LICENSE generico de projeto nao prova licenca da fonte)."""
    ev = []
    d = p.parent
    for level in range(3):
        if not d.exists(): break
        for fn in sorted(os.listdir(d)):
            if re.match(r"(?i)(license|licence|ofl|copying|copyright|fontlog)", fn) and (d/fn).is_file():
                try:
                    txt = (d/fn).read_bytes()[:8192].decode("utf-8", "ignore")
                except Exception:
                    txt = ""
                if re.search(r"(?i)open font license|font software|SIL OFL|bitstream vera|dejavu|liberation|noto", txt):
                    ev.append(str(d/fn))
        if ev: break
        d = d.parent
    return ev

def detail(e):
    p = Path(e["caminho"]); out = dict(e)
    try:
        f = TTFont(str(p), lazy=True, fontNumber=0)
        name = f["name"]
        def nid(i):
            r = name.getDebugName(i); return r
        out["nome_interno"] = {"familia": nid(1), "subfamilia": nid(2), "full": nid(4),
                               "postscript": nid(6), "versao_name": nid(5),
                               "copyright": nid(0), "licenca_name13": nid(13), "url_licenca_name14": nid(14)}
        if "head" in f: out["font_revision_head"] = round(f["head"].fontRevision, 4)
        cmap = f.getBestCmap() or {}
        faltam = sorted(corpus_cps - set(cmap.keys()))
        out["cobertura_corpus"] = {"total_codepoints_corpus_sem_espaco": len(corpus_cps),
            "presentes": len(corpus_cps)-len(faltam),
            "faltantes": [f"U+{c:04X} {chr(c)!r}" for c in faltam]}
        glyphs = set(f.getGlyphOrder())
        out["glifos_ligadura_nomeados"] = {g: (g in glyphs) for g in ["fi","fl","ffi","f_i","f_l","f_f_i"]}
        feats = {}
        for tbl in ("GSUB","GPOS"):
            s = set()
            if tbl in f and f[tbl].table.FeatureList:
                s = {r.FeatureTag for r in f[tbl].table.FeatureList.FeatureRecord}
            feats[tbl] = sorted(s)
        out["features"] = feats
        out["tabelas"] = sorted(f.keys())
        if "fvar" in f:
            axes = []
            for ax in f["fvar"].axes:
                axes.append({"tag": ax.axisTag, "min": ax.minValue, "default": ax.defaultValue, "max": ax.maxValue,
                             "nome": name.getDebugName(ax.axisNameID)})
            out["eixos_variaveis"] = axes
            out["instancias_nomeadas"] = len(f["fvar"].instances)
        f.close()
    except Exception as ex:
        out["erro_detalhe"] = str(ex)[:300]
    out["arquivos_licenca_vizinhos"] = license_evidence(p)
    # pacote debian dono (fontes de sistema)
    if str(p).startswith("/usr/"):
        rc, o = run(f"dpkg -S '{p}' 2>/dev/null | head -1")
        out["pacote_debian"] = o.strip() or None
        if o.strip():
            pkg = o.strip().split(":")[0]
            cand = f"/usr/share/doc/{pkg}/copyright"
            out["copyright_pacote"] = cand if os.path.exists(cand) else None
    # licenca efetiva: so com evidencia
    ev = []
    if out.get("arquivos_licenca_vizinhos"): ev.append("arquivo vizinho: "+", ".join(out["arquivos_licenca_vizinhos"]))
    lic13 = (out.get("nome_interno") or {}).get("licenca_name13")
    if lic13: ev.append(f"name ID13: {lic13[:300]}")
    if out.get("copyright_pacote"): ev.append(f"copyright do pacote: {out['copyright_pacote']}")
    out["licenca_evidencia"] = ev if ev else "licença não confirmada (sem arquivo de licença vizinho, sem name ID13, sem copyright de pacote localizado)"
    return out

# selecao de candidatas relevantes (criterio registrado)
candidatas = []
for e in inventory:
    p = e["caminho"]; low = p.lower()
    if e["variavel_binario"]:
        candidatas.append(e); continue
    if "/mpb-projeto/" in low and "/biblioteca/fontes/" in low:
        candidatas.append(e); continue
    if re.search(r"/usr/share/fonts/.*(notosans-(regular|bold)|notoserif-(regular|bold)|dejavusans\.|dejavusans-bold|liberationsans-(regular|bold)|liberationserif-(regular|bold))", low):
        candidatas.append(e); continue
    if "blender" in low and low.endswith("inter.woff2"):
        candidatas.append(e); continue
    if "poppins_400regular" in low or "poppins_700bold" in low:
        candidatas.append(e); continue
print(f"candidatas detalhadas: {len(candidatas)}", flush=True)
detalhes = [detail(e) for e in candidatas]

# dedup por sha p/ relatorio (mantem todos caminhos)
by_sha = defaultdict(list)
for d in detalhes: by_sha[d["sha256"]].append(d["caminho"])

result = {
 "gerado_em": subprocess.run("date -Is", shell=True, capture_output=True, text=True).stdout.strip(),
 "raizes_varridas": [str(r) for r in roots],
 "total_arquivos_fonte": len(inventory),
 "por_formato": dict(Counter(e["formato"] for e in inventory)),
 "total_variaveis_fvar": len(variaveis),
 "variaveis_caminhos": [e["caminho"] for e in variaveis],
 "criterio_candidatas": "todas variaveis (fvar) em qualquer raiz + biblioteca de fontes MPB + Noto/DejaVu/Liberation Regular/Bold do sistema (plano §7.3) + Inter.woff2 do Blender + Poppins 400/700",
 "candidatas": detalhes,
 "inventario_completo_resumo": [{"caminho": e["caminho"], "bytes": e["bytes"], "sha256": e["sha256"],
                                 "formato": e["formato"], "variavel": e["variavel_binario"]} for e in inventory],
}
(INV/"fontes.json").write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")
print("fontes.json ok", flush=True)

