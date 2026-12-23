#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""fix_12461.py — 更正 v277 中 12461 的错配：卡夫卡式 → 卡芙卡（崩坏：星穹铁道）官方主图，并重算 artIdx 偏移。"""
import json,re,os,hashlib
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
INDEX=os.path.join(ROOT,'web','index.html'); ART=os.path.join(ROOT,'web','art')
OLD='%E5%8D%A1%E5%A4%AB%E5%8D%A1%E5%BC%8F'; NEW='%E5%8D%A1%E8%8A%99%E5%8D%A1'
html=open(INDEX,encoding='utf-8').read()
assert OLD in html
html=html.replace(OLD,NEW)
m=re.search(r'(<script id="artIdx" type="application/json">)(\[.*?\])(</script>)',html,re.S); assert m
arr=json.loads(m.group(2)); NUM0=12457; N=30
assert len(arr)>=N
start=len(arr)-N
assert arr[start][0]+arr[start][1]==arr[start+1][0]
off=arr[start][0]
for i,num in enumerate(range(NUM0,NUM0+N)):
 p=os.path.join(ART,'%04d.webp'%num); ln=((os.path.getsize(p)+2)//3)*4
 arr[start+i]=[off,ln]; off+=ln
html=html[:m.start(2)]+json.dumps(arr,separators=(',',':'))+html[m.end(2):]
open(INDEX,'w',encoding='utf-8').write(html)
b=html.encode('utf-8'); print('index.html %d B sha16=%s'%(len(b),hashlib.sha256(b).hexdigest()[:16])); print('artIdx last',arr[-1],off)
