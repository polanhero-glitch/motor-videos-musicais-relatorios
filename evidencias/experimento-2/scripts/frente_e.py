#!/usr/bin/env python3
"""Frente E (E7 falha de fonte + E11 display/manuscrita) Exp2 motor videos musicais.
Sem rede, sem instalacao. Le fontes do workspace/sistema; escreve SO nesta pasta.
Gate de fonte (preflight do motor): existencia + SHA-256 vs inventario + nome interno
vs pedido + licenca registrada + shaping sem .notdef. Qualquer falha = BLOQUEIO
explicito, nunca fallback/substituicao silenciosa."""
import hashlib, json, os, subprocess, sys, unicodedata
from pathlib import Path
ROOT = Path(os.path.expanduser('~/workspace/motor-validacao/experimento-2'))
HB = ROOT/'scripts/hb_shape'; HBVAR = ROOT/'scripts/hb_var'
CAVEAT = '/home/hatch/workspace/mpb-projeto/projeto/MPB/biblioteca/fontes/caveat/Caveat[wght].ttf'
ABRIL = '/home/hatch/workspace/mpb-projeto/projeto/MPB/biblioteca/fontes/abrilfatface/AbrilFatface-Regular.ttf'
SYMBOLS2 = '/usr/share/fonts/truetype/noto/NotoSansSymbols2-Regular.ttf'
INTER_CYR = '/home/hatch/workspace/rea/node_modules/vitepress/dist/client/theme-default/fonts/inter-roman-cyrillic.woff2'
NOTO = '/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf'
TEXTO = 'coração'; SIZE = 140
LOG = []
def log(*a):
    s = ' '.join(str(x) for x in a); LOG.append(s); print(s, flush=True)
def sha_bytes(b): return hashlib.sha256(b).hexdigest()
def sha_file(p): return sha_bytes(Path(p).read_bytes())
def dump(obj, rel):
    p = ROOT/rel; p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=1)); return p

inv = json.loads((ROOT/'inventario/fontes.json').read_text())
cand = {c['caminho']: c for c in inv['candidatas']}
resumo_inv = {c['caminho']: c for c in inv['inventario_completo_resumo']}

def licenca_confirmada(c):
    if not c: return False
    ev = c.get('licenca_evidencia')
    if isinstance(ev, list): return len(ev) > 0
    return bool(ev) and 'não confirmada' not in str(ev)

def hb_shape(rows):
    """rows: (id, font, size, features, cluster_level, texto) -> dict id->registro"""
    inp = '\n'.join('\t'.join([r[0], r[1], str(r[2]), r[3], str(r[4]), r[5]]) for r in rows) + '\n'
    pr = subprocess.run([str(HB)], input=inp, capture_output=True, text=True)
    (ROOT/'logs/frente_e_hb.stderr.log').write_text(pr.stderr)
    out = {}
    for line in pr.stdout.splitlines():
        r = json.loads(line); out[r['id']] = r
    return out, pr.returncode, pr.stderr

def pillow_probe(path, texto=TEXTO):
    from PIL import ImageFont
    try:
        f = ImageFont.truetype(path, SIZE, layout_engine=ImageFont.Layout.RAQM)
        return {'ok': True, 'getname': list(f.getname()), 'getlength_px': f.getlength(texto),
                'getbbox': list(f.getbbox(texto))}
    except Exception as e:
        return {'ok': False, 'erro_tipo': type(e).__name__, 'erro': str(e)}

def fonttools_probe(path):
    from fontTools.ttLib import TTFont
    try:
        t = TTFont(path); cmap = t.getBestCmap()
        return {'ok': True, 'familia': t['name'].getDebugName(1), 'full': t['name'].getDebugName(4),
                'versao': t['name'].getDebugName(5), 'cmap_n': len(cmap),
                'cmap_texto': {ch: (ord(ch) in cmap) for ch in sorted(set(TEXTO))}}
    except Exception as e:
        return {'ok': False, 'erro_tipo': type(e).__name__, 'erro': str(e)[:200]}

def gate(pedido_familia, path, texto=TEXTO, esperado_sha=None, exigir_licenca=True, licenca_override=None):
    """Preflight do motor. Retorna decisao; render so prossegue se aprovado."""
    motivos = []; det = {'pedido_familia': pedido_familia, 'arquivo': path, 'texto': texto}
    p = Path(path)
    if not p.exists():
        return {**det, 'decisao': 'BLOQUEADO', 'motivos': ['arquivo ausente no momento do gate (ausente/atrasada): render nao inicia, sem fallback']}
    det['bytes'] = p.stat().st_size; det['sha256'] = sha_file(p)
    c = cand.get(path)
    exp = esperado_sha or (c['sha256'] if c else (resumo_inv[path]['sha256'] if path in resumo_inv else None))
    det['sha256_esperado_inventario'] = exp
    if exp and det['sha256'] != exp: motivos.append('SHA-256 difere do inventario (arquivo trocado/corrompido/truncado)')
    if not exp: motivos.append('arquivo sem registro no inventario (sem SHA/versao/licenca registrados)')
    ft = fonttools_probe(path); det['fonttools'] = ft
    if not ft['ok']: motivos.append(f"fontTools nao parseia: {ft['erro_tipo']}")
    elif pedido_familia and ft['familia'] != pedido_familia:
        motivos.append(f"nome interno '{ft['familia']}' != familia pedida '{pedido_familia}' (substituicao silenciosa detectada)")
    if exigir_licenca:
        det['licenca_evidencia'] = licenca_override if licenca_override is not None else (c.get('licenca_evidencia') if c else None)
        det['licenca_confirmada'] = bool(licenca_override) if licenca_override is not None else licenca_confirmada(c)
        if not det['licenca_confirmada']: motivos.append('licenca nao confirmada no inventario')
    hb, rc, _ = hb_shape([('gate', path, SIZE, '-', 0, texto)])
    r = hb.get('gate', {}); det['hb_exit_code'] = rc
    if 'error' in r:
        det['hb'] = r; motivos.append(f"HarfBuzz/FreeType recusou a fonte: {r['error']}")
    else:
        notdef = [g for g in r['glyphs'] if g['glyph_id'] == 0]
        det['hb'] = {'total_x_advance_1_64px': r['total_x_advance'], 'glifos': len(r['glyphs']),
                     'notdef': len(notdef), 'glyph_names': [g['glyph_name'] for g in r['glyphs']]}
        if notdef: motivos.append(f"{len(notdef)}/{len(r['glyphs'])} glifos .notdef no shaping de '{texto}' (sem cobertura PT)")
    det['pillow'] = pillow_probe(path, texto)
    if not det['pillow']['ok']: motivos.append(f"Pillow recusou: {det['pillow']['erro_tipo']}: {det['pillow']['erro']}")
    det['decisao'] = 'BLOQUEADO' if motivos else 'APROVADO'
    det['motivos'] = motivos
    return det

# ================= E7 =================
log('=== E7 falha de fonte ===')
e7 = {'criterio': 'E7 fonte ausente/atrasada detectada, bloqueia/avisa, nenhuma substituicao silenciosa, arquivo/versao/licenca registrados',
      'gate': 'existencia + SHA-256 vs inventario/fontes.json + nome interno vs pedido + licenca confirmada + shaping HB sem .notdef + Pillow carrega; falha => BLOQUEADO antes do render, sem fallback',
      'casos': {}}

# (a1) inexistente
inex = str(ROOT/'controles/e7_fonte_inexistente.ttf')
assert not Path(inex).exists()
g = gate('Caveat', inex); e7['casos']['inexistente'] = g
hb, rc, _ = hb_shape([('miss', inex, SIZE, '-', 0, TEXTO)])
e7['casos']['inexistente']['rota_hb_crua'] = {'registro': hb.get('miss'), 'exit_code_helper': rc,
    'nota': 'helper HB emite {"error":"FT_New_Face"} mas exit 0: quem nao checa o registro segue em silencio'}
e7['casos']['inexistente']['rota_pillow_crua'] = pillow_probe(inex)
log('inexistente:', g['decisao'], g['motivos'])

# (a2) corrompida: copias truncadas dentro da pasta isolada
src = Path(CAVEAT).read_bytes()
for n, rot in [(4096, 'corrompida_truncada_4k'), (65536, 'corrompida_truncada_64k')]:
    dst = ROOT/f'controles/e7_caveat_truncada_{n}.ttf'; dst.write_bytes(src[:n])
    g = gate('Caveat', str(dst), esperado_sha=cand[CAVEAT]['sha256'], licenca_override=cand[CAVEAT]['licenca_evidencia'])
    hb, rc, _ = hb_shape([('t', str(dst), SIZE, '-', 0, TEXTO)])
    g['rota_hb_crua'] = {'registro_resumo': {k: hb['t'].get(k) for k in ('error', 'total_x_advance', 'has_fvar')},
                         'exit_code_helper': rc}
    g['rota_pillow_crua'] = pillow_probe(str(dst))
    g['origem'] = f'copia dos primeiros {n} de {len(src)} bytes de Caveat[wght].ttf, gerada nesta pasta'
    e7['casos'][rot] = g
    log(rot + ':', g['decisao'], '| HB cru:', g['rota_hb_crua']['registro_resumo'], '| Pillow cru ok:', g['rota_pillow_crua']['ok'],
        g['rota_pillow_crua'].get('getname'))

# (a3) sem cobertura PT
for path, fam, rot in [(SYMBOLS2, 'Noto Sans Symbols2', 'sem_cobertura_symbols2'),
                       (INTER_CYR, 'Inter Variable', 'sem_cobertura_inter_cyrillic_subset')]:
    g = gate(fam, path, exigir_licenca=False)  # isola cobertura; licenca registrada a parte
    g['licenca_no_inventario'] = {'candidata': path in cand, 'evidencia': cand[path].get('licenca_evidencia') if path in cand else 'so no inventario_completo_resumo, sem registro de licenca'}
    hb, rc, _ = hb_shape([('s', path, SIZE, '-', 0, TEXTO)])
    g['rota_hb_crua'] = {'glyph_ids': [x['glyph_id'] for x in hb['s'].get('glyphs', [])],
                         'total_x_advance_1_64px': hb['s'].get('total_x_advance')}
    g['rota_pillow_crua'] = pillow_probe(path)
    g['nota'] = 'Pillow carrega e mede sem erro (.notdef silencioso); so o gate (cmap/shaping glyph_id=0) bloqueia'
    e7['casos'][rot] = g
    log(rot + ':', g['decisao'], g['motivos'], '| Pillow cru ok:', g['rota_pillow_crua']['ok'])

# nuance: Abril Fatface sem combinantes no cmap, mas ccmp compoe NFD -> gate decisivo e .notdef pos-shaping
nfd = unicodedata.normalize('NFD', TEXTO)
hb, _, _ = hb_shape([('abr_nfd', ABRIL, SIZE, '-', 0, nfd), ('abr_nfc', ABRIL, SIZE, '-', 0, TEXTO)])
e7['nuance_cmap_vs_shaping'] = {
    'fonte': ABRIL, 'faltantes_cmap_inventario': cand[ABRIL]['cobertura_corpus']['faltantes'],
    'nfd_glyph_names': [x['glyph_name'] for x in hb['abr_nfd']['glyphs']],
    'nfc_glyph_names': [x['glyph_name'] for x in hb['abr_nfc']['glyphs']],
    'conclusao': 'cmap cru reprovaria NFD a toa (ccmp compoe c+U+0327/a+U+0303); cobertura decisiva = .notdef apos shaping, cmap = aviso'}
log('nuance Abril NFD glyphs:', e7['nuance_cmap_vs_shaping']['nfd_glyph_names'])

# (a4) atrasada: ausente no gate -> bloqueia; quando chega, revalidacao aprova (sem ter substituido)
link = ROOT/'controles/e7_fonte_atrasada.ttf'
if link.is_symlink() or link.exists(): link.unlink()
g_antes = gate('Caveat', str(link))
link.symlink_to(CAVEAT)
g_depois = gate('Caveat', str(link), esperado_sha=cand[CAVEAT]['sha256'], licenca_override=cand[CAVEAT]['licenca_evidencia'])
link.unlink()
e7['casos']['atrasada'] = {'antes_da_chegada': g_antes, 'apos_chegada_revalidada': g_depois,
    'nota': 'symlink temporario nesta pasta simulando chegada tardia, removido apos o teste; enquanto ausente, bloqueio (nao espera com fallback)'}
log('atrasada antes:', g_antes['decisao'], 'depois:', g_depois['decisao'])

# (c) substituicao silenciosa via fontconfig
subs = []
for pedido in ['Caveat', 'Pacifico', 'FonteInexistenteXYZ123', 'Noto Sans']:
    pr = subprocess.run(['fc-match', '-f', '%{family}|%{file}|%{style}\n', pedido],
                        capture_output=True, text=True)
    fam, arq, estilo = pr.stdout.strip().split('|')
    g = gate(pedido, arq)
    subs.append({'pedido': pedido, 'fc_match_exit': pr.returncode, 'fc_match_stderr': pr.stderr.strip(),
                 'familia_devolvida': fam, 'arquivo_devolvido': arq, 'estilo': estilo,
                 'pillow_cru_no_arquivo_devolvido': pillow_probe(arq),
                 'gate': {'decisao': g['decisao'], 'motivos': g['motivos']}})
    log(f'fc-match {pedido!r} -> {fam!r} {arq} exit={pr.returncode} gate={g["decisao"]}')
e7['substituicao_silenciosa_fontconfig'] = {
    'comando': "fc-match -f '%{family}|%{file}|%{style}' <pedido>", 'casos': subs,
    'conclusao': 'fontconfig devolve Noto Sans p/ Caveat/Pacifico/inexistente com exit 0 e sem aviso; Pillow desenha a errada sem erro; gate detecta nome interno != pedido e bloqueia. Controle Noto Sans aprova.'}

# (b) SHA/versao/licenca das fontes B/C/D (+ Caveat E11)
fontes_bcd = {
    'B noto_sans': '/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf',
    'B noto_serif': '/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf',
    'B dejavu_sans': '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',
    'B liberation_sans': '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf',
    'C noto_sans_bold': '/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf',
    'D montserrat_wght': '/home/hatch/workspace/mpb-projeto/projeto/MPB/biblioteca/fontes/montserrat/Montserrat[wght].ttf',
    'D fraunces': '/home/hatch/workspace/mpb-projeto/projeto/MPB/biblioteca/fontes/fraunces/Fraunces[SOFT,WONK,opsz,wght].ttf',
    'E caveat_wght': CAVEAT}
dados_fontes_b = json.loads((ROOT/'dados/fontes.json').read_text())
verif = []
for rot, path in fontes_bcd.items():
    c = cand.get(path); real = sha_file(path)
    viz = c.get('arquivos_licenca_vizinhos') or []
    row = {'frente': rot, 'arquivo': path, 'sha256_real': real, 'sha256_inventario': c['sha256'] if c else None,
           'sha_confere': bool(c) and real == c['sha256'], 'bytes_real': Path(path).stat().st_size,
           'bytes_inventario': c['bytes'] if c else None,
           'nome_interno': c['nome_interno'] if c else None,
           'licenca_confirmada': licenca_confirmada(c),
           'licenca_evidencia': c.get('licenca_evidencia') if c else None,
           'arquivos_licenca_vizinhos_existem': {v: Path(v).exists() for v in viz}}
    verif.append(row)
    log(rot, 'sha_confere', row['sha_confere'], 'licenca', row['licenca_confirmada'],
        (c['nome_interno']['versao_name'] if c else '-'))
e7['verificacao_fontes_b_c_d_e'] = verif
e7['dados_fontes_frente_b_confere'] = {
    k: {'path': v['path'], 'sha_dados': v['sha256'], 'sha_real': sha_file(v['path']),
        'confere': v['sha256'] == sha_file(v['path'])} for k, v in dados_fontes_b.items()}

e7_ok = (all(e7['casos'][k]['decisao'] == 'BLOQUEADO' for k in
             ['inexistente', 'corrompida_truncada_4k', 'corrompida_truncada_64k',
              'sem_cobertura_symbols2', 'sem_cobertura_inter_cyrillic_subset'])
         and e7['casos']['atrasada']['antes_da_chegada']['decisao'] == 'BLOQUEADO'
         and e7['casos']['atrasada']['apos_chegada_revalidada']['decisao'] == 'APROVADO'
         and all(s['gate']['decisao'] == ('APROVADO' if s['pedido'] == 'Noto Sans' else 'BLOQUEADO') for s in subs)
         and all(v['sha_confere'] and v['licenca_confirmada'] for v in verif)
         and all(v['confere'] for v in e7['dados_fontes_frente_b_confere'].values()))
e7['veredito'] = 'PASS' if e7_ok else 'FAIL'
e7['achados_rotas_cruas'] = [
    'HB/FreeType: fonte ausente/truncada 4k => {"error":"FT_New_Face"} mas helper exit 0 (precisa checar registro)',
    'HB/Pillow: truncada 64k carrega degradada em silencio (Pillow getname=(None,None), has_fvar=false); so SHA+nome do gate pega',
    'Pillow: sem cobertura carrega e mede .notdef sem erro; substituida via fc-match desenha sem erro',
    'fontconfig: troca familia em silencio (exit 0, sem stderr)']
log('E7 veredito:', e7['veredito'])
dump(e7, 'dados/e7_resultados.json')

# prancha E7 substituicao
from PIL import Image, ImageDraw, ImageFont
def label_font(sz=26): return ImageFont.truetype(NOTO, sz, layout_engine=ImageFont.Layout.RAQM)
sheet = Image.new('RGB', (1100, 560), 'white'); d = ImageDraw.Draw(sheet)
d.text((30, 20), 'E7 substituicao silenciosa: pedido "Caveat", texto "coração"', font=label_font(30), fill='black')
fc_file = subs[0]['arquivo_devolvido']
f_wrong = ImageFont.truetype(fc_file, 110, layout_engine=ImageFont.Layout.RAQM)
f_real = ImageFont.truetype(CAVEAT, 110, layout_engine=ImageFont.Layout.RAQM)
d.text((30, 90), f'via fc-match (silencioso): {fc_file}', font=label_font(22), fill=(180, 0, 0))
d.text((30, 130), TEXTO, font=f_wrong, fill='black')
d.text((30, 300), 'Caveat real (arquivo do inventario, gate aprovado):', font=label_font(22), fill=(0, 120, 0))
d.text((30, 340), TEXTO, font=f_real, fill='black')
d.text((30, 500), 'Gate: nome interno "Noto Sans" != pedido "Caveat" => BLOQUEADO, sem render', font=label_font(24), fill='black')
sheet.save(ROOT/'frames/e7_prancha_substituicao.png')
log('prancha e7 salva')

# ================= E11 =================
log('=== E11 Caveat manuscrita ===')
c_cav = cand[CAVEAT]
e11 = {'criterio': 'E11 features prometidas aparecem na rota; gesto/conexao sobrevive ao regime de animacao ou regime muda para palavra inteira declarado',
       'fonte_escolhida': {'arquivo': CAVEAT, 'sha256_real': sha_file(CAVEAT), 'sha256_inventario': c_cav['sha256'],
                           'sha_confere': sha_file(CAVEAT) == c_cav['sha256'], 'bytes': c_cav['bytes'],
                           'nome_interno': c_cav['nome_interno'], 'variavel': c_cav['variavel_binario'],
                           'cobertura_faltantes': c_cav['cobertura_corpus']['faltantes'],
                           'licenca_confirmada': licenca_confirmada(c_cav),
                           'licenca_evidencia': c_cav['licenca_evidencia'],
                           'arquivos_licenca_vizinhos': c_cav.get('arquivos_licenca_vizinhos')},
       'gate': gate('Caveat', CAVEAT)}
info = json.loads(subprocess.run([str(HBVAR), 'info', CAVEAT], capture_output=True, text=True).stdout)
e11['info_hb_ft'] = info
from fontTools.ttLib import TTFont
tt = TTFont(CAVEAT)
def feats(tag):
    return sorted({r.FeatureTag for r in tt[tag].table.FeatureList.FeatureRecord}) if tag in tt else []
e11['features_tabelas'] = {'GSUB_inventario': c_cav['features']['GSUB'], 'GPOS_inventario': c_cav['features']['GPOS'],
                           'GSUB_fonttools': feats('GSUB'), 'GPOS_fonttools': feats('GPOS'),
                           'ausentes_nao_prometidas': [t for t in ['swsh', 'init', 'medi', 'fina', 'hlig', 'titl']
                                                       if t not in feats('GSUB')]}
log('Caveat gate', e11['gate']['decisao'], 'GSUB', feats('GSUB'), 'GPOS', feats('GPOS'))

# bateria de features (efeito real no shaping HB)
bateria = [('default', '-', 'coração aflição'), ('calt=0', 'calt=0', 'coração aflição'),
           ('liga=0', 'liga=0', 'aflição fi ffi fl'), ('dlig=1', 'dlig=1', 'st ct'),
           ('salt=1', 'salt=1', TEXTO), ('ss01=1', 'ss01=1', TEXTO), ('ss02=1', 'ss02=1', TEXTO),
           ('swsh=1_ausente', 'swsh=1', TEXTO), ('frac=1', 'frac=1', '1/2 3/4'),
           ('ordn=1', 'ordn=1', '1o 2a'), ('subs=1', 'subs=1', 'H2O'), ('sups=1', 'sups=1', 'x2'),
           ('kern=0', 'kern=0', 'coração AV To'), ('case=1', 'case=1', 'CORAÇÃO')]
hb, _, _ = hb_shape([(f'f{i}', CAVEAT, SIZE, feat, 0, txt) for i, (_, feat, txt) in enumerate(bateria)])
e11['bateria_features'] = [{'caso': nome, 'features': feat, 'texto': txt,
                            'total_px': hb[f'f{i}']['total_x_advance'] / 64,
                            'glyph_names': [g['glyph_name'] for g in hb[f'f{i}']['glyphs']]}
                           for i, (nome, feat, txt) in enumerate(bateria)]
for b in e11['bateria_features']: log('feat', b['caso'], b['total_px'], b['glyph_names'])

# shaping palavra PT NFC/NFD + substrings isoladas (re-shaping por unidade)
hb, _, _ = hb_shape([('nfc', CAVEAT, SIZE, '-', 0, TEXTO), ('nfd', CAVEAT, SIZE, '-', 0, nfd),
                     ('nfc_cl2', CAVEAT, SIZE, '-', 2, TEXTO)] +
                    [(f'iso{i}', CAVEAT, SIZE, '-', 0, ch) for i, ch in enumerate(TEXTO)])
whole = hb['nfc']
iso = [{'char': ch, 'glyph_names_isolado': [g['glyph_name'] for g in hb[f'iso{i}']['glyphs']],
        'glyph_name_na_palavra': whole['glyphs'][i]['glyph_name'],
        'advance_isolado_px': hb[f'iso{i}']['total_x_advance'] / 64,
        'advance_na_palavra_px': whole['glyphs'][i]['x_advance'] / 64,
        'unsafe_to_break_na_palavra': whole['glyphs'][i]['unsafe_to_break']}
       for i, ch in enumerate(TEXTO)]
e11['shaping_palavra'] = {
    'texto': TEXTO, 'size_px': SIZE, 'total_px': whole['total_x_advance'] / 64,
    'glyphs': whole['glyphs'],
    'nfd_glyph_names': [g['glyph_name'] for g in hb['nfd']['glyphs']],
    'nfd_total_px': hb['nfd']['total_x_advance'] / 64,
    'nfd_igual_nfc_glifos': [g['glyph_name'] for g in hb['nfd']['glyphs']] == [g['glyph_name'] for g in whole['glyphs']],
    'isolado_vs_palavra': iso,
    'perdas_re_shaping_substring': [f"{x['char']}: {x['glyph_name_na_palavra']} -> {x['glyph_names_isolado']}"
                                    for x in iso if x['glyph_names_isolado'] != [x['glyph_name_na_palavra']]],
    'soma_advances_isolados_px': sum(x['advance_isolado_px'] for x in iso)}
log('palavra total px', e11['shaping_palavra']['total_px'], 'soma isolados', e11['shaping_palavra']['soma_advances_isolados_px'],
    'perdas', e11['shaping_palavra']['perdas_re_shaping_substring'])

# renders hb_var (mesma rota HB+FT, glifos por glyph_id do shaping inteiro)
W, H, OX, OY = 900, 320, 40, 210
def render_hbvar(nome, feats_s='-', pos='-', oy=OY, texto=TEXTO):
    pgm = ROOT/f'frames/{nome}.pgm'
    pr = subprocess.run([str(HBVAR), 'render', CAVEAT, str(SIZE), 'ft', '-', feats_s, texto,
                         str(pgm), str(W), str(H), str(OX), str(oy), pos, '-'],
                        capture_output=True, text=True)
    meta = json.loads(pr.stdout); meta['pgm'] = str(pgm); meta['pgm_sha256'] = sha_file(pgm)
    Image.open(pgm).convert('RGB').save(ROOT/f'frames/{nome}.png')
    return meta
abs_pos = ';'.join(f"{g['abs_x']},{g['abs_y']}" for g in whole['glyphs'])
dy = [-78, -58, -40, -26, -14, -6, 0]  # entrada stagger: glifos abaixo da baseline (fy negativo)
stag_pos = ';'.join(f"{g['abs_x']},{g['abs_y'] + dy[i] * 64}" for i, g in enumerate(whole['glyphs']))
ctrl = render_hbvar('e11_controle_palavra_inteira')
rep_glifo = render_hbvar('e11_repouso_por_glifo_glyphid', pos=abs_pos)
stag = render_hbvar('e11_stagger_por_glifo_glyphid', pos=stag_pos)
palavra_desl = render_hbvar('e11_palavra_inteira_deslocada', oy=OY + 46)
def pgm_arr(meta): return __import__('numpy').asarray(Image.open(meta['pgm']).convert('L'), dtype='int16')
import numpy as np
from scipy import ndimage
def ink_stats(meta):
    a = pgm_arr(meta); ink = a < 128
    lab, n = ndimage.label(ink, structure=np.ones((3, 3)))
    ys, xs = np.where(ink)
    return {'componentes_tinta': int(n), 'ink_bbox': [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())],
            'pixels_tinta': int(ink.sum())}
def gaps(meta):
    gs = meta['glyphs']; out = []
    for a, b in zip(gs, gs[1:]):
        a_right = a['pos_x_px'] + a['bitmap_left'] + a['bitmap_w']
        b_left = b['pos_x_px'] + b['bitmap_left']
        out.append(round(b_left - a_right, 2))
    return out
e11['renders'] = {
    'controle_palavra_inteira': {**{k: ctrl[k] for k in ('pgm', 'pgm_sha256', 'total_px', 'ink_bbox_px')}, **ink_stats(ctrl), 'gaps_tinta_vizinhos_px': gaps(ctrl)},
    'repouso_por_glifo_glyphid': {**{k: rep_glifo[k] for k in ('pgm', 'pgm_sha256', 'total_px', 'ink_bbox_px')}, **ink_stats(rep_glifo)},
    'stagger_por_glifo_glyphid_meio': {**{k: stag[k] for k in ('pgm', 'pgm_sha256', 'total_px', 'ink_bbox_px')}, **ink_stats(stag), 'dy_px': dy, 'gaps_tinta_vizinhos_px': gaps(stag)},
    'palavra_inteira_deslocada': {**{k: palavra_desl[k] for k in ('pgm', 'pgm_sha256', 'total_px', 'ink_bbox_px')}, **ink_stats(palavra_desl), 'gaps_tinta_vizinhos_px': gaps(palavra_desl)}}
dif_rep = int(np.abs(pgm_arr(ctrl) - pgm_arr(rep_glifo)).max())
e11['repouso'] = {'por_glifo_glyphid_vs_controle_max_dif_pixel': dif_rep,
                  'pgm_identico': ctrl['pgm_sha256'] == rep_glifo['pgm_sha256']}
log('repouso glifo vs controle maxdif', dif_rep, 'componentes ctrl/stag/palavra',
    e11['renders']['controle_palavra_inteira']['componentes_tinta'],
    e11['renders']['stagger_por_glifo_glyphid_meio']['componentes_tinta'],
    e11['renders']['palavra_inteira_deslocada']['componentes_tinta'],
    'gaps ctrl', e11['renders']['controle_palavra_inteira']['gaps_tinta_vizinhos_px'])

# regime substring Pillow (metodo frente C): repouso e stagger re-shapeando unidade
f_pil = ImageFont.truetype(CAVEAT, SIZE, layout_engine=ImageFont.Layout.RAQM)
def pillow_render(nome, modo):
    img = Image.new('L', (W, H), 255); dd = ImageDraw.Draw(img)
    if modo == 'inteira':
        dd.text((OX, OY), TEXTO, font=f_pil, fill=0, anchor='ls')
    else:
        for i, ch in enumerate(TEXTO):
            off = dy[i] if modo == 'stagger' else 0
            dd.text((OX + whole['glyphs'][i]['abs_x'] / 64, OY - off), ch, font=f_pil, fill=0, anchor='ls')
    img.save(ROOT/f'frames/{nome}.png'); return img
pil_inteira = pillow_render('e11_pillow_palavra_inteira', 'inteira')
pil_rep = pillow_render('e11_pillow_repouso_substring', 'repouso')
pil_stag = pillow_render('e11_pillow_stagger_substring', 'stagger')
a1 = np.asarray(pil_inteira, dtype='int16'); a2 = np.asarray(pil_rep, dtype='int16')
e11['pillow_substring'] = {
    'getlength_palavra_px': f_pil.getlength(TEXTO),
    'soma_getlength_isolados_px': sum(f_pil.getlength(ch) for ch in TEXTO),
    'repouso_substring_vs_inteira_pixels_diferentes': int((np.abs(a1 - a2) > 0).sum()),
    'repouso_substring_vs_inteira_max_dif': int(np.abs(a1 - a2).max()),
    'nota': 're-shaping por substring perde calt (r.ss01/a.ss01 -> r/a) e muda largura/repouso; nao e o mesmo desenho'}
log('pillow substring repouso pixels dif', e11['pillow_substring']['repouso_substring_vs_inteira_pixels_diferentes'],
    'largura palavra/isolados', e11['pillow_substring']['getlength_palavra_px'],
    e11['pillow_substring']['soma_getlength_isolados_px'])

# pranchas
def prancha(nome, linhas, largura=1100):
    lh = 300; sheet = Image.new('RGB', (largura, lh * len(linhas) + 10), 'white'); dd = ImageDraw.Draw(sheet)
    for i, (rot, img) in enumerate(linhas):
        y = i * lh + 6
        dd.text((24, y), rot, font=label_font(24), fill='black')
        sheet.paste(img.convert('RGB').resize((900, 240)), (24, y + 42))
    sheet.save(ROOT/f'frames/{nome}.png'); log('prancha', nome, sheet.size)
prancha('e11_prancha_regimes', [
    ('1 controle: palavra inteira (HB+FT, glyph_ids do shaping inteiro)', Image.open(ctrl['pgm'])),
    ('2 repouso por glifo (glyph_id+pos shaped): identico ao controle', Image.open(rep_glifo['pgm'])),
    ('3 stagger por glifo meio-entrada (glyph_id): gesto/alinhamento quebra', Image.open(stag['pgm'])),
    ('4 palavra inteira deslocada (regime declarado): gesto preservado', Image.open(palavra_desl['pgm'])),
    ('5 repouso substring re-shaped (Pillow): perde calt r.ss01/a.ss01', pil_rep),
    ('6 stagger substring (Pillow): perde calt + quebra gesto', pil_stag)])
feat_rows = []
for nome, feats_s, txt in [('default calt+liga', '-', 'coração aflição'), ('calt=0', 'calt=0', 'coração aflição'),
                           ('liga=0', 'liga=0', 'aflição fi ffi'), ('salt=1', 'salt=1', TEXTO),
                           ('ss02=1', 'ss02=1', TEXTO), ('frac=1', 'frac=1', '1/2 3/4')]:
    m = render_hbvar('e11_feat_' + nome.split()[0].replace('=', ''), feats_s=feats_s, texto=txt)
    feat_rows.append((f'{nome}: {txt}', Image.open(m['pgm'])))
prancha('e11_prancha_features', feat_rows)

features_ok = (e11['bateria_features'][0]['glyph_names'] != e11['bateria_features'][1]['glyph_names']  # calt
               and 'f_l' in e11['bateria_features'][0]['glyph_names']                                  # liga
               and e11['bateria_features'][4]['glyph_names'] != [g['glyph_name'] for g in whole['glyphs']])  # salt
e11['veredito'] = 'PASS' if (e11['gate']['decisao'] == 'APROVADO' and features_ok
                             and e11['repouso']['pgm_identico']) else 'FAIL'
e11['regime_declarado'] = (
    'PALAVRA INTEIRA como unidade de animacao p/ Caveat (manuscrita): calt/liga vivem no shaping da palavra '
    '(r.ss01/a.ss01, f_l, i.ss02; unsafe_to_break em o/r/a). Stagger por glifo SO com glyph_ids+posicoes do '
    'shaping inteiro (repouso byte-identico ao controle provado), sabendo que durante o deslocamento o gesto/'
    'alinhamento manuscrita quebra (prancha linha 3). Re-shaping por substring PROIBIDO: perde calt e muda '
    'largura/repouso (linhas 5-6). swsh/init/medi/fina ausentes na fonte: nao prometidos.')
log('E11 veredito:', e11['veredito'])
dump(e11, 'dados/e11_resultados.json')
dump({'palavra': whole, 'nfd': hb.get('nfd')}, 'shaping/e11_shaping.json')

# manifest dos artefatos novos
artefatos = ['scripts/frente_e.py', 'dados/e7_resultados.json', 'dados/e11_resultados.json',
             'shaping/e11_shaping.json', 'frames/e7_prancha_substituicao.png',
             'frames/e11_prancha_regimes.png', 'frames/e11_prancha_features.png',
             'controles/e7_caveat_truncada_4096.ttf', 'controles/e7_caveat_truncada_65536.ttf']
artefatos += [f'frames/{n}.{ext}' for n in ['e11_controle_palavra_inteira', 'e11_repouso_por_glifo_glyphid',
              'e11_stagger_por_glifo_glyphid', 'e11_palavra_inteira_deslocada'] for ext in ('pgm', 'png')]
artefatos += [f'frames/e11_{n}.png' for n in ['pillow_palavra_inteira', 'pillow_repouso_substring', 'pillow_stagger_substring']]
artefatos += sorted(str(p.relative_to(ROOT)) for p in (ROOT/'frames').glob('e11_feat_*.png'))
artefatos += sorted(str(p.relative_to(ROOT)) for p in (ROOT/'frames').glob('e11_feat_*.pgm'))
(ROOT/'logs/frente_e.log').write_text('\n'.join(LOG) + '\n')
artefatos.append('logs/frente_e.log'); artefatos.append('logs/frente_e_hb.stderr.log')
manifest = {'frente': 'E (E7+E11)', 'vereditos': {'E7': e7['veredito'], 'E11': e11['veredito']},
            'arquivos': [{'file': a, 'sha256': sha_file(ROOT/a), 'bytes': (ROOT/a).stat().st_size}
                         for a in artefatos]}
dump(manifest, 'dados/frente_e_manifest.json')
log('manifest arquivos:', len(manifest['arquivos']))
(ROOT/'logs/frente_e.log').write_text('\n'.join(LOG) + '\n')
for a in manifest['arquivos']:
    if a['file'] == 'logs/frente_e.log':
        a['sha256'] = sha_file(ROOT/a['file']); a['bytes'] = (ROOT/a['file']).stat().st_size
dump(manifest, 'dados/frente_e_manifest.json')
print('sha manifest:', sha_file(ROOT/'dados/frente_e_manifest.json'))
print(json.dumps({'E7': e7['veredito'], 'E11': e11['veredito']}))
