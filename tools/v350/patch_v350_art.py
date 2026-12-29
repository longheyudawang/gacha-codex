#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""patch_v350_art.py — v350 立绘专项：纠错（撤下同人/错配 81 条）+ 外链本地化 9 条 + 述平更正 1 条 + 萌娘百科补 7 条"""
import json, os, re, sys, hashlib
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
INDEX = os.path.join(ROOT, "web", "index.html"); ART = os.path.join(ROOT, "web", "art")
MAP = os.path.join(ROOT, "tools", "v350", "art_map_v350.json"); SW = os.path.join(ROOT, "web", "sw.js")
NUM0 = 13282; NFILES = 16
MARK = "/* v350-art-fill："
ANCHOR = "\nboot().catch((err) => {"
def main():
    html = open(INDEX, encoding="utf-8").read()
    data = json.load(open(MAP, encoding="utf-8"))
    if "__V350_ART__" in html or MARK in html:
        print("[skip] index.html 已含 v350-art-fill"); return 0
    assert html.count(ANCHOR) == 1, "anchor count %d" % html.count(ANCHOR)
    table = {}; nums = []
    for m in data["rebind"]:
        assert os.path.isfile(os.path.join(ROOT, "web", m["file"])), m["file"]
        table[m["id"]] = [m["file"], m["src"], m["channel"], m["name"], m["work"]]
        nums.append(m["num"])
    nums = list(range(NUM0, NUM0 + NFILES))
    delist = {x["id"]: x["reason"] for x in data["delist"]}
    js_d = json.dumps(delist, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    js_t = json.dumps(table, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    block = (
        "\n" + MARK + "v350 立绘专项（纠错 82 条：同人/民间流通来源 75 条撤下 + 错配 7 条撤下；外链本地化 9 条；述平更正 1 条；萌娘百科公开词条主图补 6 张 / 7 条） */\n"
        "const __V350_DELIST__ = %s;\n"
        "const __V350_ART__ = %s;\n"
        "(function () {\n"
        "  try {\n"
        "    var dl = 0, bound = 0, seen = 0;\n"
        "    for (var i = 0; i < CONFIG.items.length; i += 1) {\n"
        "      var it = CONFIG.items[i];\n"
        "      if (!it) continue;\n"
        "      var why = __V350_DELIST__[it.id];\n"
        "      if (why) {\n"
        "        it.img = ''; it.portrait = ''; it.artUrl = '';\n"
        "        it.src = '暂无立绘 · 程序化档案卡（v350 纠错撤下：' + why + '）';\n"
        "        if (it.source) { try { delete it.source.art; delete it.source.image; delete it.source.channel; } catch (e) {} }\n"
        "        dl += 1;\n"
        "      }\n"
        "      var v = __V350_ART__[it.id];\n"
        "      if (!v) continue;\n"
        "      seen += 1;\n"
        "      var u = v[0];\n"
        "      it.img = u; it.portrait = u; it.artUrl = u;\n"
        "      it.src = v[1];\n"
        "      if (!it.source) it.source = {};\n"
        "      it.source.art = v[1]; it.source.image = v[1]; it.source.channel = v[2];\n"
        "      it.source.rights = '角色与图片版权归原作者及版权方所有；图片为公开词条主图/公开角色资料页素材，本地存档仅作个人本地展示，不二次分发。';\n"
        "      bound += 1;\n"
        "    }\n"
        "    window.__V350_DELISTED__ = dl; window.__V350_ART_BOUND__ = bound; window.__V350_ART_SEEN__ = seen;\n"
        "  } catch (e) {}\n"
        "})();\n"
        "window.__V350_DELISTED__ = (window.__V350_DELISTED__ || 0); window.__V350_ART_BOUND__ = (window.__V350_ART_BOUND__ || 0); window.__V350_ART_SEEN__ = (window.__V350_ART_SEEN__ || 0);\n"
    ) % (js_d, js_t)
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
    sw2 = re.sub(r"v\d+ · Service Worker", "v350 · Service Worker", sw)
    sw2 = re.sub(r"把 \d+ 张立绘", "把 %d 张立绘" % total, sw2)
    keep = int(total * 1.04 // 100 * 100 + 100)
    sw2 = re.sub(r"const KEEP_MAX = \d+;[^\n]*", "const KEEP_MAX = %d; /* v350：覆盖当前全部 %d 张立绘，给后续扩充留余量并避免滚动图鉴时反复淘汰重下 */" % (keep, total), sw2)
    open(SW, "w", encoding="utf-8").write(sw2)
    print("index.html %d B sha16=%s" % (len(html.encode("utf-8")), hashlib.sha256(html.encode("utf-8")).hexdigest()[:16]))
    print("sw.js %d B sha16=%s" % (len(sw2.encode("utf-8")), hashlib.sha256(sw2.encode("utf-8")).hexdigest()[:16]))
    print("delist", len(delist), "rebind ids", len(table), "total art", total, "KEEP_MAX", keep)
if __name__ == "__main__":
    sys.exit(main())
