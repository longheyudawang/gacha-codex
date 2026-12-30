#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""patch_v357_art.py — v357 立绘专项：纠错 40 条（第五人格 26 + 明日方舟 9 + 原神 3 + 鸣潮 2）→ 31 张官方/公开立绘"""
import json, os, re, sys, hashlib
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
INDEX = os.path.join(ROOT, "web", "index.html"); ART = os.path.join(ROOT, "web", "art")
MAP = os.path.join(ROOT, "tools", "v357", "art_map_v357.json"); SW = os.path.join(ROOT, "web", "sw.js")
MARK = "/* v357-art-fill："
ANCHOR = "\nboot().catch((err) => {"
def main():
    html = open(INDEX, encoding="utf-8").read()
    data = json.load(open(MAP, encoding="utf-8"))
    if "__V357_ART__" in html or MARK in html:
        print("[skip] index.html 已含 v357-art-fill"); return 0
    assert html.count(ANCHOR) == 1, "anchor count %d" % html.count(ANCHOR)
    NUM0 = int(data["num0"]); NFILES = int(data["count"])
    table = {}
    for m in data["rebind"]:
        assert os.path.isfile(os.path.join(ROOT, "web", m["file"])), m["file"]
        table[m["id"]] = [m["file"], m["src"], m["channel"], m["name"], m["work"]]
    nums = list(range(NUM0, NUM0 + NFILES))
    js_t = json.dumps(table, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    block = (
        "\n" + MARK + "v357 立绘专项（冻结内容新增，专做纠错：第五人格 26 条 327×571–731×974 低清裁切/压缩图 → 21 张 BWIKI 官方 810×1080 海报立绘；明日方舟 9 条裁切/压缩图 → 7 张 PRTS 官方原图；原神派蒙 3 条 230×345 严重低清 → 1 张原神 BWIKI 官方 668×896；鸣潮鉴心/维里奈 2 条带灰底/压缩版 → 2 张 BWIKI 官方 1442×1800/1321×1500 透明立绘；旧图 32 个文件已复制归档 work/artfill/retired/v357/，web/art 原文件未删、编号不复用） */\n"
        "const __V357_ART__ = %s;\n"
        "(function () {\n"
        "  try {\n"
        "    var bound = 0, seen = 0;\n"
        "    for (var i = 0; i < CONFIG.items.length; i += 1) {\n"
        "      var it = CONFIG.items[i];\n"
        "      if (!it) continue;\n"
        "      var v = __V357_ART__[it.id];\n"
        "      if (!v) continue;\n"
        "      seen += 1;\n"
        "      var u = v[0];\n"
        "      it.img = u; it.portrait = u; it.artUrl = u;\n"
        "      it.src = v[1];\n"
        "      if (!it.source) it.source = {};\n"
        "      it.source.art = v[1]; it.source.image = v[1]; it.source.channel = v[2];\n"
        "      it.source.rights = '角色与图片版权归原作者及版权方所有；图片为游戏/官网官方公开素材或公开角色资料页官方主图，本地存档仅作个人本地展示，不二次分发。';\n"
        "      it.artFixed = true;\n"
        "      bound += 1;\n"
        "    }\n"
        "    window.__V357_ART_BOUND__ = bound; window.__V357_ART_SEEN__ = seen;\n"
        "  } catch (e) {}\n"
        "})();\n"
        "window.__V357_ART_BOUND__ = (window.__V357_ART_BOUND__ || 0); window.__V357_ART_SEEN__ = (window.__V357_ART_SEEN__ || 0);\n"
    ) % js_t
    html = html.replace(ANCHOR, block + ANCHOR, 1)
    m = re.search(r'(<script id="artIdx" type="application/json">)(\[.*?\])(</script>)', html, re.S); assert m, "no artIdx"
    arr = json.loads(m.group(2))
    assert len(arr) == NUM0, (len(arr), NUM0)
    off = arr[-1][0] + arr[-1][1]; start = len(arr)
    for num in nums:
        p = os.path.join(ART, "%04d.webp" % num)
        ln = ((os.path.getsize(p) + 2) // 3) * 4
        arr.append([off, ln]); off += ln
    html = html[:m.start(2)] + json.dumps(arr, separators=(",", ":")) + html[m.end(2):]
    print("artIdx %d → %d" % (start, len(arr)))
    open(INDEX, "w", encoding="utf-8").write(html)
    sw = open(SW, encoding="utf-8").read(); total = len(arr)
    sw2 = re.sub(r"v\d+ · Service Worker", "v357 · Service Worker", sw)
    sw2 = re.sub(r"把 \d+ 张立绘", "把 %d 张立绘" % total, sw2)
    keep = int(total * 1.04 // 100 * 100 + 100)
    sw2 = re.sub(r"const KEEP_MAX = \d+;[^\n]*", "const KEEP_MAX = %d; /* v357：覆盖当前全部 %d 张立绘，给后续扩充留余量并避免滚动图鉴时反复淘汰重下 */" % (keep, total), sw2)
    open(SW, "w", encoding="utf-8").write(sw2)
    print("index.html %d B sha16=%s" % (len(html.encode("utf-8")), hashlib.sha256(html.encode("utf-8")).hexdigest()[:16]))
    print("sw.js %d B sha16=%s" % (len(sw2.encode("utf-8")), hashlib.sha256(sw2.encode("utf-8")).hexdigest()[:16]))
    print("rebind ids", len(table), "total art", total, "KEEP_MAX", keep)
if __name__ == "__main__":
    sys.exit(main())
