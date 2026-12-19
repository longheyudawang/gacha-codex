#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
patch_v222_art.py — v222 立绘补齐第三轮（可重复执行防呆）

  1. 把 tools/v222/art_map.json 的 id → 立绘绑定写成 index.html 里的 v222-art-fix IIFE（挂在 v221 块之后）
  2. 把 web/art/ 新增的编号（3374 起）登记进 <script id="artIdx">（只追加，原有 0…3373 不动）
素材红线：不生成任何图片；新增立绘均取自公开人物资料页（百度百科 / 豆瓣人物页主图，逐条记录词条页面与主图文件名）。
"""
import json, os, re, sys, hashlib
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INDEX = os.path.join(ROOT, "web", "index.html")
ART = os.path.join(ROOT, "web", "art")
MAP = os.path.join(ROOT, "tools", "v222", "art_map.json")
ANCHOR = "    window.__V221_ART_BOUND__ = n; window.__V221_ART_SEEN__ = seen;\n  } catch (e) {}\n})();\n"
MARK = "/* v222-art-fix："


def main():
    html = open(INDEX, encoding="utf-8").read()
    mapping = json.load(open(MAP, encoding="utf-8"))
    if MARK in html:
        print("[skip] index.html 已含 v222-art-fix")
        return 0
    pos = html.rfind(ANCHOR)
    if pos < 0:
        print("[fail] 找不到注入锚点")
        return 1
    table = {}
    new_nums = []
    for m in mapping:
        art = m["file"]
        if art.startswith("art/") and not os.path.isfile(os.path.join(ROOT, "web", art)):
            print("[fail] 缺文件", art)
            return 1
        table[m["id"]] = [m["file"], m["src"], m["channel"], m["name"], m["cat"]]
        if m.get("new"):
            new_nums.append(int(os.path.basename(m["file"]).split(".")[0]))
    js_table = json.dumps(table, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    n_num = len(new_nums)
    block = (
        "\n" + MARK + "v222 立绘补齐第三轮：为历史遗留「暂无立绘」条目补齐公开人物资料页立绘（%d 条，新增 art/ 图 %d 张） */\n"
        "const __V222_ART__ = %s;\n"
        "(function () {\n"
        "  try {\n"
        "    var n = 0, seen = 0;\n"
        "    for (var i = 0; i < CONFIG.items.length; i += 1) {\n"
        "      var it = CONFIG.items[i];\n"
        "      if (!it) continue;\n"
        "      var v = __V222_ART__[it.id];\n"
        "      if (!v) continue;\n"
        "      seen += 1;\n"
        "      var u = v[0];\n"
        "      it.img = u; it.portrait = u; it.artUrl = u;\n"
        "      it.src = v[1];\n"
        "      if (it.source) { it.source.art = v[1]; it.source.image = v[1]; it.source.channel = v[2]; }\n"
        "      if (!it.source) it.source = { art: v[1], image: v[1], channel: v[2], rights: '角色与图片版权归原作者及版权方所有；图片取自公开人物资料页，仅作个人本地展示，不二次分发。' };\n"
        "      else it.source.rights = '角色与图片版权归原作者及版权方所有；图片取自公开人物资料页，仅作个人本地展示，不二次分发。';\n"
        "      n += 1;\n"
        "    }\n"
        "    window.__V222_ART_BOUND__ = n; window.__V222_ART_SEEN__ = seen;\n"
        "  } catch (e) {}\n"
        "})();\n"
    ) % (len(table), n_num, js_table)
    html = html[:pos + len(ANCHOR)] + block + html[pos + len(ANCHOR):]

    m = re.search(r'(<script id="artIdx" type="application/json">)(\[.*?\])(</script>)', html, re.S)
    if not m:
        print("[fail] 找不到 artIdx")
        return 1
    arr = json.loads(m.group(2))
    new_nums = sorted(new_nums)
    if not new_nums:
        print("[fail] 映射表里没有新图")
        return 1
    if len(arr) <= max(new_nums):
        off = arr[-1][0] + arr[-1][1]
        start = len(arr)
        for num in new_nums:
            if num < len(arr):
                continue
            p = os.path.join(ART, "%04d.webp" % num)
            if not os.path.isfile(p):
                print("[fail] 缺立绘文件", p)
                return 1
            ln = ((os.path.getsize(p) + 2) // 3) * 4
            arr.append([off, ln])
            off += ln
        html = html[:m.start(2)] + json.dumps(arr, separators=(",", ":")) + html[m.end(2):]
        print("artIdx %d → %d" % (start, len(arr)))
    else:
        print("[info] artIdx 已包含 (%d 条)，跳过追加" % len(arr))

    open(INDEX, "w", encoding="utf-8").write(html)
    print("index.html %d B sha16=%s" % (len(html.encode("utf-8")), hashlib.sha256(html.encode("utf-8")).hexdigest()[:16]))
    print("bound mappings:", len(table))
    return 0


if __name__ == "__main__":
    sys.exit(main())