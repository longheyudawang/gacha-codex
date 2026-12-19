# -*- coding: utf-8 -*-
import json, os
D = os.path.dirname(os.path.abspath(__file__))
sys_path_added=False
import sys
if D not in sys.path: sys.path.insert(0, D)
MODS = [('manga','content_manga'),('anime','content_anime'),('film','content_film'),('tv','content_tv'),('game','content_game'),('celebrity','content_celeb')]
WORKS={}; ITEMS=[]; CAT_OF={}
for cat,name in MODS:
    m=__import__(name)
    for k,v in m.WORKS.items():
        if k in WORKS and WORKS[k]!=v: raise SystemExit('dup work %s'%k)
        WORKS[k]=v; CAT_OF[k]=cat
    for row in m.ITEMS: ITEMS.append((cat,)+tuple(row))
if __name__=='__main__':
    from collections import Counter
    names=[x[2] for x in ITEMS]
    dup={n for n in names if names.count(n)>1}
    print('entries',len(ITEMS),'works',len(WORKS),'dup_names',dup)
    print('cats',Counter(x[0] for x in ITEMS))
    print('regions',Counter(WORKS[x[1]]['r'] for x in ITEMS))
    bad=[(x[2],len(x[6])) for x in ITEMS if not (60<=len(x[6])<=120)]
    print('bio_out_of_range',len(bad),bad[:30])
    old=set(json.load(open('/tmp/v230/all_names.json')))
    print('collisions',[n for n in names if n in old])
    oldw=set(json.load(open('/tmp/v230/work_keys.json')))
    print('new works',len([w for w in WORKS if w not in oldw]),'existing reused',[w for w in WORKS if w in oldw])
