#!/usr/bin/env python3
"""C14: 3 vias de entrada p/ FFmpeg + repeticao. libx264 medium CRF18 yuv420p bt709 limited, AAC 128k."""
import subprocess, time, json, hashlib, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
ROOT=Path(__file__).resolve().parent.parent
W,H=1080,1920
ENC=["-c:v","libx264","-preset","medium","-crf","18","-pix_fmt","yuv420p","-r","30",
     "-color_primaries","bt709","-color_trc","bt709","-colorspace","bt709","-color_range","tv",
     "-threads","4","-c:a","aac","-b:a","128k","-ar","48000"]
VF=("scale=in_color_matrix=bt709:out_color_matrix=bt709:in_range=full:out_range=limited,format=yuv420p,"
    "setparams=range=limited:color_primaries=bt709:color_trc=bt709:colorspace=bt709")
AUDIO=str(ROOT/"video"/"cliques.wav")
def sha_file(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def run(cmd,label,feed=None):
    log=open(ROOT/"logs"/f"ffmpeg_{label}.log","wb")
    t0=time.perf_counter()
    if feed is None:
        r=subprocess.run(cmd,stdout=log,stderr=log); rc=r.returncode; prod=None
    else:
        p=subprocess.Popen(cmd,stdin=subprocess.PIPE,stdout=log,stderr=log)
        tp0=time.perf_counter(); feed(p.stdin); p.stdin.close(); prod=time.perf_counter()-tp0
        rc=p.wait()
    dt=time.perf_counter()-t0; log.close()
    print(label,"rc",rc,"total_s",round(dt,3),"producao_pipe_s",prod)
    return {"cmd":cmd,"rc":rc,"tempo_total_s":dt,"tempo_producao_e_pipe_s":prod}

def main():
    from exp1_cpu import frame_s
    res={}
    # (a) rawvideo pipe: frames regenerados (producao+pipe dentro do tempo; desenho L1 ja medido a parte)
    out_a=str(ROOT/"video"/"s_rawpipe.mp4")
    cmd_a=["ffmpeg","-y","-v","info","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30",
           "-i","-","-i",AUDIO,"-map","0:v","-map","1:a","-vf",VF]+ENC+[out_a]
    def feed_raw(stdin):
        for i in range(90):
            img=frame_s(i); stdin.write(img.tobytes()); del img
    res["a_rawpipe"]=run(cmd_a,"a_rawpipe",feed_raw); res["a_rawpipe"]["arquivo"]=out_a
    # (b) image2pipe PNG (bytes dos PNGs ja gerados)
    out_b=str(ROOT/"video"/"s_pngpipe.mp4")
    cmd_b=["ffmpeg","-y","-v","info","-f","image2pipe","-framerate","30","-i","-","-i",AUDIO,
           "-map","0:v","-map","1:a","-vf",VF]+ENC+[out_b]
    def feed_png(stdin):
        for i in range(90):
            stdin.write((ROOT/"frames_s"/f"frame_{i:03d}.png").read_bytes())
    res["b_pngpipe"]=run(cmd_b,"b_pngpipe",feed_png); res["b_pngpipe"]["arquivo"]=out_b
    # (c) arquivos PNG em disco
    out_c=str(ROOT/"video"/"s_pngfiles.mp4")
    cmd_c=["ffmpeg","-y","-v","info","-framerate","30","-i",str(ROOT/"frames_s"/"frame_%03d.png"),
           "-i",AUDIO,"-map","0:v","-map","1:a","-vf",VF]+ENC+[out_c]
    res["c_pngfiles"]=run(cmd_c,"c_pngfiles"); res["c_pngfiles"]["arquivo"]=out_c
    # repeticao identica da via (c)
    out_c2=str(ROOT/"video"/"s_pngfiles_repeat.mp4")
    cmd_c2=cmd_c[:-1]+[out_c2]
    res["c_pngfiles_repeat"]=run(cmd_c2,"c_pngfiles_repeat"); res["c_pngfiles_repeat"]["arquivo"]=out_c2
    for k,v in res.items():
        p=Path(v["arquivo"]); v["bytes"]=p.stat().st_size; v["sha256_arquivo"]=sha_file(p)
    res["repeat_hash_arquivo_igual"]=res["c_pngfiles"]["sha256_arquivo"]==res["c_pngfiles_repeat"]["sha256_arquivo"]
    res["config"]={"encoder":"libx264 preset=medium crf=18 pix_fmt=yuv420p threads=4",
                   "conversao_cor":VF+" + tags bt709/tv","audio":"AAC 128k 48kHz, fonte cliques.wav (0,5s e 2,5s)"}
    (ROOT/"medicoes"/"ffmpeg_integracao.json").write_text(json.dumps(res,indent=2,ensure_ascii=False))
    print("repeat_hash_igual",res["repeat_hash_arquivo_igual"])
if __name__=="__main__": main()
