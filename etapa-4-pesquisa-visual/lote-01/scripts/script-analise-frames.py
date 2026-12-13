#!/usr/bin/env python3
"""Inventario integral de frames (adaptacao do metodo M001, sem OpenCV).
Decodifica TODOS os frames via ffmpeg em 160x120 RGB e mede por frame:
diff medio vs anterior, % pixels alterados (>25), brilho medio,
saturacao media (max-min RGB), nitidez (gradiente medio).
Uso: script-analise-frames.py <video> <fps> <csv_saida> <json_resumo>
"""
import subprocess, sys, csv, json
import numpy as np

video, fps, csv_out, json_out = sys.argv[1], float(sys.argv[2]), sys.argv[3], sys.argv[4]
W, H = 160, 120
proc = subprocess.Popen(['ffmpeg','-v','error','-i',video,'-vf',f'scale={W}:{H}',
    '-f','rawvideo','-pix_fmt','rgb24','-'], stdout=subprocess.PIPE)
rows, prev, i = [], None, 0
while True:
    buf = proc.stdout.read(W*H*3)
    if len(buf) < W*H*3: break
    fr = np.frombuffer(buf, dtype=np.uint8).reshape(H, W, 3).astype(np.int16)
    gray = fr.mean(axis=2)
    if prev is None:
        diff, changed = 0.0, 0.0
    else:
        d = np.abs(fr - prev).mean(axis=2)
        diff, changed = float(d.mean()), float((d > 25).mean()*100)
    rows.append(dict(frame=i, timestamp_s=round(i/fps,3), diff_medio=round(diff,3),
        changed_pct=round(changed,2), brilho=round(float(gray.mean()),2),
        saturacao=round(float((fr.max(axis=2)-fr.min(axis=2)).mean()),2),
        nitidez=round(float(np.abs(np.diff(gray,axis=1)).mean()),3)))
    prev, i = fr, i+1
proc.wait()
with open(csv_out,'w',newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
diffs = np.array([r['diff_medio'] for r in rows[1:]])
cuts = [rows[k+1] for k in range(len(diffs)) if diffs[k] > 18 and rows[k+1]['changed_pct'] > 35]
# agrupar cortes a menos de 0.5s (fica o maior diff)
grouped = []
for c in cuts:
    if grouped and c['timestamp_s'] - grouped[-1]['timestamp_s'] < 0.5:
        if c['diff_medio'] > grouped[-1]['diff_medio']: grouped[-1] = c
    else: grouped.append(c)
resumo = dict(frames=len(rows), fps=fps, duracao_s=round(len(rows)/fps,3),
    diff_mediano=round(float(np.median(diffs)),3), diff_p90=round(float(np.percentile(diffs,90)),3),
    diff_max=round(float(diffs.max()),3),
    frames_parados_diff_menor_0_5=int((diffs < 0.5).sum()),
    brilho_medio=round(float(np.mean([r['brilho'] for r in rows])),2),
    saturacao_media=round(float(np.mean([r['saturacao'] for r in rows])),2),
    cortes_candidatos=[dict(t=c['timestamp_s'], frame=c['frame'], diff=c['diff_medio'],
        changed_pct=c['changed_pct']) for c in grouped],
    metodo='ffmpeg decode integral 160x120 rgb24; metricas numpy; corte candidato: diff>18 e changed>35%, agrupado 0.5s')
json.dump(resumo, open(json_out,'w'), ensure_ascii=False, indent=1)
print(json.dumps(resumo, ensure_ascii=False))
