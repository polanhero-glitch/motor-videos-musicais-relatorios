#!/usr/bin/env python3
"""Agrega perfil_base_rep*.json x perfil_otimizado_rep*.json:
medias entre reps, ganho por passe, igualdade de hashes frame a frame
(base x otimizado e x manifest da Etapa 3). Diff de pixels = 0 se e
somente se todos os hashes SHA-256 dos frames-fonte forem identicos.
"""
import glob, json, statistics
from pathlib import Path

AQUI = Path(__file__).resolve().parent.parent
DADOS = AQUI / "dados"
ETAPA3 = Path.home() / "workspace/motor-validacao/etapa-3"


def carregar(modo):
    return [json.loads(Path(p).read_text())
            for p in sorted(glob.glob(str(DADOS / f"perfil_{modo}_rep*.json")))]


def media(runs, caminho):
    """(mediana entre reps, valores por rep) — mediana p/ robustez a
    outlier de contencao da VM compartilhada (base rep1)."""
    vals = []
    for r in runs:
        v = r
        for c in caminho:
            v = v[c]
        vals.append(v)
    return round(statistics.median(vals), 3), [round(v, 3) for v in vals]


def main():
    base, otim = carregar("base"), carregar("otimizado")
    assert base and otim, "faltam runs base/otimizado"
    manifest = json.loads((ETAPA3 / "dados/frames_manifest.json").read_text())["frames"]
    passes = list(base[0]["passes"].keys())
    tabela = {}
    for p in passes + ["residuo_inline", "total_frame", "pipe_write"]:
        caminho = ["passes", p, "media_ms"] if p in passes else [p, "media_ms"]
        bm, bv = media(base, caminho)
        om, ov = media(otim, caminho)
        tabela[p] = {"base_mediana_ms": bm, "base_reps_ms": bv,
                     "otimizado_mediana_ms": om, "otimizado_reps_ms": ov,
                     "delta_ms": round(om - bm, 3),
                     "delta_pct": round(100 * (om - bm) / bm, 2) if bm else None}
    hashes_base = [r["hashes_frames"] for r in base]
    hashes_otim = [r["hashes_frames"] for r in otim]
    resumo = {
        "reps_base": len(base), "reps_otimizado": len(otim),
        "ordem_execucao": "base1, otimizado1, otimizado2, base2, base3, otimizado3",
        "tabela_passes_mediana_ms_por_frame": tabela,
        "wall_render_encode_s": {"base": media(base, ["wall_render_encode_s"]),
                                 "otimizado": media(otim, ["wall_render_encode_s"])},
        "fps_render_sem_encode": {"base": media(base, ["fps_render_sem_encode"]),
                                  "otimizado": media(otim, ["fps_render_sem_encode"])},
        "encode_pipe_write_total_s": {
            "base": media(base, ["encode_pipe_write_total_s"]),
            "otimizado": media(otim, ["encode_pipe_write_total_s"])},
        "encode_espera_final_ms": {
            "base": media(base, ["encode_espera_final_ms"]),
            "otimizado": media(otim, ["encode_espera_final_ms"])},
        "setup_shaping": {
            "base_setup_s": media(base, ["setup_construir_runs_s"]),
            "otimizado_setup_s": media(otim, ["setup_construir_runs_s"]),
            "base_shaping_ms": media(base, ["setup_passes_ms", "shaping"]),
            "otimizado_shaping_ms": media(otim, ["setup_passes_ms", "shaping"])},
        "hashes": {
            "base_igual_manifest_etapa3": all(h == manifest for h in hashes_base),
            "otimizado_igual_manifest_etapa3": all(h == manifest for h in hashes_otim),
            "frames_diferentes_base_vs_otimizado": sum(
                1 for a, b in zip(hashes_base[0], hashes_otim[0]) if a != b),
            "diff_pixels": 0 if hashes_base[0] == hashes_otim[0] else "ver hashes",
        },
        "detalhe_base_rep2": base[1]["detalhe"],
        "chamadas_base_rep2": base[1]["chamadas"],
        "caches_otimizado": [r["caches_otimizacao"] for r in otim],
        "loadavg": {"base": [r["loadavg_antes"] for r in base],
                    "otimizado": [r["loadavg_antes"] for r in otim]},
    }
    (DADOS / "resumo.json").write_text(json.dumps(resumo, indent=1, ensure_ascii=False))
    print(json.dumps(resumo, indent=1, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
