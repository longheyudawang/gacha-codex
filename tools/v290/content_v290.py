# -*- coding: utf-8 -*-
import os, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import rows_manga, rows_anime, rows_film, rows_tv, rows_game, rows_celeb1, rows_celeb2
from works import WORKS

PARTS = [('manga', rows_manga.ROWS), ('anime', rows_anime.ROWS), ('film', rows_film.ROWS),
         ('tv', rows_tv.ROWS), ('game', rows_game.ROWS), ('celebrity', rows_celeb1.ROWS), ('celebrity', rows_celeb2.ROWS)]
ROWS = []
for cat, rows in PARTS:
    for r in rows:
        ROWS.append((cat,) + tuple(r))
NORM = []
for r in ROWS:
    r = list(r)
    assert r[0] in ('manga', 'anime', 'film', 'movie', 'tv', 'game', 'celebrity'), r[0]
    r[7] = r[7].replace('。，', '。').replace('。。', '。').strip()
    assert 60 <= len(r[7]) <= 120, (r[1], r[2], len(r[7]))
    NORM.append(tuple(r))
ITEMS_NORM = NORM
