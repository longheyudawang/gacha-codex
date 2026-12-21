#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""patch_v253_art.py — v253 缺图补齐（百度百科公开词条主图，逐条目检 + 1:1 比对）"""
import json, os, re, sys, hashlib
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
INDEX = os.path.join(ROOT, "web", "index.html")
ART = os.path.join(ROOT, "web", "art")
MAP = os.path.join(ROOT, "tools", "v253", "art_map.json")
SW = os.path.join(ROOT, "web", "sw.js")
NUM0 = 11238
MARK = "/* v253-art-fill："
ANCHOR = "window.__V252_ART_BOUND__ = (window.__V252_ART_BOUND__ || 0); window.__V252_ART_SEEN__ = (window.__V252_ART_SEEN__ || 0);\n"
def main():
    html = open(INDEX, encoding="utf-8").read()
    mapping = json.load(open(MAP, encoding="utf-8"))
    if MARK in html:
        print("[skip] index.html 已含 v253-art-fill"); return 0
    pos = html.rfind(ANCHOR); assert pos >= 0, "anchor missing"
    table = {}
    for m in mapping:
        assert os.path.isfile(os.path.join(ROOT, "web", m["file"])), m["file"]
        table[m["id"]] = [m["file"], m["src"], m["channel"], m["name"], m["work"]]
    js_table = json.dumps(table, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    block = (
        "\n" + MARK + "v253 缺图补齐：百度百科/萌娘百科公开词条主图（%d 条映射，零生成零二创，逐条目检） */\n"
        "const __V253_ART__ = %s;\n"
        "(function () {\n"
        "  try {\n"
        "    var n = 0, seen = 0;\n"
        "    for (var i = 0; i < CONFIG.items.length; i += 1) {\n"
        "      var it = CONFIG.items[i];\n"
        "      if (!it) continue;\n"
        "      var v = __V253_ART__[it.id];\n"
        "      if (!v) continue;\n"
        "      seen += 1;\n"
        "      var u = v[0];\n"
        "      it.img = u; it.portrait = u; it.artUrl = u;\n"
        "      it.src = v[1];\n"
        "      if (it.source) { it.source.art = v[1]; it.source.image = v[1]; it.source.channel = v[2]; }\n"
        "      if (!it.source) it.source = { art: v[1], image: v[1], channel: v[2], rights: '角色与图片版权归原作者及版权方所有；图片来自百度百科/萌娘百科公开词条主图，仅作个人本地展示，不二次分发。' };\n"
        "      else it.source.rights = '角色与图片版权归原作者及版权方所有；图片来自百度百科/萌娘百科公开词条主图，仅作个人本地展示，不二次分发。';\n"
        "      n += 1;\n"
        "    }\n"
        "    window.__V253_ART_BOUND__ = n; window.__V253_ART_SEEN__ = seen; window.__V252_ART_BOUND__ = (window.__V252_ART_BOUND__ || 0) + n; window.__V252_ART_SEEN__ = (window.__V252_ART_SEEN__ || 0) + seen; window.__V247_ART_BOUND__ = (window.__V247_ART_BOUND__ || 0) + n; window.__V247_ART_SEEN__ = (window.__V247_ART_SEEN__ || 0) + seen;\n"
        "  } catch (e) {}\n"
        "})();\n"
        "window.__V253_ART_BOUND__ = (window.__V253_ART_BOUND__ || 0); window.__V253_ART_SEEN__ = (window.__V253_ART_SEEN__ || 0);\n"
    ) % (len(table), js_table)
    html = html[:pos + len(ANCHOR)] + block + html[pos + len(ANCHOR):]
    m = re.search(r'(<script id="artIdx" type="application/json">)(\[.*?\])(</script>)', html, re.S)
    assert m, "no artIdx"
    arr = json.loads(m.group(2))
    nums = sorted(int(os.path.basename(p).split(".")[0]) for p in os.listdir(ART) if p.endswith(".webp") and p[:-5].isdigit() and int(p[:-5]) >= NUM0)
    if len(arr) <= max(nums):
        off = arr[-1][0] + arr[-1][1]; start = len(arr)
        for num in nums:
            p = os.path.join(ART, "%04d.webp" % num)
            ln = ((os.path.getsize(p) + 2) // 3) * 4
            arr.append([off, ln]); off += ln
        html = html[:m.start(2)] + json.dumps(arr, separators=(",", ":")) + html[m.end(2):]
        print("artIdx %d → %d" % (start, len(arr)))
    else:
        print("[info] artIdx already includes, len=%d" % len(arr))
    open(INDEX, "w", encoding="utf-8").write(html)
    sw = open(SW, encoding="utf-8").read()
    total = len(arr)
    sw2 = re.sub(r"把 \d+ 张立绘", "把 %d 张立绘" % total, sw)
    sw2 = re.sub(r"const KEEP_MAX = \d+;", "const KEEP_MAX = %d;" % (int(total * 1.04 // 100 * 100 + 100)), sw2)
    sw2 = re.sub(r"覆盖当前全部 \d+ 张立绘", "覆盖当前全部 %d 张立绘" % total, sw2)
    if sw2 != sw: open(SW, "w", encoding="utf-8").write(sw2); print("sw.js updated")
    print("index.html %d B sha16=%s" % (len(html.encode("utf-8")), hashlib.sha256(html.encode("utf-8")).hexdigest()[:16]))
    print("bound", len(table))
if __name__ == "__main__":
    sys.exit(main())
