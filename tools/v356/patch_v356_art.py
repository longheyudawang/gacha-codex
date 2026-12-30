#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""patch_v356_art.py — v356 立绘专项：纠错 52 条（P5 33 + 明日方舟 9 + 鸣潮 9 + 星铁 1）→ 3 张新官方立绘 + 49 条复用既有官方/公开立绘"""
import json, os, re, sys, hashlib
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
INDEX = os.path.join(ROOT, "web", "index.html"); ART = os.path.join(ROOT, "web", "art")
MAP = os.path.join(ROOT, "tools", "v356", "art_map_v356.json"); SW = os.path.join(ROOT, "web", "sw.js")
MARK = "/* v356-art-fill："
ANCHOR = "\nboot().catch((err) => {"
def main():
    html = open(INDEX, encoding="utf-8").read()
    data = json.load(open(MAP, encoding="utf-8"))
    if "__V356_ART__" in html or MARK in html:
        print("[skip] index.html 已含 v356-art-fill"); return 0
    assert html.count(ANCHOR) == 1, "anchor count %d" % html.count(ANCHOR)
    NUM0 = int(data["num0"]); NFILES = int(data["count"])
    table = {}
    for m in data["rebind"]:
        assert os.path.isfile(os.path.join(ROOT, "web", m["file"])), m["file"]
        table[m["id"]] = [m["file"], m["src"], m["channel"], m["name"], m["work"]]
    nums = list(range(NUM0, NUM0 + NFILES))
    js_t = json.dumps(table, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    block = (
        "\n" + MARK + "v356 立绘专项（冻结内容新增，专做纠错：女神异闻录5 33 条旧 800×900 低清压缩/错配图 → 3 张新官方立绘 + 30 条复用既有官方公开立绘；明日方舟 9 条旧百科压缩/半身低清图 → 8 条复用既有精二 + 1 张棘刺新精二；鸣潮 9 条旧百科压缩图 → 复用既有 BWIKI 官方立绘；星穹铁道 1 条缇宝旧 1600×1600 → 复用 2048×2048 官方立绘；旧图 27 个文件已复制归档 work/artfill/retired/v356/，web/art 原文件未删、编号不复用） */\n"
        "const __V356_ART__ = %s;\n"
        "(function () {\n"
        "  try {\n"
        "    var bound = 0, seen = 0;\n"
        "    for (var i = 0; i < CONFIG.items.length; i += 1) {\n"
        "      var it = CONFIG.items[i];\n"
        "      if (!it) continue;\n"
        "      var v = __V356_ART__[it.id];\n"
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
        "    window.__V356_ART_BOUND__ = bound; window.__V356_ART_SEEN__ = seen;\n"
        "  } catch (e) {}\n"
        "})();\n"
        "window.__V356_ART_BOUND__ = (window.__V356_ART_BOUND__ || 0); window.__V356_ART_SEEN__ = (window.__V356_ART_SEEN__ || 0);\n"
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
    sw2 = re.sub(r"v\d+ · Service Worker", "v356 · Service Worker", sw)
    sw2 = re.sub(r"把 \d+ 张立绘", "把 %d 张立绘" % total, sw2)
    keep = int(total * 1.04 // 100 * 100 + 100)
    sw2 = re.sub(r"const KEEP_MAX = \d+;[^\n]*", "const KEEP_MAX = %d; /* v356：覆盖当前全部 %d 张立绘，给后续扩充留余量并避免滚动图鉴时反复淘汰重下 */" % (keep, total), sw2)
    open(SW, "w", encoding="utf-8").write(sw2)
    print("index.html %d B sha16=%s" % (len(html.encode("utf-8")), hashlib.sha256(html.encode("utf-8")).hexdigest()[:16]))
    print("sw.js %d B sha16=%s" % (len(sw2.encode("utf-8")), hashlib.sha256(sw2.encode("utf-8")).hexdigest()[:16]))
    print("rebind ids", len(table), "total art", total, "KEEP_MAX", keep)
if __name__ == "__main__":
    sys.exit(main())
