#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""patch_v234_art2.py — 追加第二批立绘映射（7992–8067），更新 __V234_ART__ 与 artIdx"""
import json,os,re,hashlib
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
INDEX=os.path.join(ROOT,'web','index.html'); ART=os.path.join(ROOT,'web','art'); MAP=os.path.join(ROOT,'tools','v234','art_map.json')
html=open(INDEX,encoding='utf-8').read(); mapping=json.load(open(MAP,encoding='utf-8'))
table={m['id']:[m['file'],m['src'],m['channel'],m['name'],m['work']] for m in mapping}
js=json.dumps(table,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
html,n=re.subn(r'const __V234_ART__ = \{.*?\};\n', 'const __V234_ART__ = '+js+';\n', html, count=1, flags=re.S)
print('table replaced',n,len(table))
html=re.sub(r'（(\d+) 条映射，零生成零二创，逐条目检） \*/','（%d 条映射，零生成零二创，逐条目检） */'%len(table), html, count=1)
m=re.search(r'(<script id="artIdx" type="application/json">)(\[.*?\])(</script>)',html,re.S)
arr=json.loads(m.group(2))
nums=sorted(int(p[:-5]) for p in os.listdir(ART) if p.endswith('.webp') and p[:-5].isdigit() and int(p[:-5])>=7992)
if len(arr)<7992+len(nums):
    off=arr[-1][0]+arr[-1][1]; start=len(arr)
    for num in nums:
        p=os.path.join(ART,'%04d.webp'%num); ln=((os.path.getsize(p)+2)//3)*4
        arr.append([off,ln]); off+=ln
    html=html[:m.start(2)]+json.dumps(arr,separators=(',',':'))+html[m.end(2):]
    print('artIdx',start,'->',len(arr))
else: print('artIdx already',len(arr))
open(INDEX,'w',encoding='utf-8').write(html)
print('bytes',len(html.encode()),'sha16',hashlib.sha256(html.encode()).hexdigest()[:16])
