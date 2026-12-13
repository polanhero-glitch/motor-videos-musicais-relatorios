#!/usr/bin/env python3
"""Microbenchmark isolado das operacoes INLINE de render_frame (residuo do
perfil) e de custos unitarios (shaping, spawn do helper de bitmaps).
Replica as formulas exatas de cena.py nos tamanhos reais da cena.
Declarado: tempos isolados (cache quente, sem contencao do encode);
servem para repartir o residuo, nao substituem o perfil in-situ.
"""
import json, statistics, sys, time
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

ETAPA3 = Path.home() / "workspace/motor-validacao/etapa-3"
sys.path.insert(0, str(ETAPA3 / "codigo"))
import cena  # noqa: E402

AQUI = Path(__file__).resolve().parent.parent


def medir(nome, fn, reps=15):
    fn()  # aquecimento
    ts = []
    for _ in range(reps):
        t0 = time.perf_counter(); fn(); ts.append((time.perf_counter() - t0) * 1000)
    r = {"mediana_ms": round(statistics.median(ts), 3),
         "min_ms": round(min(ts), 3), "reps": reps}
    print(nome, r, flush=True)
    return r


def main():
    eventos, cfg = cena.carregar_config()
    runs = cena.construir_runs()
    out = {}
    noite = 0.5
    img = (cena._BG_A * 0.5 + cena._BG_B * 0.5).copy()

    out["bg_mix_quadro_cheio"] = medir(
        "bg_mix", lambda: cena._BG_A * (1 - noite) + cena._BG_B * noite)

    def grao():
        g = cena._GRAO[..., None]; op = cfg["grao_blend"]["opacidade"]
        overlay = np.where(img < 0.5, 2 * img * g, 1 - 2 * (1 - img) * (1 - g))
        return img * (1 - op) + overlay * op
    out["grao_overlay_quadro_cheio"] = medir("grao", grao)

    out["vinheta_quadro_cheio"] = medir(
        "vinheta", lambda: img * (1 - cfg["vinheta"]["forca"] * cena._VINHETA[..., None]))
    out["quantizacao_quadro_cheio"] = medir(
        "quantizacao", lambda: (np.clip(img, 0, 1) * 255).round().astype(np.uint8))

    masc_arco, caixa_arco = cena.mascara_arco(1.0)
    erodida = np.asarray(Image.fromarray((masc_arco * 255).astype(np.uint8))
                         .filter(ImageFilter.GaussianBlur(3)), np.float32) / 255.0
    out["anel_aritmetica_excl_blur"] = medir(
        "anel", lambda: np.clip(masc_arco - np.clip(erodida * 1.6 - 0.6, 0, 1), 0, 1))
    out["mascara_arco_revela1"] = medir("mascara_arco", lambda: cena.mascara_arco(1.0))
    w_arco, h_arco = caixa_arco[2] - caixa_arco[0], caixa_arco[3] - caixa_arco[1]
    out["textura_arco"] = medir(
        "textura_arco", lambda: cena.textura_sintetica(5.0, w_arco, h_arco, 0.5))
    out["tamanhos"] = {"arco_crop": [w_arco, h_arco]}
    masc_heroi, caixa_heroi = cena.mascara_run(
        runs["heroi"], 5.0, eventos["heroi_entra"]["t"], "cluster", 0.09, 0.55,
        64, cena.coords_com_wght(runs["heroi"].coords_ref, 800))
    w_h, h_h = caixa_heroi[2] - caixa_heroi[0], caixa_heroi[3] - caixa_heroi[1]
    out["tamanhos"]["heroi_crop"] = [w_h, h_h]
    out["textura_heroi"] = medir(
        "textura_heroi",
        lambda: cena.textura_sintetica(5.75, w_h, h_h, 0.275, fase=2.0, sol_x=0.8))
    out["displacement_heroi_amp18"] = medir(
        "displacement",
        lambda: cena.deslocar_x(np.zeros((h_h, w_h, 3), np.float32), 18.0,
                                cfg["displacement"]["frequencia"], 6.3,
                                cfg["displacement"]["velocidade"]))
    for raio, masc in ((22, masc_arco), (22, masc_heroi), (3, masc_arco), (2, masc_heroi)):
        nome = f"blur_raio{raio}_{masc.shape[1]}x{masc.shape[0]}"
        base = Image.fromarray((np.pad(np.clip(masc, 0, 1), 64) * 255).astype(np.uint8)) \
            if raio == 22 else Image.fromarray((masc * 255).astype(np.uint8))
        out[nome] = medir(nome, lambda b=base, r=raio: b.filter(ImageFilter.GaussianBlur(r)),
                          reps=9)

    # shaping unitario (spawn do helper a cada chamada, como no codigo)
    for nome in ("heroi", "frase1"):
        run = runs[nome]
        out[f"shaping_{nome}"] = medir(
            f"shaping_{nome}",
            lambda r=run: cena.hb_shape_seguro(r.id, r.fonte, r.size,
                                               r.coords_ref, r.texto), reps=9)
    # bitmaps: miss com spawn (coords novas a cada rep) x hit de cache
    contador = [0]
    def bitmap_miss_1():
        contador[0] += 1
        coords = f"wght={100 + contador[0]},opsz=144,SOFT=50,WONK=1"
        return cena.bitmaps([("fraunces", 258, 47, 0, 0, coords)])
    out["bitmaps_miss_1_glifo_heroi_com_spawn"] = medir("bitmap_miss_1", bitmap_miss_1, reps=9)
    chave_hit = ("fraunces", 258, 47, 0, 0, "wght=650,opsz=144,SOFT=50,WONK=1")
    cena.bitmaps([chave_hit])
    out["bitmaps_hit_cache_1_glifo"] = medir(
        "bitmap_hit", lambda: cena.bitmaps([chave_hit]), reps=25)

    (AQUI / "dados" / "microbench_inline.json").write_text(
        json.dumps(out, indent=1, ensure_ascii=False))
    print("OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
