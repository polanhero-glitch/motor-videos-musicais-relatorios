#!/usr/bin/env python3
# Frente B Exp2: shaping/oraculo/clusters. Sem rede, sem instalacao. Escreve so na pasta isolada.
import unicodedata, json, csv, hashlib, subprocess, time, resource, os, sys, itertools
ROOT=os.path.expanduser('~/workspace/motor-validacao/experimento-2')
FONTS={
 'noto_sans':'/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf',
 'noto_serif':'/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf',
 'dejavu_sans':'/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',
 'liberation_sans':'/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'}
PANGO_DESC={'noto_sans':'Noto Sans 75','noto_serif':'Noto Serif 75','dejavu_sans':'DejaVu Sans 75','liberation_sans':'Liberation Sans 75'} # 75pt@96dpi=100px
SIZE=100
# Corpus extraido do plano E2 §7.1-7.2 (linhas 808-1410 do PLANO-ETAPA-2)
RAW=[
 ('acentos','coração'),('acentos','manhã'),('acentos','açaí'),('acentos','açúcar'),('acentos','ônibus'),
 ('acentos','avô'),('acentos','avó'),('acentos','pãozinho'),('acentos','história'),('acentos','saudade'),
 ('acentos','você'),('acentos','também'),('acentos','órfão'),('acentos','índice'),
 ('cobertura','ÁÉÎÕÜ ÇÃÕ ÀÈÌÒÙ'),
 ('frase','meu coração não aguenta'),('frase','a manhã de açúcar e café'),('frase','você também vai voltar'),
 ('frase_longa','meu coração não aguenta a manhã de açúcar e café você também vai voltar'),
 ('kern','AV'),('kern','To'),('kern','Va'),('kern','Yo'),('kern','r.'),('kern','Tô'),
 ('kern','AVENIDA'),('kern','Tom'),('kern','Valsa'),
 ('liga','fi'),('liga','fl'),('liga','ffi'),('liga','filho'),('liga','flor'),('liga','ofício'),('liga','aflição'),
 ('silabas','rua'),('silabas','chuva'),('silabas','quero'),('silabas','água'),
 ('contraforma','a e s o ç ã'),
 ('pontuacao',"d'água"),('pontuacao','— coração!'),('pontuacao','coração…'),
 ('pontuacao','“coração” (saudade) coração-saudade'),
 ('combinante_explicito','lingüiça'),
 ('estresse','A\u0303'),('estresse','a\u0301\u0303'),('estresse','fi\u0301'),
]
SYLLABLES={'saudade':['sau','da','de'],'coração':['co','ra','ção'],'história':['his','tó','ria'],
 'pãozinho':['pão','zi','nho'],'açaí':['a','ça','í'],'manhã':['ma','nhã'],'chuva':['chu','va'],
 'filho':['fi','lho'],'quero':['que','ro'],'água':['á','gua'],'rua':['ru','a'],'ofício':['o','fí','cio'],
 'aflição':['a','fli','ção'],'flor':['flor'],'AVENIDA':['A','VE','NI','DA']}
def sha(b): return hashlib.sha256(b).hexdigest()
def graphemes(s):
    out=[]
    for ch in s:
        if out and (unicodedata.combining(ch) or ch in '\u200d\ufe0f'): out[-1]+=ch
        else: out.append(ch)
    return out
def mapping(s):
    nfc=unicodedata.normalize('NFC',s); nfd=unicodedata.normalize('NFD',s)
    def desc(t):
        bs=t.encode('utf-8'); cps=[]; byte=0
        for i,ch in enumerate(t):
            bl=len(ch.encode('utf-8'))
            cps.append({'cp_index':i,'char':ch,'codepoint':'U+%04X'%ord(ch),'name':unicodedata.name(ch,'?'),
                        'byte_start':byte,'byte_end':byte+bl,'combining_class':unicodedata.combining(ch)})
            byte+=bl
        gr=[]; cp=0; byte=0
        for g in graphemes(t):
            gr.append({'grapheme':g,'cp_start':cp,'cp_end':cp+len(g),'byte_start':byte,'byte_end':byte+len(g.encode())})
            cp+=len(g); byte+=len(g.encode())
        return {'text':t,'utf8_bytes':len(bs),'codepoints':cps,'graphemes':gr}
    return {'original':desc(s),'nfc':desc(nfc),'nfd':desc(nfd),
            'original_is_nfc':s==nfc,'original_is_nfd':s==nfd}
corpus=[]
for i,(cat,text) in enumerate(RAW):
    corpus.append({'id':f'c{i:02d}','category':cat,'text':text,'syllables_editorial':SYLLABLES.get(text),
                   'mapping':mapping(text)})
# variantes NFD explicitas dos acentuados (mesmo id + _nfd)
nfd_items=[]
for it in corpus:
    nfd=unicodedata.normalize('NFD',it['text'])
    if nfd!=it['text']:
        nfd_items.append({'id':it['id']+'_nfd','category':it['category']+'_nfd','text':nfd,
                          'syllables_editorial':None,'mapping':mapping(nfd),'nfc_counterpart':it['id']})
ALL=corpus+nfd_items
with open(f'{ROOT}/dados/corpus.json','w') as f: json.dump({'source':'PLANO-ETAPA-2-VALIDACAO-PRATICA.md linhas 808-1410 §7.1-7.2','items':ALL},f,ensure_ascii=False,indent=1)
fontinfo={}
from fontTools.ttLib import TTFont
for k,p in FONTS.items():
    data=open(p,'rb').read(); t=TTFont(p,lazy=True)
    feats=sorted({r.FeatureTag for r in t['GSUB'].table.FeatureList.FeatureRecord}) if 'GSUB' in t else []
    gpos=sorted({r.FeatureTag for r in t['GPOS'].table.FeatureList.FeatureRecord}) if 'GPOS' in t else []
    name=t['name'].getDebugName(4); ver=t['name'].getDebugName(5)
    fontinfo[k]={'path':p,'sha256':sha(data),'bytes':len(data),'name':name,'version':ver,
                 'upem':t['head'].unitsPerEm,'has_fvar':'fvar' in t,'gsub_features':feats,'gpos_features':gpos}
    t.close()
with open(f'{ROOT}/dados/fontes.json','w') as f: json.dump(fontinfo,f,ensure_ascii=False,indent=1)

def run_helper(exe,rows):
    inp='\n'.join('\t'.join(map(str,r)) for r in rows)+'\n'
    t0=time.perf_counter(); pr=subprocess.run([exe],input=inp,capture_output=True,text=True); dt=time.perf_counter()-t0
    return [json.loads(l) for l in pr.stdout.splitlines() if l.strip()],dt,pr.stderr

# --- Rota A: HarfBuzz+FreeType, todas fontes x corpus, cluster levels 0/1/2 na fonte principal
timing={}
rows=[]; meta=[]
for fk,fp in FONTS.items():
    for it in ALL:
        rid=f"{it['id']}|{fk}|default|cl0"; rows.append((rid,fp,SIZE,'-',0,it['text'])); meta.append(rid)
for cl in (1,2):
    for it in ALL:
        rid=f"{it['id']}|noto_sans|default|cl{cl}"; rows.append((rid,FONTS['noto_sans'],SIZE,'-',cl,it['text']))
hb,dt,err=run_helper(f'{ROOT}/scripts/hb_shape',rows); timing['harfbuzz_batch_s']=dt; timing['harfbuzz_rows']=len(rows)
open(f'{ROOT}/logs/hb_shape.stderr.log','w').write(err)
# features on/off nos pares especificos
FEAT_ITEMS=['AV','To','Va','Yo','r.','Tô','AVENIDA','fi','fl','ffi','filho','flor','ofício','aflição','coração','açaí']
feat_rows=[]
for fk,fp in FONTS.items():
    for txt in FEAT_ITEMS:
        for feat in ('kern=0','liga=0','kern=0,liga=0','mark=0','kern=1,liga=1'):
            feat_rows.append((f"feat|{fk}|{feat}|{txt}",fp,SIZE,feat,0,txt))
hb_feat,dt2,err2=run_helper(f'{ROOT}/scripts/hb_shape',feat_rows); timing['harfbuzz_features_s']=dt2
open(f'{ROOT}/logs/hb_shape_features.stderr.log','w').write(err2)
# controle negativo: cada codepoint isolado (fonte principal) + tambem grafema isolado
naive_rows=[]
for it in ALL:
    for i,ch in enumerate(it['text']):
        naive_rows.append((f"naive_cp|{it['id']}|{i}",FONTS['noto_sans'],SIZE,'kern=0,liga=0',0,ch))
    for i,g in enumerate(graphemes(it['text'])):
        naive_rows.append((f"naive_gr|{it['id']}|{i}",FONTS['noto_sans'],SIZE,'kern=0,liga=0',0,g))
hb_naive,dt3,err3=run_helper(f'{ROOT}/scripts/hb_shape',naive_rows); timing['naive_batch_s']=dt3
open(f'{ROOT}/logs/hb_shape_naive.stderr.log','w').write(err3)

def enrich(rec,text):
    # intervalos de cluster: fronteira = proximo cluster distinto (ordem logica crescente p/ LTR)
    bs=text.encode(); clusters=sorted({g['cluster_byte'] for g in rec['glyphs']})
    bounds={c:(clusters[i+1] if i+1<len(clusters) else len(bs)) for i,c in enumerate(clusters)}
    for g in rec['glyphs']:
        s,e=g['cluster_byte'],bounds[g['cluster_byte']]
        sub=bs[s:e].decode('utf-8',errors='replace')
        g['cluster_byte_end']=e; g['cluster_text']=sub
        g['cluster_codepoints']=['U+%04X'%ord(c) for c in sub]
        g['cluster_cp_count']=len(sub)
        g['relation']=('ligature_1glyph_Ncp' if len(sub)>1 and not any(unicodedata.combining(c) for c in sub)
                       else 'base+marks' if any(unicodedata.combining(c) for c in sub) else '1glyph_1cp')
        g['abs_x_px']=g['abs_x']/64; g['x_advance_px']=g['x_advance']/64
    rec['total_width_px']=rec['total_x_advance']/64
    rec['logical_order_clusters']=clusters
    rec['visual_order_clusters']=[g['cluster_byte'] for g in rec['glyphs']]
    rec['order_same']=clusters==rec['visual_order_clusters'] or sorted(rec['visual_order_clusters'])==rec['visual_order_clusters']
    return rec
text_by_id={it['id']:it['text'] for it in ALL}
for rec in hb:
    cid=rec['id'].split('|')[0]; enrich(rec,text_by_id[cid])
for rec in hb_feat:
    enrich(rec,rec['id'].split('|')[-1])
with open(f'{ROOT}/shaping/harfbuzz.json','w') as f: json.dump(hb,f,ensure_ascii=False,indent=1)
with open(f'{ROOT}/shaping/harfbuzz_features.json','w') as f: json.dump(hb_feat,f,ensure_ascii=False,indent=1)
with open(f'{ROOT}/shaping/naive_isolated.json','w') as f: json.dump(hb_naive,f,ensure_ascii=False)
# CSV achatado rota principal
with open(f'{ROOT}/shaping/harfbuzz.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['item','font','cluster_level','visual_index','glyph_id','glyph_name','cluster_byte','cluster_byte_end','cluster_text','x_advance_64','y_advance_64','x_offset_64','y_offset_64','abs_x_px','unsafe_to_break','relation'])
    for rec in hb:
        cid,fk,_,cl=rec['id'].split('|')
        for g in rec['glyphs']:
            w.writerow([cid,fk,cl,g['visual_index'],g['glyph_id'],g['glyph_name'],g['cluster_byte'],g['cluster_byte_end'],g['cluster_text'],g['x_advance'],g['y_advance'],g['x_offset'],g['y_offset'],g['abs_x_px'],g['unsafe_to_break'],g['relation']])

# --- Analises: kerning/liga, muitos-para-muitos, NFCxNFD, controle negativo, silabas
def get(cid,fk='noto_sans',cl='cl0'):
    return next(r for r in hb if r['id']==f'{cid}|{fk}|default|{cl}')
def getfeat(fk,feat,txt):
    return next(r for r in hb_feat if r['id']==f'feat|{fk}|{feat}|{txt}')
analysis={'kerning_liga':[],'many_to_many':[],'nfc_vs_nfd':[],'negative_control':[],'syllables':[]}
id_by_text={}
for it in corpus: id_by_text.setdefault(it['text'],it['id'])
for txt in FEAT_ITEMS:
    cid=id_by_text.get(txt)
    for fk in FONTS:
        base=get(cid,fk)['total_width_px'] if cid else None
        row={'text':txt,'font':fk,'default_px':base,'glyphs_default':len(get(cid,fk)['glyphs']) if cid else None}
        for feat in ('kern=0','liga=0','kern=0,liga=0','mark=0'):
            r=getfeat(fk,feat,txt); row[feat+'_px']=r['total_width_px']; row[feat+'_delta_px']=round(r['total_width_px']-base,4) if base else None
            row[feat+'_glyphs']=len(r['glyphs'])
        analysis['kerning_liga'].append(row)
for rec in hb:
    if '|noto_sans|default|cl0' in rec['id']:
        for g in rec['glyphs']:
            if g['relation']!='1glyph_1cp' or g['x_offset'] or g['y_offset']:
                analysis['many_to_many'].append({'item':rec['id'].split('|')[0],'text':text_by_id[rec['id'].split('|')[0]],
                    'glyph':g['glyph_name'],'glyph_id':g['glyph_id'],'cluster_text':g['cluster_text'],
                    'codepoints':g['cluster_codepoints'],'relation':g['relation'],
                    'x_offset_64':g['x_offset'],'y_offset_64':g['y_offset'],'x_advance_px':g['x_advance_px']})
for it in nfd_items:
    a=get(it['nfc_counterpart']); b=get(it['id'])
    analysis['nfc_vs_nfd'].append({'item':it['nfc_counterpart'],'nfc_text':text_by_id[it['nfc_counterpart']],
        'nfc_glyphs':[(g['glyph_name'],g['cluster_text']) for g in a['glyphs']],'nfc_width_px':a['total_width_px'],
        'nfd_glyphs':[(g['glyph_name'],g['cluster_text']) for g in b['glyphs']],'nfd_width_px':b['total_width_px'],
        'width_delta_px':round(b['total_width_px']-a['total_width_px'],4),
        'same_glyph_ids':[g['glyph_id'] for g in a['glyphs']]==[g['glyph_id'] for g in b['glyphs']]})
naive_by={}
for r in hb_naive: naive_by[r['id']]=r
for it in ALL:
    shaped=get(it['id'])
    for kind,units in (('codepoint',list(it['text'])),('grapheme',graphemes(it['text']))):
        parts=[naive_by[f'naive_{"cp" if kind=="codepoint" else "gr"}|{it["id"]}|{i}'] for i in range(len(units))]
        naive_w=sum(p['total_x_advance'] for p in parts)/64
        naive_glyphs=sum(len(p['glyphs']) for p in parts)
        # posicoes acumuladas ingenuas vs shaped (por unidade comparavel so largura total e contagem)
        analysis['negative_control'].append({'item':it['id'],'text':it['text'],'unit':kind,
            'shaped_width_px':shaped['total_width_px'],'naive_width_px':naive_w,
            'width_error_px':round(naive_w-shaped['total_width_px'],4),
            'width_error_pct':round(100*(naive_w-shaped['total_width_px'])/shaped['total_width_px'],3) if shaped['total_width_px'] else None,
            'shaped_glyphs':len(shaped['glyphs']),'naive_glyphs':naive_glyphs,
            'detected':abs(naive_w-shaped['total_width_px'])>0.01 or naive_glyphs!=len(shaped['glyphs'])})
for it in corpus:
    if not it['syllables_editorial']: continue
    rec=get(it['id']); bs=it['text'].encode()
    # fronteiras silabicas em bytes (NFC)
    bounds=[]; acc=''
    for s in it['syllables_editorial'][:-1]:
        acc+=s; bounds.append(len(acc.encode()))
    cluster_starts=sorted({g['cluster_byte'] for g in rec['glyphs']})
    crosses=[b for b in bounds if b not in cluster_starts]
    # agrupamento: clusters por silaba
    syl=[]; start=0
    for s in it['syllables_editorial']:
        end=start+len(s.encode())
        syl.append({'syllable':s,'byte_start':start,'byte_end':end,
                    'glyphs':[g['glyph_name'] for g in rec['glyphs'] if start<=g['cluster_byte']<end],
                    'abs_x_px':[g['abs_x_px'] for g in rec['glyphs'] if start<=g['cluster_byte']<end]})
        start=end
    analysis['syllables'].append({'item':it['id'],'text':it['text'],'syllables':syl,
        'boundary_crosses_indivisible_cluster_bytes':crosses,
        'note':'fronteira dentro de cluster (ex ligadura fi em fi-lho/ofício/aflição) exige animar cluster inteiro ou concessao editorial' if crosses else 'fronteiras alinhadas a clusters'})
with open(f'{ROOT}/shaping/analise.json','w') as f: json.dump(analysis,f,ensure_ascii=False,indent=1)

# --- Rota Pillow RAQM
from PIL import Image, ImageDraw, ImageFont, features as pilfeat
pillow=[]
for fk,fp in FONTS.items():
    for engine_name,engine in (('raqm',ImageFont.Layout.RAQM),('basic',ImageFont.Layout.BASIC)):
        try: font=ImageFont.truetype(fp,SIZE,layout_engine=engine)
        except Exception as e: pillow.append({'font':fk,'engine':engine_name,'error':str(e)}); continue
        for it in ALL:
            t0=time.perf_counter()
            length=font.getlength(it['text']); bbox=font.getbbox(it['text']); mask=font.getmask(it['text'])
            pillow.append({'item':it['id'],'text':it['text'],'font':fk,'engine':engine_name,'size_px':SIZE,
                'getlength_px':length,'getbbox':bbox,'mask_size':mask.size,
                'exposes_glyph_id':False,'exposes_cluster':False,'exposes_offsets':False,
                'limitation':'Pillow ImageFont nao expoe glyph id/cluster/offset por glifo (API publica); so length/bbox/mask agregados',
                'time_s':time.perf_counter()-t0})
with open(f'{ROOT}/shaping/pillow.json','w') as f: json.dump(pillow,f,ensure_ascii=False,indent=1)

# --- Rota Pango/Cairo (helper C)
prows=[]
for fk,desc in PANGO_DESC.items():
    for it in ALL: prows.append((f"{it['id']}|{fk}|default",desc,'-',it['text']))
    for txt in FEAT_ITEMS:
        prows.append((f"feat|{fk}|kern0liga0|{txt}",desc,'kern 0, liga 0',txt))
pango,dtp,errp=run_helper(f'{ROOT}/scripts/pango_shape',prows); timing['pango_batch_s']=dtp
open(f'{ROOT}/logs/pango_shape.stderr.log','w').write(errp)
for r in pango: r['total_width_px']=r['total_width']/1024
with open(f'{ROOT}/shaping/pango.json','w') as f: json.dump(pango,f,ensure_ascii=False,indent=1)

# --- Determinismo: repetir lote HB principal 3x, hash
det=[]
main_rows=[r for r in rows if r[0].endswith('|noto_sans|default|cl0')]
for trial in range(3):
    out,dt_,_=run_helper(f'{ROOT}/scripts/hb_shape',main_rows)
    blob=json.dumps(out,ensure_ascii=False,sort_keys=True).encode()
    det.append({'trial':trial,'sha256':sha(blob),'time_s':dt_,'rows':len(out)})
timing['determinism']=det
timing['maxrss_kb_self']=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
timing['maxrss_kb_children']=resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss
with open(f'{ROOT}/shaping/determinismo_custo.json','w') as f: json.dump(timing,f,indent=1)

# --- Render de repouso: clusters em posicoes absolutas vs string inteira (Pillow RAQM, fonte principal)
renders=[]
sel=['coração','manhã','açaí','saudade','filho','ofício','AVENIDA','meu coração não aguenta']
sel+= [unicodedata.normalize('NFD','coração')]
for idx,txt in enumerate(sel):
    cid=id_by_text.get(txt) or id_by_text['coração']+'_nfd'
    rec=get(cid); font=ImageFont.truetype(FONTS['noto_sans'],SIZE,layout_engine=ImageFont.Layout.RAQM)
    W=int(rec['total_width_px'])+40; H=220
    for mode in ('clusters_abs','string_inteira'):
        img=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(img)
        if mode=='string_inteira': d.text((20,40),txt,font=font,fill='black')
        else:
            # desenha substring do cluster na posicao absoluta shaped; ligadura/marca vao juntas
            seen=set()
            for g in rec['glyphs']:
                if g['cluster_byte'] in seen: continue
                seen.add(g['cluster_byte'])
                if g['cluster_text'].strip()=='' : continue
                d.text((20+g['abs_x_px'],40),g['cluster_text'],font=font,fill='black')
        # baseline + marcas de cluster
        d.line([(0,40+font.getmetrics()[0]),(W,40+font.getmetrics()[0])],fill=(200,0,0))
        for g in rec['glyphs']:
            x=20+g['abs_x_px']; d.line([(x,H-30),(x,H-10)],fill=(0,0,200))
        path=f'{ROOT}/frames/repouso_{idx:02d}_{mode}.png'; img.save(path)
        renders.append({'text':txt,'mode':mode,'file':path,'sha256':sha(open(path,'rb').read()),'size':img.size})
    # diff pixel clusters vs string
    import numpy as np
    a=np.asarray(Image.open(f'{ROOT}/frames/repouso_{idx:02d}_clusters_abs.png').convert('L'),dtype=int)
    b=np.asarray(Image.open(f'{ROOT}/frames/repouso_{idx:02d}_string_inteira.png').convert('L'),dtype=int)
    renders.append({'text':txt,'mode':'diff_clusters_vs_string','mean_abs_diff':float(abs(a-b).mean()),
                    'pixels_differing':int((abs(a-b)>10).sum()),'total_pixels':int(a.size)})
with open(f'{ROOT}/frames/manifest.json','w') as f: json.dump(renders,f,ensure_ascii=False,indent=1)
print(json.dumps({'corpus_items':len(ALL),'hb_rows':len(hb),'feat_rows':len(hb_feat),'pillow_rows':len(pillow),
 'pango_rows':len(pango),'timing':timing},ensure_ascii=False,indent=1))
