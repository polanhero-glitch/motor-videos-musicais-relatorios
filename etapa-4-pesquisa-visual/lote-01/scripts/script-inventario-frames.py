#!/usr/bin/env python3
"""Inventario integral de frames (diff/luma/cor) via ffmpeg rawvideo + numpy.
Adaptado do metodo M001 (script-analise-movimento.py), sem OpenCV (ausente na VM):
diff medio e % pixels mudados em cinza 160x120; cor media/saturacao aprox. em RGB 80x60."""
import subprocess, numpy as np, csv, json, sys, os
BASE='/tmp/lote1-12b50'
OUT=os.path.expanduser('~/workspace/motor-validacao/etapa-4-lote1')
FILMS={'M005':('M005.mp4',29.97),'M006':('M006.mp4',29.97),'M007':('M007.webm',12.0)}
for mid,(fn,fps) in FILMS.items():
    W,H=160,120
    p=subprocess.Popen(['ffmpeg','-v','error','-i',os.path.join(BASE,fn),
        '-vf',f'scale={W}:{H}','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    rows=[]; prev=None; i=0
    while True:
        buf=p.stdout.read(W*H*3)
        if len(buf)<W*H*3: break
        img=np.frombuffer(buf,np.uint8).reshape(H,W,3).astype(np.int16)
        gray=img.mean(axis=2)
        diff=0.0; changed=0.0
        if prev is not None:
            d=np.abs(gray-prev); diff=float(d.mean()); changed=float((d>18).mean()*100)
        prev=gray
        mx=img.max(axis=2); mn=img.min(axis=2)
        sat=float(((mx-mn)/np.maximum(mx,1)).mean()*100)
        rows.append([i,round(i/fps,3),round(diff,2),round(changed,2),
                     round(float(gray.mean()),1),round(sat,1),
                     round(float(img[:,:,0].mean()),1),round(float(img[:,:,1].mean()),1),round(float(img[:,:,2].mean()),1)])
        i+=1
    p.wait()
    os.makedirs(f'{OUT}/{mid}',exist_ok=True)
    with open(f'{OUT}/{mid}/inventario-{mid}-frames.csv','w',newline='') as f:
        w=csv.writer(f); w.writerow(['frame','timestamp_s','diff_medio','changed_pct','luma_media','saturacao_media_pct','r_medio','g_medio','b_medio']); w.writerows(rows)
    diffs=np.array([r[2] for r in rows]); ch=np.array([r[3] for r in rows])
    # cortes candidatos: diff alto e pico local, agrupados a >=0.4s
    thr=max(18.0,float(np.percentile(diffs,99.5)))
    cand=[r for r in rows[1:] if r[2]>=thr]
    cuts=[]
    for r in cand:
        if cuts and r[1]-cuts[-1][1]<0.4:
            if r[2]>cuts[-1][2]: cuts[-1]=r
        else: cuts.append(r)
    hot=[r[0] for r in rows if r[2]>2.0]
    summary=dict(id=mid,arquivo=fn,fps=fps,frames=len(rows),duracao_s=round(len(rows)/fps,2),
        diff_mediana=round(float(np.median(diffs)),2),diff_p90=round(float(np.percentile(diffs,90)),2),
        diff_max=round(float(diffs.max()),2),frames_quase_parados_diff_le_0_6=int((diffs<=0.6).sum()),
        frames_diff_gt_2=int((diffs>2).sum()),limiar_corte=round(thr,2),
        cortes_candidatos=[dict(frame=r[0],t=r[1],diff=r[2],changed_pct=r[3]) for r in cuts],
        luma_media=round(float(np.mean([r[4] for r in rows])),1),
        saturacao_media_pct=round(float(np.mean([r[5] for r in rows])),1))
    json.dump(summary,open(f'{OUT}/{mid}/metricas-resumo-{mid}.json','w'),indent=1,ensure_ascii=False)
    print(mid,summary['frames'],'frames dur',summary['duracao_s'],'diffmed',summary['diff_mediana'],
          'parados',summary['frames_quase_parados_diff_le_0_6'],'cortes_cand',len(cuts))
    print(' cortes t:',[c['t'] for c in summary['cortes_candidatos']])
