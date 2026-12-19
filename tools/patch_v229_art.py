#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
patch_v229_art.py — v229 六品类缺图补齐（百度百科/萌娘百科公开资料页主图，可重复执行防呆）
1. 把 tools/v229/art_map.json 写成 index.html 内 v229-art-fill IIFE（挂在 v227 块之后）
2. 把 web/art/6849…6871 登记进 <script id="artIdx">
素材红线：不生成任何图片；全部为百度百科/萌娘百科公开词条主图，逐条目检剔除错配/截图/UI/文字图；零生成零重绘。
"""
import json, os, re, sys, hashlib
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INDEX = os.path.join(ROOT, "web", "index.html")
ART = os.path.join(ROOT, "web", "art")
MAP = os.path.join(ROOT, "tools", "v229", "art_map.json")
NUM0 = 6849
MARK = "/* v229-art-fill："
ANCHOR = "    window.__V228_ART_BOUND__ = n; window.__V228_ART_SEEN__ = seen;\n  } catch (e) {}\n})();\n"

def main():
    html = open(INDEX, encoding="utf-8").read()
    mapping = json.load(open(MAP, encoding="utf-8"))
    if MARK in html:
        print("[skip] index.html 已含 v229-art-fill")
        return 0
    pos = html.rfind(ANCHOR)
    if pos < 0:
        print("[fail] 找不到注入锚点")
        return 1
    table = {}
    for m in mapping:
        if not os.path.isfile(os.path.join(ROOT, "web", m["file"])):
            print("[fail] 缺文件", m["file"]); return 1
        table[m["id"]] = [m["file"], m["src"], m["channel"], m["name"], m["work"]]
    js_table = json.dumps(table, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    block = (
        "\n" + MARK + "v229 缺图补齐：百度百科/萌娘百科公开资料页主图 + 同角色既有合规立绘复用（%d 条映射，零生成零二创，逐条目检） */\n"
        "const __V229_ART__ = %s;\n"
        "(function () {\n"
        "  try {\n"
        "    var n = 0, seen = 0;\n"
        "    for (var i = 0; i < CONFIG.items.length; i += 1) {\n"
        "      var it = CONFIG.items[i];\n"
        "      if (!it) continue;\n"
        "      var v = __V229_ART__[it.id];\n"
        "      if (!v) continue;\n"
        "      seen += 1;\n"
        "      var u = v[0];\n"
        "      it.img = u; it.portrait = u; it.artUrl = u;\n"
        "      it.src = v[1];\n"
        "      if (it.source) { it.source.art = v[1]; it.source.image = v[1]; it.source.channel = v[2]; }\n"
        "      if (!it.source) it.source = { art: v[1], image: v[1], channel: v[2], rights: '角色与图片版权归原作者及版权方所有；图片来自公开百科资料页主图，仅作个人本地展示，不二次分发。' };\n"
        "      else it.source.rights = '角色与图片版权归原作者及版权方所有；图片来自公开百科资料页主图，仅作个人本地展示，不二次分发。';\n"
        "      n += 1;\n"
        "    }\n"
        "    window.__V229_ART_BOUND__ = n; window.__V229_ART_SEEN__ = seen;\n"
        "  } catch (e) {}\n"
        "})();\n"
    ) % (len(table), js_table)
    html = html[:pos + len(ANCHOR)] + block + html[pos + len(ANCHOR):]
    m = re.search(r'(<script id="artIdx" type="application/json">)(\[.*?\])(</script>)', html, re.S)
    if not m:
        print("[fail] 找不到 artIdx"); return 1
    arr = json.loads(m.group(2))
    nums = sorted(int(os.path.basename(p).split(".")[0]) for p in os.listdir(ART)
                  if p.endswith(".webp") and p[:-5].isdigit() and int(p[:-5]) >= NUM0)
    if len(arr) <= max(nums):
        off = arr[-1][0] + arr[-1][1]
        start = len(arr)
        for num in nums:
            if num < len(arr): continue
            p = os.path.join(ART, "%04d.webp" % num)
            ln = ((os.path.getsize(p) + 2) // 3) * 4
            arr.append([off, ln]); off += ln
        html = html[:m.start(2)] + json.dumps(arr, separators=(",", ":")) + html[m.end(2):]
        print("artIdx %d → %d" % (start, len(arr)))
    else:
        print("[info] artIdx 已包含 (%d 条)" % len(arr))
    open(INDEX, "w", encoding="utf-8").write(html)
    print("index.html %d B sha16=%s" % (len(html.encode("utf-8")), hashlib.sha256(html.encode("utf-8")).hexdigest()[:16]))
    print("bound mappings:", len(table))
    return 0

if __name__ == "__main__":
    sys.exit(main())
