import json,subprocess,os,hashlib,time
ROOT=os.path.expanduser('~/workspace/motor-validacao/experimento-2')
corpus=json.load(open(f'{ROOT}/dados/corpus.json'))['items']
items=[{'id':i['id'],'text':i['text']} for i in corpus]
html='''<!doctype html><meta charset=utf-8><body><pre id=out></pre><script>
const items='''+json.dumps(items,ensure_ascii=False)+''';
const res=[];
for(const fam of ["'Noto Sans'","'Noto Serif'","'DejaVu Sans'","'Liberation Sans'"]){
 const cv=document.createElement('canvas');const ctx=cv.getContext('2d');
 ctx.font="100px "+fam;
 for(const it of items){
  const m=ctx.measureText(it.text);
  const span=document.createElement('span');
  span.style.cssText="font:100px "+fam+";white-space:pre;position:absolute;left:0;top:0";
  span.textContent=it.text;document.body.appendChild(span);
  const r=span.getBoundingClientRect();
  // Range por codepoint (controle do que DOM expoe: rects, nao glifos/clusters)
  const range=document.createRange();const node=span.firstChild;const rects=[];
  for(let i=0;i<it.text.length;i++){range.setStart(node,i);range.setEnd(node,i+1);
    const rr=range.getBoundingClientRect();rects.push({i,x:rr.x,width:rr.width});}
  span.remove();
  res.push({item:it.id,text:it.text,font_family:fam,size_px:100,
    canvas_measureText:{width:m.width,actualBoundingBoxLeft:m.actualBoundingBoxLeft,
      actualBoundingBoxRight:m.actualBoundingBoxRight,actualBoundingBoxAscent:m.actualBoundingBoxAscent,
      actualBoundingBoxDescent:m.actualBoundingBoxDescent,fontBoundingBoxAscent:m.fontBoundingBoxAscent,
      fontBoundingBoxDescent:m.fontBoundingBoxDescent},
    dom_span_width:r.width,dom_range_rects_per_codeunit:rects,
    exposes_glyph_id:false,exposes_cluster:false,exposes_offsets:false,
    limitation:"Canvas measureText e DOM Range nao expoem glyph id/cluster/offset; Range por code unit parte ligadura/marca combinante"});
 }}
document.getElementById('out').textContent=JSON.stringify({ua:navigator.userAgent,rows:res});
</script>'''
open(f'{ROOT}/scripts/chrome_page.html','w').write(html)
CHROME='/home/hatch/workspace/tools/mpb-tools/browsers/chrome/linux-158.0.8127.107/chrome-linux64/chrome'
flags=['--headless','--no-sandbox','--disable-setuid-sandbox','--disable-dev-shm-usage','--no-first-run',
 '--no-default-browser-check','--disable-extensions','--disable-background-networking','--disable-component-update',
 '--disable-sync','--mute-audio','--hide-scrollbars','--force-device-scale-factor=1','--window-size=1080,1920',
 '--dump-dom',f'--user-data-dir=/tmp/exp2b-chrome-profile']
t0=time.perf_counter()
pr=subprocess.run([CHROME]+flags+[f'file://{ROOT}/scripts/chrome_page.html'],capture_output=True,text=True,timeout=120)
dt=time.perf_counter()-t0
open(f'{ROOT}/logs/chrome.stderr.log','w').write(f'flags: {" ".join(flags)}\ntime_s={dt}\n---\n'+pr.stderr)
import re,html as h
m=re.search(r'<pre id="out">(.*?)</pre>',pr.stdout,re.S)
if not m: raise SystemExit('dump-dom sem resultado; ver logs/chrome.stderr.log')
data=json.loads(h.unescape(m.group(1)))
data['chrome_binary']=CHROME; data['flags']=flags; data['time_s']=dt
json.dump(data,open(f'{ROOT}/shaping/chrome.json','w'),ensure_ascii=False,indent=1)
print(data['ua'],len(data['rows']),'time',round(dt,2))
