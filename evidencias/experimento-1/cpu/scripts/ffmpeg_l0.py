#!/usr/bin/env python3
import subprocess, time, json
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
FONT="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
colors=["0xFF0000","0x00FF00","0x0000FF","0x808080","0x000000","0xFFFFFF"]
parts=["[0:v]format=rgb24"]
for i,c in enumerate(colors):
    parts.append(f"drawbox=x={60+i*160}:y=80:w=140:h=200:color={c}:t=fill")
parts.append("drawbox=x=640:y=620:w=380:h=280:color=0xFF00FF:t=fill")  # fundo magenta xadrez
parts.append("drawbox=x=60:y=950:w=961:h=1:color=white:t=fill")        # linha 1px H
parts.append("drawbox=x=540:y=920:w=1:h=161:color=yellow:t=fill")      # linha 1px V
for i in range(16):
    bit=(0xA5C3>>(15-i))&1; x=60+i*60
    parts.append(f"drawbox=x={x}:y=1750:w=48:h=48:color={'white' if bit else 'black'}:t=fill")
    parts.append(f"drawbox=x={x}:y=1750:w=48:h=48:color=0x808080:t=2")
graph=",".join(parts)+"[base];"
graph+="[1:v]format=rgb24[grad];[base][grad]overlay=60:340:format=rgb[b1];"
# circulo + anel via geq (sem filtro nativo de circulo)
graph+=("[2:v]format=rgba,geq=r=255:g=128:b=0:"
        "a='if(lte((X-300)*(X-300)+(Y-760)*(Y-760),18496),255,0)'[circ];"
        "[b1][circ]overlay=0:0:format=rgb[b2];")
graph+=("[3:v]format=rgba,geq=r=255:g=255:b=255:"
        "a='if(between((X-300)*(X-300)+(Y-760)*(Y-760),18497,19600),255,0)'[ring];"
        "[b2][ring]overlay=0:0:format=rgb[b3];")
# xadrez alpha128 via geq
chk="if(eq(mod(floor((X-640)/20)+floor((Y-620)/20),2),0),255,0)"
graph+=(f"[4:v]format=rgba,geq=r='{chk}':g='{chk}':b='{chk}':"
        "a='if(between(X,640,1019)*between(Y,620,899),128,0)'[chk];"
        "[b3][chk]overlay=0:0:format=rgb[b4];")
(ROOT/"scripts"/"l0_texto.txt").write_text("Chove chuva, coração, açaí")
(ROOT/"scripts"/"l0_texto2.txt").write_text("ÁÉÍÓÚ âêô ãõ ç 0123456789")
graph+=(f"[b4]format=rgb24,drawtext=fontfile={FONT}:textfile={ROOT}/scripts/l0_texto.txt:"
        "fontsize=58:fontcolor=white:x=60:y=1150,"
        f"drawtext=fontfile={FONT}:textfile={ROOT}/scripts/l0_texto2.txt:"
        "fontsize=40:fontcolor=0xFFDC00:x=60:y=1280[out]")
(ROOT/"logs"/"ffmpeg_l0_filtergraph.txt").write_text(graph)
cmd=["ffmpeg","-y","-v","info",
 "-f","lavfi","-i","color=c=0x202020:s=1080x1920:r=1:d=1",
 "-f","lavfi","-i","gradients=s=960x200:r=1:d=1:c0=0x000000:c1=0xFFFFFF:x0=0:y0=0:x1=959:y1=0:n=2:speed=0",
 "-f","lavfi","-i","color=c=0xFF8000:s=1080x1920:r=1:d=1",
 "-f","lavfi","-i","color=c=white:s=1080x1920:r=1:d=1",
 "-f","lavfi","-i","color=c=white:s=1080x1920:r=1:d=1",
 "-filter_complex",graph,"-map","[out]","-frames:v","1",str(ROOT/"pngs"/"l0_ffmpeg.png")]
(ROOT/"logs"/"ffmpeg_l0_cmd.json").write_text(json.dumps(cmd,indent=2,ensure_ascii=False))
t0=time.perf_counter(); r=subprocess.run(cmd,capture_output=True,text=True); dt=time.perf_counter()-t0
(ROOT/"logs"/"ffmpeg_l0.log").write_text(r.stdout+r.stderr)
print("rc",r.returncode,"tempo_s",round(dt,3))
print((r.stdout+r.stderr)[-1500:])
(ROOT/"medicoes"/"ffmpeg_l0_tempo.json").write_text(json.dumps(
 {"tempo_total_s":dt,"rc":r.returncode,
  "nota":"color+drawbox+gradients+overlay+geq(circulo/anel/xadrez)+drawtext; linha diagonal nao desenhada (sem filtro nativo simples)"},indent=2))
