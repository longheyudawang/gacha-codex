# -*- coding: utf-8 -*-
"""v363 图片目检表（单图网格）: python3 grid.py <json> <out>  json: [{"label","file"}]"""
import json, sys, os
from PIL import Image, ImageDraw, ImageFont
FONT = ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc', 18)
items = json.load(open(sys.argv[1], encoding='utf-8'))
out = sys.argv[2]
COLS, ROWS = 5, 3
CW, CH = 300, 400
PER = COLS * ROWS
db = '/home/user/Doubao/chats/38460879645333506/gacha-site/work/v363/'
for si in range(0, len(items), PER):
    ch = items[si:si + PER]
    sh = Image.new('RGB', (CW * COLS, CH * ROWS), (245, 245, 245))
    d = ImageDraw.Draw(sh)
    for j, it in enumerate(ch):
        ox = (j % COLS) * CW; oy = (j // COLS) * CH
        try:
            im = Image.open(db + it['file'])
            if im.mode in ('RGBA', 'LA', 'P'):
                im = im.convert('RGBA'); bg = Image.new('RGBA', im.size, (210, 210, 210, 255)); bg.alpha_composite(im); im = bg
            im = im.convert('RGB'); im.thumbnail((CW - 8, CH - 46))
            sh.paste(im, (ox + (CW - im.width) // 2, oy + 26))
        except Exception as e:
            d.text((ox + 4, oy + 200), 'ERR', font=FONT, fill=(200, 0, 0))
        d.text((ox + 4, oy + 4), it['label'][:22], font=FONT, fill=(20, 20, 20))
    p = out % (si // PER + 1)
    sh.save(p, quality=86); print(p)
