#!/usr/bin/env python3
"""Teste tipografico curto: layout CONGELADO (origens do shaping de
referencia, como a cena da Etapa 3 faz) x RELAYOUT CONTROLADO (re-shape
do run completo no peso testado, recentrado, mesma baseline/tracking).

Runs variaveis animados da cena: heroi (Fraunces 258, ref wght=650) e
frase1+frase2 (Montserrat 64, ref wght=600). Pesos principais = extremos
e meio do eixo wght das fontes (100/500/900); pesos da faixa animada da
cena entram como suplemento no JSON.

Metricas por (run, peso, modo), a partir dos bitmaps reais por glyph ID
(mesmo helper glyphid_var, mesma colocacao fracionaria de mascara_run):
- largura total de avanco (relayout) x largura congelada de referencia;
- caixa de tinta (ink bbox) e margens ate as bordas do quadro 1080;
- pares adjacentes nao-espaco: gap horizontal de tinta (negativo =
  sobreposicao de bbox), overlap de tinta em px equivalentes
  (soma de min(a,b)/255) e px com ambas coberturas > 0 / > 127;
- overlap total entre todos os pares; gap minimo entre palavras;
- area de tinta (soma cobertura/255);
- deslocamento de origem relayout x congelado (media/max).
Isto mede colisao/espacamento; NAO e teste de legibilidade humana.
"""
import csv, json, math, sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

ETAPA3 = Path.home() / "workspace/motor-validacao/etapa-3"
sys.path.insert(0, str(ETAPA3 / "codigo"))
import cena  # noqa: E402

AQUI = Path(__file__).resolve().parent.parent
PESOS_PRINCIPAIS = [100, 500, 900]
# faixa realmente animada na cena (wght_animado): heroi 420->880, frase 350->820
PESOS_CENA = {"heroi": [420, 880], "frase1": [350, 820], "frase2": [350, 820]}


def origens(run, coords):
    """Origens congeladas (referencia) e relayout (re-shape no peso)."""
    congelado = [(g["origem_x"], g["origem_y"]) for g in run.glyphs]
    d = cena.hb_shape_seguro(run.id + "_relayout", run.fonte, run.size,
                             coords, run.texto)
    total = d["total_x_advance_64"] / 64.0 + run.tracking * max(0, len(d["glyphs"]) - 1)
    x0 = cena.W / 2 - total / 2.0
    relayout, gids_relayout = [], []
    for i, g in enumerate(d["glyphs"]):
        relayout.append((x0 + g["abs_x_64"] / 64.0 + run.tracking * i,
                         run.baseline - g["abs_y_64"] / 64.0))
        gids_relayout.append(g["glyph_id"])
    return congelado, relayout, total, gids_relayout


def colocar(run, origens_xy, coords):
    """Bitmap de cada glifo colocado no quadro (cobertura float 0..1 por
    glifo, recortada a sua caixa de tinta) + caixa (x0,y0,x1,y1)."""
    pedidos, itens = [], []
    for g, (ox, oy) in zip(run.glyphs, origens_xy):
        ix, iy = math.floor(ox), math.floor(oy)
        fx = int(round((ox - ix) * 64)); fy = -int(round((oy - iy) * 64))
        chave = (run.fonte, run.size, g["glyph_id"], fx % 64, fy, coords)
        if fx == 64:
            ix += 1
            chave = (run.fonte, run.size, g["glyph_id"], 0, fy, coords)
        pedidos.append(chave); itens.append((chave, ix, iy))
    bmps = cena.bitmaps(pedidos)
    colocados = []
    for g, (chave, ix, iy) in zip(run.glyphs, itens):
        bmp, left, top = bmps[chave]
        caixa = (ix + left, iy - top, ix + left + bmp.shape[1], iy - top + bmp.shape[0])
        colocados.append({"glyph_name": g["glyph_name"], "palavra": g["palavra"],
                          "cob": bmp.astype(np.float32) / 255.0, "caixa": caixa,
                          "vazio": bmp.size == 0 or not bmp.any()})
    return colocados


def overlap(a, b):
    """(px equivalentes de tinta sobreposta, px ambas>0, px ambas>127)."""
    ax0, ay0, ax1, ay1 = a["caixa"]; bx0, by0, bx1, by1 = b["caixa"]
    x0, y0, x1, y1 = max(ax0, bx0), max(ay0, by0), min(ax1, bx1), min(ay1, by1)
    if x1 <= x0 or y1 <= y0:
        return 0.0, 0, 0
    ca = a["cob"][y0 - ay0:y1 - ay0, x0 - ax0:x1 - ax0]
    cb = b["cob"][y0 - by0:y1 - by0, x0 - bx0:x1 - bx0]
    return (float(np.minimum(ca, cb).sum()),
            int(((ca > 0) & (cb > 0)).sum()),
            int(((ca > 0.5) & (cb > 0.5)).sum()))


def medir(run, colocados):
    tinta = [c for c in colocados if not c["vazio"]]
    x0 = min(c["caixa"][0] for c in tinta); x1 = max(c["caixa"][2] for c in tinta)
    y0 = min(c["caixa"][1] for c in tinta); y1 = max(c["caixa"][3] for c in tinta)
    gaps, gaps_palavra, pares = [], [], []
    for a, b in zip(tinta, tinta[1:]):   # adjacentes de tinta (espacos fora)
        gap = b["caixa"][0] - a["caixa"][2]
        eq, p0, p127 = overlap(a, b)
        gaps.append(gap)
        if a["palavra"] != b["palavra"]:
            gaps_palavra.append(gap)
        pares.append({"par": f'{a["glyph_name"]}|{b["glyph_name"]}',
                      "gap_tinta_px": gap, "overlap_eq_px": round(eq, 2),
                      "overlap_px_ambas_gt0": p0, "overlap_px_ambas_gt127": p127})
    tot_eq = tot_p0 = tot_p127 = 0.0
    for i in range(len(tinta)):
        for j in range(i + 1, len(tinta)):
            eq, p0, p127 = overlap(tinta[i], tinta[j])
            tot_eq += eq; tot_p0 += p0; tot_p127 += p127
    return {
        "ink_bbox": [x0, y0, x1, y1], "ink_largura_px": x1 - x0,
        "margem_esq_px": x0, "margem_dir_px": cena.W - x1,
        "area_tinta_eq_px": round(float(sum(c["cob"].sum() for c in tinta)), 1),
        "gap_adjacente_min_px": min(gaps) if gaps else None,
        "gap_adjacente_mediana_px": float(np.median(gaps)) if gaps else None,
        "gap_entre_palavras_min_px": min(gaps_palavra) if gaps_palavra else None,
        "pares_adjacentes_com_overlap_tinta": sum(1 for p in pares if p["overlap_eq_px"] > 0),
        "overlap_adjacente_eq_px": round(sum(p["overlap_eq_px"] for p in pares), 2),
        "overlap_todos_pares_eq_px": round(tot_eq, 2),
        "overlap_todos_pares_px_gt0": int(tot_p0),
        "overlap_todos_pares_px_gt127": int(tot_p127),
        "pares_adjacentes": pares,
    }


def faixa_png(run, colocados, rotulo):
    """Faixa de evidencia: tinta preta sobre branco, largura do quadro."""
    tinta = [c for c in colocados if not c["vazio"]]
    y0 = min(c["caixa"][1] for c in tinta) - 8
    y1 = max(c["caixa"][3] for c in tinta) + 8
    img = np.ones((y1 - y0, cena.W), np.float32)
    for c in tinta:
        cx0, cy0, cx1, cy1 = c["caixa"]
        sx0, sy0 = max(0, -cx0), max(0, y0 - cy0)
        sx1 = min(c["cob"].shape[1], cena.W - cx0)
        sy1 = min(c["cob"].shape[0], y1 - cy0)
        if sx1 <= sx0 or sy1 <= sy0:
            continue
        dst = img[cy0 + sy0 - y0:cy0 + sy1 - y0, cx0 + sx0:cx0 + sx1]
        img[cy0 + sy0 - y0:cy0 + sy1 - y0, cx0 + sx0:cx0 + sx1] = \
            dst * (1.0 - c["cob"][sy0:sy1, sx0:sx1])   # tinta preta s/ branco
    faixa = Image.fromarray((img * 255).astype(np.uint8)).convert("RGB")
    cab = Image.new("RGB", (cena.W, 28), (240, 240, 240))
    ImageDraw.Draw(cab).text((10, 7), rotulo, fill=(0, 0, 0))
    out = Image.new("RGB", (cena.W, 28 + faixa.height), (255, 255, 255))
    out.paste(cab, (0, 0)); out.paste(faixa, (0, 28))
    return out


def main():
    runs = cena.construir_runs()
    resultados, faixas = [], []
    for nome in ("heroi", "frase1", "frase2"):
        run = runs[nome]
        pesos = sorted(set(PESOS_PRINCIPAIS + PESOS_CENA[nome] +
                           [int(run.coords_ref.split("wght=")[1].split(",")[0])]))
        for wght in pesos:
            coords = cena.coords_com_wght(run.coords_ref, wght)
            cong_xy, rel_xy, total_rel, gids_rel = origens(run, coords)
            desloc = [abs(r[0] - c[0]) for r, c in zip(rel_xy, cong_xy)]
            for modo, xy in (("congelado", cong_xy), ("relayout", rel_xy)):
                colocados = colocar(run, xy, coords)
                m = medir(run, colocados)
                resultados.append({
                    "run": nome, "texto": run.texto, "fonte": run.fonte,
                    "size_px": run.size, "coords_ref": run.coords_ref,
                    "wght": wght, "principal": wght in PESOS_PRINCIPAIS,
                    "modo": modo,
                    "largura_avanco_px": round(run.total_px if modo == "congelado"
                                               else total_rel, 2),
                    "glyph_ids_iguais_ao_ref": gids_rel == [g["glyph_id"] for g in run.glyphs],
                    "desloc_origem_media_px": round(float(np.mean(desloc)), 2) if modo == "relayout" else 0.0,
                    "desloc_origem_max_px": round(float(np.max(desloc)), 2) if modo == "relayout" else 0.0,
                    **m})
                if wght in PESOS_PRINCIPAIS:
                    faixas.append(faixa_png(
                        run, colocados,
                        f"{nome} wght={wght} {modo} (ref {run.coords_ref})"))
            print(nome, wght, "ok", flush=True)
    (AQUI / "dados" / "layout.json").write_text(
        json.dumps(resultados, indent=1, ensure_ascii=False))
    cols = ["run", "wght", "principal", "modo", "largura_avanco_px",
            "ink_largura_px", "margem_esq_px", "margem_dir_px",
            "area_tinta_eq_px", "gap_adjacente_min_px",
            "gap_adjacente_mediana_px", "gap_entre_palavras_min_px",
            "pares_adjacentes_com_overlap_tinta", "overlap_adjacente_eq_px",
            "overlap_todos_pares_eq_px", "overlap_todos_pares_px_gt0",
            "overlap_todos_pares_px_gt127", "desloc_origem_media_px",
            "desloc_origem_max_px", "glyph_ids_iguais_ao_ref"]
    with open(AQUI / "dados" / "layout.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader(); w.writerows(resultados)
    # prancha: heroi (6 faixas) e frase1+frase2 (12 faixas) separadas
    for nome, sel in (("heroi", faixas[:6]), ("frase", faixas[6:])):
        prancha = Image.new("RGB", (cena.W, sum(f.height for f in sel)), (255, 255, 255))
        y = 0
        for f in sel:
            prancha.paste(f, (0, y)); y += f.height
        prancha.save(AQUI / "evidencias" / f"layout_{nome}_congelado_vs_relayout.png")
        print("prancha", nome, prancha.size)
    return 0


if __name__ == "__main__":
    sys.exit(main())
