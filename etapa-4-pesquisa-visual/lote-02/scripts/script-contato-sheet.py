#!/usr/bin/env python3
"""Contato sheet rotulada. Uso: script-contato-sheet.py video inicio_s duracao_s fps_tile cols saida.jpg
Extrai tiles via ffmpeg (fps_tile por segundo) e monta grade com timestamp de cada tile."""
import subprocess, sys, os, glob, tempfile
from PIL import Image, ImageDraw
video, start, dur, fps, cols, out = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
tw = 192
with tempfile.TemporaryDirectory() as td:
    subprocess.run(['ffmpeg','-v','error','-ss',str(start),'-i',video,'-t',str(dur),
        '-vf',f'fps={fps},scale={tw}:-2', os.path.join(td,'t%05d.jpg')], check=True)
    files = sorted(glob.glob(os.path.join(td,'*.jpg')))
    tiles = [Image.open(f).convert('RGB') for f in files]
    th = tiles[0].height; rows = (len(tiles)+cols-1)//cols
    sheet = Image.new('RGB',(cols*tw, rows*(th+16)),(20,20,20)); d = ImageDraw.Draw(sheet)
    for i,t in enumerate(tiles):
        x,y = (i%cols)*tw, (i//cols)*(th+16)
        sheet.paste(t,(x,y+16)); d.text((x+3,y+3), f"{start+i/fps:.1f}s", fill=(255,255,120))
    sheet.save(out, quality=82)
    print(out, sheet.size, len(tiles),'tiles')
