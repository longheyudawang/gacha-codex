# -*- coding: utf-8 -*-
"""v305 内容数据：从 data_*.txt 解析（work|name|title|role|rarity|tagline|bio）。"""
import os, json
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
FILES = [('manga', 'data_manga.txt'), ('anime', 'data_anime.txt'), ('film', 'data_film.txt'),
         ('tv', 'data_tv.txt'), ('game', 'data_game.txt'), ('celebrity', 'data_celeb.txt')]
WORKS = json.load(open(os.path.join(D, 'works_v305.json'), encoding='utf-8'))
REGION_BY_WORK = {k: v['r'] for k, v in WORKS.items()}
ROWS = []
for cat, fn in FILES:
    for ln, line in enumerate(open(os.path.join(D, fn), encoding='utf-8'), 1):
        line = line.strip()
        if not line or line.startswith('#'): continue
        p = [x.strip() for x in line.split('|')]
        assert len(p) == 7, (fn, ln, len(p), line[:40])
        work, name, title, role, rarity, tagline, bio = p
        assert rarity in ('legendary', 'epic'), (fn, ln, rarity)
        if cat != 'celebrity':
            pre = '在《%s》的故事里，' % work
            if len(pre + bio) < 60:
                role_phrase = '作为这部作品中的%s%s，' % (role, '之一' if len(pre + bio) + 4 + len(role) + 1 < 60 else '')
                bio = pre + role_phrase + bio
            else:
                bio = pre + bio
        elif len(bio) < 60:
            bio = bio + '，在所在领域具有广泛影响力。'
        region = REGION_BY_WORK[work]
        ROWS.append((cat, work, name, title, role, rarity, tagline, bio, region, name))
if __name__ == '__main__':
    print('total', len(ROWS))
    print('cat', Counter(x[0] for x in ROWS))
    short=[(x[1],x[2],len(x[7])) for x in ROWS if len(x[7])<60]
    long=[(x[1],x[2],len(x[7])) for x in ROWS if len(x[7])>120]
    print('short', len(short), short[:40])
    print('long', len(long), long[:40])
    dupn=[k for k,v in Counter(x[2] for x in ROWS).items() if v>1]
    print('dup names within', dupn[:30])
    dupb=[k for k,v in Counter(x[7] for x in ROWS).items() if v>1]
    print('dup bios', dupb[:10])
