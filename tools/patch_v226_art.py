#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
patch_v226_art.py — v226 神话级立绘本地化（可重复执行防呆）

  1. 把 tools/v226/art_map.json 的 id → 立绘绑定写成 index.html 里的 v226-art-fix IIFE（挂在 v225 数据保护块之后）
  2. 把 web/art/ 新增编号（3959 起）登记进 <script id="artIdx">（只追加，原有 0…3958 不动）

素材红线：不生成任何图片。本批 1,389 张全部是项目条目原本就引用的公开图片直链
（cdn.jsdelivr.net 上的项目既有外链），本次仅做「下载 + 转码 + 本地编号」，未新增任何图源、未做任何生成或重绘。
"""
import json, os, re, sys, hashlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INDEX = os.path.join(ROOT, "web", "index.html")
ART = os.path.join(ROOT, "web", "art")
MAP = os.path.join(ROOT, "tools", "v226", "art_map.json")
NUM0 = 3959  # 本轮新增立绘起始编号
MARK = "/* v226-art-fix："
ANCHOR = "      if (s.channel === '\\u516c\\u5f00\\u56fe\\u7247\\u641c\\u7d22\\uff08\\u6c11\\u95f4\\u6d41\\u901a\\u7acb\\u7ed8\\uff09') s.channel = '\\u516d\\u54c1\\u7c7b\\u56fe\\u9274 \\u00b7 \\u7a0b\\u5e8f\\u5316\\u6863\\u6848\\u5361';\n    }\n  } catch (e) {}\n})();\n"


def main():
    html = open(INDEX, encoding="utf-8").read()
    mapping = json.load(open(MAP, encoding="utf-8"))
    if MARK in html:
        print("[skip] index.html 已含 v226-art-fix")
        return 0
    pos = html.rfind(ANCHOR)
    if pos < 0:
        print("[fail] 找不到注入锚点")
        return 1
    table, new_nums = {}, []
    for m in mapping:
        art = m["file"]
        if not os.path.isfile(os.path.join(ROOT, "web", art)):
            print("[fail] 缺文件", art)
            return 1
        table[m["id"]] = [m["file"], m["src"], m["channel"], m["name"], m["cat"]]
        if m.get("new"):
            new_nums.append(int(os.path.basename(m["file"]).split(".")[0]))

    js_table = json.dumps(table, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    block = (
        "\n" + MARK + "v226 神话级立绘本地化：把项目条目原本引用的公开图片直链下载为本地立绘（%d 条映射，新增 art/ 图 %d 张，零生成零重绘） */\n"
        "const __V226_ART__ = %s;\n"
        "(function () {\n"
        "  try {\n"
        "    var n = 0, seen = 0;\n"
        "    for (var i = 0; i < CONFIG.items.length; i += 1) {\n"
        "      var it = CONFIG.items[i];\n"
        "      if (!it) continue;\n"
        "      var v = __V226_ART__[it.id];\n"
        "      if (!v) continue;\n"
        "      seen += 1;\n"
        "      var u = v[0];\n"
        "      it.img = u; it.portrait = u; it.artUrl = u;\n"
        "      it.src = v[1];\n"
        "      if (it.source) { it.source.art = v[1]; it.source.image = v[1]; it.source.channel = v[2]; }\n"
        "      if (!it.source) it.source = { art: v[1], image: v[1], channel: v[2], rights: '角色与图片版权归原作者及版权方所有；图片下载自项目既有公开图片直链，仅作个人本地展示，不二次分发。' };\n"
        "      else it.source.rights = '角色与图片版权归原作者及版权方所有；图片下载自项目既有公开图片直链，仅作个人本地展示，不二次分发。';\n"
        "      n += 1;\n"
        "    }\n"
        "    window.__V226_ART_BOUND__ = n; window.__V226_ART_SEEN__ = seen;\n"
        "  } catch (e) {}\n"
        "})();\n"
    ) % (len(table), len(new_nums), js_table)
    html = html[:pos + len(ANCHOR)] + block + html[pos + len(ANCHOR):]

    m = re.search(r'(<script id="artIdx" type="application/json">)(\[.*?\])(</script>)', html, re.S)
    if not m:
        print("[fail] 找不到 artIdx")
        return 1
    arr = json.loads(m.group(2))
    # artIdx 只登记「磁盘上真实存在的连续编号」，与映射表条数解耦：
    # 个别图检不合格被剔出映射时，文件仍留在 art/ 以保证编号不断档（不绑定即不展示）。
    nums = sorted(int(os.path.basename(p).split(".")[0]) for p in os.listdir(ART)
                  if p.endswith(".webp") and p[:-5].isdigit() and int(p[:-5]) >= NUM0)
    new_nums = nums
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
