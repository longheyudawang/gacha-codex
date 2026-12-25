# -*- coding: utf-8 -*-
import os, sys, json
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import rows_manga, rows_anime, rows_film, rows_tv, rows_game, rows_celeb1, rows_celeb2, rows_extra
from works import WORKS

DROP_MANGA = set('朱诺 御茶水博士 中野二乃 中野四叶 中野五月 古桥文乃 绪方理珠 小柳花子 桦仓太郎 月乃 松代健 平本洸一 北见淳 格雷 艾露莎 温蒂 哈比 不破尚 社幸一 琴南奏江'.split())
DROP_ANIME = set('三宅日向 白石结月 卡莲 娜娜莉 夏莉 南部赝作 白都有希子 南小鸟 园田海未 艾丝黛拉 桃乐丝 莱登 安琪 莎菲 卡内特 咪咪 小豆 明石真秀 大鸣门梦妮'.split())
M = [r for r in rows_manga.ROWS if r[1] not in DROP_MANGA] + list(rows_extra.MANGA_EXTRA)
A = [r for r in rows_anime.ROWS if r[1] not in DROP_ANIME] + list(rows_extra.ANIME_EXTRA)
PARTS = [('manga', M), ('anime', A), ('film', rows_film.ROWS), ('tv', rows_tv.ROWS), ('game', rows_game.ROWS),
         ('celebrity', rows_celeb1.ROWS), ('celebrity', rows_celeb2.ROWS)]
ROWS = []
for cat, rows in PARTS:
    for r in rows:
        assert len(r) == 9, (cat, r[:2], len(r))
        ROWS.append((cat,) + tuple(r))
assert len(DROP_MANGA) == 20 and len(DROP_ANIME) == 19
assert len(ROWS) == 375, len(ROWS)
assert len(set(r[2] for r in ROWS)) == len(ROWS), '重名'
assert len(set(r[7] for r in ROWS)) == len(ROWS), '重复 bio'
bad = [(r[2], len(r[7])) for r in ROWS if not 60 <= len(r[7]) <= 120]
assert not bad, bad
for r in ROWS:
    assert r[0] in ('manga','anime','film','tv','game','celebrity'), r[0]
    assert r[1] in WORKS or r[1] in json.load(open('/home/user/Doubao/chats/38460879645333506/work/v296/existing_works.json')), r[1]
ITEMS_NORM = ROWS
WORKS = WORKS
