#!/usr/bin/env python3
"""Render completo da Etapa 3: 300 frames render(t) -> pipe FFmpeg -> MP4.
Metricas medidas (tempo/frame, FPS medio, pico RAM, CPU, temporarios),
frames-chave PNG, manifest de hashes dos frames-fonte, dump do shaping.
Falha explicita: qualquer erro => exit != 0.
"""
import hashlib, json, resource, subprocess, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import cena
from PIL import Image

ROOT = cena.ROOT
KEYFRAMES = {18: "t0.60_arco", 66: "t2.20_heroi", 150: "t5.00_frase",
             210: "t7.00_transicao", 285: "t9.50_repouso"}

def main():
    # Gate pre-render (Etapa 3B): fontes externas conferidas por tamanho e
    # SHA-256 antes de qualquer shaping/frame; falha explicita se divergir.
    try:
        fontes = cena.verificar_fontes()
    except cena.FonteError as e:
        print(f"FALHA fontes: {e}", file=sys.stderr)
        return 1
    print(f"fontes verificadas (raiz {cena.RAIZ_FONTES}): "
          + ", ".join(f"{n} sha256={d['sha256'][:12]}..." for n, d in fontes.items()),
          flush=True)
    eventos, cfg = cena.carregar_config()
    runs = cena.construir_runs()
    # dump do shaping (evidencia: glyph names, clusters, advances, origens fixas)
    dump = {}
    for nome, run in runs.items():
        dump[nome] = {"texto": run.texto, "fonte": run.fonte, "size_px": run.size,
                      "coords_ref": run.coords_ref, "total_px": run.total_px,
                      "n_palavras": run.n_palavras, "n_clusters": run.n_clusters,
                      "glyphs": [{"glyph_id": g["glyph_id"], "glyph_name": g["glyph_name"],
                                  "cluster_byte": g["cluster_byte"],
                                  "x_advance_64": g["x_advance_64"],
                                  "origem_x": g["origem_x"], "origem_y": g["origem_y"],
                                  "palavra": g["palavra"], "cluster_idx": g["cluster_idx"],
                                  "unsafe_to_break": g["unsafe_to_break"]}
                                 for g in run.glyphs]}
    (ROOT / "dados" / "shaping.json").write_text(json.dumps(dump, indent=1, ensure_ascii=False))

    saida = ROOT / "video" / "etapa3_vertical_slice.mp4"
    cmd = ["ffmpeg", "-y", "-v", "error",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{cena.W}x{cena.H}",
           "-r", str(cena.FPS), "-i", "-",
           "-i", str(ROOT / "audio" / "trilha.wav"),
           "-map", "0:v", "-map", "1:a",
           "-c:v", "libx264", "-preset", "medium", "-crf", "18",
           "-pix_fmt", "yuv420p", "-r", str(cena.FPS),
           "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-ac", "2",
           "-t", str(cena.DUR), "-movflags", "+faststart", str(saida)]
    print("ffmpeg:", " ".join(cmd), flush=True)
    t_inicio = time.perf_counter()
    cpu_inicio = time.process_time()
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)
    hashes, tempos = [], []
    n = int(cena.DUR * cena.FPS)
    try:
        for i in range(n):
            t0 = time.perf_counter()
            frame = cena.render_frame(i / cena.FPS, eventos, cfg)
            tempos.append(time.perf_counter() - t0)
            hashes.append(hashlib.sha256(frame.tobytes()).hexdigest())
            if i in KEYFRAMES:
                Image.fromarray(frame).save(ROOT / "frames" / f"chave_{KEYFRAMES[i]}.png")
            proc.stdin.write(frame.tobytes())
            if i % 60 == 0:
                print(f"frame {i}/{n} t={i/cena.FPS:.2f}s", flush=True)
    finally:
        if proc.stdin:
            proc.stdin.close()
    stderr = proc.stderr.read().decode(errors="replace")
    rc = proc.wait()
    total = time.perf_counter() - t_inicio
    if rc != 0:
        print(f"FALHA ffmpeg exit={rc}\n{stderr}", file=sys.stderr)
        return 1
    metricas = {
        "frames": n, "duracao_cena_s": cena.DUR, "fps_cena": cena.FPS,
        "resolucao": [cena.W, cena.H],
        "tempo_total_render_encode_s": round(total, 3),
        "fps_medio_render": round(n / sum(tempos), 3),
        "tempo_frame_medio_ms": round(1000 * sum(tempos) / n, 2),
        "tempo_frame_min_ms": round(1000 * min(tempos), 2),
        "tempo_frame_max_ms": round(1000 * max(tempos), 2),
        "cpu_processo_s": round(time.process_time() - cpu_inicio, 3),
        "pico_ram_mb": round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024, 1),
        "pico_ram_filhos_mb": round(resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss / 1024, 1),
        "espaco_temporario_bytes": 0,
        "nota_temporario": "pipe rawvideo direto ao FFmpeg; nenhum frame intermediario em disco",
        "shaping_stats": cena._stats,
        "mp4_bytes": saida.stat().st_size,
        "mp4_sha256": hashlib.sha256(saida.read_bytes()).hexdigest(),
    }
    (ROOT / "metricas" / "render.json").write_text(json.dumps(metricas, indent=1, ensure_ascii=False))
    (ROOT / "dados" / "frames_manifest.json").write_text(json.dumps(
        {"hash": "sha256 do frame-fonte RGB24 1080x1920", "frames": hashes}, indent=1))
    print(json.dumps(metricas, indent=1, ensure_ascii=False))
    print(f"OK {saida}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
