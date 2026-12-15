import json, numpy as np, librosa

SR=22050; HOP=int(SR*0.010); WIN=int(SR*0.046)
sources={"mixagem":"/home/hatch/workspace/motor-validacao/e4-nh/clipe_chove_chuva_26p2_51p2.wav",
"stem":"/home/hatch/workspace/motor-validacao/sin06-fase1/stem_vocal.wav"}
# CTC Fase2 mix (preservado): palavra, inicio, fim, proxima palavra inicio
events=[("chove#1",2.42,3.38,3.66,3.3),("chuva#1 prolongado",3.66,4.34,5.96,5.6),
("chove#2",5.96,6.28,6.52,6.5),("sem",6.52,6.78,6.90,6.9),
("chuva#2 sem ref",10.86,11.54,13.14,None),
("controle instrumental 0.5-2.0",0.5,0.5,2.0,None)]

def features(path):
    y,sr=librosa.load(path,sr=SR,mono=True)
    f0,voiced,prob=librosa.pyin(y,fmin=65,fmax=600,sr=SR,hop_length=HOP,frame_length=2048)
    # pyin hop frames; align rms to same hop
    rms=librosa.feature.rms(y=y,frame_length=WIN,hop_length=HOP,center=True)[0]
    n=min(len(f0),len(rms)); f0,voiced,prob,rms=f0[:n],voiced[:n],prob[:n],rms[:n]
    t=np.arange(n)*HOP/SR
    floor=np.percentile(rms,10); thresh=floor*10**(12/20)
    # F0 stability: rolling median semitone deviation 150ms=15 frames
    st=np.full(n,np.nan); ok=np.isfinite(f0)&(f0>0)
    st[ok]=12*np.log2(f0[ok]/440.0)
    stable=np.zeros(n,bool)
    for i in range(n):
        w=st[max(0,i-7):i+8]; w=w[np.isfinite(w)]
        if len(w)>=8 and np.std(w)<=1.5: stable[i]=True
    cont=(voiced==True)&(prob>=0.55)&stable&(rms>=thresh)
    return t,f0,voiced,prob,rms,floor,thresh,cont

out={}
for name,path in sources.items():
    t,f0,voiced,prob,rms,floor,thresh,cont=features(path)
    out[name]={"piso_rms":float(floor),"limiar_rms":float(thresh),"eventos":[]}
    for ev,ini,fim_ctc,prox,ref_fim in events:
        end_search=min(prox+0.2,fim_ctc+2.0) if ev!="controle instrumental 0.5-2.0" else 2.0
        start_search=fim_ctc if "controle" not in ev else 0.5
        idx=np.where((t>=start_search)&(t<=end_search))[0]
        # continuity run with gaps <=120ms, stop after gap>250ms
        last=None; gap=0; run=[]
        for i in idx:
            if cont[i]: last=t[i]; gap=0; run.append(i)
            else:
                gap+=0.010
                if last is not None and gap>0.250: break
        f0s=f0[run] if run else np.array([])
        f0s=f0s[np.isfinite(f0s)]
        out[name]["eventos"].append({
          "evento":ev,"ctc_inicio":ini,"ctc_fim":fim_ctc,"ref_fim_angelo":ref_fim,
          "busca":[round(float(start_search),2),round(float(end_search),2)],
          "ultimo_continuo":None if last is None else round(float(last),3),
          "extensao_apos_ctc_s":None if last is None else round(float(last-fim_ctc),3),
          "quadros_continuos":len(run),
          "f0_mediana_hz":None if len(f0s)==0 else round(float(np.median(f0s)),1),
          "f0_p10_p90_hz":None if len(f0s)==0 else [round(float(np.percentile(f0s,10)),1),round(float(np.percentile(f0s,90)),1)],
          "prob_vozeamento_media":None if not run else round(float(np.mean(prob[run])),3),
          "rms_db_rel_piso_mediana":None if not run else round(float(20*np.log10(np.median(rms[run])/floor)),1)})
    # series dump for chuva prolongado 3.5-6.2 every 100ms
    series=[]
    for tt in np.arange(3.5,6.21,0.1):
        i=int(round(tt/0.010))
        if i<len(t): series.append([round(float(tt),1),bool(cont[i]),None if not np.isfinite(f0[i]) else round(float(f0[i]),0),round(float(prob[i]),2),round(float(20*np.log10(max(rms[i],1e-9)/floor)),1)])
    out[name]["serie_chuva_3p5_6p2_t_cont_f0_prob_db"]=series

print(json.dumps(out,ensure_ascii=False,indent=1))
json.dump(out,open("/home/hatch/workspace/motor-validacao/sin06-fase3a/resultados.json","w"),ensure_ascii=False,indent=1)
