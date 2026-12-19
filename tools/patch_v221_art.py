#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
patch_v221_art.py — v221 立绘补齐第二轮第二波（同名同角色继承既有立绘，可重复执行防呆）

  把 tools/v221/inherit_ok.json 里「同一角色」的既有立绘（主库同角色已有立绘，或主库既有官方图源直链）
  绑定给历史遗留「暂无立绘」条目。不生成任何图片、不新增图片文件、不改动 artIdx。
"""
import json, os, sys, hashlib
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INDEX = os.path.join(ROOT, "web", "index.html")
MAP = os.path.join(ROOT, "tools", "v221", "inherit_ok.json")
ANCHOR = "    window.__V220_ART_BOUND__ = n; window.__V220_ART_SEEN__ = seen;\n  } catch (e) {}\n})();\n"
MARK = "/* v221-art-fix："


def main():
    html = open(INDEX, encoding="utf-8").read()
    mapping = json.load(open(MAP, encoding="utf-8"))
    if MARK in html:
        print("[skip] index.html 已含 v221-art-fix"); return 0
    pos = html.rfind(ANCHOR)
    if pos < 0:
        print("[fail] 找不到注入锚点"); return 1
    table = {}
    for m in mapping:
        if not (('"%s"' % m["id"]) in html):
            print("[skip] 条目不在库:", m["id"], m["name"]); continue
        art = m["art"]
        if art.startswith("art/") and not os.path.isfile(os.path.join(ROOT, "web", art)):
            print("[fail] 缺文件", art); return 1
        raw = (m.get("src_src") or "").strip().replace("\n", " ")
        if len(raw) > 110: raw = raw[:110] + "…"
        src = "主库同角色既有立绘（%s · %s）· 原始来源：%s" % (m.get("src_from") or "", m.get("src_name") or "", raw)
        table[m["id"]] = [art, src, "六品类图鉴 · 主库同角色立绘", m["name"]]
    js = json.dumps(table, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    block = (
        "\n" + MARK + "v221 立绘补齐第二轮第二波：同名同角色继承主库既有立绘（%d 条，零新增图片文件） */\n"
        "const __V221_ART__ = %s;\n"
        "(function () {\n"
        "  try {\n"
        "    var n = 0, seen = 0;\n"
        "    for (var i = 0; i < CONFIG.items.length; i += 1) {\n"
        "      var it = CONFIG.items[i];\n"
        "      if (!it) continue;\n"
        "      var v = __V221_ART__[it.id];\n"
        "      if (!v) continue;\n"
        "      seen += 1;\n"
        "      var u = v[0];\n"
        "      it.img = u; it.portrait = u; it.artUrl = u;\n"
        "      it.src = v[1];\n"
        "      if (it.source) { it.source.art = v[1]; it.source.image = v[1]; it.source.channel = v[2]; }\n"
        "      if (!it.source) it.source = { art: v[1], image: v[1], channel: v[2], rights: '角色与图片版权归原作者及版权方所有；仅作个人本地展示，不二次分发。' };\n"
        "      else it.source.rights = '角色与图片版权归原作者及版权方所有；仅作个人本地展示，不二次分发。';\n"
        "      n += 1;\n"
        "    }\n"
        "    window.__V221_ART_BOUND__ = n; window.__V221_ART_SEEN__ = seen;\n"
        "  } catch (e) {}\n"
        "})();\n"
    ) % (len(table), js)
    html = html[:pos + len(ANCHOR)] + block + html[pos + len(ANCHOR):]
    open(INDEX, "w", encoding="utf-8").write(html)
    print("index.html %d B sha16=%s" % (len(html.encode("utf-8")), hashlib.sha256(html.encode("utf-8")).hexdigest()[:16]))
    print("bound mappings:", len(table))
    return 0


if __name__ == "__main__":
    sys.exit(main())
