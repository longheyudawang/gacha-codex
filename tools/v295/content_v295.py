# -*- coding: utf-8 -*-
import os, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import rows_manga, rows_anime, rows_film, rows_tv, rows_game, rows_celeb1, rows_celeb2
from works import WORKS
from bio_ext import EXT
import rows_extra
DROP = set('''白鸟爱罗 圆城寺仁 塞尔波 芦屋四郎 漆原半藏 西城雷欧哈鲁特 柴田美月 久远飞鸟 黑兔 东堂刀华 柯莱特 伊万莉玛丽亚 饭田小鸟 相泽顺一 藤田惠 8823 耶拉姆 法兰吉丝 雾子 荒卷大辅 齐格 梅勒芙 圣奈 兰兹 小熊 白钟直斗 阿加特·科洛斯纳 缇妲·拉塞尔 琪雅 诺艾尔·希卡 欧尔嘉 席琪 倖田来未 仓木麻衣 YUI 乃木坂46 樱坂46 日向坂46 AKB48 坂本冬美 冰川清志 北岛三郎 今井翼 大仓忠义 横山裕'''.split())
PARTS = [('manga', rows_manga.ROWS), ('anime', rows_anime.ROWS), ('film', rows_film.ROWS), ('tv', rows_tv.ROWS),
         ('game', rows_game.ROWS), ('celebrity', rows_celeb1.ROWS), ('celebrity', rows_celeb2.ROWS),
         ('tv', rows_extra.ROWS[:8]), ('celebrity', rows_extra.ROWS[8:])]
ROWS = []
for cat, rows in PARTS:
    for r in rows:
        if r[1] in DROP:
            continue
        assert len(r) == 9, (cat, r[:2], len(r))
        ROWS.append((cat,) + tuple(r))
NORM = []
for r in ROWS:
    r = list(r)
    assert r[0] in ('manga', 'anime', 'film', 'tv', 'game', 'celebrity'), r[0]
    r[7] = r[7].replace('。，', '。').replace('。。', '。').strip()
    if len(r[7]) < 60 and r[2] in EXT:
        r[7] = r[7].rstrip('。') + '。' + EXT[r[2]]
    assert 60 <= len(r[7]) <= 120, (r[2], len(r[7]))
    NORM.append(tuple(r))
ITEMS_NORM = NORM
WORKS = WORKS
