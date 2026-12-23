#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""fix_12479.py — 12479 改绑：剔除露娜（极恶老大）动画动感截图，改绑菲伦（葬送的芙莉莲）官方角色立绘；重写 v277 映射与 artIdx 偏移。"""
import json,re,os,hashlib
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
INDEX=os.path.join(ROOT,'web','index.html'); ART=os.path.join(ROOT,'web','art'); MAP=os.path.join(ROOT,'tools','v277','art_map.json')
html=open(INDEX,encoding='utf-8').read()
m=re.search(r'const __V277_ART__ = (\{.*?\});\n',html,re.S); assert m
tbl=json.loads(m.group(1).replace('<\\/','</'))
assert 'c155327' in tbl and 'c155916' not in tbl
del tbl['c155327']
tbl['c155916']=['art/12479.webp','https://zh.moegirl.org.cn/%E8%8F%B2%E4%BC%A6','萌娘百科公开词条主图','菲伦（葬送的芙莉莲）','葬送的芙莉莲']
assert len(tbl)==30
js=json.dumps(tbl,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
html=html[:m.start(1)]+js+html[m.end(1):]
m2=re.search(r'(<script id="artIdx" type="application/json">)(\[.*?\])(</script>)',html,re.S); assert m2
arr=json.loads(m2.group(2)); NUM0=12457; N=30; start=len(arr)-N
assert arr[start][0]+arr[start][1]==arr[start+1][0]
off=arr[start][0]
for i,num in enumerate(range(NUM0,NUM0+N)):
 p=os.path.join(ART,'%04d.webp'%num); ln=((os.path.getsize(p)+2)//3)*4
 arr[start+i]=[off,ln]; off+=ln
html=html[:m2.start(2)]+json.dumps(arr,separators=(',',':'))+html[m2.end(2):]
open(INDEX,'w',encoding='utf-8').write(html)
b=html.encode('utf-8'); print('index.html %d B sha16=%s'%(len(b),hashlib.sha256(b).hexdigest()[:16])); print('artIdx last',arr[-1],off)
