#!/usr/bin/env python3
"""C12: FFmpeg como compositor parcial. 30 frames 1080x1920 por filtro + composicao combinada.
Saida -f null (processa todos os frames) + framemd5 no combinado p/ provar contagem."""
import subprocess, time, json
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
FONT="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
BASE="gradients=s=1080x1920:r=30:d=1:c0=0x102050:c1=0x008080:x0=0:y0=0:x1=0:y1=1919:n=2:speed=0"
TESTS={
 "gblur": (["-f","lavfi","-i",BASE], "[0:v]format=rgb24,gblur=sigma=10[out]"),
 "overlay": (["-f","lavfi","-i",BASE,"-f","lavfi","-i","color=c=0xFF8000:s=300x300:r=30:d=1"],
             "[0:v]format=rgb24[base];[1:v]format=rgba,colorchannelmixer=aa=0.8[box];"
             "[base][box]overlay=x='100+20*n':y='700+5*n':format=rgb[out]"),
 "blend_screen": (["-f","lavfi","-i",BASE,"-f","lavfi","-i",
                   "gradients=s=1080x1920:r=30:d=1:c0=0x000000:c1=0xFF8000:x0=0:y0=1919:x1=1079:y1=0:n=2:speed=0"],
                  "[0:v]format=rgb24[a];[1:v]format=rgb24[b];[a][b]blend=all_mode=screen:all_opacity=0.5[out]"),
 "displace": (["-f","lavfi","-i",BASE,
               "-f","lavfi","-i","gradients=s=1080x1920:r=30:d=1:c0=0x707070:c1=0x909090:x0=0:y0=0:x1=1079:y1=0:n=2:speed=0",
               "-f","lavfi","-i","color=c=0x808080:s=1080x1920:r=30:d=1"],
              "[0:v]format=rgb24[a];[1:v]format=gray[x];[2:v]format=gray[y];[a][x][y]displace=edge=wrap[out]"),
 "drawtext_acentos": (["-f","lavfi","-i",BASE],
              f"[0:v]format=rgb24,drawtext=fontfile={FONT}:textfile={ROOT}/scripts/l0_texto.txt:"
              "fontsize=64:fontcolor=white:borderw=3:bordercolor=black:x=60:y=300[out]"),
 "vignette_noise": (["-f","lavfi","-i",BASE],
              "[0:v]format=rgb24,vignette=angle=0.7,noise=alls=8:allf=t+u[out]"),
 "combinado": (["-f","lavfi","-i",BASE,"-f","lavfi","-i","color=c=0xFF8000:s=300x300:r=30:d=1"],
              "[0:v]format=rgb24,split[a][b];[b]gblur=sigma=12[blur];"
              "[a][blur]blend=all_mode=screen:all_opacity=0.35[glow];"
              "[1:v]format=rgba,colorchannelmixer=aa=0.85[box];"
              "[glow][box]overlay=x='100+20*n':y='700+5*n':format=rgb,"
              f"drawtext=fontfile={FONT}:textfile={ROOT}/scripts/l0_texto.txt:fontsize=64:"
              "fontcolor=white:borderw=3:bordercolor=black:x=60:y=300,"
              "vignette=angle=0.7,noise=alls=8:allf=t+u[out]"),
}
res={}
for nome,(inputs,graph) in TESTS.items():
    out_args=(["-f","framemd5",str(ROOT/"logs"/"c12_combinado.framemd5")] if nome=="combinado"
              else ["-f","null","-"])
    cmd=["ffmpeg","-y","-v","info"]+inputs+["-filter_complex",graph,"-map","[out]",
         "-frames:v","30"]+out_args
    t0=time.perf_counter(); r=subprocess.run(cmd,capture_output=True,text=True); dt=time.perf_counter()-t0
    (ROOT/"logs"/f"c12_{nome}.log").write_text(r.stdout+r.stderr)
    frames_line=[l for l in (r.stdout+r.stderr).splitlines() if l.startswith("frame=")]
    res[nome]={"rc":r.returncode,"tempo_total_s":dt,"s_por_frame":dt/30,
               "filtergraph":graph,"ultima_linha_frame":frames_line[-1] if frames_line else None,
               "erro_literal":None if r.returncode==0 else (r.stdout+r.stderr)[-800:]}
    print(nome,"rc",r.returncode,"total",round(dt,3),"s/frame",round(dt/30,4))
# frame de exemplo do combinado p/ inspecao visual
cmd=["ffmpeg","-y","-v","error"]+TESTS["combinado"][0]+["-filter_complex",TESTS["combinado"][1],
     "-map","[out]","-frames:v","1","-update","1",str(ROOT/"pngs"/"c12_combinado_frame0.png")]
r=subprocess.run(cmd,capture_output=True,text=True)
res["combinado_frame0_png_rc"]=r.returncode
(ROOT/"medicoes"/"ffmpeg_c12.json").write_text(json.dumps(res,indent=2,ensure_ascii=False))
