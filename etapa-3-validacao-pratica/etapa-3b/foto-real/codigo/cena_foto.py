#!/usr/bin/env python3
"""Cena foto-real da Etapa 3B (5 s, 1080x1920, 30 fps), render(t) deterministico.

Reutiliza o pipeline tipografico da Etapa 3 SEM reshaping ingenuo:
importa Run/mascara_run de ../../etapa-3/codigo/cena.py (shaping de run
completo HarfBuzz -> glyph ID -> FreeType; animacao desloca/esmaece
bitmaps por palavra/cluster, nunca re-shapeia substring).

Planos (prova de profundidade com midia real):
  1. fundo gradiente + disco + palavra gigante "VIOLAO" (SEGUNDO plano,
     parcialmente ocluida pelo recorte);
  2. recorte fotografico real do violao (mascara GrabCut, ver recorte.py)
     com sombra, subida de entrada e flutuacao/respiracao leves;
  3. texto em PRIMEIRO plano sobre a foto (heroi "meu violao" por cluster,
     frase por palavra, credito da foto legivel no rodape).

Uso: python3 codigo/cena_foto.py [t] [saida.png]   (frame isolado / seek)
     python3 codigo/render.py                      (MP4 + frames + metricas)
"""
import json, math, sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT.parent.parent / "etapa-3" / "codigo"))
import cena as base  # noqa: E402  (pipeline HarfBuzz+FreeType da Etapa 3)

W, H = base.W, base.H
CFG = json.loads((ROOT / "config" / "cena.json").read_text())
EV = CFG["eventos"]
COR = {k: base.cor(v) for k, v in CFG["cores"].items()}

_RECORTE = Image.open(ROOT / "assets" / "violao_recorte_rgba.png").convert("RGBA")

_RUNS = {}
def runs():
    if _RUNS:
        return _RUNS
    _RUNS["fundo"] = base.Run("fundo", "montserrat", 300, "wght=800",
                              "VIOLÃO", baseline=905, tracking=6.0)
    _RUNS["eyebrow"] = base.Run("eyebrow", "montserrat", 40, "wght=700",
                                "FOTOGRAFIA REAL · RECORTE", baseline=168, tracking=10.0)
    _RUNS["heroi"] = base.Run("heroi", "fraunces", 172,
                              "wght=650,opsz=144,SOFT=50,WONK=1",
                              "meu violão", baseline=1528)
    _RUNS["frase"] = base.Run("frase", "montserrat", 56, "wght=600",
                              "chora na madeira do Brasil", baseline=1646)
    _RUNS["credito"] = base.Run("credito", "montserrat", 31, "wght=600",
                                "Foto: PJ · Wikimedia Commons · CC BY-SA 3.0",
                                baseline=1828)
    _RUNS["tecnica"] = base.Run("tecnica", "montserrat", 28, "wght=500",
                                "recorte GrabCut · texto HarfBuzz/FreeType",
                                baseline=1882)
    return _RUNS


def _fundo():
    g = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
    img = (COR["fundo_topo"][None, None, :] * (1 - g) +
           COR["fundo_base"][None, None, :] * g).repeat(W, axis=1).copy()
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.hypot(xx - 540, yy - 1020)
    disco = np.clip((430 - d) / 60.0, 0, 1) ** 1.5 * 0.34
    img = base.compor_sobre(img, np.broadcast_to(COR["disco"], (H, W, 3)), disco)
    return img


_BG = _fundo()


def _colar_texto(img, masc, caixa, cor_rgb, alfa=1.0, dx=0, dy=0):
    if masc is None:
        return img
    x0, y0, x1, y1 = caixa
    x0, x1, y0, y1 = x0 + dx, x1 + dx, y0 + dy, y1 + dy
    sx0, sy0 = max(0, -x0), max(0, -y0)
    sx1 = min(masc.shape[1], W - x0); sy1 = min(masc.shape[0], H - y0)
    if sx1 <= sx0 or sy1 <= sy0:
        return img
    m = masc[sy0:sy1, sx0:sx1] * alfa
    reg = img[y0 + sy0:y0 + sy1, x0 + sx0:x0 + sx1]
    img[y0 + sy0:y0 + sy1, x0 + sx0:x0 + sx1] = base.compor_sobre(
        reg, np.broadcast_to(cor_rgb, reg.shape), m)
    return img


def _violao(img, t):
    v = CFG["violao"]
    p = base.ease_out(base.clamp01((t - EV["violao_entra"]) / EV["violao_duracao"]))
    if p <= 0:
        return img
    flutua = math.sin(max(0.0, t - 1.4) * 1.6) * v["flutuacao_px"] if t > 1.4 else 0.0
    escala = (0.96 + 0.04 * p) * (1.0 + v["respiracao_escala"] *
                                  math.sin(max(0.0, t - 1.4) * 1.6 - 1.2) if t > 1.4 else 1.0)
    alt = int(round(v["altura_px"] * escala))
    larg = int(round(_RECORTE.width * alt / _RECORTE.height))
    rec = _RECORTE.resize((larg, alt), Image.LANCZOS)
    arr = np.asarray(rec, np.float32) / 255.0
    rgb, alfa = arr[..., :3], arr[..., 3] * p
    x0 = int(round(v["centro_x"] - larg / 2))
    y0 = int(round(v["topo_y"] + (1 - p) * 90 + flutua - (alt - v["altura_px"]) / 2))
    caixa = (x0, y0, x0 + larg, y0 + alt)
    img = base.aplicar_sombra(img, alfa, caixa, CFG["efeitos"]["sombra"],
                              base.cor("#5a3418"), 0.9)
    img[y0:y0 + alt, x0:x0 + larg] = base.compor_sobre(
        img[y0:y0 + alt, x0:x0 + larg], rgb, alfa)
    return img


def render_frame(t):
    r = runs()
    img = _BG.copy()
    # --- segundo plano: palavra gigante atras do recorte (desliza e assenta)
    p = base.ease_out(base.clamp01(t / 1.0))
    masc, caixa = base.mascara_run(r["fundo"], t, EV["palavra_fundo_entra"],
                                   "palavra", 0.0, 0.9, 0, r["fundo"].coords_ref)
    img = _colar_texto(img, masc, caixa, COR["fundo_texto"],
                       alfa=0.30 * p, dx=int(round(60 + (1 - p) * -150)))
    # --- eyebrow
    masc, caixa = base.mascara_run(r["eyebrow"], t, EV["eyebrow_entra"],
                                   "palavra", 0.12, 0.5, 24, r["eyebrow"].coords_ref)
    img = _colar_texto(img, masc, caixa, COR["eyebrow"])
    # --- fotografia real recortada
    img = _violao(img, t)
    # --- primeiro plano: heroi por cluster, sobre o corpo do violao
    wght = base.wght_animado(t, EV["heroi_entra"], 2.6, 420, 880, 650, t_repouso=4.6)
    masc, caixa = base.mascara_run(
        r["heroi"], t, EV["heroi_entra"], "cluster", 0.07, 0.55, 56,
        base.coords_com_wght(r["heroi"].coords_ref, wght))
    if masc is not None:
        # contorno creme fino atras (legibilidade sobre a madeira)
        cont = np.asarray(Image.fromarray((masc * 255).astype(np.uint8))
                          .filter(ImageFilter.GaussianBlur(3)), np.float32) / 255.0
        img = _colar_texto(img, np.clip(cont * 1.5 - 0.3, 0, 1), caixa,
                           base.cor("#fff8e7"), alfa=0.85)
        img = base.aplicar_sombra(img, masc, caixa,
                                  {"blur_px": 16, "dx": 0, "dy": 10, "opacidade": 0.28},
                                  base.cor("#173f3a"), 0.8)
        img = _colar_texto(img, masc, caixa, COR["heroi"])
    # --- frase por palavra
    masc, caixa = base.mascara_run(r["frase"], t, EV["frase_entra"], "palavra",
                                   EV["frase_passo_palavra_s"], 0.45, 32,
                                   r["frase"].coords_ref)
    img = _colar_texto(img, masc, caixa, COR["frase"])
    # --- credito/tecnica (atribuicao da licenca, legivel)
    for nome, alfa in (("credito", 0.85), ("tecnica", 0.6)):
        masc, caixa = base.mascara_run(r[nome], t, EV["credito_entra"],
                                       "palavra", 0.06, 0.6, 14, r[nome].coords_ref)
        img = _colar_texto(img, masc, caixa, COR["frase"], alfa=alfa)
    # --- grao + vinheta leves (mesmos geradores deterministicos da Etapa 3)
    g = base._GRAO[..., None]; op = CFG["efeitos"]["grao_opacidade"]
    overlay = np.where(img < 0.5, 2 * img * g, 1 - 2 * (1 - img) * (1 - g))
    img = img * (1 - op) + overlay * op
    img = img * (1 - CFG["efeitos"]["vinheta_forca"] * base._VINHETA[..., None])
    return (np.clip(img, 0, 1) * 255).round().astype(np.uint8)


if __name__ == "__main__":
    t = float(sys.argv[1]) if len(sys.argv) > 1 else 4.6
    out = sys.argv[2] if len(sys.argv) > 2 else "/tmp/etapa3b_foto_frame.png"
    Image.fromarray(render_frame(t)).save(out)
    print(f"OK t={t} -> {out} stats={base._stats}")
