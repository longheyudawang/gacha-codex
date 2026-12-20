# -*- coding: utf-8 -*-
import json, os, sys
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
if D not in sys.path: sys.path.insert(0, D)
MODS = [('manga','content_manga'),('anime','content_anime'),('film','content_film'),('tv','content_tv'),('game','content_game'),('celebrity','content_celeb')]
WORKS = {}; ITEMS = []; CAT_OF = {}
REUSED = {'潜水员戴夫':'韩国'}
for cat, name in MODS:
    m = __import__(name)
    for k, v in m.WORKS.items():
        if k in WORKS and WORKS[k] != v: raise SystemExit('dup work %s' % k)
        WORKS[k] = v; CAT_OF[k] = cat
    for row in m.ITEMS:
        work, nm, title, role, rarity, bio = row[:6]
        region = row[6] if len(row) > 6 else WORKS[work]['r']
        cls_name = {'manga':'漫画','anime':'动画','film':'电影','tv':'电视剧','game':'游戏','celebrity':'名人'}[cat]
        ITEMS.append((cat, work, nm, title, role, title, bio, rarity, region))

if __name__ == '__main__':
    W = '/home/user/Doubao/chats/38460879645333506/work/v234/inventory.json'
    inv = json.load(open(W, encoding='utf-8'))
    old = set(inv['names']); oldw = set(inv['wiki']); ws = set(inv['works'])
    names = [x[2] for x in ITEMS]
    dup = {n for n in names if names.count(n) > 1}
    print('entries', len(ITEMS), 'works', len(WORKS), 'dup_names', dup)
    print('cats', Counter(x[0] for x in ITEMS))
    print('regions', Counter(x[8] for x in ITEMS))
    print('rarity', Counter(x[7] for x in ITEMS))
    bad = [(x[2], len(x[6])) for x in ITEMS if not (60 <= len(x[6]) <= 120)]
    print('bio_out_of_range', len(bad), bad[:20])
    bios = [x[6] for x in ITEMS]; print('dup_bios', len(bios) - len(set(bios)))
    print('collisions', [n for n in names if n in old])
    print('new works', [w for w in WORKS if w not in oldw]); print('reused/existing works', [w for w in WORKS if w in oldw])
