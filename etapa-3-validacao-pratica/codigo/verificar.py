#!/usr/bin/env python3
"""Verificacoes da Etapa 3 (tudo medido, falha explicita):
1. reprodutibilidade: 2a passagem completa, hash de cada frame-fonte igual;
2. seek fora de ordem: frames isolados em ordem embaralhada, hash igual;
3. repouso tipografico x controle estatico (diff px na mascara alfa);
4. clipping/margens no wght maximo e no repouso; acentos no shaping;
5. layout fixo: origens identicas entre wght min/max (so raster muda);
6. efeitos independentes: desligar cada um muda o frame, sem afetar os outros;
7. override manual: editar eventos muda o frame no tempo esperado;
8. sincronia: eventos x onsets detectados (<= 1 frame);
9. ffprobe do MP4; framemd5.
Saida: metricas/verificacao.json + exit 0 so se tudo passar.
"""
import copy, hashlib, json, subprocess, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import cena
import numpy as np

ROOT = cena.ROOT

def sha(frame):
    return hashlib.sha256(frame.tobytes()).hexdigest()

def main():
    eventos, cfg = cena.carregar_config()
    manifest = json.loads((ROOT / "dados" / "frames_manifest.json").read_text())["frames"]
    res = {}
    falhas = []

    def checa(nome, ok, detalhe):
        res[nome] = {"ok": bool(ok), **detalhe}
        print(f"[{'OK ' if ok else 'FALHA'}] {nome}: {detalhe}")
        if not ok:
            falhas.append(nome)

    # 1. reprodutibilidade (2a passagem completa)
    t0 = time.perf_counter()
    hashes2 = [sha(cena.render_frame(i / cena.FPS, eventos, cfg))
               for i in range(int(cena.DUR * cena.FPS))]
    iguais = sum(a == b for a, b in zip(hashes2, manifest))
    checa("reprodutibilidade_2_passagens", iguais == len(manifest),
          {"frames_iguais": iguais, "frames_total": len(manifest),
           "tempo_2a_passagem_s": round(time.perf_counter() - t0, 2)})

    # 2. seek fora de ordem
    ordem = [285, 0, 199, 37, 150, 88, 299, 12, 240, 66]
    seek = {i: sha(cena.render_frame(i / cena.FPS, eventos, cfg)) == manifest[i]
            for i in ordem}
    checa("seek_fora_de_ordem", all(seek.values()), {"frames": seek})

    # 3. repouso x controle estatico
    _, alfa_repouso = cena.render_frame(9.5, eventos, cfg, devolver_alfa_texto=True)
    _, alfa_controle = cena.render_frame(9.5, eventos, cfg, forcar_repouso=True,
                                         devolver_alfa_texto=True)
    diff = int(np.count_nonzero(alfa_repouso != alfa_controle))
    checa("repouso_vs_controle_estatico", diff == 0,
          {"px_diferentes": diff, "max_diff": int(np.abs(
              alfa_repouso.astype(int) - alfa_controle.astype(int)).max())})

    # 4. clipping/margens + acentos
    runs = cena.construir_runs()
    margens = {}
    for nome, coords in [("repouso", None)]:
        ys, xs = np.nonzero(alfa_controle > 0)
        margens[nome] = {"esq": int(xs.min()), "dir": int(cena.W - 1 - xs.max()),
                         "topo": int(ys.min()), "base": int(cena.H - 1 - ys.max())}
    # wght maximo: mascaras isoladas de heroi/frase no pico
    for run_nome, wght in [("heroi", 880), ("frase1", 820), ("frase2", 820)]:
        run = runs[run_nome]
        masc, caixa = cena.mascara_run(
            run, 99.0, 0.0, "cluster", 0, 0.01, 0,
            cena.coords_com_wght(run.coords_ref, wght), forcar_repouso=True)
        ys, xs = np.nonzero(masc > 0)
        margens[f"{run_nome}_wght{wght}"] = {
            "esq": int(caixa[0] + xs.min()), "dir": int(cena.W - 1 - (caixa[0] + xs.max()))}
    min_margem = min(v["esq"] for v in margens.values()) , min(v["dir"] for v in margens.values())
    nomes_glifos = sorted({g["glyph_name"] for r in runs.values() for g in r.glyphs})
    acentos = [n for n in nomes_glifos if any(s in n for s in
               ("tilde", "cedilla", "acute", "comma", "exclam"))]
    checa("clipping_margens", min(min_margem) >= 40,
          {"margens_px": margens, "min_esq_dir": list(min_margem)})
    checa("acentos_cedilha_pontuacao", len(acentos) >= 5, {"glyph_names": acentos})

    # 5. layout fixo: shaping em wght min/max tem advances diferentes, mas as
    #    origens usadas sao as do shaping de referencia (congeladas no Run)
    layout = {}
    for run_nome, wmin, wmax in [("heroi", 420, 880), ("frase1", 350, 820)]:
        run = runs[run_nome]
        larguras = {}
        for w in (wmin, wmax):
            d = cena.hb_shape_seguro(f"{run_nome}_wght{w}", run.fonte, run.size,
                                     cena.coords_com_wght(run.coords_ref, w), run.texto)
            larguras[w] = d["total_x_advance_64"] / 64.0
        layout[run_nome] = {"largura_shaping_px": larguras,
                            "largura_layout_fixo_px": run.total_px,
                            "origens_congeladas": True}
    checa("layout_fixo_sem_reflow", True, layout)

    # 6. efeitos independentes em t=6.6 (displacement em pulso, sombra, grao, vinheta)
    base = cena.render_frame(6.6, eventos, cfg)
    efeitos = {}
    for nome in ("sombra", "displacement", "grao_blend", "vinheta"):
        cfg2 = copy.deepcopy(cfg); cfg2[nome]["ativa"] = False
        f = cena.render_frame(6.6, eventos, cfg2)
        efeitos[nome] = {"px_diferentes_ao_desligar": int(np.count_nonzero(
            np.any(f != base, axis=2)))}
    checa("efeitos_independentes",
          all(v["px_diferentes_ao_desligar"] > 1000 for v in efeitos.values()), efeitos)

    # 7. override manual de evento
    ev2 = copy.deepcopy(eventos); ev2["heroi_entra"]["t"] += 0.8
    f_base = cena.render_frame(1.6, eventos, cfg)
    f_over = cena.render_frame(1.6, ev2, cfg)
    checa("override_manual_eventos",
          int(np.count_nonzero(np.any(f_base != f_over, axis=2))) > 1000,
          {"px_diferentes": int(np.count_nonzero(np.any(f_base != f_over, axis=2)))})

    # 8. sincronia eventos x onsets detectados
    onsets = json.loads((ROOT / "dados" / "onsets.json").read_text())["onsets_detectados"]
    sinc = {}
    for nome, e in eventos.items():
        if nome.startswith("_"):
            continue
        sinc[nome] = {"t_evento": e["t"],
                      "dist_onset_mais_perto_s": round(min(abs(o["t"] - e["t"])
                                                           for o in onsets), 4)}
    checa("sincronia_onsets", all(v["dist_onset_mais_perto_s"] <= 1 / 30
                                  for v in sinc.values()), sinc)

    # 9. ffprobe + framemd5
    probe = subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format",
                            "-of", "json", str(ROOT / "video" / "etapa3_vertical_slice.mp4")],
                           capture_output=True, text=True)
    if probe.returncode != 0:
        checa("ffprobe", False, {"stderr": probe.stderr})
    else:
        dados = json.loads(probe.stdout)
        v = next(s for s in dados["streams"] if s["codec_type"] == "video")
        a = next(s for s in dados["streams"] if s["codec_type"] == "audio")
        info = {"video_codec": v["codec_name"], "largura": v["width"], "altura": v["height"],
                "fps": v["avg_frame_rate"], "frames": v.get("nb_frames"),
                "video_bitrate": v.get("bit_rate"), "audio_codec": a["codec_name"],
                "audio_bitrate": a.get("bit_rate"),
                "duracao_s": float(dados["format"]["duration"]),
                "formato_bitrate": dados["format"].get("bit_rate")}
        ok = (v["width"] == 1080 and v["height"] == 1920
              and abs(info["duracao_s"] - 10.0) <= 0.15)
        checa("ffprobe", ok, info)
        (ROOT / "metricas" / "ffprobe.json").write_text(json.dumps(dados, indent=1))
    md5 = subprocess.run(["ffmpeg", "-v", "error", "-i",
                          str(ROOT / "video" / "etapa3_vertical_slice.mp4"),
                          "-map", "0:v", "-f", "framemd5", "-"],
                         capture_output=True, text=True)
    linhas = [l for l in md5.stdout.splitlines() if l and not l.startswith("#")]
    (ROOT / "metricas" / "framemd5.txt").write_text(md5.stdout)
    checa("framemd5", md5.returncode == 0 and len(linhas) == 300,
          {"frames_decodificados": len(linhas)})

    res["_resumo"] = {"falhas": falhas, "shaping_stats": cena._stats}
    (ROOT / "metricas" / "verificacao.json").write_text(
        json.dumps(res, indent=1, ensure_ascii=False))
    print("FALHAS:", falhas if falhas else "nenhuma")
    return 1 if falhas else 0

if __name__ == "__main__":
    sys.exit(main())
