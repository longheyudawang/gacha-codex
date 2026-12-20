# -*- coding: utf-8 -*-
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import c1, c2, c3, c4
from collections import Counter

WORKS = {}
ITEMS = []
for m in (c1, c2, c3, c4):
    WORKS.update(m.WORKS)
    for r in m.ITEMS:
        ITEMS.append(r)

CATS = {}
for w in c1.WORKS:
    CATS[w] = 'manga' if c1.WORKS[w]['t'].startswith('漫画') else 'anime'
for w in c2.WORKS:
    CATS[w] = 'film' if c2.WORKS[w]['t'].startswith('电影') else 'tv'
for w in c3.WORKS:
    CATS[w] = 'game'
for w in c4.WORKS:
    CATS[w] = 'celebrity'

if __name__ == '__main__':
    inv = json.load(open('/home/user/Doubao/chats/38460879645333506/work/v234/inventory.json', encoding='utf-8'))
    old = set(inv['names'])
    oldw = set(inv['wiki']) | set(inv['works'])
    sys.path.insert(0, '/home/user/Doubao/chats/38460879645333506/gacha-site/tools/v234')
    import content_all as v234
    old |= {x[2] for x in v234.ITEMS}
    old |= set(v234.WORKS)
    names = [x[1] for x in ITEMS]
    print('entries', len(ITEMS), 'works', len(WORKS))
    print('cat', Counter(CATS.get(x[0]) for x in ITEMS))
    print('region', Counter(x[6] for x in ITEMS))
    print('rarity', Counter(x[4] for x in ITEMS))
    print('dup_names', [n for n in set(names) if names.count(n) > 1])
    print('dup_bio', len(names) - len(set(x[5] for x in ITEMS)))
    print('collision', [n for n in names if n in old])
    print('badlen', [(x[1], len(x[5])) for x in ITEMS if not 60 <= len(x[5]) <= 120])
    print('new works', [w for w in WORKS if w not in oldw])
    print('reused', [w for w in WORKS if w in oldw])
ITEMS_NORM = []
for _row in ITEMS:
    _work, _nm, _title, _role, _rarity, _bio, _region = _row
    ITEMS_NORM.append((CATS[_work], _work, _nm, _title, _role, _title, _bio, _rarity, _region))
