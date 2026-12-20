# -*- coding: utf-8 -*-
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import c1, c2, c4
from collections import Counter

WORKS = {}
for m in (c1, c2, c4):
    WORKS.update(m.WORKS)
ITEMS = []
for m in (c1, c2, c4):
    for r in m.ITEMS:
        ITEMS.append(r)

def cat_of(t):
    if t.startswith('漫画'): return 'manga'
    if t.startswith('动画'): return 'anime'
    if t.startswith('电影'): return 'film'
    if t.startswith('电视剧'): return 'tv'
    if t.startswith('游戏'): return 'game'
    if t.startswith('名人合集'): return 'celebrity'
    raise ValueError(t)

CATS = {w: cat_of(v['t']) for w, v in WORKS.items()}
for r in ITEMS:
    assert r[0] in CATS, r[0]

ITEMS_NORM = []
for _row in ITEMS:
    _work, _nm, _title, _role, _rarity, _bio, _region = _row
    ITEMS_NORM.append((CATS[_work], _work, _nm, _title, _role, _title, _bio, _rarity, _region))

if __name__ == '__main__':
    inv = json.load(open('/home/user/Doubao/chats/38460879645333506/work/v236/inventory.json', encoding='utf-8'))
    old = set(inv['names']); oldw = set(inv['wiki']) | set(inv['works'])
    names = [x[2] for x in ITEMS_NORM]
    print('entries', len(ITEMS_NORM), 'works', len(WORKS))
    print('cat', Counter(x[0] for x in ITEMS_NORM))
    print('region', Counter(x[8] for x in ITEMS_NORM).most_common())
    print('rarity', Counter(x[7] for x in ITEMS_NORM))
    print('dup_names', [n for n in set(names) if names.count(n) > 1])
    print('dup_bio', len(names) - len(set(x[6] for x in ITEMS_NORM)))
    print('collision', [n for n in names if n in old])
    print('badlen', [(x[2], len(x[6])) for x in ITEMS_NORM if not 60 <= len(x[6]) <= 120])
    print('new works', len([w for w in WORKS if w not in oldw]))
    print('reused', [w for w in WORKS if w in oldw])
