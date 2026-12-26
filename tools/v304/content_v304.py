# -*- coding: utf-8 -*-
"""v304 内容数据：从 data_*.txt 解析（work|name|title|role|rarity|tagline|bio）。"""
import os, json
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
FILES = [('manga', 'data_manga.txt'), ('anime', 'data_anime.txt'), ('film', 'data_film.txt'),
         ('tv', 'data_tv.txt'), ('game', 'data_game.txt'), ('celebrity', 'data_celeb.txt')]
WORKS = json.load(open(os.path.join(D, 'works_v304.json'), encoding='utf-8'))
REGION_BY_WORK = {k: v['r'] for k, v in WORKS.items()}
OLDW = set(json.load(open('/home/user/Doubao/chats/38460879645333506/work/v304/existing_workinfo.json', encoding='utf-8')))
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
        region = REGION_BY_WORK.get(work) or REGION_OVERRIDE.get(name)
        if not region and work in OLDW:
            region = '中国大陆'
        assert region, (fn, ln, work)
        ROWS.append((cat, work, name, title, role, rarity, tagline, bio, region, ORIG_OVERRIDE.get(name, name)))
dup_n = [k for k, v in Counter(x[2] for x in ROWS).items() if v > 1]
assert not dup_n, dup_n
dup_b = [k for k, v in Counter(x[7] for x in ROWS).items() if v > 1]
assert not dup_b, dup_b
ITEMS_NORM = ROWS
if __name__ == '__main__':
    print('total', len(ROWS))
    print('cat', Counter(x[0] for x in ROWS))
    def grp(r):
        if r in ('中国香港','中国澳门','中国台湾','中国港澳台','中国港台'): return '港澳台'
        if r in ('中国大陆','日本','韩国'): return r
        return '欧美及其他'
    print('region', Counter(grp(x[8]) for x in ROWS))
    print('cat x region', Counter((x[0], grp(x[8])) for x in ROWS))
    print('works', len(WORKS))
