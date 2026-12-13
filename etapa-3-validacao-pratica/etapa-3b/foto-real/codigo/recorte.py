#!/usr/bin/env python3
"""Recorte real do violao (foto CC BY-SA 3.0, ver ORIGEM-E-LICENCA.md).

Tecnica: OpenCV GrabCut (segmentacao iterativa GMM + graph cut),
inicializado por retangulo ao redor do sujeito + borda como fundo certo.
Pos-processo documentado: maior componente conectado, fechamento
morfologico pequeno, erosao de 1 px e feather gaussiano leve para
evitar halo branco do fundo original. Sem modelo baixado, sem IA
generativa; deterministico para os mesmos parametros.

Uso (venv do projeto MPB, que tem opencv-python-headless):
  ~/workspace/tools/mpb-tools/venv/bin/python codigo/recorte.py
"""
import json
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "assets" / "guitarra_di_giorgio_original.jpg"
# Retangulo inicial (x, y, w, h) ao redor do violao, inspecionado na foto.
RECT = (95, 65, 680, 1585)
ITER = 6


def main():
    bgr = cv2.imread(str(SRC))
    assert bgr is not None, SRC
    h, w = bgr.shape[:2]
    mask = np.zeros((h, w), np.uint8)
    bgd = np.zeros((1, 65), np.float64)
    fgd = np.zeros((1, 65), np.float64)
    cv2.grabCut(bgr, mask, RECT, bgd, fgd, ITER, cv2.GC_INIT_WITH_RECT)
    # 2a passada com sementes: o fundo da foto e branco conhecido; pixels
    # quase-brancos e dessaturados (fundo, sombra clara da base, vaos da
    # mao do violao) sao fundo CERTO. A madeira clara e saturada (pessego),
    # por isso nao e atingida pela regra (S alto). Sem isso, o GrabCut puro
    # inclui a sombra da base como sujeito (conferido visualmente).
    hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV)
    quase_branco = (hsv[..., 1] < 30) & (hsv[..., 2] > 230)
    mask2 = np.where(mask == cv2.GC_FGD, cv2.GC_PR_FGD, mask).astype(np.uint8)
    mask2[quase_branco] = cv2.GC_BGD
    # nucleo erodido do FG anterior como semente certa (longe da borda)
    fg_prev = np.where((mask == cv2.GC_FGD) | (mask == cv2.GC_PR_FGD), 255, 0).astype(np.uint8)
    nucleo = cv2.erode(fg_prev, np.ones((9, 9), np.uint8), iterations=2)
    mask2[(nucleo > 0) & ~quase_branco] = cv2.GC_FGD
    bgd2 = np.zeros((1, 65), np.float64); fgd2 = np.zeros((1, 65), np.float64)
    cv2.grabCut(bgr, mask2, None, bgd2, fgd2, ITER, cv2.GC_INIT_WITH_MASK)
    mask = mask2
    fg = np.where((mask == cv2.GC_FGD) | (mask == cv2.GC_PR_FGD), 255, 0).astype(np.uint8)

    # maior componente conectado (remove ilhas espurias do fundo)
    n, labels, stats, _ = cv2.connectedComponentsWithStats(fg, connectivity=8)
    maior = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))
    fg = np.where(labels == maior, 255, 0).astype(np.uint8)
    # resto da sombra do piso: faixa inferior da foto (abaixo do cavalete),
    # onde o corpo do violao e madeira saturada; pixel palido dessaturado
    # ali so pode ser sombra/fundo. Regra localizada e declarada (aplicar
    # na foto inteira comeria trechos claros do braco/tarraxas: testado).
    hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV)
    palido = (hsv[..., 1] < 32) & (hsv[..., 2] > 200)
    palido[:1480, :] = False
    fg[palido] = 0
    n, labels, stats, _ = cv2.connectedComponentsWithStats(fg, connectivity=8)
    maior = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))
    fg = np.where(labels == maior, 255, 0).astype(np.uint8)
    # fechamento pequeno p/ serrilhado; NAO preenche furos (vaos da mao
    # do violao continuam transparentes, como na foto)
    fg = cv2.morphologyEx(fg, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8), iterations=1)
    # erosao 1px contra halo branco + feather
    fg_er = cv2.erode(fg, np.ones((3, 3), np.uint8), iterations=1)
    alpha = cv2.GaussianBlur(fg_er, (0, 0), sigmaX=0.9)

    rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
    rgba = np.dstack([rgb, alpha])
    ys, xs = np.where(alpha > 8)
    x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    pad = 12
    x0, y0 = max(0, x0 - pad), max(0, y0 - pad)
    x1, y1 = min(w, x1 + pad), min(h, y1 + pad)

    Image.fromarray(alpha).save(ROOT / "assets" / "mascara_alpha.png")
    Image.fromarray(rgba[y0:y1, x0:x1]).save(ROOT / "assets" / "violao_recorte_rgba.png")

    # conferencias visuais: sobre magenta e sobre xadrez
    a = alpha.astype(np.float32) / 255.0
    magenta = np.zeros_like(rgb); magenta[:] = (255, 0, 200)
    comp = (rgb * a[..., None] + magenta * (1 - a[..., None])).astype(np.uint8)
    Image.fromarray(comp).save(ROOT / "frames" / "conferencia_mascara_magenta.png")
    yy, xx = np.mgrid[0:h, 0:w]
    xadrez = np.where(((xx // 24 + yy // 24) % 2)[..., None] == 0, 235, 180).astype(np.uint8)
    xadrez = np.repeat(xadrez, 3, axis=2)
    comp2 = (rgb * a[..., None] + xadrez * (1 - a[..., None])).astype(np.uint8)
    Image.fromarray(comp2[y0:y1, x0:x1]).save(ROOT / "frames" / "conferencia_recorte_xadrez.png")

    metricas = {
        "foto_px": [w, h], "rect_grabcut": list(RECT), "iteracoes": ITER,
        "opencv": cv2.__version__,
        "cobertura_alpha_gt128_pct": round(float((alpha > 128).mean() * 100), 2),
        "bbox_recorte": [int(x0), int(y0), int(x1), int(y1)],
        "recorte_px": [int(x1 - x0), int(y1 - y0)],
        "componentes_removidos": int(n - 2),
    }
    (ROOT / "metricas" / "recorte.json").write_text(
        json.dumps(metricas, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps(metricas, ensure_ascii=False))


if __name__ == "__main__":
    main()
