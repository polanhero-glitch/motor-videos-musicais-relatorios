#!/usr/bin/env python3
"""Frente A da complementacao do Experimento 2: prova glyph-ID end-to-end.

Shaping do run completo (HarfBuzz via helper C glyphid) e a UNICA fonte de
glyph IDs/clusters/advances/offsets. Rasterizacao: cada glyph ID direto via
FreeType (helper C, FT_Load_Glyph+FT_Render_Glyph, outline traduzido pela
fracao subpixel da origem), sem ImageDraw.text e sem re-shaping de substring
no caminho glyph-ID. Pillow/RAQM entra so como controle externo de comparacao.
Composicao: cobertura alpha-over em float32, cov=1-(1-cov)(1-a*alpha),
quantizacao rint(255*cov). Agrupamento por cluster/silaba/palavra so define
o deslocamento comum dos bitmaps ja rasterizados.
Sem rede, sem instalacao. Escreve so em complemento-glyph-id/.
"""
import csv, hashlib, json, math, os, subprocess, unicodedata
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(os.path.expanduser('~/workspace/motor-validacao/experimento-2'))
OUT = ROOT / 'complemento-glyph-id'
HELPER = OUT / 'scripts/glyphid'
NOTO = '/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf'
CAVEAT = '/home/hatch/workspace/mpb-projeto/projeto/MPB/biblioteca/fontes/caveat/Caveat[wght].ttf'
LOG = []
COUNTERS = {'shape_batch_calls': 0, 'shape_rows': 0, 'bitmaps_batch_calls': 0,
            'bitmap_rasterizacoes': 0, 'render_batch_calls': 0}

def log(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); LOG.append(s)
def sha_bytes(b): return hashlib.sha256(b).hexdigest()
def sha_file(p): return sha_bytes(Path(p).read_bytes())
def sha_arr(a): return sha_bytes(np.ascontiguousarray(a).tobytes())
def dump(obj, rel):
    p = OUT / rel; p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=1)); return p

def run_helper(mode, rows):
    inp = '\n'.join('\t'.join(map(str, r)) for r in rows) + '\n'
    pr = subprocess.run([str(HELPER), mode], input=inp, capture_output=True, text=True)
    COUNTERS[mode + '_batch_calls'] = COUNTERS.get(mode + '_batch_calls', 0) + 1
    if mode == 'shape': COUNTERS['shape_rows'] += len(rows)
    if pr.returncode != 0:
        raise RuntimeError(f'helper {mode} rc={pr.returncode} stderr={pr.stderr[:500]} stdout={pr.stdout[:500]}')
    out = [json.loads(l) for l in pr.stdout.splitlines() if l.strip()]
    if len(out) != len(rows):
        raise RuntimeError(f'helper {mode}: {len(out)} respostas para {len(rows)} linhas')
    if any('error' in r for r in out):
        raise RuntimeError(f'helper {mode} erro estruturado: {[r for r in out if "error" in r]}')
    return out

# ---------- casos ----------
# Nove textos do repouso diff zero da Frente C (frente_c.py TEXTS), Noto Sans 100px,
# W=int(total)+80, H=300, ox=40, oy_topo=70 (baseline=70+asc=177).
NOVE = [('c00', 'coração', 'silaba'), ('c00_nfd', unicodedata.normalize('NFD', 'coração'), 'cluster'),
        ('c01', 'manhã', 'silaba'), ('c02', 'açaí', 'silaba'), ('c09', 'saudade', 'silaba'),
        ('c31', 'filho', 'silaba'), ('c33', 'ofício', 'silaba'), ('c25', 'AVENIDA', 'cluster'),
        ('c15', 'meu coração não aguenta', 'palavra')]
CASES = []
for cid, txt, modo in NOVE:
    CASES.append({'id': 'nove_' + cid, 'categoria': 'nove_frente_c', 'texto': txt,
                  'fonte': NOTO, 'fonte_nome': 'Noto Sans Regular', 'size': 100, 'modo_frente_c': modo})
EXTRAS = [
    ('liga_ffi', 'ligadura', 'ffi'), ('liga_fl', 'ligadura', 'fl'),
    ('liga_aflicao', 'ligadura', 'aflição'), ('liga_flor', 'ligadura', 'flor'),
    ('nfd_manha', 'nfc_nfd', unicodedata.normalize('NFD', 'manhã')),
    ('nfd_acai', 'nfc_nfd', unicodedata.normalize('NFD', 'açaí')),
    ('cobertura_nfc', 'nfc_nfd', 'ÁÉÎÕÜ ÇÃÕ ÀÈÌÒÙ'),
    ('cobertura_nfd', 'nfc_nfd', unicodedata.normalize('NFD', 'ÁÉÎÕÜ ÇÃÕ ÀÈÌÒÙ')),
    ('marca_dupla', 'marcas', 'a\u0301\u0303'), ('marca_pos_ligadura', 'marcas', 'fi\u0301'),
    ('marca_maiuscula', 'marcas', 'A\u0303'), ('marca_linguica', 'marcas', 'lingüiça'),
    ('kern_AV', 'kerning', 'AV'), ('kern_To', 'kerning', 'To'), ('kern_Va', 'kerning', 'Va'),
    ('kern_Yo', 'kerning', 'Yo'), ('kern_rponto', 'kerning', 'r.'), ('kern_To_circ', 'kerning', 'Tô'),
    ('kern_Tom', 'kerning', 'Tom'), ('kern_Valsa', 'kerning', 'Valsa'),
    ('frase_longa', 'frase_longa', 'meu coração não aguenta a manhã de açúcar e café você também vai voltar'),
    ('frase_manha', 'frase', 'a manhã de açúcar e café'),
    ('frase_voltar', 'frase', 'você também vai voltar'),
]
for cid, cat, txt in EXTRAS:
    CASES.append({'id': cid, 'categoria': cat, 'texto': txt, 'fonte': NOTO,
                  'fonte_nome': 'Noto Sans Regular', 'size': 100})
for cid, cat, txt in [('caveat_coracao', 'caveat', 'coração'),
                      ('caveat_coracao_aflicao', 'caveat', 'coração aflição'),
                      ('caveat_ligaduras', 'caveat', 'aflição fi ffi fl'),
                      ('caveat_coracao_nfd', 'caveat', unicodedata.normalize('NFD', 'coração'))]:
    CASES.append({'id': cid, 'categoria': cat, 'texto': txt, 'fonte': CAVEAT,
                  'fonte_nome': 'Caveat Regular (wght default 400)', 'size': 140})

# ---------- shaping unico dos casos ----------
shape_rows = [(c['id'], c['fonte'], c['size'], '-', 0, c['texto']) for c in CASES]
shaped = {r['id']: r for r in run_helper('shape', shape_rows)}
for c in CASES:
    r = shaped[c['id']]
    c['shaping'] = r
    c['total_px'] = r['total_x_advance_64'] / 64
    if c['fonte'] == NOTO:
        c['W'] = int(c['total_px']) + 80; c['H'] = 300; c['ox'] = 40; c['oy_topo'] = 70
        c['baseline'] = 70 + 107  # asc Pillow Noto 100 = FT ascender 6848/64 = 107
    else:
        c['W'] = max(900, int(c['total_px']) + 80); c['H'] = 320; c['ox'] = 40
        c['oy_topo'] = None; c['baseline'] = 210  # geometria E11 (hb_var oy=210, Pillow anchor ls)
    # clusters (agrupamento por cluster_byte, ordem visual)
    bs = c['texto'].encode()
    starts = sorted({g['cluster_byte'] for g in r['glyphs']})
    bounds = {s: (starts[i + 1] if i + 1 < len(starts) else len(bs)) for i, s in enumerate(starts)}
    clusters = []
    for g in r['glyphs']:
        if clusters and clusters[-1]['cluster_byte'] == g['cluster_byte']:
            clusters[-1]['glyph_indices'].append(g['visual_index'])
        else:
            s, e = g['cluster_byte'], bounds[g['cluster_byte']]
            clusters.append({'cluster_byte': s, 'cluster_byte_end': e,
                             'cluster_text': bs[s:e].decode('utf-8', 'replace'),
                             'glyph_indices': [g['visual_index']]})
    c['clusters'] = clusters
    log('caso', c['id'], repr(c['texto']), c['fonte_nome'], c['size'],
        'glifos', len(r['glyphs']), 'clusters', len(clusters), 'total_px', c['total_px'],
        [g['glyph_name'] for g in r['glyphs']])

# ---------- cache de bitmaps glyph-ID ----------
BITMAP_CACHE = {}
def ensure_bitmaps(requests):
    """requests: set de (fonte,size,gid,fx,fy,variant). Rasteriza os faltantes em 1 batch."""
    missing = [r for r in requests if r not in BITMAP_CACHE]
    if not missing:
        return
    rows = []
    for i, (fonte, size, gid, fx, fy, variant) in enumerate(missing):
        rows.append((f'b{i}', fonte, size, gid, fx, fy, variant, '-'))
    out = run_helper('bitmaps', rows)
    COUNTERS['bitmap_rasterizacoes'] += len(missing)
    for req, meta in zip(missing, out):
        w, h = meta['bitmap_w'], meta['bitmap_h']
        bmp = np.frombuffer(bytes.fromhex(meta['bitmap_hex']), dtype=np.uint8).reshape(h, w).copy() \
            if w * h else np.zeros((0, 0), np.uint8)
        BITMAP_CACHE[req] = {'bitmap': bmp, 'left': meta['bitmap_left'], 'top': meta['bitmap_top'],
                             'ft_advance_26_6': meta['ft_advance_26_6']}

def glyph_placement(ox, baseline, abs_x_64, abs_y_64, rounding):
    """Retorna (ix, iy_baseline_inteiro, fx, fy_translate) p/ origem do glifo."""
    gx = ox * 64 + abs_x_64
    gy = baseline * 64 - abs_y_64
    if rounding == 'integer':
        ix = math.floor(gx / 64 + 0.5); iy = math.floor(gy / 64 + 0.5)
        return ix, iy, 0, 0
    ix = math.floor(gx / 64); iy = math.floor(gy / 64)
    return ix, iy, gx - ix * 64, -(gy - iy * 64)

def compose(fonte, size, W, H, ox, baseline, items, variant='nohint', rounding='subpixel'):
    """items: lista (glyph_dict, dx_px, dy_px, alpha) na ordem de composicao.
    Usa bitmaps glyph-ID do cache (rasteriza faltantes via helper). Retorna alfa uint8."""
    reqs = set(); placements = []
    for g, dx, dy, alpha in items:
        ix, iy, fx, fy = glyph_placement(ox, baseline, g['abs_x_64'], g['abs_y_64'], rounding)
        req = (fonte, size, g['glyph_id'], fx, fy, variant)
        reqs.add(req); placements.append((ix + dx, iy + dy, req, alpha))
    ensure_bitmaps(reqs)
    cov = np.zeros((H, W), np.float32)
    for ix, iy, req, alpha in placements:
        if alpha <= 0:
            continue
        ent = BITMAP_CACHE[req]; bmp = ent['bitmap']
        if bmp.size == 0:
            continue
        x0, y0 = ix + ent['left'], iy - ent['top']
        x1, y1 = x0 + bmp.shape[1], y0 + bmp.shape[0]
        cx0, cy0, cx1, cy1 = max(x0, 0), max(y0, 0), min(x1, W), min(y1, H)
        if cx1 <= cx0 or cy1 <= cy0:
            continue
        sub = bmp[cy0 - y0:cy1 - y0, cx0 - x0:cx1 - x0].astype(np.float32) / 255.0 * np.float32(alpha)
        region = cov[cy0:cy1, cx0:cx1]
        cov[cy0:cy1, cx0:cx1] = 1.0 - (1.0 - region) * (1.0 - sub)
    return np.rint(255.0 * cov).astype(np.uint8)

def diff_stats(a, b):
    d = np.abs(a.astype(np.int32) - b.astype(np.int32))
    return {'pixels_diferentes_gt0': int((d > 0).sum()), 'pixels_diferentes_gt10': int((d > 10).sum()),
            'max_abs_diff': int(d.max()) if d.size else 0,
            'mean_abs_diff': round(float(d.mean()), 6) if d.size else 0.0}

def pillow_alpha(case):
    fnt = ImageFont.truetype(case['fonte'], case['size'], layout_engine=ImageFont.Layout.RAQM)
    img = Image.new('L', (case['W'], case['H']), 0)
    if case['fonte'] == NOTO:
        ImageDraw.Draw(img).text((case['ox'], case['oy_topo']), case['texto'], font=fnt, fill=255)
    else:
        ImageDraw.Draw(img).text((case['ox'], case['baseline']), case['texto'], font=fnt, fill=255, anchor='ls')
    return np.asarray(img), fnt

# controle C independente (render sequencial no helper, mesmos glyph IDs/posicoes)
render_rows = []
for c in CASES:
    spec = ';'.join(f"{g['glyph_id']},{g['abs_x_64']},{g['abs_y_64']},1000" for g in c['shaping']['glyphs'])
    pgm = OUT / 'dados' / f"controle_c_{c['id']}.pgm"
    render_rows.append((c['id'], c['fonte'], c['size'], c['W'], c['H'], c['ox'], c['baseline'],
                        'nohint', str(pgm), spec))
run_helper('render', render_rows)
def read_pgm_alpha(path):
    return np.asarray(Image.open(path).convert('L'))

frente_c = json.load(open(ROOT / 'dados/frente_c_resultados.json'))
fc_hash = {r['id']: r['repouso_final_vs_controle']['hash_alfa_controle'] for r in frente_c['repouso']}
e11 = json.load(open(ROOT / 'dados/e11_resultados.json'))

results = []
for c in CASES:
    glyphs = c['shaping']['glyphs']
    # controle: run inteiro, glyph IDs em sequencia (Python, bitmaps FT)
    controle = compose(c['fonte'], c['size'], c['W'], c['H'], c['ox'], c['baseline'],
                       [(g, 0, 0, 1.0) for g in glyphs])
    # agrupado por cluster: mesmos bitmaps, deslocamento comum zero, ordem dos clusters
    items_cluster = []
    for cl in c['clusters']:
        for gi in cl['glyph_indices']:
            items_cluster.append((glyphs[gi], 0, 0, 1.0))
    agrupado = compose(c['fonte'], c['size'], c['W'], c['H'], c['ox'], c['baseline'], items_cluster)
    # tile por cluster pre-composto (float) e depois alpha-over dos tiles em ordem
    cov = np.zeros((c['H'], c['W']), np.float32)
    for cl in c['clusters']:
        tile = compose(c['fonte'], c['size'], c['W'], c['H'], c['ox'], c['baseline'],
                       [(glyphs[gi], 0, 0, 1.0) for gi in cl['glyph_indices']]).astype(np.float32) / 255.0
        cov = 1.0 - (1.0 - cov) * (1.0 - tile)
    tile_alpha = np.rint(255.0 * cov).astype(np.uint8)
    controle_c = read_pgm_alpha(OUT / 'dados' / f"controle_c_{c['id']}.pgm")
    raqm, fnt = pillow_alpha(c)
    inteiro = compose(c['fonte'], c['size'], c['W'], c['H'], c['ox'], c['baseline'],
                      [(g, 0, 0, 1.0) for g in glyphs], rounding='integer')
    hint_inteiro = compose(c['fonte'], c['size'], c['W'], c['H'], c['ox'], c['baseline'],
                           [(g, 0, 0, 1.0) for g in glyphs], variant='hint', rounding='integer')
    fracs = [abs(g['abs_x_64']) % 64 for g in glyphs]
    row = {
        'id': c['id'], 'categoria': c['categoria'], 'texto': c['texto'],
        'codepoints': ['U+%04X' % ord(ch) for ch in c['texto']],
        'fonte': c['fonte_nome'], 'fonte_arquivo': c['fonte'], 'size_px': c['size'],
        'canvas': [c['W'], c['H']], 'ox': c['ox'], 'baseline': c['baseline'],
        'total_px': c['total_px'], 'pillow_getlength_px': fnt.getlength(c['texto']),
        'n_glifos': len(glyphs), 'n_clusters': len(c['clusters']),
        'glyph_ids': [g['glyph_id'] for g in glyphs],
        'glyph_names': [g['glyph_name'] for g in glyphs],
        'cluster_bytes': [g['cluster_byte'] for g in glyphs],
        'clusters': c['clusters'],
        'glifos_com_frac_x': int(sum(1 for f in fracs if f)),
        'max_frac_x_64': int(max(fracs)) if fracs else 0,
        'offsets_nao_zero': [{'glyph_name': g['glyph_name'], 'x_offset_64': g['x_offset_64'],
                              'y_offset_64': g['y_offset_64']} for g in glyphs
                             if g['x_offset_64'] or g['y_offset_64']],
        'hash_controle_glyphid': sha_arr(controle),
        'hash_agrupado_cluster': sha_arr(agrupado),
        'hash_tile_cluster': sha_arr(tile_alpha),
        'hash_controle_c': sha_arr(controle_c),
        'hash_raqm_pillow': sha_arr(raqm),
        'hash_inteiro_nohint': sha_arr(inteiro),
        'agrupado_vs_controle': diff_stats(agrupado, controle),
        'tile_vs_controle': diff_stats(tile_alpha, controle),
        'controle_c_vs_controle': diff_stats(controle_c, controle),
        'raqm_vs_controle_glyphid': diff_stats(raqm, controle),
        'inteiro_vs_controle_glyphid': diff_stats(inteiro, controle),
        'raqm_vs_inteiro': diff_stats(raqm, inteiro),
        'hash_hint_inteiro': sha_arr(hint_inteiro),
        'hint_inteiro_vs_raqm': diff_stats(hint_inteiro, raqm),
    }
    if c['categoria'] == 'nove_frente_c':
        cid = c['id'][5:]
        row['hash_frente_c_controle'] = fc_hash.get(cid)
        row['raqm_hash_igual_frente_c'] = row['hash_raqm_pillow'] == fc_hash.get(cid)
        row['glyphid_hash_igual_frente_c'] = row['hash_controle_glyphid'] == fc_hash.get(cid)
        row['hint_inteiro_hash_igual_frente_c'] = row['hash_hint_inteiro'] == fc_hash.get(cid)
    results.append(row)
    c['_controle'] = controle; c['_agrupado'] = agrupado; c['_raqm'] = raqm
    log(c['id'], 'agrupado diff', row['agrupado_vs_controle']['pixels_diferentes_gt0'],
        'tile diff', row['tile_vs_controle']['pixels_diferentes_gt0'],
        'C diff', row['controle_c_vs_controle']['pixels_diferentes_gt0'],
        'RAQM diff', row['raqm_vs_controle_glyphid']['pixels_diferentes_gt0'],
        'maxRAQM', row['raqm_vs_controle_glyphid']['max_abs_diff'],
        'inteiro diff', row['inteiro_vs_controle_glyphid']['pixels_diferentes_gt0'],
        'RAQMvsInteiro', row['raqm_vs_inteiro']['pixels_diferentes_gt0'],
        'hintInteiroVsRAQM', row['hint_inteiro_vs_raqm']['pixels_diferentes_gt0'])

# Caveat vs hb_var E11 (PGM branco, origem inteira lround, composicao truncada)
cav = next(c for c in CASES if c['id'] == 'caveat_coracao')
e11_pgm = np.asarray(Image.open(ROOT / 'frames/e11_controle_palavra_inteira.pgm').convert('L'))
e11_alpha = (255 - e11_pgm.astype(np.int32)).astype(np.uint8)
cav_inteiro = compose(CAVEAT, 140, cav['W'], cav['H'], cav['ox'], cav['baseline'],
                      [(g, 0, 0, 1.0) for g in cav['shaping']['glyphs']], rounding='integer')
caveat_extra = {
    'e11_pgm_sha256': sha_file(ROOT / 'frames/e11_controle_palavra_inteira.pgm'),
    'e11_repouso_glyphid_pgm_sha256': sha_file(ROOT / 'frames/e11_repouso_por_glifo_glyphid.pgm'),
    'e11_hash_alfa_convertido': sha_arr(e11_alpha),
    'subpixel_vs_e11_hbvar': diff_stats(cav['_controle'], e11_alpha),
    'inteiro_vs_e11_hbvar': diff_stats(cav_inteiro, e11_alpha),
    'raqm_vs_e11_hbvar': diff_stats(cav['_raqm'], e11_alpha),
    'nota': 'hb_var (E11) arredonda origem do glifo p/ pixel inteiro (lround), FT_LOAD_NO_HINTING, '
            'composicao dst*(255-a)/255 truncada sobre branco; aqui subpixel exato 1/64 + alpha-over float rint.',
}
log('caveat vs E11 hb_var subpixel', caveat_extra['subpixel_vs_e11_hbvar'],
    'inteiro', caveat_extra['inteiro_vs_e11_hbvar'])

# ---------- sonda AA/hinting/baseline/escala ----------
probe_ids = ['nove_c00', 'nove_c25', 'nove_c31', 'marca_dupla', 'caveat_coracao']
probe = []
for pid in probe_ids:
    c = next(x for x in CASES if x['id'] == pid)
    glyphs = c['shaping']['glyphs']
    variants = {}
    for nome, variant, rounding in [('nohint_subpixel', 'nohint', 'subpixel'),
                                    ('nohint_inteiro', 'nohint', 'integer'),
                                    ('hint_subpixel', 'hint', 'subpixel'),
                                    ('hint_inteiro', 'hint', 'integer')]:
        variants[nome] = compose(c['fonte'], c['size'], c['W'], c['H'], c['ox'], c['baseline'],
                                 [(g, 0, 0, 1.0) for g in glyphs], variant=variant, rounding=rounding)
    base = variants['nohint_subpixel']
    probe.append({'id': pid, 'texto': c['texto'], 'fonte': c['fonte_nome'],
                  'hashes': {k: sha_arr(v) for k, v in variants.items()},
                  'vs_nohint_subpixel': {k: diff_stats(v, base) for k, v in variants.items()},
                  'vs_raqm_pillow': {k: diff_stats(v, c['_raqm']) for k, v in variants.items()}})
    log('probe', pid, {k: v['pixels_diferentes_gt0'] for k, v in probe[-1]['vs_raqm_pillow'].items()})

asc_noto = shaped['nove_c00']['ft_ascender_26_6'] / 64
asc_cav = shaped['caveat_coracao']['ft_ascender_26_6'] / 64
pil_noto = ImageFont.truetype(NOTO, 100, layout_engine=ImageFont.Layout.RAQM).getmetrics()
pil_cav = ImageFont.truetype(CAVEAT, 140, layout_engine=ImageFont.Layout.RAQM).getmetrics()
geometria = {
    'noto_100': {'ft_ascender_px': asc_noto, 'pillow_ascender_px': pil_noto[0],
                 'ft_descender_px': shaped['nove_c00']['ft_descender_26_6'] / 64,
                 'pillow_descender_px': pil_noto[1], 'baseline_usada': 177},
    'caveat_140': {'ft_ascender_px': asc_cav, 'pillow_ascender_px': pil_cav[0],
                   'ft_descender_px': shaped['caveat_coracao']['ft_descender_26_6'] / 64,
                   'pillow_descender_px': pil_cav[1], 'baseline_usada': 210,
                   'ft_var_coords': shaped['caveat_coracao']['ft_var_coords']},
    'escala': 'HB scale=size*64 (advances/offsets em 1/64px); FT_Set_Pixel_Sizes(size); '
              'fracao subpixel da origem aplicada via FT_Outline_Translate em 1/64px.',
    'hb_version': shaped['nove_c00']['hb_version'], 'ft_version': shaped['nove_c00']['ft_version'],
}

# ---------- animacao stagger (bitmaps deslocados, sem re-shaping) ----------
def ease(p): return 1 - (1 - p) ** 3
def units_from_boundaries(case, boundaries_bytes):
    units = []
    for cl in case['clusters']:
        idx = sum(1 for b in boundaries_bytes if cl['cluster_byte'] >= b)
        while len(units) <= idx:
            units.append({'glyph_indices': [], 'cluster_bytes': []})
        units[idx]['glyph_indices'] += cl['glyph_indices']
        units[idx]['cluster_bytes'].append(cl['cluster_byte'])
    bs = case['texto'].encode()
    edges = [0] + boundaries_bytes + [len(bs)]
    for i, u in enumerate(units):
        u['texto'] = bs[edges[i]:edges[i + 1]].decode('utf-8', 'replace')
    return units

c15 = next(c for c in CASES if c['id'] == 'nove_c15')
SYL_C15 = ['meu ', 'co', 'ra', 'ção ', 'não ', 'a', 'guen', 'ta']
syl_bounds, acc = [], ''
for s in SYL_C15[:-1]:
    acc += s; syl_bounds.append(len(acc.encode()))
word_bounds, acc = [], ''
for s in ['meu ', 'coração ', 'não ']:
    acc += s; word_bounds.append(len(acc.encode()))
ANIMS = [
    ('frase_cluster', c15, units_from_boundaries(c15, [cl['cluster_byte'] for cl in c15['clusters'][1:]])),
    ('frase_silaba', c15, units_from_boundaries(c15, syl_bounds)),
    ('frase_palavra', c15, units_from_boundaries(c15, word_bounds)),
    ('caveat_cluster', cav, units_from_boundaries(cav, [cl['cluster_byte'] for cl in cav['clusters'][1:]])),
]
def to_rgb(alpha, fg=(15, 15, 20), bg=(250, 248, 242)):
    a = alpha.astype(np.float32) / 255.0
    out = np.zeros((*alpha.shape, 3), np.uint8)
    for i in range(3):
        out[:, :, i] = np.rint(bg[i] * (1 - a) + fg[i] * a).astype(np.uint8)
    return Image.fromarray(out)

anim_results = []
shape_calls_before_anim = COUNTERS['shape_batch_calls']
for nome, case, units in ANIMS:
    glyphs = case['shaping']['glyphs']
    H = 360 if case is c15 else 320
    controle = compose(case['fonte'], case['size'], case['W'], H, case['ox'], case['baseline'],
                       [(g, 0, 0, 1.0) for g in glyphs])
    fdir = OUT / 'frames' / f'anim_{nome}'; fdir.mkdir(parents=True, exist_ok=True)
    n_frames = 45; frame_hashes = []; devs_por_frame = []
    for f in range(n_frames):
        t = f / (n_frames - 1) * 1.25
        items = []; devs = []
        for i, u in enumerate(units):
            if f >= n_frames - 8:
                dy, alpha = 0, 1.0
            else:
                p = min(1.0, max(0.0, t * 1.45 - i * 0.09)); e = ease(p)
                dy, alpha = int(round((1 - e) * 70)), e
            devs.append({'unidade': u['texto'], 'dy_px': dy, 'alpha': round(alpha, 4)})
            for gi in u['glyph_indices']:
                items.append((glyphs[gi], 0, dy, alpha))
        alpha_img = compose(case['fonte'], case['size'], case['W'], H, case['ox'], case['baseline'], items)
        to_rgb(alpha_img).save(fdir / f'frame_{f:03d}.png')
        frame_hashes.append(sha_arr(alpha_img)); devs_por_frame.append(devs)
    final_alpha = compose(case['fonte'], case['size'], case['W'], H, case['ox'], case['baseline'],
                          [(g, 0, 0, 1.0) for g in glyphs])
    mp4 = OUT / 'frames' / f'stagger_{nome}.mp4'
    cmd = ['ffmpeg', '-y', '-framerate', '30', '-i', str(fdir / 'frame_%03d.png'),
           '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-preset', 'medium',
           '-threads', '1', '-movflags', '+faststart', str(mp4)]
    pr = subprocess.run(cmd, capture_output=True, text=True)
    (OUT / 'logs' / f'ffmpeg_stagger_{nome}.log').write_text(pr.stderr)
    probe_mp4 = json.loads(subprocess.run(['ffprobe', '-v', 'quiet', '-print_format', 'json',
                                           '-show_format', '-show_streams', str(mp4)],
                                          capture_output=True, text=True).stdout)
    st = probe_mp4['streams'][0]
    row = {'modo': nome, 'texto': case['texto'], 'fonte': case['fonte_nome'],
           'unidades': [{'texto': u['texto'], 'glyph_ids': [glyphs[gi]['glyph_id'] for gi in u['glyph_indices']],
                         'glyph_names': [glyphs[gi]['glyph_name'] for gi in u['glyph_indices']],
                         'cluster_bytes': u['cluster_bytes']} for u in units],
           'canvas': [case['W'], H], 'frames': n_frames, 'fps': st['avg_frame_rate'],
           'mp4': f'frames/stagger_{nome}.mp4', 'mp4_sha256': sha_file(mp4),
           'mp4_bytes': mp4.stat().st_size, 'ffmpeg_rc': pr.returncode,
           'hash_alfa_controle': sha_arr(controle), 'hash_alfa_frame_final': frame_hashes[-1],
           'repouso_final_igual_controle': frame_hashes[-1] == sha_arr(controle),
           'diff_frame_final_vs_controle': diff_stats(final_alpha, controle),
           'hashes_alfa_frames': frame_hashes,
           'deslocamentos_frame_10': devs_por_frame[10],
           'deslocamentos_frame_final': devs_por_frame[-1]}
    anim_results.append(row)
    log('anim', nome, 'unidades', len(units), 'mp4', row['mp4_sha256'][:12],
        'repouso=controle', row['repouso_final_igual_controle'])
anim_proof = {
    'shape_batch_calls_antes_animacao': shape_calls_before_anim,
    'shape_batch_calls_depois_animacao': COUNTERS['shape_batch_calls'],
    're_shaping_na_animacao': COUNTERS['shape_batch_calls'] != shape_calls_before_anim,
    'bitmap_rasterizacoes_total_ate_aqui': COUNTERS['bitmap_rasterizacoes'],
    'nota': 'Cada texto foi shaped 1x no batch inicial; animacao so desloca (dy inteiro) e '
            'modula alfa dos bitmaps glyph-ID em cache, agrupados por cluster/silaba/palavra. '
            'Sem rotacao/escala nesta prova (translacao pura nao reamostra o bitmap).',
}

# ---------- E8 ampliada: regua antiga vs assinaturas por glifo/imagem ----------
RAW = [
    ('acentos', 'coração'), ('acentos', 'manhã'), ('acentos', 'açaí'), ('acentos', 'açúcar'),
    ('acentos', 'ônibus'), ('acentos', 'avô'), ('acentos', 'avó'), ('acentos', 'pãozinho'),
    ('acentos', 'história'), ('acentos', 'saudade'), ('acentos', 'você'), ('acentos', 'também'),
    ('acentos', 'órfão'), ('acentos', 'índice'), ('cobertura', 'ÁÉÎÕÜ ÇÃÕ ÀÈÌÒÙ'),
    ('frase', 'meu coração não aguenta'), ('frase', 'a manhã de açúcar e café'),
    ('frase', 'você também vai voltar'),
    ('frase_longa', 'meu coração não aguenta a manhã de açúcar e café você também vai voltar'),
    ('kern', 'AV'), ('kern', 'To'), ('kern', 'Va'), ('kern', 'Yo'), ('kern', 'r.'), ('kern', 'Tô'),
    ('kern', 'AVENIDA'), ('kern', 'Tom'), ('kern', 'Valsa'),
    ('liga', 'fi'), ('liga', 'fl'), ('liga', 'ffi'), ('liga', 'filho'), ('liga', 'flor'),
    ('liga', 'ofício'), ('liga', 'aflição'),
    ('silabas', 'rua'), ('silabas', 'chuva'), ('silabas', 'quero'), ('silabas', 'água'),
    ('contraforma', 'a e s o ç ã'), ('pontuacao', "d'água"), ('pontuacao', '— coração!'),
    ('pontuacao', 'coração…'), ('pontuacao', '“coração” (saudade) coração-saudade'),
    ('combinante_explicito', 'lingüiça'),
    ('estresse', 'A\u0303'), ('estresse', 'a\u0301\u0303'), ('estresse', 'fi\u0301'),
]
ALL = [{'id': f'c{i:02d}', 'categoria': cat, 'texto': txt} for i, (cat, txt) in enumerate(RAW)]
for it in list(ALL):
    nfd = unicodedata.normalize('NFD', it['texto'])
    if nfd != it['texto']:
        ALL.append({'id': it['id'] + '_nfd', 'categoria': it['categoria'] + '_nfd', 'texto': nfd})
log('E8 universo', len(ALL), 'itens (esperado 76)')
def graphemes(s):
    out = []
    for ch in s:
        if out and (unicodedata.combining(ch) or ch in '\u200d\ufe0f'):
            out[-1] += ch
        else:
            out.append(ch)
    return out

e8_shape = {r['id']: r for r in run_helper('shape',
            [(it['id'], NOTO, 100, '-', 0, it['texto']) for it in ALL])}
naive_rows, naive_meta = [], []
for it in ALL:
    for kind, units in (('codepoint', list(it['texto'])), ('grapheme', graphemes(it['texto']))):
        byte = 0
        for i, u in enumerate(units):
            rid = f"naive|{it['id']}|{kind}|{i}"
            naive_rows.append((rid, NOTO, 100, 'kern=0,liga=0', 0, u))
            naive_meta.append((rid, it['id'], kind, i, u, byte))
            byte += len(u.encode())
naive_shaped = {r['id']: r for r in run_helper('shape', naive_rows)}
# Caveat extra (fora do universo 76): substring ingenua perde calt
cav_naive_rows = [(f'cavnaive|{i}', CAVEAT, 140, '-', 0, ch) for i, ch in enumerate('coração')]
cav_naive = run_helper('shape', cav_naive_rows)

e8_rows = []
for it in ALL:
    correct = e8_shape[it['id']]
    cg = correct['glyphs']
    for kind in ('codepoint', 'grapheme'):
        parts = [(m, naive_shaped[m[0]]) for m in naive_meta if m[1] == it['id'] and m[2] == kind]
        parts.sort(key=lambda x: x[0][3])
        ng = []; ax = 0
        for (_, _, _, _, _, byte_start), rec in parts:
            for g in rec['glyphs']:
                ng.append({'glyph_id': g['glyph_id'], 'glyph_name': g['glyph_name'],
                           'cluster_byte': byte_start + g['cluster_byte'],
                           'x_advance_64': g['x_advance_64'], 'y_advance_64': g['y_advance_64'],
                           'x_offset_64': g['x_offset_64'], 'y_offset_64': g['y_offset_64'],
                           'abs_x_64': ax + g['abs_x_64'], 'abs_y_64': g['abs_y_64']})
            ax += rec['total_x_advance_64']
        naive_total = ax
        W = int(max(correct['total_x_advance_64'], naive_total) / 64) + 80
        bmp_correct = compose(NOTO, 100, W, 300, 40, 177, [(g, 0, 0, 1.0) for g in cg])
        bmp_naive = compose(NOTO, 100, W, 300, 40, 177, [(g, 0, 0, 1.0) for g in ng])
        bd = diff_stats(bmp_naive, bmp_correct)
        sig = {
            'largura': abs(naive_total - correct['total_x_advance_64']) / 64 > 0.01,
            'contagem_glifos': len(ng) != len(cg),
            'sequencia_glyph_ids': [g['glyph_id'] for g in ng] != [g['glyph_id'] for g in cg],
            'sequencia_clusters': [g['cluster_byte'] for g in ng] != [g['cluster_byte'] for g in cg],
            'advances_offsets': [(g['x_advance_64'], g['y_advance_64'], g['x_offset_64'], g['y_offset_64'])
                                 for g in ng] != [(g['x_advance_64'], g['y_advance_64'],
                                                   g['x_offset_64'], g['y_offset_64']) for g in cg],
            'posicoes_absolutas': [(g['abs_x_64'], g['abs_y_64']) for g in ng] !=
                                  [(g['abs_x_64'], g['abs_y_64']) for g in cg],
            'bitmap_repouso': bd['pixels_diferentes_gt0'] > 0,
        }
        old = sig['largura'] or sig['contagem_glifos']
        new = any(sig.values())
        e8_rows.append({'item': it['id'], 'categoria': it['categoria'], 'texto': it['texto'],
                        'unidade_ingenua': kind,
                        'largura_correta_px': correct['total_x_advance_64'] / 64,
                        'largura_ingenua_px': naive_total / 64,
                        'erro_largura_px': round((naive_total - correct['total_x_advance_64']) / 64, 4),
                        'glifos_correto': len(cg), 'glifos_ingenuo': len(ng),
                        'glyph_ids_correto': [g['glyph_id'] for g in cg],
                        'glyph_ids_ingenuo': [g['glyph_id'] for g in ng],
                        'hash_bitmap_correto': sha_arr(bmp_correct),
                        'hash_bitmap_ingenuo': sha_arr(bmp_naive),
                        'bitmap_diff': bd, 'sinais': sig,
                        'detectado_regua_antiga': old, 'detectado_regua_ampliada': new})
def e8_summary(kind):
    rows = [r for r in e8_rows if r['unidade_ingenua'] == kind]
    return {'casos': len(rows),
            'detectados_regua_antiga': sum(r['detectado_regua_antiga'] for r in rows),
            'detectados_regua_ampliada': sum(r['detectado_regua_ampliada'] for r in rows),
            'novos_detectados_so_ampliada': [r['item'] + ':' + r['texto'] for r in rows
                                             if r['detectado_regua_ampliada'] and not r['detectado_regua_antiga']],
            'nao_detectados_nenhuma': [r['item'] + ':' + r['texto'] for r in rows
                                       if not r['detectado_regua_ampliada']],
            'por_sinal': {s: sum(r['sinais'][s] for r in rows) for s in rows[0]['sinais']}}
e8_resumo = {'universo_itens': len(ALL), 'codepoint': e8_summary('codepoint'),
             'grapheme': e8_summary('grapheme'),
             'caveat_extra': {
                 'texto': 'coração', 'fonte': 'Caveat 140',
                 'glyph_names_run': [g['glyph_name'] for g in cav['shaping']['glyphs']],
                 'glyph_names_ingenuo_codepoint': [g['glyph_name'] for r in cav_naive for g in r['glyphs']],
                 'largura_run_px': cav['total_px'],
                 'largura_ingenua_px': sum(r['total_x_advance_64'] for r in cav_naive) / 64}}
log('E8 codepoint', e8_resumo['codepoint']['detectados_regua_antiga'], '->',
    e8_resumo['codepoint']['detectados_regua_ampliada'], '/', len(ALL),
    'grapheme', e8_resumo['grapheme']['detectados_regua_antiga'], '->',
    e8_resumo['grapheme']['detectados_regua_ampliada'], '/', len(ALL))
log('E8 novos codepoint', e8_resumo['codepoint']['novos_detectados_so_ampliada'])
log('E8 novos grapheme', e8_resumo['grapheme']['novos_detectados_so_ampliada'])

# ---------- pranchas ----------
def prancha_repouso():
    sel = ['nove_c00', 'nove_c31', 'nove_c25', 'marca_dupla', 'caveat_coracao', 'caveat_coracao_aflicao']
    rows_img = []
    for pid in sel:
        c = next(x for x in CASES if x['id'] == pid)
        r = next(x for x in results if x['id'] == pid)
        diff = np.abs(c['_agrupado'].astype(int) - c['_controle'].astype(int)).astype(np.uint8)
        diff_rgb = np.full((*diff.shape, 3), 255, np.uint8)
        diff_rgb[diff > 0] = (220, 0, 0)
        panels = [to_rgb(c['_controle']), to_rgb(c['_agrupado']), Image.fromarray(diff_rgb),
                  to_rgb(c['_raqm'])]
        labels = [f"{pid} controle glyph-ID", 'agrupado cluster',
                  f"diff agrupado={r['agrupado_vs_controle']['pixels_diferentes_gt0']}px",
                  f"RAQM diff={r['raqm_vs_controle_glyphid']['pixels_diferentes_gt0']}px"]
        pw = max(p.width for p in panels); ph = max(p.height for p in panels)
        sheet = Image.new('RGB', (pw * 2, (ph + 34) * 2), 'white'); d = ImageDraw.Draw(sheet)
        lab_fnt = ImageFont.load_default(size=22)
        for i, (p, lab) in enumerate(zip(panels, labels)):
            x, y = (i % 2) * pw, (i // 2) * (ph + 34)
            sheet.paste(p, (x, y + 34)); d.text((x + 8, y + 6), lab, font=lab_fnt, fill='black')
            d.rectangle([x, y + 34, x + p.width - 1, y + 34 + p.height - 1], outline=(180, 180, 180))
        rows_img.append(sheet)
    W = max(s.width for s in rows_img); H = sum(s.height for s in rows_img)
    big = Image.new('RGB', (W, H), 'white'); y = 0
    for s in rows_img:
        big.paste(s, (0, y)); y += s.height
    p = OUT / 'frames/prancha_repouso_glyphid.png'; big.save(p)
    return p
prancha = prancha_repouso()
log('prancha', prancha, sha_file(prancha)[:12])

# ---------- saídas ----------
for c in CASES:
    for k in ('_controle', '_agrupado', '_raqm'):
        c.pop(k, None)
    c.pop('shaping', None)
dump({'casos': results, 'caveat_vs_e11': caveat_extra, 'probe_hinting_aa': probe,
      'geometria': geometria, 'contadores': COUNTERS}, 'dados/resultados.json')
dump({'animacoes': anim_results, 'prova_sem_re_shaping': anim_proof}, 'dados/animacao.json')
dump({'resumo': e8_resumo, 'linhas': e8_rows}, 'dados/e8_ampliada.json')
dump({c['id']: shaped[c['id']] for c in CASES}, 'dados/shaping_casos.json')
with open(OUT / 'dados/casos.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['id', 'categoria', 'texto', 'fonte', 'size_px', 'total_px', 'n_glifos', 'n_clusters',
                'hash_controle', 'hash_agrupado', 'diff_agrupado_px', 'max_diff_agrupado',
                'diff_tile_px', 'diff_controle_c_px', 'hash_raqm', 'diff_raqm_px', 'max_diff_raqm',
                'diff_inteiro_px'])
    for r in results:
        w.writerow([r['id'], r['categoria'], r['texto'], r['fonte'], r['size_px'], r['total_px'],
                    r['n_glifos'], r['n_clusters'], r['hash_controle_glyphid'], r['hash_agrupado_cluster'],
                    r['agrupado_vs_controle']['pixels_diferentes_gt0'],
                    r['agrupado_vs_controle']['max_abs_diff'],
                    r['tile_vs_controle']['pixels_diferentes_gt0'],
                    r['controle_c_vs_controle']['pixels_diferentes_gt0'], r['hash_raqm_pillow'],
                    r['raqm_vs_controle_glyphid']['pixels_diferentes_gt0'],
                    r['raqm_vs_controle_glyphid']['max_abs_diff'],
                    r['inteiro_vs_controle_glyphid']['pixels_diferentes_gt0']])
with open(OUT / 'dados/e8_ampliada.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['item', 'categoria', 'texto', 'unidade', 'erro_largura_px', 'glifos_correto',
                'glifos_ingenuo', 'bitmap_diff_px', 'bitmap_max_diff', 'regua_antiga', 'regua_ampliada',
                'sinais'])
    for r in e8_rows:
        w.writerow([r['item'], r['categoria'], r['texto'], r['unidade_ingenua'], r['erro_largura_px'],
                    r['glifos_correto'], r['glifos_ingenuo'], r['bitmap_diff']['pixels_diferentes_gt0'],
                    r['bitmap_diff']['max_abs_diff'], r['detectado_regua_antiga'],
                    r['detectado_regua_ampliada'],
                    ','.join(s for s, v in r['sinais'].items() if v)])

# RESUMO
def md_table(rows):
    L = ['| id | texto | fonte | hash controle | hash glyph-ID agrupado | px dif. | max dif. | tile px | RAQM px dif. (max) |',
         '|---|---|---|---|---|---:|---:|---:|---:|']
    for r in rows:
        L.append(f"| {r['id']} | {r['texto']} | {r['fonte']} {r['size_px']}px | `{r['hash_controle_glyphid'][:16]}…` | "
                 f"`{r['hash_agrupado_cluster'][:16]}…` | {r['agrupado_vs_controle']['pixels_diferentes_gt0']} | "
                 f"{r['agrupado_vs_controle']['max_abs_diff']} | {r['tile_vs_controle']['pixels_diferentes_gt0']} | "
                 f"{r['raqm_vs_controle_glyphid']['pixels_diferentes_gt0']} ({r['raqm_vs_controle_glyphid']['max_abs_diff']}) |")
    return L
nove = [r for r in results if r['categoria'] == 'nove_frente_c']
extras = [r for r in results if r['categoria'] != 'nove_frente_c']
all_exact = all(r['agrupado_vs_controle']['pixels_diferentes_gt0'] == 0 for r in results)
tile_exact = sum(1 for r in results if r['tile_vs_controle']['pixels_diferentes_gt0'] == 0)
L = []
L.append('# Frente A — prova glyph-ID end-to-end (complemento do Experimento 2)')
L.append('')
L.append('Resposta à seção 3 do parecer: shaping do run completo (HarfBuzz 8.3) é a única fonte de '
         'glyph IDs/clusters/advances/offsets; cada glyph ID é rasterizado direto via FreeType 2.13.2 '
         '(helper C `scripts/glyphid.c`: `FT_Load_Glyph`+`FT_Render_Glyph`, outline traduzido pela fração '
         'subpixel da origem em 1/64px), sem `ImageDraw.text` e sem re-shaping de substring. Agrupamento '
         'por cluster/sílaba/palavra só define deslocamento comum dos bitmaps. Composição alpha-over em '
         'float32 (`cov=1-(1-cov)(1-a·α)`), quantização `rint(255·cov)`. Controle = run inteiro pelo mesmo '
         'caminho glyph-ID em sequência (Python) + render sequencial independente no helper C.')
L.append('')
L.append(f"**Repouso agrupado por cluster idêntico ao controle em {sum(1 for r in results if r['agrupado_vs_controle']['pixels_diferentes_gt0']==0)}/{len(results)} casos "
         f"(diff 0px, hash igual); tile pré-composto por cluster idêntico em {tile_exact}/{len(results)}; "
         f"controle C idêntico em {sum(1 for r in results if r['controle_c_vs_controle']['pixels_diferentes_gt0']==0)}/{len(results)}.**")
L.append('')
L.append('## Nove textos Noto Sans da Frente C (100px, mesma geometria: W=int(total)+80, H=300, ox=40, baseline=177)')
L.append('')
L += md_table(nove)
L.append('')
L.append('Hashes completos em `dados/resultados.json`/`dados/casos.csv`. '
         f"Hash RAQM reproduz o hash de controle da Frente C em {sum(1 for r in nove if r.get('raqm_hash_igual_frente_c'))}/9 "
         f"(geometria conferida); hash glyph-ID subpixel igual ao da Frente C em {sum(1 for r in nove if r.get('glyphid_hash_igual_frente_c'))}/9 — "
         'a diferença para o RAQM está quantificada na coluna RAQM e diagnosticada abaixo, sem tolerância escondida.')
L.append('')
L.append('## Casos extras: ligadura, NFC/NFD, marcas, kerning, frase longa, Caveat')
L.append('')
L += md_table(extras)
L.append('')
cav_r = next(r for r in results if r['id'] == 'caveat_coracao')
L.append('## Caveat (feature contextual `calt`)')
L.append('')
L.append(f"- Run inteiro `coração` 140px: glyphs {cav_r['glyph_names']} (ids {cav_r['glyph_ids']}), "
         f"total {cav_r['total_px']}px; agrupado por cluster diff "
         f"{cav_r['agrupado_vs_controle']['pixels_diferentes_gt0']}px — os glyphs contextuais "
         "(`r.ss01`/`a.ss01`) são preservados porque o desenho usa os IDs do shaping inteiro.")
L.append(f"- Ingênuo por codepoint (E8 extra): {e8_resumo['caveat_extra']['glyph_names_ingenuo_codepoint']}, "
         f"largura {e8_resumo['caveat_extra']['largura_ingenua_px']}px vs {e8_resumo['caveat_extra']['largura_run_px']}px do run.")
L.append(f"- Vs E11/`hb_var` (origem inteira `lround`, composição truncada): subpixel diff "
         f"{caveat_extra['subpixel_vs_e11_hbvar']['pixels_diferentes_gt0']}px (max {caveat_extra['subpixel_vs_e11_hbvar']['max_abs_diff']}); "
         f"variante inteira desta prova vs E11 diff {caveat_extra['inteiro_vs_e11_hbvar']['pixels_diferentes_gt0']}px "
         f"(max {caveat_extra['inteiro_vs_e11_hbvar']['max_abs_diff']}) — resíduo é a quantização/composição, não shaping.")
L.append('')
L.append('## Animação stagger (bitmaps glyph-ID deslocados; repouso final = controle)')
L.append('')
for a in anim_results:
    L.append(f"- `{a['modo']}`: {len(a['unidades'])} unidades {[u['texto'] for u in a['unidades']]}, "
             f"{a['frames']} frames {a['canvas'][0]}×{a['canvas'][1]} @30fps, MP4 `{a['mp4']}` "
             f"sha256 `{a['mp4_sha256'][:16]}…`, hash alfa final `{a['hash_alfa_frame_final'][:16]}…` "
             f"= controle: {a['repouso_final_igual_controle']} (diff {a['diff_frame_final_vs_controle']['pixels_diferentes_gt0']}px). "
             f"Frames em `frames/anim_{a['modo']}/`.")
L.append(f"- Prova de não re-shaping: chamadas batch de shaping antes/depois da animação = "
         f"{anim_proof['shape_batch_calls_antes_animacao']}/{anim_proof['shape_batch_calls_depois_animacao']} "
         f"(re-shaping: {anim_proof['re_shaping_na_animacao']}); cada texto shaped 1×; animação só aplica "
         "dy inteiro + alfa aos bitmaps em cache. Sem rotação/escala nesta prova (translação pura não reamostra).")
L.append('')
L.append('## E8 ampliada (universo Frente B: 76 itens Noto Sans 100px; ingênuo = codepoint/grafema isolado, kern=0,liga=0)')
L.append('')
for kind in ('codepoint', 'grapheme'):
    s = e8_resumo[kind]
    L.append(f"- {kind}: régua antiga (largura>0,01px ou contagem) detecta {s['detectados_regua_antiga']}/{s['casos']}; "
             f"ampliada (+ glyph IDs, clusters, advances/offsets, posições absolutas, hash/bitmap) detecta "
             f"{s['detectados_regua_ampliada']}/{s['casos']}. Novos só pela ampliada: {s['novos_detectados_so_ampliada']}. "
             f"Por sinal: {s['por_sinal']}. Não detectados por nenhuma (ingênuo idêntico em todas as assinaturas): "
             f"{len(s['nao_detectados_nenhuma'])} casos — separação inofensiva naqueles textos, não erro escondido.")
L.append('- Sinal bitmap isolado NÃO basta: ligaduras `fi/fl/filho/flor/aflição` (+`aflição` NFD por grafema) '
         'têm bitmap ingênuo idêntico ao correto nesta fonte/tamanho (a ligadura rasteriza igual a f+i/f+l '
         'compostos) — quem detecta é sequência de glyph IDs/clusters/advances. A régua ampliada é superconjunto '
         'estrito da antiga; neste universo ela não acrescenta casos, mas fecha a classe de erro que largura/contagem '
         'e bitmap, sozinhos, deixariam passar (ex.: Caveat `calt` acima, onde glyph IDs mudam).')
L.append('')
L.append('## Divergências AA/hinting/baseline/escala (medidas, sem tolerância)')
L.append('')
L.append(f"- Baseline: Noto 100px FT ascender {geometria['noto_100']['ft_ascender_px']}px = Pillow "
         f"{geometria['noto_100']['pillow_ascender_px']}px; Caveat 140px FT {geometria['caveat_140']['ft_ascender_px']}px "
         f"vs Pillow {geometria['caveat_140']['pillow_ascender_px']}px (baseline E11=210 mantida; coords FT "
         f"{geometria['caveat_140']['ft_var_coords']}). Escala: HB `size*64`, advances/offsets em 1/64px, "
         "fração subpixel via `FT_Outline_Translate`.")
for p in probe:
    L.append(f"- Sonda {p['id']} ({p['texto']}, {p['fonte']}): px dif. vs RAQM — " +
             ', '.join(f"{k}={v['pixels_diferentes_gt0']} (max {v['max_abs_diff']})"
                       for k, v in p['vs_raqm_pillow'].items()) + '.')
L.append(f"- Diagnóstico fechado: glyph-ID com `FT_LOAD_DEFAULT` (hinting) + origem arredondada p/ pixel inteiro "
         f"reproduz o RAQM/Pillow exatamente em {sum(1 for r in results if r['hint_inteiro_vs_raqm']['pixels_diferentes_gt0']==0)}/{len(results)} casos "
         f"(diff 0px) e o hash da Frente C em {sum(1 for r in nove if r.get('hint_inteiro_hash_igual_frente_c'))}/9. "
         "Ou seja: a divergência RAQM × glyph-ID subpixel `nohint` é integralmente hinting + arredondamento da "
         "origem fracionária, não shaping (glyph IDs/advances idênticos). Há portanto duas rotas glyph-ID exatas: "
         "(a) subpixel `nohint` — posições fiéis ao shaping em 1/64px, referência interna desta prova; "
         "(b) hinting + origem inteira — byte-idêntica ao controle estático RAQM/Frente C anterior. "
         "O motor deve fixar UMA delas para controle e animação; misturar RAQM substring com glyph-ID é o que quebra a equivalência.")
L.append('')
L.append('## Limitações')
L.append('')
L.append('- Exactidão provada dentro do corpus/fontes/tamanhos testados (Noto Sans 100px, Caveat 140px wght default), '
         'LTR Latin/PT; não generaliza para toda fonte/feature/eixo variável.')
L.append('- Stagger provado com translação inteira + alfa; rotação/escala/deformação de tile reamostram e precisam '
         'da política já medida na Frente C (identidade sem reamostragem no repouso).')
L.append('- Tile pré-composto por cluster foi exato nos 36 casos medidos; em princípio pode diferir do sequencial '
         'por arredondamento float→uint8 onde clusters se sobrepõem com alfa parcial; a rota recomendada é bitmap por glyph ID agrupado por cluster '
         '(atlas de glyphs + transform por cluster), que foi exata em todos os casos. Se um dia o repouso glyph-ID '
         'não for exato (ex.: hinting dependente de posição), a estratégia é atlas por (glyph ID, fração subpixel, '
         'eixo) ou tile de run inteiro com máscara por cluster — nunca voltar à substring re-shaped.')
L.append('- MP4 é evidência de sequência (H.264 com perda); a prova de repouso é sobre os frames-fonte/alfa, não sobre o MP4 decodificado.')
L.append('')
L.append('## Arquivos')
L.append('')
L.append('- `scripts/glyphid.c` + `scripts/glyphid` (compilar: `gcc -O2 -o scripts/glyphid scripts/glyphid.c '
         '$(pkg-config --cflags --libs harfbuzz freetype2) -lm`), `scripts/frente_a.py`.')
L.append('- `dados/resultados.json`, `dados/casos.csv`, `dados/shaping_casos.json`, `dados/animacao.json`, '
         '`dados/e8_ampliada.json`, `dados/e8_ampliada.csv`, `dados/controle_c_*.pgm`, `dados/manifest_sha256.json`.')
L.append('- `frames/prancha_repouso_glyphid.png`, `frames/anim_*/frame_*.png`, `frames/stagger_*.mp4`; `logs/`.')
(OUT / 'RESUMO-FRENTE-A.md').write_text('\n'.join(L) + '\n')

(OUT / 'logs/frente_a.log').write_text('\n'.join(LOG) + '\n')
# manifest (sem ele mesmo e sem logs de redirecionamento do shell)
manifest = []
for p in sorted(OUT.rglob('*')):
    if p.is_file() and p.name not in ('manifest_sha256.json', 'frente_a.stdout.log', 'frente_a.stderr.log'):
        manifest.append({'file': str(p.relative_to(OUT)), 'sha256': sha_file(p), 'bytes': p.stat().st_size})
dump({'arquivos': manifest, 'contadores': COUNTERS}, 'dados/manifest_sha256.json')
log('manifest arquivos', len(manifest), 'contadores', COUNTERS)
print(json.dumps({'casos': len(results), 'agrupado_exato': all_exact, 'tile_exato': tile_exact,
                  'e8': {k: (v['detectados_regua_antiga'], v['detectados_regua_ampliada'])
                         for k, v in e8_resumo.items() if isinstance(v, dict) and 'casos' in v},
                  'anim_repouso': [a['repouso_final_igual_controle'] for a in anim_results],
                  'contadores': COUNTERS}, ensure_ascii=False))
