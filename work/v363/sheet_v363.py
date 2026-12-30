# -*- coding: utf-8 -*-
"""v363 目检表：旧图 | 官方新图，6 格/页，大字标签。用法: python3 sheet_v363.py <rows.json> <outprefix> [start] [count]"""
import json, sys, os
from PIL import Image, ImageDraw, ImageFont

ROOT = '/home/user/Doubao/chats/38460879645333506/gacha-site/'
WEB = ROOT + 'web/'
W = ROOT + 'work/v363/'
FONT = ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc', 26)
FONT2 = ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc', 20)

rows = json.load(open(sys.argv[1], encoding='utf-8'))
pref = sys.argv[2]
start = int(sys.argv[3]) if len(sys.argv) > 3 else 0
count = int(sys.argv[4]) if len(sys.argv) > 4 else len(rows)
sel = rows[start:start + count]
CW, CH, COLS, ROWS = 460, 620, 4, 2
PER = COLS * ROWS
os.makedirs(W + 'sheets', exist_ok=True)
for si in range(0, len(sel), PER):
    chunk = sel[si:si + PER]
    sh = Image.new('RGB', (CW * COLS, CH * ROWS), (22, 24, 30))
    d = ImageDraw.Draw(sh)
    for j, r in enumerate(chunk):
        ox = (j % COLS) * CW; oy = (j // COLS) * CH
        half = (CW - 16) // 2
        try:
            old = Image.open(WEB + r['old']).convert('RGB'); old.thumbnail((half, 400))
            sh.paste(old, (ox + 4 + (half - old.width) // 2, oy + 30))
        except Exception:
            pass
        try:
            new = Image.open(W + 'official/' + r['file']).convert('RGB'); new.thumbnail((half, 400))
            sh.paste(new, (ox + 8 + half + (half - new.width) // 2, oy + 30))
        except Exception:
            pass
        d.text((ox + 4, oy + 2), '%s %s' % (r['id'], r['name'][:20]), font=FONT, fill=(255, 235, 150))
        d.text((ox + 4, oy + 445), '旧 %dx%d  →  新 %dx%d  d=%d' % (r['ow'], r['oh'], r['nw'], r['nh'], r['d']),
               font=FONT2, fill=(170, 215, 255))
        d.text((ox + 4, oy + 472), '%s id=%s 形态:%s' % (r['type'], r['nid'], (r['rzfmc'] or '-')[:16]),
               font=FONT2, fill=(150, 235, 180))
        d.text((ox + 4, oy + 499), 'gain %.2f  n=%d  左旧｜右新' % (r['gain'], r['n']), font=FONT2, fill=(210, 210, 210))
    p = W + 'sheets/%s_%02d.jpg' % (pref, si // PER + 1)
    sh.save(p, quality=88)
    print(p)
