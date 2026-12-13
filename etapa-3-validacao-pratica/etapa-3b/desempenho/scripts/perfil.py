#!/usr/bin/env python3
"""Perfil por passe da cena da Etapa 3 (300 frames, sem amostragem).

Instrumentacao por monkey-patch sobre o modulo cena ORIGINAL
(~/workspace/motor-validacao/etapa-3/codigo/cena.py), sem altera-lo.
Tempos EXCLUSIVOS hierarquicos: tempo de um passe = tempo proprio,
descontados os passes instrumentados chamados dentro dele. O residuo
(total do frame - soma dos exclusivos) e o codigo inline de render_frame
(fundo, grao, vinheta, quantizacao, aritmetica de anel/contorno, Python).

Modos:
  base       cena como esta.
  otimizado  + cache LRU limitado por bytes de (a) mascara do arco em
             revela==1, (b) mascaras de texto em repouso de entrada
             (p==1 p/ todos os glifos; chave inclui coords, logo cobre
             wght repetido/quantizado) e (c) sombra+blur por identidade
             da mascara. Arrays cacheados sao tratados como somente
             leitura (nenhum chamador os muta; igualdade de hash dos
             300 frames contra a base prova isso empiricamente).

Encode: mesmo pipe FFmpeg de render.py (libx264 medium crf18 + AAC),
medindo bloqueio de escrita no pipe por frame e espera final do ffmpeg.
Saida MP4 temporaria fora do repo de evidencias (hash/tamanho registrados).
"""
import argparse, csv, hashlib, json, os, subprocess, sys, time
from collections import OrderedDict, defaultdict
from pathlib import Path

import numpy as np
from PIL import Image

ETAPA3 = Path.home() / "workspace/motor-validacao/etapa-3"
sys.path.insert(0, str(ETAPA3 / "codigo"))
import cena  # noqa: E402

PASSES = ["shaping", "raster_glyph_bitmaps", "textura", "mascara_arco",
          "mascara_texto", "blur_filter", "sombra_preparo", "sombra_blend",
          "displacement", "blend_compor_sobre"]


class Profiler:
    def __init__(self):
        self.stack = []          # [categoria, t_inicio, tempo_filhos]
        self.frame = defaultdict(float)   # ms exclusivos do frame atual
        self.setup = defaultdict(float)   # ms exclusivos fora dos frames
        self.em_frame = False
        self.calls = defaultdict(int)
        self.detail = defaultdict(float)

    def wrap(self, fn, cat, detail_pre=None, detail_pos=None):
        def wrapped(*args, **kwargs):
            if detail_pre:
                detail_pre(self, args, kwargs)
            self.calls[cat] += 1
            node = [cat, time.perf_counter(), 0.0]
            self.stack.append(node)
            try:
                out = fn(*args, **kwargs)
            finally:
                elapsed = time.perf_counter() - node[1]
                self.stack.pop()
                excl_ms = (elapsed - node[2]) * 1000.0
                (self.frame if self.em_frame else self.setup)[cat] += excl_ms
                if self.stack:
                    self.stack[-1][2] += elapsed
            if detail_pos:
                detail_pos(self, args, out)
            return out
        return wrapped


class ByteLRU:
    """Cache LRU com teto de bytes; resultado deve ser somente leitura."""
    def __init__(self, nome, teto_bytes):
        self.nome, self.teto = nome, teto_bytes
        self.d = OrderedDict()   # chave -> (valor, nbytes, ref_extra)
        self.bytes = 0
        self.hits = self.misses = self.evictions = 0

    def get(self, chave):
        ent = self.d.get(chave)
        if ent is None:
            self.misses += 1
            return None
        self.hits += 1
        self.d.move_to_end(chave)
        return ent[0]

    def put(self, chave, valor, nbytes, ref_extra=None):
        if nbytes > self.teto:
            return
        if chave in self.d:
            self.bytes -= self.d.pop(chave)[1]
        while self.bytes + nbytes > self.teto and self.d:
            _, (_, nb, _) = self.d.popitem(last=False)
            self.bytes -= nb
            self.evictions += 1
        self.d[chave] = (valor, nbytes, ref_extra)
        self.bytes += nbytes

    def stats(self):
        return {"hits": self.hits, "misses": self.misses,
                "evictions": self.evictions, "entradas": len(self.d),
                "bytes_retidos": self.bytes, "teto_bytes": self.teto}


def instalar_otimizacao(caches):
    """Devolve dict nome->funcao cacheada a partir das funcoes originais."""
    orig_arco, orig_run, orig_sombra = cena.mascara_arco, cena.mascara_run, cena.sombra_de
    c_arco = caches["mascara_arco"] = ByteLRU("mascara_arco", 8 * 1024**2)
    c_texto = caches["mascara_texto"] = ByteLRU("mascara_texto", 48 * 1024**2)
    c_sombra = caches["sombra"] = ByteLRU("sombra", 48 * 1024**2)

    def mascara_arco_cache(revela=1.0):
        if revela != 1.0:            # entrada: valor unico por frame, nao cachear
            return orig_arco(revela)
        hit = c_arco.get(1.0)
        if hit is not None:
            return hit
        out = orig_arco(revela)
        c_arco.put(1.0, out, out[0].nbytes)
        return out

    def mascara_run_cache(run, t, evento_t, granularidade, stagger, dur, rise,
                          coords, forcar_repouso=False, palavra_offset=0):
        if granularidade == "palavra":
            max_idx = max(g["palavra"] for g in run.glyphs) + palavra_offset
        else:
            max_idx = max(g["cluster_idx"] for g in run.glyphs)
        em_repouso = forcar_repouso or t >= evento_t + max_idx * stagger + dur
        if not em_repouso:           # entrada animada: mascara unica por frame
            return orig_run(run, t, evento_t, granularidade, stagger, dur,
                            rise, coords, forcar_repouso, palavra_offset)
        chave = (run.id, granularidade, coords, palavra_offset)
        hit = c_texto.get(chave)
        if hit is not None:
            return hit
        out = orig_run(run, t, evento_t, granularidade, stagger, dur,
                       rise, coords, forcar_repouso, palavra_offset)
        if out[0] is not None:
            c_texto.put(chave, out, out[0].nbytes)
        return out

    def sombra_cache(mascara, cfg, pad=64):
        chave = (id(mascara), cfg["blur_px"], cfg["opacidade"], pad, mascara.shape)
        hit = c_sombra.get(chave)
        if hit is not None:
            return hit
        out = orig_sombra(mascara, cfg, pad)
        # ref_extra=mascara impede reuso de id() enquanto a entrada viver
        c_sombra.put(chave, out, out[0].nbytes, ref_extra=mascara)
        return out

    return {"mascara_arco": mascara_arco_cache, "mascara_run": mascara_run_cache,
            "sombra_de": sombra_cache}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--modo", choices=["base", "otimizado"], required=True)
    ap.add_argument("--rep", type=int, required=True)
    ap.add_argument("--saida-dir", required=True)
    args = ap.parse_args()
    saida = Path(args.saida_dir)
    saida.mkdir(parents=True, exist_ok=True)
    prof = Profiler()
    caches = {}

    # --- detalhes por passe
    def det_bitmaps_pre(p, a, k):
        pedidos = a[0]
        faltam = [x for x in dict.fromkeys(pedidos) if x not in cena._cache]
        p.detail["bitmaps_pedidos"] += len(pedidos)
        p.detail["bitmaps_unicos_pedidos"] += len(set(pedidos))
        p.detail["bitmaps_miss"] += len(faltam)
        p.detail["bitmaps_chamadas_com_miss"] += 1 if faltam else 0

    def det_textura_pos(p, a, out):
        p.detail["textura_pixels"] += out.shape[0] * out.shape[1]

    def det_blur_pre(p, a, k):
        r = getattr(a[1], "radius", -1) if len(a) > 1 else -1
        p.detail[f"blur_chamadas_raio_{r}"] += 1

    def det_blur_pos(p, a, out):
        p.detail["blur_pixels"] += out.size[0] * out.size[1]

    def det_compor_pre(p, a, k):
        p.detail["blend_pixels"] += a[2].shape[0] * a[2].shape[1]

    def det_mascara_arco_pos(p, a, out):
        p.detail["mascara_arco_pixels"] += out[0].size

    def det_mascara_texto_pos(p, a, out):
        if out[0] is not None:
            p.detail["mascara_texto_pixels"] += out[0].size

    # --- instalacao (otimizacao por dentro, profiler por fora)
    fns = {"mascara_arco": cena.mascara_arco, "mascara_run": cena.mascara_run,
           "sombra_de": cena.sombra_de}
    if args.modo == "otimizado":
        fns.update(instalar_otimizacao(caches))
    cena.hb_shape_seguro = prof.wrap(cena.hb_shape_seguro, "shaping")
    cena.bitmaps = prof.wrap(cena.bitmaps, "raster_glyph_bitmaps", det_bitmaps_pre)
    cena.textura_sintetica = prof.wrap(cena.textura_sintetica, "textura",
                                       detail_pos=det_textura_pos)
    cena.mascara_arco = prof.wrap(fns["mascara_arco"], "mascara_arco",
                                  detail_pos=det_mascara_arco_pos)
    cena.mascara_run = prof.wrap(fns["mascara_run"], "mascara_texto",
                                 detail_pos=det_mascara_texto_pos)
    cena.sombra_de = prof.wrap(fns["sombra_de"], "sombra_preparo")
    cena.aplicar_sombra = prof.wrap(cena.aplicar_sombra, "sombra_blend")
    cena.deslocar_x = prof.wrap(cena.deslocar_x, "displacement")
    cena.compor_sobre = prof.wrap(cena.compor_sobre, "blend_compor_sobre", det_compor_pre)
    orig_filter = Image.Image.filter
    Image.Image.filter = prof.wrap(orig_filter, "blur_filter", det_blur_pre, det_blur_pos)

    eventos, cfg = cena.carregar_config()
    load_antes = os.getloadavg()
    t_setup0 = time.perf_counter()
    cena.construir_runs()     # shaping frio: 6 runs, 1x cada
    setup_s = time.perf_counter() - t_setup0

    mp4_tmp = Path(f"/tmp/etapa3b_perfil_{args.modo}_rep{args.rep}.mp4")
    cmd = ["ffmpeg", "-y", "-v", "error",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{cena.W}x{cena.H}",
           "-r", str(cena.FPS), "-i", "-",
           "-i", str(ETAPA3 / "audio" / "trilha.wav"),
           "-map", "0:v", "-map", "1:a",
           "-c:v", "libx264", "-preset", "medium", "-crf", "18",
           "-pix_fmt", "yuv420p", "-r", str(cena.FPS),
           "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-ac", "2",
           "-t", str(cena.DUR), "-movflags", "+faststart", str(mp4_tmp)]
    n = int(cena.DUR * cena.FPS)
    linhas, hashes = [], []
    cpu0 = time.process_time()
    t_wall0 = time.perf_counter()
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)
    try:
        for i in range(n):
            prof.frame = defaultdict(float)
            prof.em_frame = True
            t0 = time.perf_counter()
            frame = cena.render_frame(i / cena.FPS, eventos, cfg)
            total_ms = (time.perf_counter() - t0) * 1000.0
            prof.em_frame = False
            hashes.append(hashlib.sha256(frame.tobytes()).hexdigest())
            t1 = time.perf_counter()
            proc.stdin.write(frame.tobytes())
            pipe_ms = (time.perf_counter() - t1) * 1000.0
            row = {"frame": i, "t": round(i / cena.FPS, 4),
                   "total_ms": round(total_ms, 3), "pipe_write_ms": round(pipe_ms, 3)}
            soma = 0.0
            for passe in PASSES:
                row[passe + "_ms"] = round(prof.frame.get(passe, 0.0), 3)
                soma += prof.frame.get(passe, 0.0)
            row["residuo_inline_ms"] = round(total_ms - soma, 3)
            linhas.append(row)
            if i % 60 == 0:
                print(f"{args.modo} rep{args.rep} frame {i}/{n}", flush=True)
    finally:
        if proc.stdin:
            proc.stdin.close()
    t_wait0 = time.perf_counter()
    stderr = proc.stderr.read().decode(errors="replace")
    rc = proc.wait()
    wait_ms = (time.perf_counter() - t_wait0) * 1000.0
    wall_s = time.perf_counter() - t_wall0
    if rc != 0:
        print(f"FALHA ffmpeg exit={rc}\n{stderr}", file=sys.stderr)
        return 1

    def stats(chave):
        v = np.array([r[chave] for r in linhas], dtype=float)
        return {"media_ms": round(float(v.mean()), 3),
                "mediana_ms": round(float(np.median(v)), 3),
                "p95_ms": round(float(np.percentile(v, 95)), 3),
                "min_ms": round(float(v.min()), 3),
                "max_ms": round(float(v.max()), 3),
                "total_s": round(float(v.sum()) / 1000.0, 3)}

    resumo = {
        "modo": args.modo, "rep": args.rep, "frames": n,
        "resolucao": [cena.W, cena.H], "fps_cena": cena.FPS,
        "loadavg_antes": [round(x, 2) for x in load_antes],
        "loadavg_depois": [round(x, 2) for x in os.getloadavg()],
        "setup_construir_runs_s": round(setup_s, 4),
        "setup_passes_ms": {k: round(v, 3) for k, v in sorted(prof.setup.items())},
        "wall_render_encode_s": round(wall_s, 3),
        "cpu_processo_s": round(time.process_time() - cpu0, 3),
        "fps_render_sem_encode": round(n / (sum(r["total_ms"] for r in linhas) / 1000.0), 3),
        "fps_wall_com_encode": round(n / wall_s, 3),
        "encode_pipe_write_total_s": round(sum(r["pipe_write_ms"] for r in linhas) / 1000.0, 3),
        "encode_espera_final_ms": round(wait_ms, 1),
        "mp4_bytes": mp4_tmp.stat().st_size,
        "mp4_sha256": hashlib.sha256(mp4_tmp.read_bytes()).hexdigest(),
        "passes": {p: stats(p + "_ms") for p in PASSES},
        "total_frame": stats("total_ms"),
        "residuo_inline": stats("residuo_inline_ms"),
        "pipe_write": stats("pipe_write_ms"),
        "chamadas": dict(sorted(prof.calls.items())),
        "detalhe": {k: (int(v) if float(v).is_integer() else v)
                    for k, v in sorted(prof.detail.items())},
        "caches_otimizacao": {k: v.stats() for k, v in caches.items()},
        "shaping_stats_cena": cena._stats,
        "hashes_frames": hashes,
    }
    mp4_tmp.unlink()
    nome = f"perfil_{args.modo}_rep{args.rep}"
    (saida / f"{nome}.json").write_text(json.dumps(resumo, indent=1, ensure_ascii=False))
    with open(saida / f"{nome}.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(linhas[0].keys()))
        w.writeheader()
        w.writerows(linhas)
    print(json.dumps({k: resumo[k] for k in
                      ["modo", "rep", "wall_render_encode_s", "fps_render_sem_encode",
                       "total_frame", "encode_pipe_write_total_s",
                       "encode_espera_final_ms", "caches_otimizacao"]},
                     indent=1, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
