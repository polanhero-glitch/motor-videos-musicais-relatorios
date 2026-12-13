#!/usr/bin/env python3
"""Experimento 1 - frente CPU/FFmpeg. Instrumento descartavel, sem rede/instalacao.
Cena deterministica 1080x1920. Subcomandos: manifesto l0 s s_repeat l2 estabilidade audio verificar_video
"""
import sys, os, json, time, hashlib, resource, platform, subprocess, io, wave, struct, csv, random
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
W,H,FPS = 1080,1920,30
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
COLORS = [("vermelho",(255,0,0)),("verde",(0,255,0)),("azul",(0,0,255)),
          ("cinza128",(128,128,128)),("preto",(0,0,0)),("branco",(255,255,255))]
RECT = lambda i:(60+i*160,80,60+i*160+140,280)  # x0,y0,x1excl,y1excl
GRAD = (60,340,1020,540)
CIRCLE = (300,760,140,(255,128,0))
CHECK = (640,620,1020,900)  # sobre magenta, xadrez branco/preto alpha128, celula 20
MARK_Y0,MARK_H,MARK_X0,MARK_DX,MARK_W = 1750,48,60,60,48

def rss_mb():
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024.0
def cur_rss_mb():
    try:
        for line in open("/proc/self/status"):
            if line.startswith("VmRSS:"): return int(line.split()[1])/1024.0
    except Exception: pass
    return rss_mb()
def sha(b): return hashlib.sha256(b).hexdigest()
def stats(xs):
    xs=sorted(xs); n=len(xs)
    return {"n":n,"mediana_s":xs[n//2] if n%2 else (xs[n//2-1]+xs[n//2])/2,
            "min_s":xs[0],"max_s":xs[-1],"media_s":sum(xs)/n,"total_s":sum(xs)}
def save_json(name,obj):
    p=ROOT/"medicoes"/name; p.write_text(json.dumps(obj,indent=2,ensure_ascii=False)); print(p); return obj

def draw_marker(draw,value):
    for i in range(16):
        bit=(value>>(15-i))&1; x=MARK_X0+i*MARK_DX
        draw.rectangle([x,MARK_Y0,x+MARK_W-1,MARK_Y0+MARK_H-1],
                       fill=(255,255,255) if bit else (0,0,0),outline=(128,128,128),width=2)
def read_marker(arr):
    v=0; vals=[]
    cy=MARK_Y0+MARK_H//2
    for i in range(16):
        cx=MARK_X0+i*MARK_DX+MARK_W//2
        patch=arr[cy-8:cy+8,cx-8:cx+8,:3].astype(float).mean(axis=(0,1))
        lum=float(patch.mean()); vals.append(round(lum,1)); v=(v<<1)|(1 if lum>128 else 0)
    return v,vals

def gradient_h(w,h):
    xs=np.linspace(0,255,w,dtype=np.float32).round().astype(np.uint8)
    g=np.tile(xs,(h,1)); return np.stack([g,g,g],axis=2)

def l0_pillow():
    img=Image.new("RGB",(W,H),(32,32,32)); d=ImageDraw.Draw(img)
    for i,(name,c) in enumerate(COLORS):
        x0,y0,x1,y1=RECT(i); d.rectangle([x0,y0,x1-1,y1-1],fill=c)
    gx0,gy0,gx1,gy1=GRAD
    img.paste(Image.fromarray(gradient_h(gx1-gx0,gy1-gy0)),(gx0,gy0))
    cx,cy,r,c=CIRCLE; d.ellipse([cx-r,cy-r,cx+r-1,cy+r-1],fill=c,outline=(255,255,255),width=4)
    # linhas 1px
    d.line([60,950,1020,950],fill=(255,255,255),width=1)
    d.line([540,920,540,1080],fill=(255,255,0),width=1)
    d.line([60,1080,1020,920],fill=(0,255,255),width=1)
    # xadrez alpha128 sobre magenta (composicao RGBA real)
    x0,y0,x1,y1=CHECK
    base=Image.new("RGBA",(x1-x0,y1-y0),(255,0,255,255))
    over=Image.new("RGBA",(x1-x0,y1-y0),(0,0,0,0)); od=ImageDraw.Draw(over)
    cell=20
    for yy in range(0,y1-y0,cell):
        for xx in range(0,x1-x0,cell):
            white=((xx//cell)+(yy//cell))%2==0
            od.rectangle([xx,yy,xx+cell-1,yy+cell-1],fill=(255,255,255,128) if white else (0,0,0,128))
    img.paste(Image.alpha_composite(base,over).convert("RGB"),(x0,y0))
    font=ImageFont.truetype(FONT,58)
    d.text((60,1150),"Chove chuva, coração, açaí",font=font,fill=(255,255,255))
    font2=ImageFont.truetype(FONT_REG,40)
    d.text((60,1280),"ÁÉÍÓÚ âêô ãõ ç 0123456789",font=font2,fill=(255,220,0))
    draw_marker(d,0xA5C3)
    return img

def l0_opencv():
    import cv2
    arr=np.full((H,W,3),(32,32,32),dtype=np.uint8)  # RGB (trabalhamos em RGB e convertemos no fim)
    for i,(name,c) in enumerate(COLORS):
        x0,y0,x1,y1=RECT(i); cv2.rectangle(arr,(x0,y0),(x1-1,y1-1),c,-1)
    gx0,gy0,gx1,gy1=GRAD; arr[gy0:gy1,gx0:gx1]=gradient_h(gx1-gx0,gy1-gy0)
    cx,cy,r,c=CIRCLE; cv2.circle(arr,(cx,cy),r,c,-1); cv2.circle(arr,(cx,cy),r,(255,255,255),4)
    cv2.line(arr,(60,950),(1020,950),(255,255,255),1)
    cv2.line(arr,(540,920),(540,1080),(255,255,0),1)
    cv2.line(arr,(60,1080),(1020,920),(0,255,255),1)
    x0,y0,x1,y1=CHECK; cell=20
    region=np.full((y1-y0,x1-x0,3),(255,0,255),dtype=np.float32)
    for yy in range(0,y1-y0,cell):
        for xx in range(0,x1-x0,cell):
            white=((xx//cell)+(yy//cell))%2==0
            fg=np.array([255,255,255] if white else [0,0,0],dtype=np.float32)
            region[yy:yy+cell,xx:xx+cell]=fg*(128/255)+region[yy:yy+cell,xx:xx+cell]*(1-128/255)
    arr[y0:y1,x0:x1]=np.round(region).astype(np.uint8)
    # texto: Hershey nao tem acentos; registra tentativa literal
    txt="Chove chuva, coração, açaí"
    cv2.putText(arr,txt,(60,1220),cv2.FONT_HERSHEY_SIMPLEX,1.3,(255,255,255),3,cv2.LINE_AA)
    for i in range(16):
        bit=(0xA5C3>>(15-i))&1; x=MARK_X0+i*MARK_DX
        cv2.rectangle(arr,(x,MARK_Y0),(x+MARK_W-1,MARK_Y0+MARK_H-1),
                      (255,255,255) if bit else (0,0,0),-1)
        cv2.rectangle(arr,(x,MARK_Y0),(x+MARK_W-1,MARK_Y0+MARK_H-1),(128,128,128),2)
    return Image.fromarray(arr)

def sample_l0(img):
    a=np.asarray(img.convert("RGB")); out={}
    for i,(name,c) in enumerate(COLORS):
        x0,y0,x1,y1=RECT(i); patch=a[y0+20:y1-20,x0+20:x1-20].reshape(-1,3)
        med=np.median(patch,axis=0); out[name]={"esperado":list(c),"mediana":med.tolist(),
            "erro_max_canal":float(np.abs(med-np.array(c)).max())}
    gx0,gy0,gx1,gy1=GRAD
    for frac in (0.0,0.25,0.5,0.75,1.0):
        x=int(gx0+frac*(gx1-gx0-1)); exp=round(255*(x-gx0)/(gx1-gx0-1))
        med=np.median(a[gy0+20:gy1-20,x-2:x+3].reshape(-1,3),axis=0)
        out[f"gradiente_{frac}"]={"x":x,"esperado":exp,"mediana":med.tolist(),
            "erro_max_canal":float(np.abs(med-exp).max())}
    cx,cy,r,c=CIRCLE
    med=np.median(a[cy-20:cy+20,cx-20:cx+20].reshape(-1,3),axis=0)
    out["circulo_centro"]={"esperado":list(c),"mediana":med.tolist(),"erro_max_canal":float(np.abs(med-np.array(c)).max())}
    x0,y0,x1,y1=CHECK
    # celula (0,0) branco a128 sobre magenta; (1,0) preto a128
    for nome,xx,exp in [("xadrez_branco_a128",x0+10,(255,128,255)),("xadrez_preto_a128",x0+30,(127,0,127))]:
        med=np.median(a[y0+5:y0+15,xx-5:xx+5].reshape(-1,3),axis=0)
        out[nome]={"esperado_aprox":list(exp),"mediana":med.tolist(),
                   "erro_max_canal_vs_aprox":float(np.abs(med-np.array(exp)).max())}
    # linhas 1px: contagem de pixels brancos na linha y=950
    out["linha_1px_y950_pixels_brancos"]=int(((a[950,60:1021]>200).all(axis=1)).sum())
    out["texto_bbox_pixels_claros"]=int(((a[1150:1280,60:1020]>150).any(axis=2)).sum())
    v,vals=read_marker(a); out["marcador"]={"esperado":0xA5C3,"lido":v,"ok":v==0xA5C3,"luminancias":vals}
    out["dimensoes"]=list(img.size); out["modo"]=img.mode
    return out

def cmd_manifesto():
    import PIL, scipy
    info={"python":sys.version,"executavel":sys.executable,"plataforma":platform.platform(),
          "pillow":PIL.__version__,"numpy":np.__version__,"scipy":scipy.__version__}
    for m in ["cv2","cairo","gi","pangocffi","cairocffi","skia","pyvips"]:
        try:
            mod=__import__(m); info[m]=getattr(mod,"__version__","presente")
        except Exception as e: info[m]=f"AUSENTE ({type(e).__name__}: {e})"
    from PIL import features
    info["pillow_features"]={k:bool(features.check(k)) for k in ["freetype2","raqm","littlecms2","webp"]}
    info["fonte_declarada"]=FONT
    for cmd in [["ffmpeg","-version"],["ffprobe","-version"],
                ["pkg-config","--modversion","cairo"],["pkg-config","--modversion","pango"],
                ["pkg-config","--modversion","pangocairo"],["pkg-config","--modversion","harfbuzz"],
                ["pkg-config","--modversion","freetype2"],["pkg-config","--modversion","fontconfig"],
                ["nproc"],["free","-h"],["df","-h",str(ROOT)]]:
        r=subprocess.run(cmd,capture_output=True,text=True)
        info[" ".join(cmd)]=(r.stdout+r.stderr).strip().splitlines()[:4]
    # python do sistema
    r=subprocess.run(["/usr/bin/python3","-c",
      "import sys,PIL,numpy,scipy;print(sys.version);print('Pillow',PIL.__version__);print('numpy',numpy.__version__);print('scipy',scipy.__version__);"
      "[print(m,'AUSENTE') for m in ['cv2','cairo','gi'] if __import__('importlib.util',fromlist=['util']).find_spec(m) is None]"],
      capture_output=True,text=True)
    info["python_sistema"]=r.stdout.strip().splitlines()
    save_json("manifesto.json",info)

def cmd_l0():
    import cv2  # import fora do cronometro
    ImageFont.truetype(FONT,58)
    res={}
    for nome,fn in [("pillow",l0_pillow),("opencv",l0_opencv)]:
        t0=time.perf_counter(); img=fn(); t1=time.perf_counter()
        p=ROOT/"pngs"/f"l0_{nome}.png"; img.save(p); t2=time.perf_counter()
        res[nome]={"desenho_s":t1-t0,"png_save_s":t2-t1,"arquivo":str(p),
                   "sha256_png":sha(p.read_bytes()),"sha256_rgb":sha(img.convert("RGB").tobytes()),
                   "amostras":sample_l0(img),"rss_pico_mb":rss_mb()}
        del img
    # FFmpeg L0 ja gerado por script shell (se existir)
    p=ROOT/"pngs"/"l0_ffmpeg.png"
    if p.exists():
        img=Image.open(p); res["ffmpeg"]={"arquivo":str(p),"sha256_png":sha(p.read_bytes()),
            "sha256_rgb":sha(img.convert("RGB").tobytes()),"amostras":sample_l0(img)}
    save_json("l0.json",res)

# ---------- Sequencia S (L1) ----------
_font_cache={}
def font(size):
    if size not in _font_cache: _font_cache[size]=ImageFont.truetype(FONT,size)
    return _font_cache[size]
_base=None
def base_gradient():
    global _base
    if _base is None:
        top=np.array([16,32,80],dtype=np.float32); bot=np.array([0,128,128],dtype=np.float32)
        f=np.linspace(0,1,H,dtype=np.float32)[:,None,None]
        _base=np.round(top[None,None,:]*(1-f)+bot[None,None,:]*f).astype(np.uint8)
        _base=np.repeat(_base,W,axis=1)
    return _base
WORDS=["CHOVE","CHUVA","CORAÇÃO"]
def frame_s(i):
    img=Image.fromarray(base_gradient().copy()); d=ImageDraw.Draw(img)
    t=i/FPS; frac=i/89.0
    cx=int(160+760*frac); cy=int(700+260*np.sin(2*np.pi*t/3.0))
    d.ellipse([cx-130,cy-130,cx+129,cy+129],fill=(255,128,0),outline=(255,255,255),width=5)
    rx=int(120+700*(1-frac)); d.rectangle([rx,1250,rx+220,1420],fill=(255,220,0))
    word=WORDS[min(i//30,2)]
    d.text((W//2,300),word,font=font(130),fill=(255,255,255),anchor="mm",
           stroke_width=4,stroke_fill=(0,0,0))
    d.text((60,1600),f"frame {i}  t={t:.3f}s",font=font(44),fill=(255,255,255))
    draw_marker(d,i)
    return img

def cmd_s():
    prep0=time.perf_counter(); base_gradient(); font(130); font(44); prep=time.perf_counter()-prep0
    draw_t=[]; png_t=[]; write_t=[]; hashes=[]; marker_ok=0; rss_series=[]
    for i in range(90):
        t0=time.perf_counter(); img=frame_s(i); t1=time.perf_counter()
        buf=io.BytesIO(); img.save(buf,format="PNG"); data=buf.getvalue(); t2=time.perf_counter()
        (ROOT/"frames_s"/f"frame_{i:03d}.png").write_bytes(data); t3=time.perf_counter()
        draw_t.append(t1-t0); png_t.append(t2-t1); write_t.append(t3-t2)
        hashes.append({"frame":i,"sha256_rgb":sha(img.tobytes()),"sha256_png":sha(data),"png_bytes":len(data)})
        v,_=read_marker(np.asarray(img)); marker_ok+= (v==i)
        if i%15==0: rss_series.append({"frame":i,"rss_mb":cur_rss_mb()})
        del img,data,buf
    save_json("sequencia_s.json",{"frames":90,"fps":FPS,"preparacao_s":prep,
        "desenho":stats(draw_t),"png_encode":stats(png_t),"escrita_disco":stats(write_t),
        "marcador_ok":f"{marker_ok}/90","rss_pico_mb":rss_mb(),"rss_serie":rss_series,"hashes":hashes})

def cmd_s_repeat():
    order=list(range(90)); random.Random(42).shuffle(order)
    hashes={}
    for i in order:
        img=frame_s(i); hashes[i]=sha(img.tobytes()); del img
    ref=json.loads((ROOT/"medicoes"/"sequencia_s.json").read_text())
    ok=sum(1 for h in ref["hashes"] if hashes[h["frame"]]==h["sha256_rgb"])
    save_json("sequencia_s_repeat.json",{"processo_novo":True,"ordem_embaralhada_seed42":order,
        "hashes_iguais":f"{ok}/90","rss_pico_mb":rss_mb()})

# ---------- L2 ----------
_vig=None
def vignette():
    global _vig
    if _vig is None:
        y,x=np.mgrid[0:H,0:W].astype(np.float32)
        r2=((x-W/2)/(W*0.75))**2+((y-H/2)/(H*0.75))**2
        _vig=np.clip(1-0.55*np.clip(r2-0.25,0,None),0.35,1).astype(np.float32)
    return _vig
def l2_pillow(i,blur_scale=1):
    img=frame_s(i)
    # remove marcador/texto do efeito? nao: efeito sobre tudo, marcador redesenhado depois
    if blur_scale==1:
        blurred=img.filter(ImageFilter.GaussianBlur(10))
    else:
        small=img.resize((W//blur_scale,H//blur_scale),Image.BILINEAR)
        small=small.filter(ImageFilter.GaussianBlur(10/blur_scale))
        blurred=small.resize((W,H),Image.BILINEAR); del small
    a=np.asarray(img).astype(np.float32); b=np.asarray(blurred).astype(np.float32); del blurred
    glow=255-(255-a)*(255-b)/255.0          # screen com a versao borrada
    out=np.clip((a*0.65+glow*0.35)*vignette()[:,:,None],0,255)
    rng=np.random.default_rng(1000+i)
    out=np.clip(out+rng.standard_normal(out.shape,dtype=np.float32)*8,0,255).astype(np.uint8)
    res=Image.fromarray(out); d=ImageDraw.Draw(res); draw_marker(d,i)
    return res
def l2_opencv(i):
    import cv2
    img=frame_s(i); a=np.asarray(img)
    blurred=cv2.GaussianBlur(a,(0,0),sigmaX=10)
    af=a.astype(np.float32); bf=blurred.astype(np.float32)
    glow=255-(255-af)*(255-bf)/255.0
    out=np.clip((af*0.65+glow*0.35)*vignette()[:,:,None],0,255)
    rng=np.random.default_rng(1000+i)
    out=np.clip(out+rng.standard_normal(out.shape,dtype=np.float32)*8,0,255).astype(np.uint8)
    res=Image.fromarray(out); d=ImageDraw.Draw(res); draw_marker(d,i)
    return res

def cmd_l2():
    vignette(); base_gradient()
    times={"pillow_cheia":[],"pillow_1_2":[],"pillow_1_4":[],"opencv_cheia":[]}
    err={"1_2_vs_cheia":[],"1_4_vs_cheia":[],"opencv_vs_pillow":[]}
    marker_ok=0
    for i in range(30):
        t0=time.perf_counter(); full=l2_pillow(i,1); t1=time.perf_counter()
        half=l2_pillow(i,2); t2=time.perf_counter()
        quarter=l2_pillow(i,4); t3=time.perf_counter()
        ocv=l2_opencv(i); t4=time.perf_counter()
        times["pillow_cheia"].append(t1-t0); times["pillow_1_2"].append(t2-t1)
        times["pillow_1_4"].append(t3-t2); times["opencv_cheia"].append(t4-t3)
        fa=np.asarray(full).astype(np.int16)
        for nome,im in [("1_2_vs_cheia",half),("1_4_vs_cheia",quarter),("opencv_vs_pillow",ocv)]:
            d=np.abs(fa-np.asarray(im).astype(np.int16))
            err[nome].append({"frame":i,"erro_medio":float(d.mean()),"erro_max":int(d.max()),
                              "pct_pixels_erro_gt8":float((d.max(axis=2)>8).mean()*100)})
        v,_=read_marker(np.asarray(full)); marker_ok+=(v==i)
        if i in (0,15,29): full.save(ROOT/"frames_l2"/f"l2_pillow_{i:03d}.png")
        del full,half,quarter,ocv,fa
    def agg(xs): return {"erro_medio_media":float(np.mean([x["erro_medio"] for x in xs])),
                         "erro_max_global":max(x["erro_max"] for x in xs),
                         "pct_pixels_erro_gt8_media":float(np.mean([x["pct_pixels_erro_gt8"] for x in xs]))}
    save_json("l2.json",{"frames":30,"efeitos":"GaussianBlur raio/sigma10 + glow screen 0.35 + vinheta + grain sigma8 seed=1000+frame; marcador redesenhado apos efeitos",
        "tempos":{k:stats(v) for k,v in times.items()},
        "erros":{k:agg(v) for k,v in err.items()},"erros_por_frame":err,
        "marcador_ok":f"{marker_ok}/30","rss_pico_mb":rss_mb()})

def cmd_estabilidade(n=300):
    vignette(); base_gradient()
    times=[]; rss_series=[]; t_start=time.perf_counter()
    for i in range(n):
        t0=time.perf_counter(); img=l2_pillow(i%90,1); h=sha(img.tobytes()); times.append(time.perf_counter()-t0)
        if i%30==0 or i==n-1: rss_series.append({"frame":i,"rss_mb":cur_rss_mb(),"elapsed_s":time.perf_counter()-t_start})
        del img
    save_json("estabilidade.json",{"frames":n,"caminho":"L2 Pillow cheia, sem encode PNG, com sha256 do RGB",
        "tempo_total_s":time.perf_counter()-t_start,"tempos":stats(times),
        "primeiros_30":stats(times[:30]),"ultimos_30":stats(times[-30:]),
        "rss_serie":rss_series,"rss_pico_mb":rss_mb()})

def cmd_audio():
    sr=48000; dur=3.0; n=int(sr*dur); samples=np.zeros(n,dtype=np.float32)
    clicks=[0.5,2.5]
    for c in clicks:
        s=int(c*sr); L=int(0.005*sr)
        t=np.arange(L)/sr; samples[s:s+L]+=0.9*np.sin(2*np.pi*2000*t)*np.hanning(L)
    pcm=(np.clip(samples,-1,1)*32767).astype(np.int16)
    p=ROOT/"video"/"cliques.wav"
    with wave.open(str(p),"wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(sr); wf.writeframes(pcm.tobytes())
    save_json("audio_fronteira.json",{"arquivo":str(p),"sample_rate":sr,"duracao_s":dur,
        "cliques_s":clicks,"clique":"burst seno 2000Hz, 5ms, janela Hann, amp 0.9, mono 16bit"})

def cmd_verificar_video(path,label):
    # decodifica frames declarados via ffmpeg rawvideo rgb24 (conversao bt709 declarada)
    frames=[0,45,89]; out={"arquivo":path,"label":label,"frames":{}}
    for f in frames:
        cmd=["ffmpeg","-v","error","-i",path,"-vf",
             f"select='eq(n\\,{f})',scale=in_color_matrix=bt709:out_color_matrix=bt709:in_range=limited:out_range=full,format=rgb24",
             "-vsync","0","-frames:v","1","-f","rawvideo","-"]
        r=subprocess.run(cmd,capture_output=True)
        if len(r.stdout)!=W*H*3:
            out["frames"][str(f)]={"erro":f"bytes decodificados={len(r.stdout)} esperado={W*H*3}","stderr":r.stderr.decode()[:300]}; continue
        dec=np.frombuffer(r.stdout,dtype=np.uint8).reshape(H,W,3)
        src=np.asarray(Image.open(ROOT/"frames_s"/f"frame_{f:03d}.png"))
        d=np.abs(dec.astype(np.int16)-src.astype(np.int16))
        v,vals=read_marker(dec)
        out["frames"][str(f)]={"marcador_esperado":f,"marcador_lido":v,"marcador_ok":v==f,
            "luminancias":vals,"mae_vs_fonte":float(d.mean()),"erro_max":int(d.max()),
            "psnr_db":float(10*np.log10(255**2/ max(float((d.astype(np.float64)**2).mean()),1e-12))),
            "sha256_decodificado_rgb":sha(r.stdout)}
    # audio: decodifica e acha picos
    cmd=["ffmpeg","-v","error","-i",path,"-map","0:a:0","-ac","1","-ar","48000","-f","s16le","-"]
    r=subprocess.run(cmd,capture_output=True)
    if r.stdout:
        a=np.frombuffer(r.stdout,dtype=np.int16).astype(float)/32768
        env=np.abs(a); peaks=[]
        # janelas em torno dos cliques esperados +-0.25s
        for c in (0.5,2.5):
            lo=int((c-0.25)*48000); hi=int((c+0.25)*48000)
            idx=lo+int(np.argmax(env[lo:hi])); peaks.append({"esperado_s":c,"pico_s":idx/48000,
                "offset_ms":(idx/48000-c)*1000,"amplitude":float(env[idx])})
        out["audio"]={"samples_decodificados":len(a),"duracao_s":len(a)/48000,"picos":peaks,
                      "max_fora_das_janelas":float(max(env[:int(0.25*48000)].max(initial=0),
                          env[int(0.75*48000):int(2.25*48000)].max(initial=0),
                          env[int(2.75*48000):].max(initial=0)))}
    else:
        out["audio"]={"erro":r.stderr.decode()[:300]}
    save_json(f"verificar_{label}.json",out)

if __name__=="__main__":
    cmd=sys.argv[1]
    if cmd=="manifesto": cmd_manifesto()
    elif cmd=="l0": cmd_l0()
    elif cmd=="s": cmd_s()
    elif cmd=="s_repeat": cmd_s_repeat()
    elif cmd=="l2": cmd_l2()
    elif cmd=="estabilidade": cmd_estabilidade(int(sys.argv[2]) if len(sys.argv)>2 else 300)
    elif cmd=="audio": cmd_audio()
    elif cmd=="verificar_video": cmd_verificar_video(sys.argv[2],sys.argv[3])
    else: raise SystemExit(f"desconhecido {cmd}")
