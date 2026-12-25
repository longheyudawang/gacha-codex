# -*- coding: utf-8 -*-
import os, sys, json
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import rows_manga, rows_anime, rows_film, rows_tv, rows_game, rows_celeb1, rows_celeb2, rows_extra, rows_extra2, rows_extra3
from works import WORKS
PARTS = [('manga', rows_manga.ROWS), ('anime', rows_anime.ROWS), ('film', rows_film.ROWS), ('tv', rows_tv.ROWS),
         ('game', rows_game.ROWS), ('celebrity', rows_celeb1.ROWS), ('celebrity', rows_celeb2.ROWS)]
for r in rows_extra.ROWS:
    cat = {'我仍在此':'film','艾米莉亚·佩雷斯':'film','编号17':'film','疾速追杀：芭蕾杀姬':'film','安妮·雪莉':'manga','川柳少女':'anime','妖怪公寓的幽雅日常':'anime','全修。':'anime','超神学院':'anime','中国当代影视演员群像':'celebrity'}
    c = cat.get(r[0], 'tv' if r[0] not in ('牧神记','某某','二哈和他的白猫师尊','撒野') else 'manga')
    PARTS.append((c, [r]))
for r in rows_extra2.ROWS:
    c = 'film' if r[0] in ('死侍与金刚狼','美国队长4','雷霆特攻队*','神奇4侠：初露锋芒','超人') else ('tv' if r[0] in ('龙之家族','最后生还者','星期三','熊家餐馆','安多') else 'celebrity')
    PARTS.append((c, [r]))
PARTS.append(('celebrity', rows_extra3.ROWS))
ROWS = []
for cat, rows in PARTS:
    for r in rows:
        assert len(r) == 9, (cat, r[:2], len(r))
        r = list(r); r[6] = r[6].replace('。，', '，').replace('。。', '。').rstrip('，') + '。' if not r[6].endswith('。') else r[6].replace('。，', '，').replace('。。', '。')
        ROWS.append((cat,) + tuple(r))
assert len(ROWS) == 446, len(ROWS)
assert len(set(r[7] for r in ROWS)) == len(ROWS)
bad = [(r[2], len(r[7])) for r in ROWS if not 60 <= len(r[7]) <= 120]
assert not bad, bad
for r in ROWS:
    assert r[0] in ('manga','anime','film','tv','game','celebrity'), r[0]
    assert r[1] in WORKS or r[1] in json.load(open('/home/user/Doubao/chats/38460879645333506/work/v298/existing_works.json')), r[1]
ITEMS_NORM = ROWS
WORKS = WORKS
