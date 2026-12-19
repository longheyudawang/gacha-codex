#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
patch_v218_art.py — v218 立绘补齐补丁（可重复执行防呆）

做三件事：
  1. 把 tools/v218/art_map.json 里的条目 → 立绘绑定，写成 index.html 末尾的 v218-art-fix IIFE
     （按 id 设置 artUrl / portrait / img 与 source.art / source.image / source.rights / source.channel）
  2. 把 web/art/ 新增的 2261… 号立绘登记进 <script id="artIdx">（只追加长度对，原有 0–2260 不动）
  3. 打印统计；不改数据文件、不改已有 2,261 张立绘

素材红线：不生成任何图片；新增立绘全部来自公开角色资料页（萌娘百科角色页首图，逐条记录页面与文件名）
或主库同角色既有条目（同作品同名继承）；已人工目检 907 张候选、剔除 60 张不符/低质/梗图。
"""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INDEX = os.path.join(ROOT, "web", "index.html")
ART = os.path.join(ROOT, "web", "art")
MAP = os.path.join(ROOT, "tools", "v218", "art_map.json")
ANCHOR = "      if (s.channel === '公开图片搜索（民间流通立绘）') s.channel = '六品类图鉴 · 程序化档案卡';\n    }\n  } catch (e) {}\n})();\n"
MARK = "/* v218-art-fix："

def main():
    html = open(INDEX, encoding="utf-8").read()
    mapping = json.load(open(MAP, encoding="utf-8"))
    if MARK in html:
        print("[skip] index.html 已含 v218-art-fix")
        return 0
    if ANCHOR not in html:
        print("[fail] 找不到 v216-fix 之后的注入锚点"); return 1
    # 1) 生成映射表 id -> [相对路径, 来源说明, channel]
    table = {}
    for m in mapping:
        if m.get("by") == "moegirl":
            src = "公开角色资料页 · 萌娘百科《%s》角色页（%s）· 文件 %s" % (m["pagetitle"], m["page"], m["imgname"])
            ch = "六品类图鉴 · 公开角色资料页"
        else:
            src = "主库同角色既有立绘（同作品同名条目 %s，来源 %s）" % (m.get("src_id", ""), m["srcimg"])
            ch = "六品类图鉴 · 主库同角色立绘"
        table[m["id"]] = [m["file"], src, ch, m["name"], m["cat"]]
    js_table = json.dumps(table, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    block = (
        "\n" + MARK + "为 v211–v217 及历史遗留「暂无立绘」条目补齐公开角色立绘（%d 条，art/2261–%04d） */\n"
        "const __V218_ART__ = %s;\n"
        "(function () {\n"
        "  try {\n"
        "    var n = 0, seen = 0;\n"
        "    for (var i = 0; i < CONFIG.items.length; i += 1) {\n"
        "      var it = CONFIG.items[i];\n"
        "      if (!it) continue;\n"
        "      var v = __V218_ART__[it.id];\n"
        "      if (!v) continue;\n"
        "      seen += 1;\n"
        "      var u = v[0];\n"
        "      it.img = u; it.portrait = u; it.artUrl = u;\n"
        "      it.src = v[1];\n"
        "      if (it.source) { it.source.art = v[1]; it.source.image = v[1]; it.source.channel = v[2]; }\n"
        "      if (!it.source) it.source = { art: v[1], image: v[1], channel: v[2], rights: '角色与图片版权归原作者及版权方所有；图片取自公开角色资料页，仅作个人本地展示，不二次分发。' };\n"
        "      else it.source.rights = '角色与图片版权归原作者及版权方所有；图片取自公开角色资料页，仅作个人本地展示，不二次分发。';\n"
        "      n += 1;\n"
        "    }\n"
        "    window.__V218_ART_BOUND__ = n; window.__V218_ART_SEEN__ = seen;\n"
        "  } catch (e) {}\n"
        "})();\n"
    ) % (len(mapping), mapping[-1]["num"], js_table)
    html = html.replace(ANCHOR, ANCHOR + block, 1)

    # 2) artIdx 追加登记
    m = re.search(r'(<script id="artIdx" type="application/json">)(\[.*?\])(</script>)', html, re.S)
    if not m:
        print("[fail] 找不到 artIdx"); return 1
    arr = json.loads(m.group(2))
    if len(arr) == 2261:
        off = arr[-1][0] + arr[-1][1]
        for x in mapping:
            num = x["num"]
            if x.get("by") == "reuse-existing":
                continue  # 复用旧图，不新增编号
        nums = sorted(x["num"] for x in mapping if x.get("by") != "reuse-existing")
        for num in nums:
            p = os.path.join(ART, "%04d.webp" % num)
            if not os.path.isfile(p):
                print("[fail] 缺立绘文件", p); return 1
            ln = ((os.path.getsize(p) + 2) // 3) * 4
            arr.append([off, ln]); off += ln
        html = html[:m.start(2)] + json.dumps(arr, separators=(",", ":")) + html[m.end(2):]
        print("artIdx %d → %d" % (len(arr) - (len(mapping) - sum(1 for x in mapping if x.get("by") == "reuse-existing")), len(arr)))
    else:
        print("[info] artIdx 已经是 %d 条，跳过追加" % len(arr))

    open(INDEX, "w", encoding="utf-8").write(html)
    import hashlib
    print("index.html %d B sha16=%s" % (len(html.encode("utf-8")), hashlib.sha256(html.encode("utf-8")).hexdigest()[:16]))
    print("bound mappings:", len(table))
    return 0

if __name__ == "__main__":
    sys.exit(main())
