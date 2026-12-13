#!/usr/bin/env python3
"""Frente D (E6) fonte variavel: coerencia HB x FT, layout fixo x reflow, animacao de eixo.
Escreve so em shaping/ frames/ sequencias/ dados/ logs/ desta pasta. Fontes do workspace: leitura."""
import csv, hashlib, json, statistics, subprocess, time, unicodedata
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
HB = BASE / "scripts/hb_var"
LOG = []
def log(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); LOG.append(s)
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def run(cmd, inp=None):
    t0 = time.perf_counter()
    r = subprocess.run(cmd, input=inp, capture_output=True, text=True)
    dt = (time.perf_counter() - t0) * 1000
    if r.returncode != 0:
        log("FALHA", cmd, r.returncode, r.stderr[:500]); raise SystemExit(1)
    return r.stdout, r.stderr, dt

MONT = "/home/hatch/workspace/mpb-projeto/projeto/MPB/biblioteca/fontes/montserrat/Montserrat[wght].ttf"
FRAU = "/home/hatch/workspace/mpb-projeto/projeto/MPB/biblioteca/fontes/fraunces/Fraunces[SOFT,WONK,opsz,wght].ttf"
FONTS = {"montserrat": MONT, "fraunces": FRAU}
SIZE = 100

# ---------- 1. fontes escolhidas (evidencia do inventario da frente A) ----------
inv = json.loads((BASE / "inventario/fontes.json").read_text())
escolhidas = {}
for nome, caminho in FONTS.items():
    cand = [c for c in inv["candidatas"] if c["caminho"] == caminho]
    assert cand, caminho
    c = cand[0]; real = sha(caminho)
    assert real == c["sha256"], (nome, real, c["sha256"])
    info = json.loads(run([str(HB), "info", caminho])[0])
    escolhidas[nome] = {
        "caminho": caminho, "sha256": real, "bytes": c["bytes"],
        "nome_interno": c["nome_interno"], "tabelas": c["tabelas"],
        "HVAR": "HVAR" in c["tabelas"], "gvar": "gvar" in c["tabelas"],
        "cobertura_corpus": c["cobertura_corpus"], "features": c["features"],
        "glifos_ligadura_nomeados": c["glifos_ligadura_nomeados"],
        "licenca_evidencia": c["licenca_evidencia"],
        "arquivos_licenca_vizinhos": c["arquivos_licenca_vizinhos"],
        "eixos_inventario": c["eixos_variaveis"], "info_hb_ft": info}
    log(nome, "sha256 confere com inventario", real[:16], "eixos", info["eixos_ft"])

# probe de acoplamento hb-ft (coords diferentes de proposito)
probes = []
for ordem in ("ft_hb", "hb_ft"):
    p = json.loads(run([str(HB), "probe", MONT, "wght=900", "wght=100", ordem])[0])
    probes.append(p); log("probe", ordem, p["ft_coords_readback"], p["hb_coords_design_readback"])

# ---------- 2. shaping por eixo/coordenada ----------
NFC = lambda s: unicodedata.normalize("NFC", s)
NFD = lambda s: unicodedata.normalize("NFD", s)
TEXTOS = {
    "afliação_nfc": NFC("aflição"), "coração_nfc": NFC("coração"),
    "coração_nfd": NFD("coração"), "marcas_nfd": NFD("ç ã é"),
    "ligaduras": NFC("fi fl ffi filho flor ofício"),
    "kerning": "AV To Va", "frase": NFC("coração filho"),
    "marcas_sem_precomposta": NFD("a\u0327 o\u0327 a\u0303\u0301 e\u0327"),
}
MONT_COORDS = ["-", "wght=100", "wght=300", "wght=400", "wght=700", "wght=900"]
FRAU_COORDS = ["-", "opsz=9,wght=900,SOFT=0,WONK=1", "wght=100", "wght=400",
               "opsz=72", "opsz=144", "opsz=144,wght=400", "SOFT=50", "SOFT=100",
               "WONK=0", "opsz=9,wght=100,SOFT=0,WONK=0",
               "opsz=144,wght=900,SOFT=100,WONK=1", "opsz=72,wght=400,SOFT=50,WONK=0"]
casos = []  # (id, fontkey, funcs, coords, feats, textkey)
for ck in MONT_COORDS:
    for tk in TEXTOS: casos.append((f"mont|{ck}|{tk}", "montserrat", "ft", ck, "-", tk))
for ck in FRAU_COORDS:
    for tk in TEXTOS: casos.append((f"frau|{ck}|{tk}", "fraunces", "ft", ck, "-", tk))
# features desligadas nos extremos + rota OT (HVAR puro) p/ comparar
for fk, ck in (("montserrat", "wght=100"), ("montserrat", "wght=900"),
               ("fraunces", "wght=100"), ("fraunces", "opsz=144,wght=900,SOFT=100,WONK=1")):
    for feats in ("liga=0", "kern=0", "liga=0,kern=0,mark=0,mkmk=0"):
        casos.append((f"{fk[:4]}|{ck}|{feats}|ligaduras", fk, "ft", ck, feats, "ligaduras"))
        casos.append((f"{fk[:4]}|{ck}|{feats}|coração_nfd", fk, "ft", ck, feats, "coração_nfd"))
    casos.append((f"{fk[:4]}|{ck}|ot|afliação_nfc", fk, "ot", ck, "-", "afliação_nfc"))
    casos.append((f"{fk[:4]}|{ck}|ot|coração_nfd", fk, "ot", ck, "-", "coração_nfd"))

inp = "\n".join("\t".join([cid, FONTS[fk], str(SIZE), funcs, ck, feats, TEXTOS[tk]])
                for cid, fk, funcs, ck, feats, tk in casos) + "\n"
out, err, dt = run([str(HB), "shape"], inp)
rows = [json.loads(l) for l in out.strip().split("\n")]
assert len(rows) == len(casos), (len(rows), len(casos))
by_id = {r["id"]: r for r in rows}
log(f"shape: {len(rows)} casos em {dt:.0f}ms stderr={err.strip()!r}")
(BASE / "shaping/variavel_shaping.json").write_text(json.dumps(
    {"size_px": SIZE, "casos": rows}, ensure_ascii=False, indent=1))

with open(BASE / "shaping/variavel_advances.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["caso", "font", "funcs", "coords", "features", "texto", "idx", "glyph_id",
                "glyph_name", "cluster_byte", "hb_x_advance", "hb_glyph_h_advance",
                "ft_advance_scaled", "hb_menos_ft", "x_offset", "y_offset", "abs_x",
                "ft_advance_design", "ft_outline_points", "ft_outline_contours",
                "ft_bbox_x_min", "ft_bbox_y_min", "ft_bbox_x_max", "ft_bbox_y_max",
                "ft_outline_checksum", "total_px"])
    for r in rows:
        for g in r["glyphs"]:
            w.writerow([r["id"], Path(r["font"]).name, r["funcs"], r["coords_pedidas"],
                        r["features"], r["texto"], g["visual_index"], g["glyph_id"],
                        g["glyph_name"], g["cluster_byte"], g["x_advance"],
                        g["hb_glyph_h_advance"], g["ft_advance_scaled_26_6"],
                        g["x_advance"] - g["ft_advance_scaled_26_6"], g["x_offset"],
                        g["y_offset"], g["abs_x"], g["ft_advance_design"],
                        g["ft_outline_points"], g["ft_outline_contours"],
                        g["ft_bbox_design"]["x_min"], g["ft_bbox_design"]["y_min"],
                        g["ft_bbox_design"]["x_max"], g["ft_bbox_design"]["y_max"],
                        g["ft_outline_checksum_fnv1a"], r["total_px"]])

# ---------- analise de coerencia ----------
def analise():
    dif_hadv, dif_xadv, dif_ext, dif_cbox = [], [], [], []
    for r in rows:
        esc = SIZE * 64 / r["upem"]
        for g in r["glyphs"]:
            dif_hadv.append(abs(g["hb_glyph_h_advance"] - g["ft_advance_scaled_26_6"]))
            dif_xadv.append(g["x_advance"] - g["ft_advance_scaled_26_6"])  # kern/mark GPOS
            if g["hb_extents"] and g["ft_outline_points"] > 0:
                b = g["ft_bbox_design"]
                dif_ext.append(max(abs(g["hb_extents"]["x_bearing"] - b["x_min"] * esc),
                                   abs(g["hb_extents"]["y_bearing"] - b["y_max"] * esc),
                                   abs(g["hb_extents"]["width"] - (b["x_max"] - b["x_min"]) * esc),
                                   abs(g["hb_extents"]["height"] + (b["y_max"] - b["y_min"]) * esc)))
                cb = g["ft_cbox_design"]
                dif_cbox.append(max(abs(g["hb_extents"]["x_bearing"] - cb["x_min"] * esc),
                                    abs(g["hb_extents"]["y_bearing"] - cb["y_max"] * esc),
                                    abs(g["hb_extents"]["width"] - (cb["x_max"] - cb["x_min"]) * esc),
                                    abs(g["hb_extents"]["height"] + (cb["y_max"] - cb["y_min"]) * esc)))
    def stats(v): return {"n": len(v), "max_abs": max(v), "media_abs": round(statistics.mean(v), 3)}
    # marcas combinantes NFD
    marcas = {}
    for fk, ck in (("mont", "wght=100"), ("mont", "wght=900"), ("frau", "wght=100"),
                   ("frau", "opsz=9,wght=900,SOFT=0,WONK=1")):
        r = by_id[f"{fk}|{ck}|coração_nfd"]
        marcas[f"{fk}|{ck}"] = [{"glyph": g["glyph_name"], "cluster": g["cluster_byte"],
                                 "x_adv": g["x_advance"], "x_off": g["x_offset"], "y_off": g["y_offset"]}
                                for g in r["glyphs"]]
    # ligaduras sob variacao
    lig = {}
    for r in rows:
        if r["texto"] == TEXTOS["ligaduras"] and r["features"] == "-":
            lig[r["id"]] = [g["glyph_name"] for g in r["glyphs"]]
    # efeito de eixo: largura total + checksum do 'a'/'ç' por coordenada
    efeito = {}
    for r in rows:
        if r["texto"] == TEXTOS["afliação_nfc"] and r["funcs"] == "ft" and r["features"] == "-":
            efeito[r["id"]] = {"total_px": r["total_px"],
                               "glifos": [g["glyph_name"] for g in r["glyphs"]],
                               "checksums": [g["ft_outline_checksum_fnv1a"][:8] for g in r["glyphs"]],
                               "advances_px": [round(g["x_advance"] / 64, 2) for g in r["glyphs"]]}
    # glifos sem efeito de wght (checksum igual 100 vs 900) em 'frase'
    sem_efeito = {}
    for fk, c1, c2 in (("mont", "wght=100", "wght=900"), ("frau", "wght=100", "opsz=9,wght=900,SOFT=0,WONK=1")):
        a, b = by_id[f"{fk}|{c1}|frase"], by_id[f"{fk}|{c2}|frase"]
        sem_efeito[fk] = [x["glyph_name"] for x, y in zip(a["glyphs"], b["glyphs"])
                          if x["ft_outline_checksum_fnv1a"] == y["ft_outline_checksum_fnv1a"]]
    # OT x FT funcs
    ot_ft = []
    for r in rows:
        if r["funcs"] == "ot":
            base = by_id[r["id"].replace("|ot|", "|").replace("mont|", "mont|")] if False else None
            # par ft: mesmo prefixo de fonte/coords/texto
            cand = [x for x in rows if x["funcs"] == "ft" and x["font"] == r["font"]
                    and x["coords_pedidas"] == r["coords_pedidas"] and x["texto"] == r["texto"]
                    and x["features"] == "-"]
            if cand:
                ot_ft.append({"caso_ot": r["id"], "total_ot_px": r["total_px"],
                              "total_ft_px": cand[0]["total_px"],
                              "dif_total_1_64px": r["total_x_advance_1_64px"] - cand[0]["total_x_advance_1_64px"],
                              "mesmos_glifos": [g["glyph_id"] for g in r["glyphs"]] == [g["glyph_id"] for g in cand[0]["glyphs"]]})
    marcas_extra = {}
    for fk, ck in (("mont", "wght=100"), ("mont", "wght=900"), ("frau", "wght=100"),
                   ("frau", "opsz=9,wght=900,SOFT=0,WONK=1"), ("frau", "opsz=144,wght=900,SOFT=100,WONK=1")):
        r = by_id[f"{fk}|{ck}|marcas_sem_precomposta"]
        marcas_extra[f"{fk}|{ck}"] = [{"glyph": g["glyph_name"], "cluster": g["cluster_byte"],
            "x_adv": g["x_advance"], "x_off": g["x_offset"], "y_off": g["y_offset"]} for g in r["glyphs"]]
    wonk_soft = {}
    for ck in ("WONK=0", "SOFT=50", "SOFT=100"):
        a = by_id["frau|opsz=9,wght=900,SOFT=0,WONK=1|frase"]; b = by_id[f"frau|{ck}|frase"]
        wonk_soft[ck] = {"total_default_px": a["total_px"], "total_px": b["total_px"],
            "glifos_checksum_mudou": [x["glyph_name"] for x, y in zip(a["glyphs"], b["glyphs"])
                if x["ft_outline_checksum_fnv1a"] != y["ft_outline_checksum_fnv1a"]]}
    return {"marcas_sem_precomposta_nfd": marcas_extra, "wonk_soft_vs_default": wonk_soft,
            "hb_h_advance_vs_ft_scaled_1_64px": stats(dif_hadv),
            "hb_x_advance_menos_ft_scaled (kern/mark GPOS)": {
                "n": len(dif_xadv), "min": min(dif_xadv), "max": max(dif_xadv),
                "nao_zero": sum(1 for v in dif_xadv if v != 0)},
            "hb_extents_vs_ft_bbox_exata_escalado_1_64px": stats(dif_ext),
            "hb_extents_vs_ft_cbox_escalado_1_64px": stats(dif_cbox),
            "marcas_nfd_coração": marcas, "ligaduras_por_coordenada": lig,
            "efeito_eixo_afliação": efeito, "glifos_sem_efeito_wght_frase": sem_efeito,
            "ot_vs_ft_funcs": ot_ft}
coerencia = analise()
log("coerencia hadv", coerencia["hb_h_advance_vs_ft_scaled_1_64px"],
    "extents", coerencia["hb_extents_vs_ft_bbox_exata_escalado_1_64px"], coerencia["hb_extents_vs_ft_cbox_escalado_1_64px"],
    "xadv-ft", coerencia["hb_x_advance_menos_ft_scaled (kern/mark GPOS)"])

# ---------- 3. layout fixo x reflow ----------
def gaps(shape_row, pos_row=None):
    """gap de tinta entre glifos vizinhos (px); pos_row = posicoes de outro shaping (fixo)."""
    gs = shape_row["glyphs"]; out = []
    for i in range(len(gs) - 1):
        a, b = gs[i], gs[i + 1]
        ax = (pos_row["glyphs"][i]["abs_x"] if pos_row else a["abs_x"]) / 64
        bx = (pos_row["glyphs"][i + 1]["abs_x"] if pos_row else b["abs_x"]) / 64
        direita = ax + (a["hb_extents"]["x_bearing"] + a["hb_extents"]["width"]) / 64
        esquerda = bx + b["hb_extents"]["x_bearing"] / 64
        out.append(round(esquerda - direita, 2))
    return out
layout = {}
for fk, default_ck, alvos in (("mont", "wght=100", ["wght=400", "wght=900"]),
                              ("frau", "opsz=9,wght=900,SOFT=0,WONK=1",
                               ["wght=100", "opsz=144", "opsz=144,wght=900,SOFT=100,WONK=1"])):
    base = by_id[f"{fk}|{default_ck}|frase"]
    layout[fk] = {"texto": base["texto"], "coords_default": default_ck,
                  "largura_default_px": base["total_px"], "gaps_default_px": gaps(base), "alvos": {}}
    for ck in alvos:
        alvo = by_id[f"{fk}|{ck}|frase"]
        mesmos = [g["glyph_id"] for g in base["glyphs"]] == [g["glyph_id"] for g in alvo["glyphs"]]
        gf, gr = gaps(alvo, base), gaps(alvo)
        layout[fk]["alvos"][ck] = {
            "mesmos_glifos_que_default": mesmos, "largura_reflow_px": alvo["total_px"],
            "delta_largura_px": round(alvo["total_px"] - base["total_px"], 2),
            "fixo": {"gaps_tinta_px": gf, "gap_min_px": min(gf),
                     "sobreposicoes": sum(1 for v in gf if v < 0)},
            "reflow": {"gaps_tinta_px": gr, "gap_min_px": min(gr),
                       "sobreposicoes": sum(1 for v in gr if v < 0)}}
        log("layout", fk, ck, layout[fk]["alvos"][ck])
(BASE / "shaping/variavel_layout_fixo_vs_reflow.json").write_text(
    json.dumps(layout, ensure_ascii=False, indent=1))

# ---------- render util ----------
def render(font, size, coords, texto, pgm, W, H, ox, oy, pos="-", cpg="-", feats="-"):
    cmd = [str(HB), "render", font, str(size), "ft", coords, feats, texto,
           str(pgm), str(W), str(H), str(ox), str(oy), pos, cpg]
    out, err, dt = run(cmd)
    meta = json.loads(out); meta["wall_ms"] = round(dt, 3); meta["pgm_sha256"] = sha(pgm)
    return meta
def pgm_png(pgm, png):
    Image.open(pgm).convert("RGB").save(png); return png

# ---------- 5. repouso: default explicito x controle sem variacao ----------
repouso = {}
for fk, font, default_ck in (("montserrat", MONT, "wght=100"),
                             ("fraunces", FRAU, "opsz=9,wght=900,SOFT=0,WONK=1")):
    d = BASE / "frames"; a = d / f"variavel_repouso_{fk}_controle.pgm"
    b = d / f"variavel_repouso_{fk}_default_explicito.pgm"
    ma = render(font, 120, "-", NFC("aflição"), a, 760, 260, 40, 170)
    mb = render(font, 120, default_ck, NFC("aflição"), b, 760, 260, 40, 170)
    ia, ib = Image.open(a), Image.open(b)
    dif = sum(1 for x, y in zip(ia.getdata(), ib.getdata()) if x != y)
    pgm_png(a, d / f"variavel_repouso_{fk}_controle.png")
    pgm_png(b, d / f"variavel_repouso_{fk}_default_explicito.png")
    repouso[fk] = {"coords_default": default_ck, "sha_controle": ma["pgm_sha256"],
                   "sha_default_explicito": mb["pgm_sha256"],
                   "identico": ma["pgm_sha256"] == mb["pgm_sha256"], "pixels_diferentes": dif,
                   "total_px": ma["total_px"]}
    log("repouso", fk, repouso[fk])

# prancha de extremos por eixo
def prancha_extremos():
    itens = [("Montserrat wght=100 (default=min)", MONT, "wght=100"),
             ("Montserrat wght=400", MONT, "wght=400"),
             ("Montserrat wght=900 (max)", MONT, "wght=900"),
             ("Fraunces default opsz9 wght900 SOFT0 WONK1", FRAU, "opsz=9,wght=900,SOFT=0,WONK=1"),
             ("Fraunces wght=100", FRAU, "wght=100"),
             ("Fraunces opsz=144 wght=400", FRAU, "opsz=144,wght=400"),
             ("Fraunces SOFT=100", FRAU, "SOFT=100"),
             ("Fraunces WONK=0", FRAU, "WONK=0"),
             ("Fraunces all-max opsz144 wght900 SOFT100 WONK1", FRAU, "opsz=144,wght=900,SOFT=100,WONK=1")]
    W, Hh = 980, 150
    img = Image.new("RGB", (W, Hh * len(itens)), "white"); dr = ImageDraw.Draw(img)
    try: lf = ImageFont.load_default(size=20)
    except TypeError: lf = ImageFont.load_default()
    metas = []
    for i, (rot, font, ck) in enumerate(itens):
        pgm = BASE / f"frames/variavel_extremo_{i:02d}.pgm"
        m = render(font, 90, ck, NFC("aflição coração"), pgm, W, 110, 30, 82)
        img.paste(Image.open(pgm).convert("RGB"), (0, i * Hh + 34))
        dr.text((30, i * Hh + 6), f"{rot}  largura={m['total_px']:.1f}px@90", fill="black", font=lf)
        metas.append({"rotulo": rot, "coords": ck, "total_px": m["total_px"], "sha": m["pgm_sha256"]})
    p = BASE / "frames/variavel_prancha_extremos.png"; img.save(p)
    log("prancha extremos", p, sha(p))
    return {"arquivo": str(p), "sha256": sha(p), "itens": metas}
prancha = prancha_extremos()

# ---------- 4. animacao de eixo ----------
def posicoes_default(font, coords, texto, size):
    inp = f"p\t{font}\t{size}\tft\t{coords}\t-\t{texto}\n"
    r = json.loads(run([str(HB), "shape"], inp)[0])
    return ";".join(f"{g['abs_x']},{g['abs_y']}" for g in r["glyphs"]), r

def sequencia(nome, font, texto, size, W, H, ox, oy, coords_fn, pos="-", cpg_fn=None, n=60):
    d = BASE / "sequencias" / nome; d.mkdir(parents=True, exist_ok=True)
    frames, custos = [], []
    for i in range(n):
        t = i / (n - 1); ck = coords_fn(t)
        cpg = cpg_fn(t) if cpg_fn else "-"
        pgm = d / f"frame_{i:03d}.pgm"; png = d / f"frame_{i:03d}.png"
        m = render(font, size, ck, texto, pgm, W, H, ox, oy, pos=pos, cpg=cpg)
        pgm_png(pgm, png)
        frames.append({"frame": i, "t": round(t, 4), "coords": ck, "coords_por_glifo": cpg,
                       "total_px": m["total_px"], "ink_bbox_px": m["ink_bbox_px"],
                       "png": str(png), "png_sha256": sha(png),
                       "wall_ms": m["wall_ms"], "interno_ms": m["elapsed_ms_interno"]})
        custos.append(m["wall_ms"])
    mp4 = BASE / "sequencias" / f"{nome}.mp4"
    out, err, dt = run(["ffmpeg", "-y", "-v", "error", "-framerate", "30",
                        "-i", str(d / "frame_%03d.png"), "-c:v", "libx264", "-pix_fmt", "yuv420p",
                        "-crf", "18", "-threads", "1", "-r", "30", str(mp4)])
    probe = json.loads(run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v:0",
                            "-show_entries", "stream=nb_read_frames,r_frame_rate,width,height,duration",
                            "-of", "json", str(mp4)])[0])["streams"][0]
    # prancha amostras
    idx = [0, 15, 30, 45, 59]
    img = Image.new("RGB", (W, (H + 28) * len(idx)), "white"); dr = ImageDraw.Draw(img)
    try: lf = ImageFont.load_default(size=20)
    except TypeError: lf = ImageFont.load_default()
    for j, i in enumerate(idx):
        img.paste(Image.open(frames[i]["png"]), (0, j * (H + 28) + 28))
        dr.text((16, j * (H + 28) + 4),
                f"{nome} frame {i} coords={frames[i]['coords']} largura={frames[i]['total_px']:.1f}px",
                fill="black", font=lf)
    pr = BASE / f"frames/variavel_prancha_{nome}.png"; img.save(pr)
    res = {"nome": nome, "frames": n, "fps": 30, "mp4": str(mp4), "mp4_sha256": sha(mp4),
           "ffprobe": probe, "prancha": str(pr), "prancha_sha256": sha(pr),
           "custo_wall_ms_por_frame": {"media": round(statistics.mean(custos), 2),
                                       "mediana": round(statistics.median(custos), 2),
                                       "max": round(max(custos), 2),
                                       "nota": "inclui spawn do helper por frame"},
           "custo_interno_ms_por_frame_media": round(statistics.mean(
               [f["interno_ms"] for f in frames]), 3),
           "largura_inicial_px": frames[0]["total_px"], "largura_final_px": frames[-1]["total_px"],
           "detalhe_frames": frames}
    log("sequencia", nome, "mp4", res["mp4_sha256"][:16], probe,
        "custo medio wall", res["custo_wall_ms_por_frame"]["media"], "ms")
    return res

texto_anim = NFC("aflição")
pos_mont_default, _ = posicoes_default(MONT, "wght=100", texto_anim, 120)
pos_mont_400, shape400 = posicoes_default(MONT, "wght=400", texto_anim, 120)
ng400 = len(shape400["glyphs"])
seqs = {}
seqs["mont_reflow"] = sequencia(
    "variavel_montserrat_wght_reflow", MONT, texto_anim, 120, 760, 260, 40, 170,
    lambda t: f"wght={100 + 800 * t:.1f}")
seqs["mont_fixo"] = sequencia(
    "variavel_montserrat_wght_fixo", MONT, texto_anim, 120, 760, 260, 40, 170,
    lambda t: f"wght={100 + 800 * t:.1f}", pos=pos_mont_default)
seqs["frau_reflow"] = sequencia(
    "variavel_fraunces_multieixo_reflow", FRAU, texto_anim, 120, 760, 260, 40, 170,
    lambda t: f"opsz={9 + 135 * t:.1f},wght={100 + 800 * t:.1f},SOFT={100 * t:.1f},WONK=1")
def cpg_stagger(t):
    vals = []
    for i in range(ng400):
        p = min(1.0, max(0.0, t * 1.45 - i * 0.075))
        vals.append(f"wght={100 + 800 * p:.1f}")
    return ";".join(vals)
seqs["mont_por_glifo"] = sequencia(
    "variavel_montserrat_wght_por_glifo", MONT, texto_anim, 120, 760, 260, 40, 170,
    lambda t: "wght=400", pos=pos_mont_400, cpg_fn=cpg_stagger)

# determinismo: repetir 2 sequencias inteiras e comparar hashes frame a frame + mp4
determinismo = {}
for chave, nome, font, ckfn, pos, cpgfn in (
        ("mont_reflow", "variavel_montserrat_wght_reflow", MONT,
         lambda t: f"wght={100 + 800 * t:.1f}", "-", None),
        ("mont_por_glifo", "variavel_montserrat_wght_por_glifo", MONT,
         lambda t: "wght=400", pos_mont_400, cpg_stagger)):
    rep = sequencia(nome + "_repeat", font, texto_anim, 120, 760, 260, 40, 170, ckfn, pos=pos, cpg_fn=cpgfn)
    orig = seqs[chave]
    iguais = sum(1 for a, b in zip(orig["detalhe_frames"], rep["detalhe_frames"])
                 if a["png_sha256"] == b["png_sha256"])
    determinismo[chave] = {"frames_iguais": iguais, "frames_total": 60,
                           "mp4_original_sha256": orig["mp4_sha256"],
                           "mp4_repeat_sha256": rep["mp4_sha256"],
                           "mp4_identico": orig["mp4_sha256"] == rep["mp4_sha256"]}
    log("determinismo", chave, determinismo[chave])

# limiar rvrn Fraunces: h.alt -> h conforme opsz
rvrn_inp = "".join(f"rvrn{o}\t{FRAU}\t100\tft\topsz={o}\t-\tfilho\n" for o in (9,18,20,21,22,24,36,72,144))
rvrn = [{"opsz": o, "glifos": [g["glyph_name"] for g in json.loads(l)["glyphs"]]}
        for o, l in zip((9,18,20,21,22,24,36,72,144), run([str(HB), "shape"], rvrn_inp)[0].strip().split("\n"))]
log("rvrn opsz", rvrn)
resumo = {"rvrn_fraunces_opsz_filho": rvrn, "fontes_escolhidas": escolhidas, "probe_acoplamento_hb_ft": probes,
          "coerencia": coerencia, "layout_fixo_vs_reflow": layout, "repouso": repouso,
          "prancha_extremos": prancha,
          "sequencias": {k: {kk: vv for kk, vv in v.items() if kk != "detalhe_frames"}
                         for k, v in seqs.items()},
          "determinismo": determinismo}
(BASE / "dados/variavel_resumo.json").write_text(json.dumps(resumo, ensure_ascii=False, indent=1))
(BASE / "sequencias/variavel_manifest.json").write_text(json.dumps(
    {"sequencias": seqs, "determinismo": determinismo}, ensure_ascii=False, indent=1))
(BASE / "shaping/variavel_coerencia.json").write_text(json.dumps(
    {"probe_acoplamento_hb_ft": probes, "coerencia": coerencia}, ensure_ascii=False, indent=1))
(BASE / "logs/frente_d.log").write_text("\n".join(LOG) + "\n")
log("FIM frente D")
(BASE / "logs/frente_d.log").write_text("\n".join(LOG) + "\n")
