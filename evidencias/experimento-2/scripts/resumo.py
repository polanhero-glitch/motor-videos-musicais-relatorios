import json,os,hashlib,statistics
R=os.path.expanduser('~/workspace/motor-validacao/experimento-2')
hb=json.load(open(f'{R}/shaping/harfbuzz.json')); an=json.load(open(f'{R}/shaping/analise.json'))
pil=json.load(open(f'{R}/shaping/pillow.json')); pan=json.load(open(f'{R}/shaping/pango.json'))
chr_=json.load(open(f'{R}/shaping/chrome.json'))
def hbw(cid,fk): return next(r['total_width_px'] for r in hb if r['id']==f'{cid}|{fk}|default|cl0')
cross=[]
for fk in ('noto_sans','noto_serif','dejavu_sans','liberation_sans'):
    for cid in [r['id'].split('|')[0] for r in hb if r['id'].endswith(f'|{fk}|default|cl0')]:
        base=hbw(cid,fk)
        p_raqm=next((x['getlength_px'] for x in pil if x.get('item')==cid and x['font']==fk and x['engine']=='raqm'),None)
        p_basic=next((x['getlength_px'] for x in pil if x.get('item')==cid and x['font']==fk and x['engine']=='basic'),None)
        pg=next((x['total_width_px'] for x in pan if x['id']==f'{cid}|{fk}|default'),None)
        fam={'noto_sans':"'Noto Sans'",'noto_serif':"'Noto Serif'",'dejavu_sans':"'DejaVu Sans'",'liberation_sans':"'Liberation Sans'"}[fk]
        ch=next((x['canvas_measureText']['width'] for x in chr_['rows'] if x['item']==cid and x['font_family']==fam),None)
        cross.append({'item':cid,'font':fk,'harfbuzz_px':base,'pillow_raqm_px':p_raqm,'pillow_basic_px':p_basic,
          'pango_px':pg,'chrome_canvas_px':ch,
          'delta_raqm':round(p_raqm-base,3) if p_raqm else None,'delta_basic':round(p_basic-base,3) if p_basic else None,
          'delta_pango':round(pg-base,3) if pg else None,'delta_chrome':round(ch-base,3) if ch else None})
json.dump(cross,open(f'{R}/shaping/comparacao_rotas.json','w'),ensure_ascii=False,indent=1)
def agg(key):
    v=[abs(c[key]) for c in cross if c[key] is not None]
    return {'n':len(v),'max_abs_delta_px':max(v),'mean_abs_delta_px':round(statistics.mean(v),4),
            'items_over_0.5px':sum(1 for x in v if x>0.5)}
neg=an['negative_control']
summary={
 'cross_route_width_vs_harfbuzz':{k:agg(k) for k in ('delta_raqm','delta_basic','delta_pango','delta_chrome')},
 'negative_control':{
   'codepoint':{'detected':sum(1 for x in neg if x['unit']=='codepoint' and x['detected']),'of':sum(1 for x in neg if x['unit']=='codepoint'),
     'max_abs_width_error_px':max(abs(x['width_error_px']) for x in neg if x['unit']=='codepoint')},
   'grapheme':{'detected':sum(1 for x in neg if x['unit']=='grapheme' and x['detected']),'of':sum(1 for x in neg if x['unit']=='grapheme'),
     'max_abs_width_error_px':max(abs(x['width_error_px']) for x in neg if x['unit']=='grapheme')},
   'worst':sorted(neg,key=lambda x:-abs(x['width_error_px']))[:8]},
 'kerning_liga_noto_sans':[x for x in an['kerning_liga'] if x['font']=='noto_sans'],
 'kerning_liga_liberation':[x for x in an['kerning_liga'] if x['font']=='liberation_sans'],
 'many_to_many_count_noto':len(an['many_to_many']),
 'many_to_many_sample':an['many_to_many'][:20],
 'nfc_nfd':{'items':len(an['nfc_vs_nfd']),'same_glyph_ids':sum(1 for x in an['nfc_vs_nfd'] if x['same_glyph_ids']),
   'max_abs_width_delta_px':max(abs(x['width_delta_px']) for x in an['nfc_vs_nfd']),
   'different':[x for x in an['nfc_vs_nfd'] if not x['same_glyph_ids']][:10]},
 'syllable_boundary_crossings':[x for x in an['syllables'] if x['boundary_crosses_indivisible_cluster_bytes']],
 'variable_font':{'status':'BLOQUEADO_E6','detail':'nenhuma fonte com tabela fvar: varredura fontTools de 1845 arquivos em /usr/share/fonts = 0 fvar; fontes do corpus has_fvar=false no dump HB. Sem baixar/instalar (proibido nesta frente), eixos min/default/max, layout fixo vs reflow nao executados.'},
 'cluster_levels':{}}
for cl in ('cl0','cl1','cl2'):
    rows=[r for r in hb if r['id'].endswith(f'|noto_sans|default|{cl}')]
    summary['cluster_levels'][cl]={'rows':len(rows),'total_glyphs':sum(len(r['glyphs']) for r in rows),
      'distinct_clusters_total':sum(len({g['cluster_byte'] for g in r['glyphs']}) for r in rows)}
json.dump(summary,open(f'{R}/shaping/resumo.json','w'),ensure_ascii=False,indent=1)
print(json.dumps(summary,ensure_ascii=False,indent=1)[:9000])
