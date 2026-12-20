# -*- coding: utf-8 -*-
import json, os, sys
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
if D not in sys.path: sys.path.insert(0, D)
MODS = [('manga','content_manga'),('anime','content_anime'),('film','content_film'),('tv','content_tv'),('game','content_game'),('celebrity','content_celeb')]
WORKS = {}; ITEMS = []; CAT_OF = {}
REUSED = {'骷髅13':'日本','恶魔奶爸':'日本','加勒比海盗':'欧美','暗杀':'韩国','求婚大作战':'日本','明日方舟：终末地':'中国大陆','重返未来：1999':'中国大陆','尘白禁区':'中国大陆','少女前线2：追放':'中国大陆','头文字D':'日本'}
for cat, name in MODS:
    m = __import__(name)
    for k, v in m.WORKS.items():
        if k in WORKS and WORKS[k] != v: raise SystemExit('dup work %s' % k)
        WORKS[k] = v; CAT_OF[k] = cat
    for row in m.ITEMS:
        work, nm, title, role, rarity, bio = row[:6]
        region = row[6] if len(row) > 6 else (WORKS[work]['r'] if work in WORKS else REUSED[work])
        cls_name = {'manga':'漫画','anime':'动画','film':'电影','tv':'电视剧','game':'游戏','celebrity':'名人'}[cat]
        tagline = title
        ITEMS.append((cat, work, nm, title, role, tagline, bio, rarity, region))

if __name__ == '__main__':
    names = [x[2] for x in ITEMS]
    dup = {n for n in names if names.count(n) > 1}
    print('entries', len(ITEMS), 'works', len(WORKS), 'dup_names', dup)
    print('cats', Counter(x[0] for x in ITEMS))
    print('regions', Counter(x[8] for x in ITEMS))
    print('rarity', Counter(x[7] for x in ITEMS))
    bad = [(x[2], len(x[6])) for x in ITEMS if not (60 <= len(x[6]) <= 120)]
    print('bio_out_of_range', len(bad), bad[:20])
    bios = [x[6] for x in ITEMS]
    print('dup_bios', len(bios) - len(set(bios)))
    old = set(json.load(open('/tmp/v233/existing.json', encoding='utf-8'))['names'])
    oldw = set(json.load(open('/tmp/v233/existing.json', encoding='utf-8'))['works'])
    print('collisions', [n for n in names if n in old])
    print('new works', [w for w in WORKS if w not in oldw], 'existing reused', [w for w in WORKS if w in oldw])
    print('works collision count', len([w for w in WORKS if w in oldw]))
