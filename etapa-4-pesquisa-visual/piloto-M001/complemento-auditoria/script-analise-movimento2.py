#!/usr/bin/env python3
import cv2, numpy as np, json, os
BASE=os.path.dirname(os.path.abspath(__file__)); FR=os.path.join(BASE,'frames_todos')
files=sorted(os.listdir(FR)); FPS=30
rows=json.load(open(os.path.join(BASE,'metricas_frames.json')))
# brilho medio + nitidez (laplaciano) + rosa do texto nascendo
extra=[]
for i,fn in enumerate(files):
    img=cv2.imread(os.path.join(FR,fn)); g=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
    small=cv2.resize(g,(270,270))
    b,g_,r=cv2.split(img.astype(int))
    pink=((r>140)&(r-g_>35)&(r-b>20)&(g_>70)).mean()*100
    extra.append(dict(frame=i,bright=round(float(g.mean()),1),
        sharp=round(float(cv2.Laplacian(small,cv2.CV_64F).var()),1),pink_pct=round(float(pink),2)))
json.dump(extra,open(os.path.join(BASE,'metricas_extra.json'),'w'))
br=np.array([e['bright'] for e in extra])
print('FLASHES brilho>mediana+18:',[(int(i),round(i/FPS,2),float(br[i])) for i in range(2,578) if br[i]>np.median(br)+18 and br[i]>=br[i-1] and br[i]>=br[i+1]])
print('brilho mediana',float(np.median(br)),'min',float(br.min()),'max',float(br.max()))
sh=np.array([e['sharp'] for e in extra]); print('sharp mediana',float(np.median(sh)),'p10',float(np.percentile(sh,10)),'p90',float(np.percentile(sh,90)))
# ORB affine parcial entre frames consecutivos (540px)
orb=cv2.ORB_create(800); bf=cv2.BFMatcher(cv2.NORM_HAMMING,crossCheck=True)
prev=None; aff=[]
for i,fn in enumerate(files):
    img=cv2.resize(cv2.imread(os.path.join(FR,fn),0),(540,540))
    kp,des=orb.detectAndCompute(img,None)
    rec=dict(frame=i,scale=None,rot=None,tx=None,ty=None,inliers=0)
    if prev and des is not None and prev[1] is not None:
        m=bf.match(prev[1],des); m=sorted(m,key=lambda x:x.distance)[:200]
        if len(m)>25:
            src=np.float32([prev[0][x.queryIdx].pt for x in m]).reshape(-1,1,2)
            dst=np.float32([kp[x.trainIdx].pt for x in m]).reshape(-1,1,2)
            M,inl=cv2.estimateAffinePartial2D(src,dst,method=cv2.RANSAC,ransacReprojThreshold=3)
            if M is not None:
                rec=dict(frame=i,scale=round(float(np.hypot(M[0,0],M[1,0])),4),
                    rot=round(float(np.degrees(np.arctan2(M[1,0],M[0,0]))),2),
                    tx=round(float(M[0,2]*2),1),ty=round(float(M[1,2]*2),1),
                    inliers=int(inl.sum()) if inl is not None else 0)
    aff.append(rec); prev=(kp,des)
json.dump(aff,open(os.path.join(BASE,'metricas_afim.json'),'w'))
SEGS=[('INTRO ID',0,60),('RUN THE TRACK',61,97),('WHAT MAKES YOU THINK',98,202),
 ("I'M NOT IN LOVE",203,305),('HOW COULD YOU KNOW',306,407),("WHAT'S BEST FOR US",408,507),('WHY AM I HERE',508,577)]
for name,a,b in SEGS:
    seg=rows[a:b+1]; af=[x for x in aff[a+1:b+1] if x['scale'] and 0.9<x['scale']<1.12 and x['inliers']>15]
    cum=float(np.prod([x['scale'] for x in af])) if af else None
    rot=float(np.sum([x['rot'] for x in af])) if af else None
    print(f"\n== {name} f{a}-{b} {a/FPS:.2f}-{b/FPS:.2f}s dur={(b-a+1)/FPS:.2f}")
    print(f" diff med={np.median([r['diff'] for r in seg]):.2f} p90={np.percentile([r['diff'] for r in seg],90):.2f} changed med={np.median([r['changed_pct'] for r in seg]):.1f}% flow_med med={np.median([r['flow_med_px'] for r in seg]):.1f}px/f")
    print(f" creme med={np.median([r['cream']['pct'] for r in seg]):.1f}% dark med={np.median([r['dark']['pct'] for r in seg]):.1f}% pastel med={np.median([r['pastel']['pct'] for r in seg]):.1f}% photo med={np.median([r['photo']['pct'] for r in seg]):.1f}%")
    print(f" afim: pares validos={len(af)}/{b-a} escala_cum={cum:.3f} rot_cum={rot:.1f}deg escala/frame med={np.median([x['scale'] for x in af]):.4f} tx med={np.median([x['tx'] for x in af]):.1f} ty med={np.median([x['ty'] for x in af]):.1f}")
    print(f" sharp med={np.median(sh[a:b+1]):.0f} min={sh[a:b+1].min():.0f} pink max={max(e['pink_pct'] for e in extra[a:b+1]):.2f}%")
    # centroides dark/photo inicio-meio-fim (media 5f)
    for lab,key in [('dark','dark'),('photo','photo')]:
        def avg(i0):
            v=[rows[i][key] for i in range(i0,i0+5) if rows[i][key]['cx'] is not None]
            return (round(np.mean([x['cx'] for x in v]),1),round(np.mean([x['cy'] for x in v]),1),round(np.mean([x['pct'] for x in v]),1)) if v else None
        print(f" {lab} centroide% (cx,cy,pct) ini={avg(a)} meio={avg((a+b)//2)} fim={avg(b-4)}")
# serie a cada 3f nas entradas de texto (dark+pink) e bbox foto RUN
for name,a,b in [('RUN entrada',61,97),('WHAT entrada',98,140),('HOW entrada',306,345),('WHY entrada',508,545),('INTRO',0,60)]:
    print(f"\n-- {name}")
    for i in range(a,b+1,3):
        r=rows[i]; print(f" f{i} {i/FPS:.2f} diff={r['diff']:.1f} chg={r['changed_pct']:.0f}% dark={r['dark']['pct']:.1f}% pink={extra[i]['pink_pct']:.2f}% photo={r['photo']['pct']:.1f}% photobbox={r['photo']['bbox']} darkbbox={r['dark']['bbox']} bright={extra[i]['bright']} sharp={extra[i]['sharp']:.0f} afim={aff[i]['scale']}/{aff[i]['rot']}deg tx={aff[i]['tx']} ty={aff[i]['ty']}")
# holds: deriva centroide + escala afim por janela 'parada'
for name,a,b in [('WHAT hold',144,202),('LOVE hold',240,305),('HOW zoomout',340,407),('BEST hold',450,507),('WHY zoom',537,577),('INTRO hold',39,60)]:
    af=[x for x in aff[a+1:b+1] if x['scale'] and 0.9<x['scale']<1.12 and x['inliers']>15]
    print(f"HOLD {name} f{a}-{b} {(b-a)/FPS:.2f}s escala_cum={np.prod([x['scale'] for x in af]):.3f} rot_cum={np.sum([x['rot'] for x in af]):.1f} diff_med={np.median([rows[i]['diff'] for i in range(a,b+1)]):.2f} flow_med={np.median([rows[i]['flow_med_px'] for i in range(a,b+1)]):.1f}px dark_cx {rows[a]['dark']['cx']}->{rows[b]['dark']['cx']} dark_cy {rows[a]['dark']['cy']}->{rows[b]['dark']['cy']} pastel {rows[a]['pastel']['pct']}->{rows[b]['pastel']['pct']} (min {min(rows[i]['pastel']['pct'] for i in range(a,b+1))} max {max(rows[i]['pastel']['pct'] for i in range(a,b+1))})")
