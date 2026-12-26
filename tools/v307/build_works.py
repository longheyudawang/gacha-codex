# -*- coding: utf-8 -*-
import json, os, re
D = os.path.dirname(os.path.abspath(__file__))
FILES = ['data_manga.txt','data_anime.txt','data_film.txt','data_tv.txt','data_game.txt','data_celeb.txt']
cast = {}
order = []
for fn in FILES:
    for l in open(os.path.join(D, fn), encoding='utf-8'):
        l = l.strip()
        if not l or l.startswith('#'): continue
        p = l.split('|'); w, nm = p[0], p[1]
        if w not in cast: cast[w] = []; order.append(w)
        if nm not in cast[w] and len(cast[w]) < 4: cast[w].append(nm)
W = {}
for l in open(os.path.join(D, 'works_meta.txt'), encoding='utf-8'):
    l = l.strip()
    if not l: continue
    p = l.split('|'); assert len(p) == 7, (l[:30], len(p))
    k, t, o, r, y, kk, d = p
    assert k in cast, k
    W[k] = {'t': t, 'd': d, 'w': d, 'k': kk, 'o': o, 'r': r, 'y': int(y), 'c': '、'.join(cast[k])}
assert set(W) == set(order), (len(W), len(order))
json.dump(W, open(os.path.join(D, 'works_v307.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('works', len(W))
