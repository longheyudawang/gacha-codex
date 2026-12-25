# -*- coding: utf-8 -*-
"""v303 内容数据：从 data_*.txt 解析（work|name|title|role|rarity|tagline|bio）。"""
import os, json
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
FILES = [('manga', 'data_manga.txt'), ('anime', 'data_anime.txt'), ('film', 'data_film.txt'),
         ('tv', 'data_tv.txt'), ('game', 'data_game.txt'), ('celebrity', 'data_celeb.txt')]
WORKS = json.load(open(os.path.join(D, 'works_v303.json'), encoding='utf-8'))
REGION_BY_WORK = {k: v['r'] for k, v in WORKS.items()}
ORIG_OVERRIDE = {}
REGION_OVERRIDE = {}
ROWS = []
for cat, fn in FILES:
    for ln, line in enumerate(open(os.path.join(D, fn), encoding='utf-8'), 1):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        p = [x.strip() for x in line.split('|')]
        assert len(p) == 7, (fn, ln, len(p), line[:40])
        work, name, title, role, rarity, tagline, bio = p
        assert rarity in ('legendary', 'epic'), (fn, ln, rarity)
        if cat != 'celebrity':
            bio = '在《%s》的故事里，' % work + bio
        assert 60 <= len(bio) <= 120, (fn, ln, name, len(bio), bio)
        region = REGION_OVERRIDE.get(name) or REGION_BY_WORK.get(work)
        assert region, (fn, ln, work)
        ROWS.append((cat, work, name, title, role, rarity, tagline, bio, region, ORIG_OVERRIDE.get(name, name)))
dup_n = [k for k, v in Counter(x[2] for x in ROWS).items() if v > 1]
assert not dup_n, dup_n
dup_b = [k for k, v in Counter(x[7] for x in ROWS).items() if v > 1]
assert not dup_b, dup_b
ITEMS_NORM = ROWS