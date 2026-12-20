# -*- coding: utf-8 -*-
import json, os, sys
D = os.path.dirname(os.path.abspath(__file__))
if D not in sys.path: sys.path.insert(0, D)
MODS = [('manga','content_manga'),('anime','content_anime'),('film','content_film'),('tv','content_tv'),('game','content_game'),('celebrity','content_celeb'),('extra','content_extra')]
WORKS={}; ITEMS=[]; CAT_OF={}
for cat,name in MODS:
    m=__import__(name)
    for k,v in m.WORKS.items():
        if k in WORKS and WORKS[k]!=v: raise SystemExit('dup work %s'%k)
        WORKS[k]=v; CAT_OF[k]=cat
    for row in m.ITEMS:
        c=cat
        if cat=='extra':
            w=row[0]
            c='game' if (w in m.WORKS or w=='千恋万花') else ('anime' if w in ('药屋少女的呢喃','葬送的芙莉莲','跃动青春','天国大魔境','胆大党') else 'celebrity')
        ITEMS.append((c,)+tuple(row))
if __name__=='__main__':
    from collections import Counter
    names=[x[2] for x in ITEMS]
    dup={n for n in names if names.count(n)>1}
    print('entries',len(ITEMS),'works',len(WORKS),'dup_names',dup)
    print('cats',Counter(x[0] for x in ITEMS))
    R={'迷宫饭':'日本','男子高中生的日常':'日本','噬魂师':'日本','监狱学园':'日本','宝石之国':'日本','工作细胞':'日本','滑头鬼之孙':'日本','来自深渊':'日本','机动战士高达SEED':'日本','反叛的鲁路修':'日本','我独自升级':'韩国','异兽魔都':'日本','明日方舟：终末地':'中国大陆','只狼：影逝二度':'日本','装甲核心6':'日本','药屋少女的呢喃':'日本','葬送的芙莉莲':'日本','跃动青春':'日本','天国大魔境':'日本','胆大党':'日本','千恋万花':'日本'}
    print('regions',Counter(WORKS[x[1]]['r'] if x[1] in WORKS else R[x[1]] for x in ITEMS))
    bad=[(x[2],len(x[6])) for x in ITEMS if not (60<=len(x[6])<=120)]
    print('bio_out_of_range',len(bad),bad[:30])
    old=set(json.load(open('/tmp/v231/all_names.json')))
    print('collisions',[n for n in names if n in old])
    oldw=set(json.load(open('/tmp/v231/work_keys.json')))
    print('new works',len([w for w in WORKS if w not in oldw]),'existing reused',[w for w in WORKS if w in oldw])
    print('new works list', [w for w in WORKS if w not in oldw])
