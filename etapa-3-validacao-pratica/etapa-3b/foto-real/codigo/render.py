#!/usr/bin/env python3
"""Renderiza a cena foto-real: MP4 5 s 1080x1920 30 fps + frames + metricas.

Audio: trilha AAC silenciosa declarada (a prova e visual; sem musica de
terceiros). Determinismo: frame t=4.6 renderizado 2x, hashes comparados.
"""
import hashlib, json, subprocess, time
from pathlib import Path

import numpy as np
from PIL import Image

import cena_foto
from cena_foto import ROOT, CFG, render_frame
import cena as base

FPS, DUR = CFG["fps"], CFG["duracao_s"]
N = int(FPS * DUR)
OUT = ROOT / "video" / "etapa3b_foto_real.mp4"


def _fit(img, fundo):
    canvas = Image.new("RGB", (1080, 1920), fundo)
    esc = 1760 / img.height
    novo = img.resize((int(img.width * esc), 1760), Image.LANCZOS)
    canvas.paste(novo, ((1080 - novo.width) // 2, 80))
    return canvas


def main():
    t0 = time.time()
    # frames antes / mascara (mesmo enquadramento, sem composicao)
    foto = Image.open(ROOT / "assets" / "guitarra_di_giorgio_original.jpg").convert("RGB")
    _fit(foto, (255, 255, 255)).save(ROOT / "frames" / "antes_foto_original.png")
    masc = Image.open(ROOT / "assets" / "mascara_alpha.png").convert("RGB")
    _fit(masc, (0, 0, 0)).save(ROOT / "frames" / "mascara.png")

    cmd = ["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", "1080x1920", "-r", str(FPS), "-i", "-",
           "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=48000",
           "-t", str(DUR), "-c:v", "libx264", "-preset", "medium", "-crf", "18",
           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "64k",
           "-movflags", "+faststart", "-shortest", str(OUT)]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    hashes = {}
    for i in range(N):
        t = i / FPS
        frame = render_frame(t)
        proc.stdin.write(frame.tobytes())
        if i in (27, 60, 138):  # t=0.9 / 2.0 / 4.6
            nome = {27: "chave_t0.90_entrada", 60: "chave_t2.00_heroi",
                    138: "depois_t4.60_composicao"}[i]
            Image.fromarray(frame).save(ROOT / "frames" / f"{nome}.png")
            hashes[nome] = hashlib.sha256(frame.tobytes()).hexdigest()
    proc.stdin.close()
    log = proc.stdout.read().decode(errors="replace")
    proc.wait()
    (ROOT / "logs" / "ffmpeg.log").write_text(log)
    assert proc.returncode == 0, log[-2000:]

    # determinismo / seek: mesmo t, mesmo frame
    de_novo = render_frame(138 / FPS)
    h2 = hashlib.sha256(de_novo.tobytes()).hexdigest()
    probe = subprocess.run(
        ["ffprobe", "-v", "quiet", "-print_format", "json",
         "-show_format", "-show_streams", str(OUT)],
        capture_output=True, text=True).stdout
    (ROOT / "metricas" / "ffprobe.json").write_text(probe)
    pj = json.loads(probe)
    v = next(s for s in pj["streams"] if s["codec_type"] == "video")
    metricas = {
        "mp4": str(OUT.relative_to(ROOT)), "bytes": OUT.stat().st_size,
        "sha256_mp4": hashlib.sha256(OUT.read_bytes()).hexdigest(),
        "duracao_s": float(pj["format"]["duration"]), "frames": N, "fps": FPS,
        "resolucao": [v["width"], v["height"]], "codec_video": v["codec_name"],
        "audio": "AAC silencioso (declarado; prova visual)",
        "tempo_render_s": round(time.time() - t0, 1),
        "hashes_frames_rgb": hashes,
        "determinismo_t4.60": h2 == hashes["depois_t4.60_composicao"],
        "shaping": dict(base._stats),
    }
    (ROOT / "metricas" / "render.json").write_text(
        json.dumps(metricas, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps(metricas, ensure_ascii=False))


if __name__ == "__main__":
    main()
