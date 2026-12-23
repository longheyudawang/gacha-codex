#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""patch_v267_art.py — v267 立绘补齐（萌娘百科公开词条主图，逐条目检 + 1:1 目检）"""
import json, os, re, sys, hashlib
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
INDEX = os.path.join(ROOT, "web", "index.html"); ART = os.path.join(ROOT, "web", "art")
MAP = os.path.join(ROOT, "tools", "v267", "art_map.json"); SW = os.path.join(ROOT, "web", "sw.js")
NUM0 = 12109
MARK = "/* v267-art-fill："
ANCHOR = "window.__V266_ART_BOUND__ = (window.__V266_ART_BOUND__ || 0); window.__V266_ART_SEEN__ = (window.__V266_ART_SEEN__ || 0);\n"
def main():
    html = open(INDEX, encoding="utf-8").read()
    mapping = json.load(open(MAP, encoding="utf-8"))
    if MARK in html:
        print("[skip] index.html 已含 v267-art-fill"); return 0
    pos = html.rfind(ANCHOR); assert pos >= 0, "anchor missing"
    table = {}
    SKIP = set()  # 26 个文件中 12123/12134 已从 art_map 剔除，保留空槽不绑定
    for m in mapping:
        if m["id"] in SKIP:
            continue
        assert os.path.isfile(os.path.join(ROOT, "web", m["file"])), m["file"]
        table[m["id"]] = [m["file"], m["src"], m["channel"], m["name"], m["work"]]
    assert len(table) == len(mapping), len(table)
    assert len(set(m["id"] for m in mapping)) == len(mapping)
    js_table = json.dumps(table, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    block = (
        "\n" + MARK + "v267 缺图补齐：萌娘百科公开词条主图（%d 条绑定映射，零生成零二创，逐条目检；错配/带字/水印/低清均已剔除；26 张逐条目检后绑定 23 张，12123/12134 空槽未绑定） */\n"
        "const __V266_ART__ = %s;\n"
        "(function () {\n"
        "  try {\n"
        "    var n = 0, seen = 0;\n"
        "    for (var i = 0; i < CONFIG.items.length; i += 1) {\n"
        "      var it = CONFIG.items[i];\n"
        "      if (!it) continue;\n"
        "      var v = __V266_ART__[it.id];\n"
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
        "    window.__V266_ART_BOUND__ = n; window.__V266_ART_SEEN__ = seen;\n"
        "  } catch (e) {}\n"
        "})();\n"
        "window.__V266_ART_BOUND__ = (window.__V266_ART_BOUND__ || 0); window.__V266_ART_SEEN__ = (window.__V266_ART_SEEN__ || 0);\n"
    ) % (len(table), js_table)
    html = html[:pos + len(ANCHOR)] + block + html[pos + len(ANCHOR):]
    m = re.search(r'(<script id="artIdx" type="application/json">)(\[.*?\])(</script>)', html, re.S); assert m, "no artIdx"
    arr = json.loads(m.group(2))
    nums = sorted(int(os.path.basename(p).split(".")[0]) for p in os.listdir(ART) if p.endswith(".webp") and p[:-5].isdigit() and int(p[:-5]) >= NUM0)
    assert len(nums) == 26, len(nums)
    assert nums == list(range(NUM0, NUM0 + 26)), (nums[:3], nums[-3:])
    off = arr[-1][0] + arr[-1][1]; start = len(arr)
    for num in nums:
        p = os.path.join(ART, "%04d.webp" % num)
        ln = ((os.path.getsize(p) + 2) // 3) * 4
        arr.append([off, ln]); off += ln
    html = html[:m.start(2)] + json.dumps(arr, separators=(",", ":")) + html[m.end(2):]
    print("artIdx %d → %d" % (start, len(arr)))
    open(INDEX, "w", encoding="utf-8").write(html)
    sw = open(SW, encoding="utf-8").read(); total = len(arr)
    sw2 = re.sub(r"v\d+ · Service Worker", "v267 · Service Worker", sw)
    sw2 = re.sub(r"把 \d+ 张立绘", "把 %d 张立绘" % total, sw2)
    keep = int(total * 1.04 // 100 * 100 + 100)
    sw2 = re.sub(r"const KEEP_MAX = \d+;[^\n]*", "const KEEP_MAX = %d; /* v267：覆盖当前全部 %d 张立绘，给后续扩充留余量并避免滚动图鉴时反复淘汰重下 */" % (keep, total), sw2)
    open(SW, "w", encoding="utf-8").write(sw2)
    print("index.html %d B sha16=%s" % (len(html.encode("utf-8")), hashlib.sha256(html.encode("utf-8")).hexdigest()[:16]))
    print("bound", len(table), "total art", total, "KEEP_MAX", keep)
if __name__ == "__main__":
    sys.exit(main())
