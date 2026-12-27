#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""patch_v326_art.py — v326 立绘补齐（4 条：榊游矢、黑咲隼、星矢、冰璃，萌娘百科公开词条主图，非 AI 非二创）"""
import json, os, re, sys, hashlib
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
INDEX = os.path.join(ROOT, "web", "index.html"); ART = os.path.join(ROOT, "web", "art")
MAP = os.path.join(ROOT, "tools", "v326", "art_map.json"); SW = os.path.join(ROOT, "web", "sw.js")
NUM0 = 13108; NFILES = 4
MARK = "/* v326-art-fill："
ANCHOR = "window.__V324_ART_BOUND__ = (window.__V324_ART_BOUND__ || 0); window.__V324_ART_SEEN__ = (window.__V324_ART_SEEN__ || 0);\n"
def main():
    html = open(INDEX, encoding="utf-8").read()
    mapping = json.load(open(MAP, encoding="utf-8"))
    if "__V326_ART__" in html or MARK in html:
        print("[skip] index.html 已含 v326-art-fill"); return 0
    assert html.count(ANCHOR) == 1, "anchor missing"
    table = {}
    nums = []
    for m in mapping:
        if m.get("num", 0) < NUM0: continue
        assert os.path.isfile(os.path.join(ROOT, "web", m["file"])), m["file"]
        table[m["id"]] = [m["file"], m.get("src") or m.get("page") or "", m["channel"], m["name"], m["work"]]
        nums.append(m["num"])
    assert len(table) == NFILES, len(table)
    nums.sort(); assert nums == list(range(NUM0, NUM0 + NFILES)), nums
    js_table = json.dumps(table, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    block = (
        "\n" + MARK + "v326 立绘补齐（4 条：游戏王ARC-V 榊游矢/黑咲隼、圣斗士星矢ND 星矢、天地劫 冰璃，非 AI 非二创）：萌娘百科公开词条主图（%d 条绑定映射，零生成零二创，逐条目检 + 1:1 目检；55 候选 51 条因错配/带文字/logo/截图/群像/低清/同人风险剔除） */\n"
        "const __V326_ART__ = %s;\n"
        "(function () {\n"
        "  try {\n"
        "    var n = 0, seen = 0;\n"
        "    for (var i = 0; i < CONFIG.items.length; i += 1) {\n"
        "      var it = CONFIG.items[i];\n"
        "      if (!it) continue;\n"
        "      var v = __V326_ART__[it.id];\n"
        "      if (!v) continue;\n"
        "      seen += 1;\n"
        "      var u = v[0];\n"
        "      it.img = u; it.portrait = u; it.artUrl = u;\n"
        "      it.src = v[1];\n"
        "      if (!it.source) it.source = {};\n"
        "      it.source.art = v[1]; it.source.image = v[1]; it.source.channel = v[2];\n"
        "      it.source.rights = '角色与图片版权归原作者及版权方所有；图片来自萌娘百科公开词条主图，仅作个人本地展示，不二次分发。';\n"
        "      n += 1;\n"
        "    }\n"
        "    window.__V326_ART_BOUND__ = n; window.__V326_ART_SEEN__ = seen;\n"
        "  } catch (e) {}\n"
        "})();\n"
        "window.__V326_ART_BOUND__ = (window.__V326_ART_BOUND__ || 0); window.__V326_ART_SEEN__ = (window.__V326_ART_SEEN__ || 0);\n"
    ) % (len(table), js_table)
    html = html.replace(ANCHOR, ANCHOR + block, 1)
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
    sw2 = re.sub(r"v\d+ · Service Worker", "v326 · Service Worker", sw)
    sw2 = re.sub(r"把 \d+ 张立绘", "把 %d 张立绘" % total, sw2)
    keep = int(total * 1.04 // 100 * 100 + 100)
    sw2 = re.sub(r"const KEEP_MAX = \d+;[^\n]*", "const KEEP_MAX = %d; /* v326：覆盖当前全部 %d 张立绘，给后续扩充留余量并避免滚动图鉴时反复淘汰重下 */" % (keep, total), sw2)
    open(SW, "w", encoding="utf-8").write(sw2)
    print("index.html %d B sha16=%s" % (len(html.encode("utf-8")), hashlib.sha256(html.encode("utf-8")).hexdigest()[:16]))
    print("sw.js %d B sha16=%s" % (len(sw2.encode("utf-8")), hashlib.sha256(sw2.encode("utf-8")).hexdigest()[:16]))
    print("bound", len(table), "total art", total, "KEEP_MAX", keep)
if __name__ == "__main__":
    sys.exit(main())
