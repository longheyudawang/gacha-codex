# -*- coding: utf-8 -*-
import os, sys, json
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import rows_manga, rows_anime, rows_film, rows_tv, rows_game, rows_celeb1, rows_celeb2
from works import WORKS
PARTS = [('manga', rows_manga.ROWS), ('anime', rows_anime.ROWS), ('film', rows_film.ROWS), ('tv', rows_tv.ROWS),
         ('game', rows_game.ROWS), ('celebrity', rows_celeb1.ROWS), ('celebrity', rows_celeb2.ROWS)]
ROWS = []
for cat, rows in PARTS:
    for r in rows:
        assert len(r) == 9, (cat, r[:2], len(r))
        r = list(r); r[6] = r[6].replace('。，', '，').replace('。。', '。').rstrip('，') + '。' if not r[6].endswith('。') else r[6].replace('。，', '，').replace('。。', '。')
        ROWS.append((cat,) + tuple(r))
assert len(ROWS) == 371, len(ROWS)
assert len(set(r[7] for r in ROWS)) == len(ROWS)
bad = [(r[2], len(r[7])) for r in ROWS if not 60 <= len(r[7]) <= 120]
assert not bad, bad
for r in ROWS:
    assert r[0] in ('manga','anime','film','tv','game','celebrity'), r[0]
    assert r[1] in WORKS or r[1] in json.load(open('/home/user/Doubao/chats/38460879645333506/work/v296/existing_works.json')), r[1]
ITEMS_NORM = ROWS
WORKS = WORKS
