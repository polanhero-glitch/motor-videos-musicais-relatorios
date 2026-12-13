#!/usr/bin/env python3
# Frente C Exp2: animacao/repouso, mascaras/contraformas, cenas 1-2, sequencias.
# Sem rede, sem instalacao. Escreve so na pasta isolada. Pillow/NumPy/SciPy + FFmpeg existentes.
# Modelo: unidades (cluster/silaba/palavra) sobre posicoes shaped de origem (harfbuzz.json,
# 100px, 1/64px); animacao = desvio temporario (translacao/rotacao/escala/alfa) em torno de
# pivot explicito; repouso = desvio zero. Mascara por unidade renderizada via FreeType (Pillow
# RAQM) desenhando a substring do cluster na posicao absoluta shaped; composicao por maximo
# (uniao) das coberturas. Controle estatico = string inteira desenhada de uma vez.
import json, hashlib, math, os, subprocess, time, resource, unicodedata
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy import ndimage

ROOT = os.path.expanduser('~/workspace/motor-validacao/experimento-2')
FONT_PATH = '/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf'
FONT_BOLD = '/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf'
HB = json.load(open(f'{ROOT}/shaping/harfbuzz.json'))
LOG = []
def log(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); LOG.append(s)
def sha_file(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
def sha_arr(a): return hashlib.sha256(np.ascontiguousarray(a).tobytes()).hexdigest()
def rec(cid): return next(r for r in HB if r['id'] == f'{cid}|noto_sans|default|cl0')
def font(size, bold=False):
    return ImageFont.truetype(FONT_BOLD if bold else FONT_PATH, size,
                              layout_engine=ImageFont.Layout.RAQM)
COSTS = {}
def timed(name, fn, reps=5):
    ts = []
    for _ in range(reps):
        t0 = time.perf_counter(); out = fn(); ts.append(time.perf_counter()-t0)
    COSTS[name] = {'ms_medio': round(1000*sum(ts)/len(ts),3), 'ms_min': round(1000*min(ts),3), 'reps': reps}
    return out

# ---------- unidades a partir do shaping ----------
def clusters(cid):
    r = rec(cid); seen = {}; order = []
    for g in r['glyphs']:
        if g['cluster_byte'] not in seen:
            seen[g['cluster_byte']] = {'text': g['cluster_text'], 'abs_x': g['abs_x_px'],
                'advance': g['x_advance_px'], 'glyphs': [], 'byte': g['cluster_byte']}
            order.append(seen[g['cluster_byte']])
        seen[g['cluster_byte']]['glyphs'].append(g['glyph_name'])
        seen[g['cluster_byte']]['advance'] = max(seen[g['cluster_byte']]['advance'],
            g['abs_x_px'] + g['x_advance_px'] - seen[g['cluster_byte']]['abs_x'])
    return r, order

SYL = {'c00':['co','ra','ção'],'c01':['ma','nhã'],'c02':['a','ça','í'],'c09':['sau','da','de'],
       'c31':['fi','lho'],'c33':['o','fí','cio'],'c25':['A','VE','NI','DA'],
       'c15':['meu ','co','ra','ção ','não ','a','guen','ta']}
def syllable_units(cid):
    """Agrupa clusters por silaba editorial; fronteira dentro de cluster (ligadura) mantem
    o cluster inteiro na silaba onde comeca (registrado)."""
    r, cl = clusters(cid); text = ''.join(c['text'] for c in cl)
    bounds = []; acc = ''
    for s in SYL[cid][:-1]:
        acc += s; bounds.append(len(acc.encode()))
    units = []; notes = []
    for c in cl:
        idx = sum(1 for b in bounds if c['byte'] >= b)
        if any(c['byte'] < b < c['byte'] + len(c['text'].encode()) for b in bounds):
            notes.append(f"fronteira de silaba dentro do cluster '{c['text']}' (byte {c['byte']}): cluster indivisivel")
        while len(units) <= idx:
            units.append({'text':'','abs_x':None,'advance':0,'glyphs':[],'byte':None})
        u = units[idx]
        if u['abs_x'] is None: u['abs_x'] = c['abs_x']; u['byte'] = c['byte']
        u['text'] += c['text']; u['glyphs'] += c['glyphs']
        u['advance'] = c['abs_x'] + c['advance'] - u['abs_x']
    return r, [u for u in units if u['text']], notes

def word_units(cid):
    r, cl = clusters(cid); units = []; cur = None
    for c in cl:
        if cur is None or cur['text'].endswith(' '):
            cur = {'text':'','abs_x':c['abs_x'],'advance':0,'glyphs':[],'byte':c['byte']}; units.append(cur)
        cur['text'] += c['text']; cur['glyphs'] += c['glyphs']
        cur['advance'] = c['abs_x'] + c['advance'] - cur['abs_x']
    return r, units

# ---------- render com desvio ----------
def unit_mask(unit, W, H, ox, oy, fnt, scale_pos=1.0):
    img = Image.new('L', (W,H), 0); d = ImageDraw.Draw(img)
    if unit['text'].strip():
        d.text((ox + unit['abs_x']*scale_pos, oy), unit['text'], font=fnt, fill=255)
    return img

def transform_mask(mask, pivot, dx, dy, rot_deg, scale):
    if dx == 0 and dy == 0 and rot_deg == 0 and scale == 1.0:
        return mask  # identidade: sem reamostragem
    th = math.radians(rot_deg); c, s = math.cos(th), math.sin(th)
    # direto: p' = pivot + R*S*(p-pivot) + d ; Pillow AFFINE pede inversa (saida->entrada)
    a = c/scale; b = s/scale; dd = -s/scale; e = c/scale
    px, py = pivot
    # p = M (p' - pivot - d) + pivot, M=[[a,b],[dd,e]]
    tx = px - (a*(px+dx) + b*(py+dy)); ty = py - (dd*(px+dx) + e*(py+dy))
    return mask.transform(mask.size, Image.AFFINE, (a,b,tx,dd,e,ty),
                          resample=Image.BILINEAR, fillcolor=0)

def render_units(units, W, H, ox, oy, fnt, deviations, scale_pos=1.0, baseline_off=None):
    """deviations: lista (dx,dy,rot,scale,alpha) por unidade. Retorna alfa uint8 (uniao=max)."""
    asc, _ = fnt.getmetrics()
    acc = np.zeros((H,W), np.uint8); pivots = []
    for u, (dx,dy,rot,sc,al) in zip(units, deviations):
        if al <= 0: 
            pivots.append(None); continue
        m = unit_mask(u, W, H, ox, oy, fnt, scale_pos)
        pivot = (ox + (u['abs_x'] + u['advance']/2)*scale_pos, oy + asc*0.62)
        pivots.append([round(pivot[0],2), round(pivot[1],2)])
        m = transform_mask(m, pivot, dx, dy, rot, sc)
        a = np.asarray(m)
        if al < 1.0: a = (a.astype(np.float32)*al).astype(np.uint8)
        np.maximum(acc, a, out=acc)
    return acc, pivots

def ease(p): return 1-(1-p)**3
def stagger_devs(n, t, dy0=70, rot0=-14, sc0=0.65):
    devs = []
    for i in range(n):
        p = min(1.0, max(0.0, t*1.45 - i*0.09)); e = ease(p)
        devs.append((0.0, (1-e)*dy0, (1-e)*rot0, sc0+(1-sc0)*e, e))
    return devs

def control_alpha(text, W, H, ox, oy, fnt):
    img = Image.new('L', (W,H), 0); ImageDraw.Draw(img).text((ox,oy), text, font=fnt, fill=255)
    return np.asarray(img)

def to_rgb(alpha, fg=(15,15,20), bg=(250,248,242)):
    a = alpha.astype(np.float32)/255.0
    out = np.zeros((*alpha.shape,3), np.uint8)
    for i in range(3): out[:,:,i] = (bg[i]*(1-a) + fg[i]*a).astype(np.uint8)
    return Image.fromarray(out)

RESULTS = {'metodo': 'unidades sobre posicoes shaped HarfBuzz 100px; mascara FreeType/Pillow RAQM por substring de cluster/silaba na posicao absoluta; composicao uniao(max); desvio afim em torno de pivot explicito; identidade sem reamostragem',
           'fonte': 'Noto Sans Regular 100px (pranchas) / escalada declarada nas sequencias e cenas'}

# ---------- 1. Animacao/repouso: >=6 textos incl ligadura e NFD ----------
log('== 1. repouso animado vs controle ==')
TEXTS = [('c00','silaba'),('c00_nfd','cluster'),('c01','silaba'),('c02','silaba'),
         ('c09','silaba'),('c31','silaba'),('c33','silaba'),('c25','cluster'),('c15','palavra')]
# c00_nfd nao tem SYL; usa cluster. c31/c33 silaba cruza ligadura (nota registrada)
repouso = []; manifest = []
for cid, mode in TEXTS:
    if mode == 'silaba' and cid in SYL: r, units, notes = syllable_units(cid)
    elif mode == 'palavra': r, units = word_units(cid); notes = []
    else: r, units = clusters(cid); notes = []
    text = ''.join(u['text'] for u in units)
    fnt = font(100); W = int(r['total_width_px']) + 80; H = 300; ox, oy = 40, 70
    ctrl = control_alpha(text, W, H, ox, oy, fnt)
    ident = [(0,0,0,1.0,1.0)]*len(units)
    rest, pivots = render_units(units, W, H, ox, oy, fnt, ident)
    diff = np.abs(rest.astype(int)-ctrl.astype(int))
    frames = {}
    for label, t in [('entrada',0.35),('meio',0.65)]:
        a,_ = render_units(units, W, H, ox, oy, fnt, stagger_devs(len(units), t))
        frames[label] = a
    # tambem stagger por glifo/cluster quando modo != cluster
    extra = None
    if mode != 'cluster':
        _, cl = clusters(cid)
        a,_ = render_units(cl, W, H, ox, oy, fnt, stagger_devs(len(cl), 0.5))
        extra = {'unidades_cluster': len(cl), 'diff_meio_vs_controle_px': int((np.abs(a.astype(int)-ctrl.astype(int))>10).sum())}
    row = {'id': cid, 'texto': text, 'codepoints': ['U+%04X'%ord(c) for c in text],
           'modo_unidade': mode, 'unidades': [{'texto':u['text'],'abs_x_px':u['abs_x'],
             'advance_px':round(u['advance'],3),'glifos':u['glyphs'],'pivot_px':p}
             for u,p in zip(units,pivots)],
           'notas': notes,
           'repouso_final_vs_controle': {'pixels_diferentes_gt10': int((diff>10).sum()),
             'pixels_diferentes_gt0': int((diff>0).sum()), 'max_abs_diff': int(diff.max()),
             'hash_alfa_repouso': sha_arr(rest), 'hash_alfa_controle': sha_arr(ctrl),
             'identico': bool((diff==0).all())},
           'intermediarios_diferem': {k: int((np.abs(v.astype(int)-ctrl.astype(int))>10).sum())
                                      for k,v in frames.items()},
           'stagger_cluster_extra': extra}
    repouso.append(row)
    log(cid, repr(text), mode, 'unidades', len(units), 'diff>0', row['repouso_final_vs_controle']['pixels_diferentes_gt0'],
        'max', row['repouso_final_vs_controle']['max_abs_diff'], notes)
    # prancha: controle | entrada | meio | repouso final + overlay
    panels = [('controle estatico', ctrl), ('entrada t=0.35', frames['entrada']),
              ('meio t=0.65', frames['meio']), ('repouso final', rest)]
    pw, ph = W, H+34
    sheet = Image.new('RGB', (pw*2, ph*3), (255,255,255)); sd = ImageDraw.Draw(sheet)
    small = font(22)
    for i,(label,a) in enumerate(panels):
        x, y = (i%2)*pw, (i//2)*ph
        sheet.paste(to_rgb(a), (x,y+34)); sd.text((x+8,y+6), label, font=small, fill=(0,0,0))
    # overlay: repouso + baseline, caixas de unidade, pivots
    ov = to_rgb(rest).convert('RGB'); od = ImageDraw.Draw(ov); asc,_ = fnt.getmetrics()
    od.line([(0,oy+asc),(W,oy+asc)], fill=(220,0,0), width=2)
    for u,p in zip(units,pivots):
        x0 = ox+u['abs_x']; x1 = x0+u['advance']
        od.rectangle([x0,oy+10,x1,oy+asc+45], outline=(0,80,220), width=2)
        if p: od.ellipse([p[0]-6,p[1]-6,p[0]+6,p[1]+6], fill=(220,120,0))
    y = 2*ph; sheet.paste(ov, (0,y+34)); sd.text((8,y+6),'overlay unidades/pivots/baseline',font=small,fill=(0,0,0))
    sd.text((pw+8,y+6), f"{cid} {mode}: diff repouso={row['repouso_final_vs_controle']['pixels_diferentes_gt0']}px",
            font=small, fill=(0,0,0))
    path = f'{ROOT}/frames/prancha_repouso_{cid}_{mode}.png'; sheet.save(path)
    manifest.append({'file':os.path.relpath(path,ROOT),'sha256':sha_file(path),'size':sheet.size})
RESULTS['repouso'] = repouso
RESULTS['repouso_todos_identicos'] = all(r['repouso_final_vs_controle']['identico'] for r in repouso)

# custo render unidade
r15, u15 = word_units('c15')
timed('render_frase_palavras_1300x300', lambda: render_units(u15,1300,300,40,70,font(100),stagger_devs(len(u15),0.5)))
_, cl15 = clusters('c15')
timed('render_frase_clusters_1300x300', lambda: render_units(cl15,1300,300,40,70,font(100),stagger_devs(len(cl15),0.5)))

# ---------- 2. Sequencias MP4 1080x1920 30fps, determinismo 2x ----------
log('== 2. sequencias ==')
def seq_frames(mode, n_frames=60):
    """Frase PT, fonte 70px, posicoes shaped escaladas x0.7 (declarado)."""
    cid = 'c15'; scale = 0.7; fnt = font(70)
    if mode == 'silaba': r, units, _ = syllable_units(cid)
    else: r, units = clusters(cid)
    W,H = 1080,1920; ox = (W - r['total_width_px']*scale)/2; oy = 860
    out = []
    for f in range(n_frames):
        t = f/(n_frames-1) * 1.25  # entrada completa ~frame 38, resto repouso
        devs = stagger_devs(len(units), min(t,1.0), dy0=90, rot0=-10, sc0=0.7)
        if f >= 45: devs = [(0,0,0,1.0,1.0)]*len(units)
        a,_ = render_units(units, W, H, ox, oy, fnt, devs, scale_pos=scale)
        img = to_rgb(a, fg=(250,248,242), bg=(18,20,38))
        d = ImageDraw.Draw(img); d.text((40,60), f'frase PT - stagger por {mode} - frame {f:02d}',
                                        font=font(30), fill=(160,170,200))
        out.append(img)
    return out, units

def write_mp4(frames, path):
    tmp = path + '.frames'; os.makedirs(tmp, exist_ok=True)
    for i,im in enumerate(frames): im.save(f'{tmp}/f{i:03d}.png')
    cmd = ['ffmpeg','-y','-framerate','30','-i',f'{tmp}/f%03d.png','-c:v','libx264',
           '-pix_fmt','yuv420p','-crf','18','-preset','medium','-threads','1',
           '-movflags','+faststart', path]
    pr = subprocess.run(cmd, capture_output=True, text=True)
    open(f'{ROOT}/logs/ffmpeg_{os.path.basename(path)}.log','w').write(pr.stderr)
    for f in os.listdir(tmp): os.remove(f'{tmp}/{f}')
    os.rmdir(tmp)
    return pr.returncode

def framemd5(path):
    pr = subprocess.run(['ffmpeg','-i',path,'-f','framemd5','-'], capture_output=True, text=True)
    lines = [l.split(',')[-1].strip() for l in pr.stdout.splitlines() if l and not l.startswith('#')]
    return lines

seqs = []
for mode in ('silaba','glifo_cluster'):
    t0 = time.perf_counter(); frames, units = seq_frames('silaba' if mode=='silaba' else 'cluster')
    gen_s = time.perf_counter()-t0
    hashes = [hashlib.sha256(im.tobytes()).hexdigest() for im in frames]
    p1 = f'{ROOT}/sequencias/frase_stagger_{mode}.mp4'
    p2 = f'{ROOT}/sequencias/frase_stagger_{mode}_repeticao.mp4'
    rc1 = write_mp4(frames, p1)
    frames2, _ = seq_frames('silaba' if mode=='silaba' else 'cluster')
    hashes2 = [hashlib.sha256(im.tobytes()).hexdigest() for im in frames2]
    rc2 = write_mp4(frames2, p2)
    probe = json.loads(subprocess.run(['ffprobe','-v','quiet','-print_format','json',
        '-show_format','-show_streams',p1], capture_output=True, text=True).stdout)
    st = probe['streams'][0]
    fm1, fm2 = framemd5(p1), framemd5(p2)
    row = {'modo':mode,'arquivo':os.path.relpath(p1,ROOT),'repeticao':os.path.relpath(p2,ROOT),
      'resolucao':[st['width'],st['height']],'fps':st['avg_frame_rate'],'frames':len(frames),
      'duracao_s':float(probe['format']['duration']),'codec':st['codec_name'],
      'sha256':sha_file(p1),'sha256_repeticao':sha_file(p2),
      'arquivos_identicos': sha_file(p1)==sha_file(p2),
      'hashes_frames_fonte_identicos_2x': hashes==hashes2,
      'framemd5_decodificados_identicos_2x': fm1==fm2,'n_framemd5':len(fm1),
      'hash_frame_repouso_fonte': hashes[-1],
      'tempo_geracao_frames_s':round(gen_s,2),'ms_por_frame_1080x1920':round(1000*gen_s/len(frames),1),
      'unidades':[u['text'] for u in units],'ffmpeg_rc':[rc1,rc2]}
    seqs.append(row); log(mode, row['sha256'][:12], 'identico', row['arquivos_identicos'],
                          'frames2x', hashes==hashes2, 'ms/frame', row['ms_por_frame_1080x1920'])
RESULTS['sequencias'] = seqs

# ---------- 3. Mascaras/contraformas/transformacoes/preenchimento ----------
log('== 3. mascaras ==')
def holes_components(alpha, thresh=128):
    fg = alpha > thresh
    lab_bg, n_bg = ndimage.label(~fg)
    border = set(np.unique(np.concatenate([lab_bg[0,:],lab_bg[-1,:],lab_bg[:,0],lab_bg[:,-1]])))
    holes = [i for i in range(1,n_bg+1) if i not in border]
    hole_areas = sorted(int((lab_bg==i).sum()) for i in holes)
    _, n_fg = ndimage.label(fg)
    return {'furos':len(holes),'areas_furos_px':hole_areas,'componentes_fg':int(n_fg),
            'area_mascara_px':round(float(alpha.sum()/255),1)}

def word_alpha(text, size=220, pad=90):
    fnt = font(size); w = int(fnt.getlength(text)) + 2*pad; h = size + 2*pad
    img = Image.new('L',(w,h),0); ImageDraw.Draw(img).text((pad,pad//2),text,font=fnt,fill=255)
    return np.asarray(img), img

mask_rows = []
for ch in ['a','e','o','ç','ã','s']:
    a,_ = word_alpha(ch); hc = holes_components(a)
    mask_rows.append({'texto':ch,'tipo':'letra',**hc}); log('letra',ch,hc)
for w in ['coração','saudade','açaí','ofício']:
    a,_ = word_alpha(w); hc = holes_components(a)
    mask_rows.append({'texto':w,'tipo':'palavra',**hc}); log('palavra',w,hc)
RESULTS['contraformas_repouso'] = mask_rows
RESULTS['regra_preenchimento'] = ('mascara alfa de cobertura FreeType (antialiasing); furos contados '
  'sobre binarizacao alfa>128 por componentes do fundo que nao tocam a borda (scipy.ndimage.label, '
  'conectividade 4). Contornos TrueType usam regra nonzero; a cobertura rasterizada ja a aplica.')

base_text = 'coração'; base_a, base_img = word_alpha(base_text)
base_hc = holes_components(base_a)
def persp_coeffs(src, dst):
    m = []
    for (x,y),(u,v) in zip(src,dst):
        m.append([x,y,1,0,0,0,-u*x,-u*y]); m.append([0,0,0,x,y,1,-v*x,-v*y])
    return np.linalg.solve(np.array(m,float), np.array(dst,float).reshape(8))

def displacement(alpha, amp, period=180.0):
    yy, xx = np.mgrid[0:alpha.shape[0],0:alpha.shape[1]].astype(np.float32)
    sx = xx + amp*np.sin(2*np.pi*yy/period); sy = yy + amp*0.6*np.sin(2*np.pi*xx/period)
    return ndimage.map_coordinates(alpha.astype(np.float32), [sy,sx], order=1, mode='constant').clip(0,255).astype(np.uint8)

Wm,Hm = base_img.size
transforms = {}
transforms['escala_0.5'] = np.asarray(base_img.resize((Wm//2,Hm//2), Image.BILINEAR))
transforms['escala_2.0'] = np.asarray(base_img.resize((Wm*2,Hm*2), Image.BILINEAR))
transforms['rotacao_15'] = np.asarray(base_img.rotate(15, resample=Image.BILINEAR, expand=False, fillcolor=0))
transforms['rotacao_45'] = np.asarray(base_img.rotate(45, resample=Image.BILINEAR, expand=True, fillcolor=0))
src = [(0,0),(Wm,0),(Wm,Hm),(0,Hm)]; dst = [(90,40),(Wm-30,110),(Wm-120,Hm-30),(20,Hm-90)]
# Pillow PERSPECTIVE: coeficientes mapeiam saida->entrada; resolvemos dst->src
coef = persp_coeffs(dst, src)
transforms['perspectiva'] = np.asarray(base_img.transform((Wm,Hm), Image.PERSPECTIVE, coef,
                                       resample=Image.BILINEAR, fillcolor=0))
transforms['skew_0.35'] = np.asarray(base_img.transform((Wm,Hm), Image.AFFINE, (1,-0.35,60,0,1,0),
                                     resample=Image.BILINEAR, fillcolor=0))
transforms['displacement_amp6'] = displacement(base_a, 6)
transforms['displacement_amp14'] = displacement(base_a, 14)
transforms['elastico_amp22_escalaY0.62'] = displacement(
    np.asarray(base_img.resize((Wm,int(Hm*0.62)), Image.BILINEAR)), 22)
trows = []
for name,a in transforms.items():
    hc = holes_components(a)
    trows.append({'transformacao':name,'area_antes':base_hc['area_mascara_px'],
      'area_depois':hc['area_mascara_px'],'furos_antes':base_hc['furos'],'furos_depois':hc['furos'],
      'furos_preservados': hc['furos']==base_hc['furos'],'areas_furos_px':hc['areas_furos_px'],
      'componentes_fg':hc['componentes_fg']})
    log(name, trows[-1])
RESULTS['mascara_transformacoes_coracao'] = trows
timed('displacement_1000x400', lambda: displacement(base_a,10))
timed('perspectiva_1000x400', lambda: base_img.transform((Wm,Hm),Image.PERSPECTIVE,coef,resample=Image.BILINEAR))

# preenchimento textura (asset sintetico declarado) e video/frame (frames sinteticos declarados)
rng = np.random.default_rng(42)
yy,xx = np.mgrid[0:Hm,0:Wm]
tex = np.zeros((Hm,Wm,3),np.uint8)
tex[:,:,0] = (120+110*np.sin(xx/47.0)).clip(0,255); tex[:,:,1] = (90+100*np.cos(yy/39.0)).clip(0,255)
tex[:,:,2] = (160+80*np.sin((xx+yy)/61.0)).clip(0,255)
tex = (tex.astype(np.float32)*0.82 + rng.normal(0,14,(Hm,Wm,1))).clip(0,255).astype(np.uint8)
Image.fromarray(tex).save(f'{ROOT}/mascaras/textura_sintetica_declarada.png')
def fill_with(alpha, rgb):
    a = (alpha.astype(np.float32)/255)[...,None]
    bg = np.full_like(rgb, 245)
    return Image.fromarray((rgb*a + bg*(1-a)).astype(np.uint8))
video_fills = []
for k in range(3):
    fr = np.zeros((Hm,Wm,3),np.uint8)
    fr[:,:,0] = ((xx + k*140) % 256); fr[:,:,1] = ((yy*2 + k*60) % 256); fr[:,:,2] = 200-k*60
    fr[:26,:] = (255,255,255); fr[:26,:40*(k+1)] = (0,0,0)  # marca de frame: barra = k+1
    img = fill_with(base_a, fr); img.save(f'{ROOT}/mascaras/preenchimento_video_frame{k}.png')
    # verificacao frame exato: reamostra a marca fora da mascara? marca esta no asset; confere cor media dentro da mascara
    m = base_a>128
    video_fills.append({'frame_pedido':k,'marca_barras':k+1,
        'cor_media_dentro_mascara':[round(float(fr[:,:,i][m].mean()),1) for i in range(3)]})
RESULTS['preenchimento'] = {'textura':'sintetica gerada por codigo (gradiente+ruido seed42), asset de teste declarado',
  'video':'frames sinteticos declarados com marca de indice; frame exibido = frame pedido por construcao e cor media registrada',
  'video_frames':video_fills}
fill_with(base_a, tex).save(f'{ROOT}/mascaras/preenchimento_textura_coracao.png')

# prancha mascaras
panels = [('mascara alfa', to_rgb(base_a)), ('textura na letra', fill_with(base_a,tex)),
          ('video frame 1 na letra', Image.open(f'{ROOT}/mascaras/preenchimento_video_frame1.png'))]
for name in ['escala_0.5','rotacao_15','perspectiva','displacement_amp6','displacement_amp14','elastico_amp22_escalaY0.62']:
    a = transforms[name]
    im = to_rgb(a); im.thumbnail((Wm,Hm))
    canvas = Image.new('RGB',(Wm,Hm),(255,255,255)); canvas.paste(im,((Wm-im.width)//2,(Hm-im.height)//2))
    panels.append((name, canvas))
cols = 3; rows_n = math.ceil(len(panels)/cols)
sheet = Image.new('RGB',(cols*Wm//2, rows_n*(Hm//2+30)),(255,255,255)); sd = ImageDraw.Draw(sheet)
for i,(label,im) in enumerate(panels):
    im2 = im.resize((Wm//2,Hm//2), Image.BILINEAR)
    x,y = (i%cols)*Wm//2, (i//cols)*(Hm//2+30)
    sheet.paste(im2,(x,y+30)); sd.text((x+8,y+6),label,font=font(24),fill=(0,0,0))
p = f'{ROOT}/mascaras/prancha_mascaras_coracao.png'; sheet.save(p)
manifest.append({'file':os.path.relpath(p,ROOT),'sha256':sha_file(p),'size':sheet.size})
# ampliacao de borda (legibilidade/antialiasing) 4x nearest do 'a'
a_img = word_alpha('a')[1]; crop = a_img.crop((60,60,320,330)).resize((1040,1080), Image.NEAREST)
p = f'{ROOT}/mascaras/ampliacao_borda_a_4x_nearest.png'; to_rgb(np.asarray(crop)).save(p)
manifest.append({'file':os.path.relpath(p,ROOT),'sha256':sha_file(p),'size':crop.size})

# ---------- 4. Perspectiva/profundidade/sombra/texto atras de objeto (E9-E11 escopo) ----------
log('== 4. profundidade/oclusao ==')
W,H = 1080,1920
img = Image.new('RGB',(W,H),(24,26,44)); d = ImageDraw.Draw(img)
# parede de texto em perspectiva (palavra) + sombra
wa, wimg = word_alpha('saudade', size=200, pad=60)
shadow = Image.new('RGBA',(W,H),(0,0,0,0))
sh = Image.new('L', wimg.size, 0); sh.paste(wimg,(0,0))
sh = sh.filter(ImageFilter.GaussianBlur(10))
shadow.paste(Image.new('RGB',wimg.size,(0,0,0)), (90,760), sh.point(lambda v:int(v*0.55)))
img.paste(shadow,(0,0),shadow)
src=[(0,0),(wimg.width,0),(wimg.width,wimg.height),(0,wimg.height)]
dst=[(60,0),(wimg.width-160,70),(wimg.width-230,wimg.height-40),(0,wimg.height-110)]
coef2 = persp_coeffs(dst,src)
warp = wimg.transform(wimg.size, Image.PERSPECTIVE, coef2, resample=Image.BILINEAR, fillcolor=0)
img.paste(Image.new('RGB',wimg.size,(245,240,225)), (60,700), warp)
d.text((60,620),'perspectiva de palavra + sombra',font=font(34),fill=(170,180,210))
# texto atras de objeto: frase, depois barra opaca por cima (oclusao)
d.text((60,1150),'texto atras de objeto',font=font(34),fill=(170,180,210))
fnt = font(110); d.text((60,1230),'meu coração',font=fnt,fill=(245,240,225))
d.rounded_rectangle([330,1210,760,1400], radius=36, fill=(214,90,60))
d.text((380,1280),'OBJETO',font=font(56,True),fill=(255,255,255))
# profundidade simples: 3 copias escala/alfa
for i,(sc,al,y) in enumerate([(0.55,90,1520),(0.8,160,1600),(1.15,255,1700)]):
    f2 = font(int(90*sc)); d.text((60,y),'profundidade',font=f2,fill=tuple(int(245*al/255) for _ in range(3)))
p = f'{ROOT}/mascaras/prancha_perspectiva_oclusao_sombra.png'; img.save(p)
manifest.append({'file':os.path.relpath(p,ROOT),'sha256':sha_file(p),'size':img.size})
RESULTS['profundidade_oclusao'] = {'arquivo':os.path.relpath(p,ROOT),
  'escopo':'E9/E10: perspectiva de palavra, sombra desfocada, oclusao por objeto opaco, profundidade por escala/alfa. E11 (fonte display/manuscrita): NAO executado - nenhuma fonte display licenciada no ambiente; nao inventado.'}

# ---------- 5. Cenas-padrao 1 e 2 ----------
log('== 5. cenas ==')
# Cena 1: tipografia complexa 1080x1920
img = Image.new('RGB',(W,H),(16,18,34)); d = ImageDraw.Draw(img)
d.text((60,70),'CENA-PADRAO 1 - tipografia complexa',font=font(36,True),fill=(150,165,205))
lines = [('meu coração',128,True,(250,246,235)),('não aguenta',128,True,(250,246,235)),
         ('filho · ofício · aflição',72,False,(255,214,140)),
         ('AVENIDA  Tom  Valsa',72,False,(170,220,255)),
         (unicodedata.normalize('NFD','coração')+'  (NFD)',72,False,(190,255,200)),
         ('pãozinho · história · açaí',72,False,(250,246,235)),
         ('a e o ç ã',110,False,(255,170,170)),
         ('ÁÉÎÕÜ ÇÃÕ',72,False,(250,246,235))]
y = 190
for txt,sz,bold,col in lines:
    d.text((60,y),txt,font=font(sz,bold),fill=col); y += int(sz*1.55)
d.text((60,y+20),'ligaduras fi/ffi; kerning AV/To/Va; NFD solidario',
       font=font(30),fill=(150,165,205))
d.text((60,y+70),'contraformas a/e/o/ç/ã; repouso=controle diff 0',
       font=font(30),fill=(150,165,205))
p1 = f'{ROOT}/cenas/cena1_tipografia_complexa_1080x1920.png'; img.save(p1)
manifest.append({'file':os.path.relpath(p1,ROOT),'sha256':sha_file(p1),'size':img.size})

# Cena 2: musical, onset simulado declarado, stagger palavra+silaba tonica, envelope sintetico
ONSETS = {'meu':0.0,'coração':0.45,'não':1.05,'aguenta':1.5}  # dado declarado, nao sincronia real
def cena2_frame(t):
    img = Image.new('RGB',(W,H),(18,20,38)); d = ImageDraw.Draw(img)
    d.text((60,70),'CENA-PADRAO 2 - tipografia musical (onset simulado declarado)',
           font=font(32,True),fill=(150,165,205))
    d.text((60,120),f't={t:.2f}s  onsets={ONSETS}',font=font(28),fill=(120,135,170))
    r, units = word_units('c15'); scale=0.78; fnt=font(78)
    ox=(W-r['total_width_px']*scale)/2; oy=820
    devs=[]
    for u in units:
        onset = ONSETS[u['text'].strip()]; p=min(1,max(0,(t-onset)/0.35)); e=ease(p)
        # envelope sintetico: pulso de escala na tonica apos onset
        env = 1 + 0.10*math.exp(-max(0,t-onset-0.35)*4)*math.sin(max(0,t-onset-0.35)*18) if t>onset+0.35 else 1
        devs.append((0,(1-e)*80,(1-e)*-8,(0.7+0.3*e)*env,e))
    a,_ = render_units(units,W,H,ox,oy,fnt,devs,scale_pos=scale)
    base = to_rgb(a,fg=(250,246,235),bg=(18,20,38))
    img.paste(base,(0,0))
    d = ImageDraw.Draw(img)
    d.text((60,70),'CENA-PADRAO 2 - tipografia musical (onset simulado declarado)',
           font=font(32,True),fill=(150,165,205))
    d.text((60,120),f't={t:.2f}s onsets declarados (dado, nao audio)',font=font(28),fill=(120,135,170))
    # destaque silaba tonica 'ção' quando assentada
    if t > 0.85:
        _, syl, _ = syllable_units('c15'); u = syl[3]
        x0 = ox+u['abs_x']*scale; x1 = x0+u['advance']*scale
        d.line([(x0,oy+150),(x1,oy+150)],fill=(255,190,80),width=8)
        d.text((x0,oy+175),'tonica',font=font(30),fill=(255,190,80))
    return img
cena2_stills=[]
for t in (0.2,0.75,1.7,2.6):
    p=f'{ROOT}/cenas/cena2_t{t:.2f}.png'; cena2_frame(t).save(p)
    manifest.append({'file':os.path.relpath(p,ROOT),'sha256':sha_file(p),'size':(W,H)})
    cena2_stills.append(os.path.relpath(p,ROOT))
frames=[cena2_frame(f/30) for f in range(90)]
pc=f'{ROOT}/sequencias/cena2_musical_onset_simulado.mp4'; rc=write_mp4(frames,pc)
probe=json.loads(subprocess.run(['ffprobe','-v','quiet','-print_format','json','-show_format','-show_streams',pc],
                 capture_output=True,text=True).stdout); st=probe['streams'][0]
RESULTS['cenas']={
 'cena1':{'arquivo':os.path.relpath(p1,ROOT),'sha256':sha_file(p1),'resolucao':[W,H],
   'comprova':'acentos PT, ligaduras, kerning, NFD, contraformas e cobertura maiuscula coexistem em 1080x1920 num unico caminho (HarfBuzz+FreeType via Pillow RAQM)',
   'defeitos':'composicao estatica de linhas (sem quebra automatica provada aqui); fonte unica Noto Sans; sem fonte variavel/display (E6/E11 pendentes de outra frente/licenca)'},
 'cena2':{'stills':cena2_stills,'sequencia':os.path.relpath(pc,ROOT),'sha256':sha_file(pc),
   'resolucao':[st['width'],st['height']],'fps':st['avg_frame_rate'],'frames':90,'ffmpeg_rc':rc,
   'onsets_simulados_declarados':ONSETS,'envelope':'sintetico declarado (pulso de escala pos-onset)',
   'comprova':'layout shaped sustenta entrada palavra a palavra com stagger, destaque de tonica e repouso final sem empurrar palavras assentadas (posicoes de origem fixas)',
   'defeitos':'onset/envelope sao dado simulado, nao sincronia musical real (frente de sincronia); pulso de escala pode invadir vizinha se amplitude crescer - aqui 10% sem colisao visivel'}}
log('cena2 mp4', RESULTS['cenas']['cena2']['sha256'][:12], st['width'], st['height'])

# ---------- 6/7 custo, legibilidade, manifest ----------
RESULTS['custos']={'operacoes':COSTS,
  'sequencias_ms_por_frame':{s['modo']:s['ms_por_frame_1080x1920'] for s in seqs},
  'maxrss_kb':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
  'resolucoes':'pranchas 100px fonte; sequencias/cenas 1080x1920 30fps',
  'nota':'medicao nesta VM (CPU compartilhada), sem limiar de aprovacao; Pillow por unidade re-renderiza substring a cada frame (sem cache de tile) - custo e do harness, nao teto do motor'}
RESULTS['legibilidade_qualitativa']=('pranchas em tamanho final 1080x1920 (cenas/sequencias) e ampliacao '
  'de borda 4x nearest; repouso identico ao controle; sem alegacao de aprovacao formal L3 (limiar nao definido)')
# manifest completo da frente C (frames/ + mascaras/ + cenas/)
all_files=[]
for sub in ('frames','mascaras','cenas','sequencias'):
    for f in sorted(os.listdir(f'{ROOT}/{sub}')):
        if f.startswith(('prancha_','cena','frase_','preenchimento','textura','ampliacao')):
            p=f'{ROOT}/{sub}/{f}'; all_files.append({'file':f'{sub}/{f}','sha256':sha_file(p),'bytes':os.path.getsize(p)})
json.dump(all_files, open(f'{ROOT}/frames/manifest_frente_c.json','w'), ensure_ascii=False, indent=1)
json.dump(RESULTS, open(f'{ROOT}/dados/frente_c_resultados.json','w'), ensure_ascii=False, indent=1)
log('arquivos manifest', len(all_files), 'repouso todos identicos', RESULTS['repouso_todos_identicos'])
open(f'{ROOT}/logs/frente_c.log','w').write('\n'.join(LOG)+'\n')
print(json.dumps({'repouso_identicos':RESULTS['repouso_todos_identicos'],
  'seqs':[(s['modo'],s['arquivos_identicos'],s['ms_por_frame_1080x1920']) for s in seqs],
  'furos_base':base_hc,'custos':COSTS},ensure_ascii=False,indent=1))
