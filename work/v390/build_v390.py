import json, os, re
from PIL import Image
from collections import defaultdict
ROOT='/home/user/Doubao/chats/38460879645333506/gacha-site'
os.chdir(ROOT)
acc=json.load(open('work/v390/accept.json',encoding='utf-8'))
c2=json.load(open('work/v390/cand2.json',encoding='utf-8'))
byurl={x['url']:x for x in c2}
byname={}
for x in c2:
    for n in x['names']:
        byname.setdefault(n,x)
inv=json.load(open('work/v359/inventory.json'))['missing']
bmap=defaultdict(list)
for x in inv: bmap[x['base']].append(x['id'])
def artname(n): return ('%04d.webp'%n) if n<10000 else ('%d.webp'%n)

extra_new=[('艾达·王',None),('艾迪',None),('托尔芬',None)]
# resolve records
newrecs=[]
for nm,_ in extra_new:
    r=byname.get(nm); assert r, nm
    newrecs.append((nm,r))

binds=[]; items=[]
num0=None
arr=re.search(r'<script id="artIdx" type="application/json">(\[.*?\])</script>', open('web/index.html',encoding='utf-8').read(), re.S)
artidx=json.loads(arr.group(1)); assert len(artidx)==14890, len(artidx)
num=len(artidx)
for nm,r in newrecs:
    im=Image.open(r['f'])
    if im.mode in ('RGBA','LA','P'):
        im=im.convert('RGBA')
        bg=Image.new('RGBA',im.size,(255,255,255,255)); bg.alpha_composite(im); im=bg.convert('RGB')
    else: im=im.convert('RGB')
    w,h=im.size
    if max(w,h)>1600:
        s=1600/max(w,h); im=im.resize((int(w*s),int(h*s)),Image.LANCZOS)
    p='web/art/%d.webp'%num
    im.save(p,'WEBP',quality=92,method=5)
    ids=bmap.get(nm,[])
    assert ids, nm
    items.append({'num':num,'name':nm,'art':'art/%s'%os.path.basename(p),'src':r['url'],'w':im.size[0],'h':im.size[1]})
    for i in ids: binds.append({'id':i,'name':nm,'art':'art/%s'%os.path.basename(p),'kind':'fill','from':r['url'],'src':r['url']})
    num+=1
# reuse
for a in acc:
    r=byurl.get(a['url']) or byname.get(a['name'])
    if not r or r.get('dnear') is None or r['dmin']>0.12: continue
    bn=artname(int(r['dnear']))
    if not os.path.exists('web/art/'+bn): print('missing art',bn); continue
    for i in a['bind']:
        binds.append({'id':i,'name':a['name'],'art':'art/'+bn,'kind':'reuse','from':a['url'],'src':a['url']})
# extra reuse set B
for nm in ['朱迪·阿尔瓦雷兹','尤利乌斯·凯撒','彼得·帕克','二郎神','今敏','埃隆·马斯克','莱克斯·卢瑟']:
    r=byname.get(nm)
    if not r or r['dmin']>0.12:
        print('skip reuse',nm, r and r['dmin']); continue
    bn=artname(int(r['dnear']))
    if not os.path.exists('web/art/'+bn): print('no art',bn); continue
    for i in bmap.get(nm,[]):
        binds.append({'id':i,'name':nm,'art':'art/'+bn,'kind':'reuse','from':r['url'],'src':r['url']})
seen=set(); uniq=[]
for b in binds:
    if b['id'] in seen: continue
    seen.add(b['id']); uniq.append(b)
mapd={'version':390,'num0':14890,'count':len(items),'fill':len(items),
      'reuse':len([b for b in uniq if b['kind']=='reuse']),
      'items':items,'bind':uniq,
      'counts':{'bind':len(uniq),'new_img':len(items),'reuse_entries':len([b for b in uniq if b['kind']=='reuse'])}}
os.makedirs('tools/v390',exist_ok=True)
json.dump(mapd,open('tools/v390/art_map_v390.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('new imgs',len(items),'binds',len(uniq),'reuse',mapd['reuse'])
print([ (i['num'],i['name'],i['w'],i['h']) for i in items])
