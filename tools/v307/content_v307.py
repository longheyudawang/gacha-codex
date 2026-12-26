# -*- coding: utf-8 -*-
"""v307 内容数据：从 data_*.txt 解析（work|name|title|role|rarity|tagline|bio）。"""
import os, json, re
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
FILES = [('manga', 'data_manga.txt'), ('anime', 'data_anime.txt'), ('film', 'data_film.txt'),
         ('tv', 'data_tv.txt'), ('game', 'data_game.txt'), ('celebrity', 'data_celeb.txt')]
WORKS = json.load(open(os.path.join(D, 'works_v307.json'), encoding='utf-8'))
REGION_BY_WORK = {k: v['r'] for k, v in WORKS.items()}
ROWS = []
def _grp(r):
    if r in ('中国香港', '中国澳门', '中国台湾', '中国港澳台', '中国港台'): return '港澳台'
    if r in ('中国大陆', '日本', '韩国'): return r
    return '欧美及其他'
for cat, fn in FILES:
    for ln, line in enumerate(open(os.path.join(D, fn), encoding='utf-8'), 1):
        line = line.strip()
        if not line or line.startswith('#'): continue
        p = [x.strip() for x in line.split('|')]
        assert len(p) == 7, (fn, ln, len(p), line[:40])
        work, name, title, role, rarity, tagline, bio = p
        assert rarity in ('legendary', 'epic'), (fn, ln, rarity)
        region = REGION_BY_WORK[work]
        ROWS.append((cat, work, name, title, role, rarity, tagline, bio, region, name))
if __name__ == '__main__':
    print('total', len(ROWS), 'works', len(WORKS))
    print('cat', dict(Counter(x[0] for x in ROWS)))
    short=[(x[1],x[2],len(x[7]),x[7]) for x in ROWS if len(x[7])<60]
    long=[(x[1],x[2],len(x[7]),x[7][:55]) for x in ROWS if len(x[7])>120]
    print('short', len(short));
    for x in short[:40]: print('SHORT', x[1], x[2], x[2], x[3])
    print('long', len(long));
    for x in long[:40]: print('LONG', x[1], x[2], x[2], x[3])
    dupn=[k for k,v in Counter(x[2] for x in ROWS).items() if v>1]
    print('dup names within', dupn[:30])
    dupb=[k for k,v in Counter(x[7] for x in ROWS).items() if v>1]
    print('dup bios', dupb[:10])
    grc=Counter(_grp(x[8]) for x in ROWS); print('region', dict(grc), {k: round(v/len(ROWS)*100,1) for k,v in grc.items()})
    grcat=Counter((x[0], _grp(x[8])) for x in ROWS)
    print('cat x region', {k:{g:v for (a,g),v in grcat.items() if a==k} for k in ('manga','anime','film','tv','game','celebrity')})
    s=open(os.path.join(D,'..','..','web','index.html'),encoding='utf-8').read()
    OLD=set(re.findall(r'"name":"([^"]+)"',s))
    dup_old=[(x[0],x[1],x[2]) for x in ROWS if x[2] in OLD]
    print('dup vs existing', len(dup_old), dup_old[:60])
