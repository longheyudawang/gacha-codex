# -*- coding: utf-8 -*-
import os, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import rows_manga, rows_anime, rows_film, rows_tv, rows_game, rows_celeb1, rows_celeb2
from works import WORKS

# 307 条：漫画 12 / 动画 37 / 电影 36 / 电视剧 22 / 游戏 60 / 名人 140
MANGA_IDX = [0, 1, 3, 4, 7, 8, 10, 14, 17, 21, 25, 29]
ANIME_IDX = list(range(0, 16)) + list(range(16, 32)) + list(range(40, 45))
ROWS = []
for i in MANGA_IDX: ROWS.append(rows_manga.ROWS[i])
for i in ANIME_IDX: ROWS.append(rows_anime.ROWS[i])
ROWS += rows_film.ROWS + rows_tv.ROWS + rows_game.ROWS + rows_celeb1.ROWS + rows_celeb2.ROWS

# 规范化：清理重复标点，校验长度
NORM = []
for r in ROWS:
    r = list(r)
    assert r[0] in ('manga', 'anime', 'film', 'movie', 'tv', 'game', 'celebrity'), r[0]
    r[7] = r[7].replace('。，', '。').replace('。。', '。').strip()
    assert 60 <= len(r[7]) <= 120, (r[1], r[2], len(r[7]))
    NORM.append(tuple(r))
ITEMS_NORM = NORM