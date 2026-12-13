#!/usr/bin/env python3
"""Mede movimento frame a frame do edit Tyler (tyler_melhor.mp4, 1080x1080, 30fps).
Saidas: metricas_frames.csv, resumo_movimento.json, folhas_densas/*.jpg, onsets.json
Classes de pixel (HSV/BGR):
 - creme (fundo): valor alto, saturacao baixa
 - texto escuro: valor baixo (<90) 
 - pastel (estrelas): valor>150, saturacao 40..170, nao-creme
 - resto saturado/foto (artista+objetos): saturacao>90 e valor<=210, ou valor 90..150
"""
import cv2, numpy as np, json, csv, os, wave, struct
BASE=os.path.dirname(os.path.abspath(__file__))
FR=os.path.join(BASE,'frames_todos'); SH=os.path.join(BASE,'folhas_densas')
os.makedirs(SH,exist_ok=True)
files=sorted(os.listdir(FR)); N=len(files); FPS=30.0
print('frames',N)
prev=None; prev_small=None; rows=[]
for i,fn in enumerate(files):
    img=cv2.imread(os.path.join(FR,fn)); h,w=img.shape[:2]
    hsv=cv2.cvtColor(img,cv2.COLOR_BGR2HSV)
    H,S,V=hsv[:,:,0].astype(int),hsv[:,:,1].astype(int),hsv[:,:,2].astype(int)
    cream=(V>205)&(S<70)
    dark=(V<95)
    pastel=(V>150)&(S>=45)&(S<180)&(~cream)
    photo=(~cream)&(~dark)&(~pastel)
    def stats(mask):
        ys,xs=np.where(mask)
        if len(xs)<50: return dict(pct=round(100*len(xs)/mask.size,2),bbox=None,cx=None,cy=None)
        return dict(pct=round(100*len(xs)/mask.size,2),
            bbox=[int(xs.min()),int(ys.min()),int(xs.max()),int(ys.max())],
            cx=round(float(xs.mean())/w*100,1),cy=round(float(ys.mean())/h*100,1))
    small=cv2.resize(cv2.cvtColor(img,cv2.COLOR_BGR2GRAY),(270,270))
    diff=0.0; changed=0.0; flow_med=0.0; flow_p90=0.0; shift=[0,0]
    if prev_small is not None:
        d=cv2.absdiff(small,prev_small); diff=float(d.mean()); changed=float((d>18).mean()*100)
        fl=cv2.calcOpticalFlowFarneback(prev_small,small,None,0.5,3,15,3,5,1.2,0)
        mag=np.sqrt(fl[:,:,0]**2+fl[:,:,1]**2)
        moving=mag[mag>0.3]
        flow_med=float(np.median(moving))*4 if len(moving) else 0.0  # px no 1080
        flow_p90=float(np.percentile(mag,90))*4
        (sx,sy),_=cv2.phaseCorrelate(prev_small.astype(np.float32),small.astype(np.float32))
        shift=[round(sx*4,1),round(sy*4,1)]
    prev_small=small
    # componentes do texto escuro: linhas (agrupa por y)
    nlab,lab,stat,cent=cv2.connectedComponentsWithStats(dark.astype(np.uint8),8)
    comps=[(int(stat[k,0]),int(stat[k,1]),int(stat[k,2]),int(stat[k,3]),int(stat[k,4]))
           for k in range(1,nlab) if stat[k,4]>800]
    comps.sort(key=lambda c:(c[1],c[0]))
    rows.append(dict(frame=i,t=round(i/FPS,3),diff=round(diff,2),changed_pct=round(changed,2),
        flow_med_px=round(flow_med,1),flow_p90_px=round(flow_p90,1),shift=shift,
        cream=stats(cream),dark=stats(dark),pastel=stats(pastel),photo=stats(photo),
        dark_comps=comps))
# segmentos: diff alto = transicao/entrada
with open(os.path.join(BASE,'metricas_frames.csv'),'w',newline='') as f:
    wr=csv.writer(f); wr.writerow(['frame','t','diff','changed_pct','flow_med_px','flow_p90_px','shift_x','shift_y',
        'cream_pct','dark_pct','dark_cx','dark_cy','dark_bbox','pastel_pct','photo_pct','photo_cx','photo_cy','photo_bbox','n_dark_comps'])
    for r in rows:
        wr.writerow([r['frame'],r['t'],r['diff'],r['changed_pct'],r['flow_med_px'],r['flow_p90_px'],r['shift'][0],r['shift'][1],
            r['cream']['pct'],r['dark']['pct'],r['dark']['cx'],r['dark']['cy'],r['dark']['bbox'],
            r['pastel']['pct'],r['photo']['pct'],r['photo']['cx'],r['photo']['cy'],r['photo']['bbox'],len(r['dark_comps'])])
json.dump(rows,open(os.path.join(BASE,'metricas_frames.json'),'w'))
# picos de diff (top, agrupados)
peaks=sorted(rows,key=lambda r:-r['diff'])[:60]
print('TOP DIFF',[(r['frame'],r['t'],r['diff'],r['changed_pct']) for r in sorted(peaks,key=lambda r:r['frame'])])
# janelas de movimento: diff>2.0
hot=[r['frame'] for r in rows if r['diff']>2.0]
wins=[]
for fr in hot:
    if wins and fr-wins[-1][1]<=3: wins[-1][1]=fr
    else: wins.append([fr,fr])
print('JANELAS diff>2 (frames / s):')
for a,b in wins: print(f'  f{a}-{b}  {a/FPS:.2f}-{b/FPS:.2f}s  dur={(b-a+1)/FPS:.2f}s  maxdiff={max(r["diff"] for r in rows[a:b+1])}')
cold=[r for r in rows if r['diff']<=0.6]
print('frames quase parados diff<=0.6:',len(cold),'de',N)
print('diff mediana',float(np.median([r['diff'] for r in rows])),'p90',float(np.percentile([r['diff'] for r in rows],90)))
# audio onsets: energia espectral simples
import subprocess
subprocess.run(['ffmpeg','-v','error','-y','-i',os.path.join(BASE,'tyler_melhor.mp4'),'-vn','-ac','1','-ar','22050','-c:a','pcm_s16le',os.path.join(BASE,'audio_mono.wav')],check=True)
wf=wave.open(os.path.join(BASE,'audio_mono.wav')); sr=wf.getframerate(); n=wf.getnframes()
x=np.frombuffer(wf.readframes(n),dtype=np.int16).astype(float)/32768
hop=256; win=1024; spec=[]
for s in range(0,len(x)-win,hop):
    spec.append(np.abs(np.fft.rfft(x[s:s+win]*np.hanning(win))))
spec=np.array(spec); flux=np.maximum(0,np.diff(spec,axis=0)).sum(axis=1)
flux=(flux-flux.mean())/(flux.std()+1e-9)
ons=[]
for i in range(2,len(flux)-2):
    if flux[i]>1.6 and flux[i]>=flux[i-1] and flux[i]>=flux[i+1]:
        t=(i+1)*hop/sr
        if not ons or t-ons[-1]['t']>0.18: ons.append(dict(t=round(float(t),3),frame=int(round(t*FPS)),z=round(float(flux[i]),2)))
print('ONSETS',ons)
json.dump(dict(windows=wins,onsets=ons),open(os.path.join(BASE,'resumo_movimento.json'),'w'),indent=1)
# folhas densas: a cada 3 frames, 6x6, rotulo f/t
sel=list(range(0,N,3))
for si in range(0,len(sel),36):
    chunk=sel[si:si+36]; sheet=np.full((6*268,6*240,3),255,np.uint8)
    for k,fr in enumerate(chunk):
        img=cv2.imread(os.path.join(FR,files[fr])); th=cv2.resize(img,(240,240))
        r,c=divmod(k,6); y,x0=r*268,c*240
        sheet[y:y+240,x0:x0+240]=th
        cv2.putText(sheet,f'f{fr} {fr/FPS:.2f}s',(x0+4,y+262),cv2.FONT_HERSHEY_SIMPLEX,0.55,(0,0,0),2)
    cv2.imwrite(os.path.join(SH,f'folha_{si//36+1:02d}_f{chunk[0]}-{chunk[-1]}.jpg'),sheet,[cv2.IMWRITE_JPEG_QUALITY,82])
print('folhas',sorted(os.listdir(SH)))
