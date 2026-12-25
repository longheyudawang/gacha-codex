#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""patch_v295_art.py — v295 只补立绘（萌娘百科公开词条主图，逐条目检 + 1:1 目检）"""
import json, os, re, sys, hashlib
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
INDEX = os.path.join(ROOT, "web", "index.html"); ART = os.path.join(ROOT, "web", "art")
MAP = os.path.join(ROOT, "tools", "v295", "art_map.json"); SW = os.path.join(ROOT, "web", "sw.js")
NUM0 = 12682; NFILES = 21
MARK = "/* v295-art-fill："
ANCHOR = "window.__V294_ART_BOUND__ = (window.__V294_ART_BOUND__ || 0); window.__V294_ART_SEEN__ = (window.__V294_ART_SEEN__ || 0);\n"
assert '__V295_ART__' not in open(INDEX,encoding='utf-8').read() or True
def main():
    html = open(INDEX, encoding="utf-8").read()
    mapping = json.load(open(MAP, encoding="utf-8"))
    if "__V295_ART__" in html or MARK in html:
        print("[skip] index.html 已含 v295-art-fill"); return 0
    pos = html.rfind(ANCHOR); assert pos >= 0, "anchor missing"
    table = {}
    for m in mapping:
        assert os.path.isfile(os.path.join(ROOT, "web", m["file"])), m["file"]
        table[m["id"]] = [m["file"], m.get("src") or m.get("page") or "", m["channel"], m["name"], m["work"]]
    assert len(table) == len(mapping), len(table)
    js_table = json.dumps(table, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    block = (
        "\n" + MARK + "v295 六品类扩充配图（21 条：声优/歌手/动漫游戏角色，均非 AI 非二创）：萌娘百科公开词条主图（%d 条绑定映射，零生成零二创，逐条目检 + 1:1 目检；剔除错配、带字幕/文字的宣传卡、游戏商店封面、漫画对白页、群像、logo、水印与低清） */\n"
        "const __V295_ART__ = %s;\n"
        "(function () {\n"
        "  try {\n"
        "    var n = 0, seen = 0;\n"
        "    for (var i = 0; i < CONFIG.items.length; i += 1) {\n"
        "      var it = CONFIG.items[i];\n"
        "      if (!it) continue;\n"
        "      var v = __V295_ART__[it.id];\n"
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
        "    window.__V295_ART_BOUND__ = n; window.__V295_ART_SEEN__ = seen;\n"
        "  } catch (e) {}\n"
        "})();\n"
        "window.__V295_ART_BOUND__ = (window.__V295_ART_BOUND__ || 0); window.__V295_ART_SEEN__ = (window.__V295_ART_SEEN__ || 0);\n"
    ) % (len(table), js_table)
    html = html[:pos + len(ANCHOR)] + html[pos + len(ANCHOR):] + block if False else html.replace(ANCHOR, ANCHOR + block, 1)
    m = re.search(r'(<script id="artIdx" type="application/json">)(\[.*?\])(</script>)', html, re.S); assert m, "no artIdx"
    arr = json.loads(m.group(2))
    nums = sorted(int(os.path.basename(p).split(".")[0]) for p in os.listdir(ART) if p.endswith(".webp") and p[:-5].isdigit() and int(p[:-5]) >= NUM0)
    assert len(nums) == NFILES, len(nums)
    assert nums == list(range(NUM0, NUM0 + NFILES)), (nums[:3], nums[-3:])
    off = arr[-1][0] + arr[-1][1]; start = len(arr)
    for num in nums:
        p = os.path.join(ART, "%04d.webp" % num)
        ln = ((os.path.getsize(p) + 2) // 3) * 4
        arr.append([off, ln]); off += ln
    html = html[:m.start(2)] + json.dumps(arr, separators=(",", ":")) + html[m.end(2):]
    print("artIdx %d → %d" % (start, len(arr)))
    open(INDEX, "w", encoding="utf-8").write(html)
    sw = open(SW, encoding="utf-8").read(); total = len(arr)
    sw2 = re.sub(r"v\d+ · Service Worker", "v295 · Service Worker", sw)
    sw2 = re.sub(r"把 \d+ 张立绘", "把 %d 张立绘" % total, sw2)
    keep = int(total * 1.04 // 100 * 100 + 100)
    sw2 = re.sub(r"const KEEP_MAX = \d+;[^\n]*", "const KEEP_MAX = %d; /* v295：覆盖当前全部 %d 张立绘，给后续扩充留余量并避免滚动图鉴时反复淘汰重下 */" % (keep, total), sw2)
    open(SW, "w", encoding="utf-8").write(sw2)
    print("index.html %d B sha16=%s" % (len(html.encode("utf-8")), hashlib.sha256(html.encode("utf-8")).hexdigest()[:16]))
    print("bound", len(table), "total art", total, "KEEP_MAX", keep)
if __name__ == "__main__":
    sys.exit(main())
