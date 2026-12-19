# -*- coding: utf-8 -*-
"""v220 立绘补齐第二轮：阶段2 — 下载候选图、转 webp 预览、生成联系表供人工目检。
用法: python3 dl_v220.py [--all]
输出: /tmp/v220/dl/<id>-<n>.bin 原图, /tmp/v220/webp/<key>.webp, tools/v220/dl_meta.json, /tmp/v220/sheets/*.jpg
"""
import json, os, re, sys, time, hashlib, io, urllib.request
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw

ROOT = "/home/user/Doubao/chats/38460879645333506/gacha-site"
V = ROOT + "/tools/v220"
DL = "/tmp/v220/dl"; WP = "/tmp/v220/webp"; SH = "/tmp/v220/sheets"
for d in (DL, WP, SH):
    os.makedirs(d, exist_ok=True)
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"

import sys as _s
SRC = _s.argv[1] if len(_s.argv) > 1 else "candidates_merged.json"
cands = json.load(open(V + "/" + SRC, encoding="utf-8"))
picked = []
byid = {}
for c in cands:
    if not c.get("rel"):
        continue
    w, h = c.get("w") or 0, c.get("h") or 0
    if w and h and (min(w, h) < 200 or max(w, h) / max(1, min(w, h)) > 3.2):
        continue
    cur = byid.get(c["id"])
    if cur is None or (c["kind"] == "exact" and cur["kind"] != "exact"):
        byid[c["id"]] = c
picked = list(byid.values())
print("picked", len(picked), flush=True)


def dl(c):
    key = hashlib.md5(c["src"].encode()).hexdigest()[:14]
    c["key"] = key
    binp = os.path.join(DL, key + ".bin")
    if os.path.exists(binp) and os.path.getsize(binp) > 1000:
        c["raw"] = binp; return c
    for k in range(3):
        try:
            r = urllib.request.Request(c["src"], headers={"User-Agent": UA, "Referer": "https://zh.moegirl.org.cn/"})
            with urllib.request.urlopen(r, timeout=30) as f:
                data = f.read()
            if len(data) > 800:
                open(binp, "wb").write(data); c["raw"] = binp; return c
        except Exception as e:
            c["err"] = str(e)[:80]; time.sleep(1.0 + k)
    return c


with ThreadPoolExecutor(max_workers=8) as ex:
    res = list(ex.map(dl, picked))
ok, bad = [], []
for c in res:
    if not c.get("raw"):
        bad.append(c); continue
    try:
        im = Image.open(c["raw"]); im.load()
        c["orig"] = list(im.size); c["fmt"] = im.format
        if im.mode in ("RGBA", "LA", "P"):
            im = im.convert("RGBA")
            bg = Image.new("RGB", im.size, (255, 255, 255)); bg.paste(im, mask=im.split()[-1]); im = bg
        else:
            im = im.convert("RGB")
        if max(im.size) > 900:
            im.thumbnail((900, 900), Image.LANCZOS)
        c["size"] = list(im.size)
        wp = os.path.join(WP, c["key"] + ".webp")
        im.save(wp, "WEBP", quality=82, method=4)
        c["webp"] = wp; c["bytes"] = os.path.getsize(wp)
        ok.append(c)
    except Exception as e:
        c["err"] = "pil:" + str(e)[:80]; bad.append(c)
print("downloaded ok", len(ok), "bad", len(bad), flush=True)
json.dump(ok, open(V + "/dl_meta.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
json.dump([{"id": c["id"], "name": c["name"], "from": c["from"], "src": c["src"], "err": c.get("err")} for c in bad], open(V + "/dl_bad.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)

# 联系表
from PIL import ImageFont
try:
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 16)
except Exception:
    font = ImageFont.load_default()
CW, CH, COLS, ROWS = 230, 300, 5, 4
per = COLS * ROWS
for si in range(0, len(ok), per):
    chunk = ok[si:si + per]
    sheet = Image.new("RGB", (CW * COLS, CH * ROWS), (30, 30, 36))
    dr = ImageDraw.Draw(sheet)
    for j, c in enumerate(chunk):
        cx, cy = (j % COLS) * CW, (j // COLS) * CH
        try:
            im = Image.open(c["webp"]); im.thumbnail((CW - 8, CH - 34))
            ox, oy = cx + (CW - im.width) // 2, cy + 28 + (CH - 34 - im.height) // 2
            sheet.paste(im, (ox, oy))
        except Exception:
            pass
        dr.text((cx + 4, cy + 4), "#%d %s" % (si + j, c["key"][:6]), fill=(255, 220, 120), font=font)
    sheet.save(os.path.join(SH, "sheet_%02d.jpg" % (si // per)), quality=72)
print("sheets", (len(ok) + per - 1) // per, "index file", V + "/dl_index.json")
json.dump([{"i": i, "key": c["key"], "id": c["id"], "name": c["name"], "from": c["from"], "cat": c["cat"], "title": c["title"], "kind": c["kind"], "src": c["src"], "page": "https://zh.moegirl.org.cn/" + urllib.parse.quote(c["title"]) if False else "", "size": c["size"], "orig": c["orig"], "bytes": c["bytes"]} for i, c in enumerate(ok)], open(V + "/dl_index.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)