#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
add_v224.py — v224 六品类大扩充注入脚本（一次性，可重复运行防呆）

做三件事：
  1. 把 tools/v224/items_*.json（漫画 / 动画 / 电影 / 电视剧 / 游戏 / 名人）共 376 条注入 web/index.html
     → 生成 const __V224_ITEMS__ + __V224_NEW__（沿用 v208 的原型继承注入模式），
       追加 `CONFIG.items = CONFIG.items.concat(__V224_NEW__)...`
  2. 把 tools/v224/works.json 里的新作品档案（WORK_INFO：{t,d,w,k}）合并进 <script id="workInfo"> 的 JSON
  3. 打印统计（条目数 / 新作品数 / 各品类数量），不改 art/ 与 data/

红线：不生成任何图片；新条目一律无立绘（img 为空 → UI 自动显示「暂无立绘 · 程序化档案卡」）。
"""
import json
import os
import re
import hashlib
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INDEX = os.path.join(ROOT, "web", "index.html")
V224 = os.path.join(ROOT, "tools", "v224")
CATS = ["manga", "anime", "film", "tv", "game", "celebrity"]
CAT_STYLE = {
    "manga": ("#c8553d", "◈"),
    "anime": ("#7a5ac9", "◆"),
    "film": ("#2f6fb0", "❖"),
    "tv": ("#3f8f7a", "✦"),
    "game": ("#d08a2c", "⚔"),
    "celebrity": ("#b8860b", "☆"),
}
STARS = {"mythic": 5, "legendary": 4, "epic": 3, "rare": 2, "common": 1}
BASE_STAT = {"mythic": 86, "legendary": 76, "epic": 64, "rare": 54}
ANCHOR = "CONFIG.items = CONFIG.items.concat(__V223_JP_NEW__).filter((it) => !__PRUNE_IDS__.has(it.id));"
ANCHOR_AFTER = None  # v217 之后出现两次，取最后一次


def main():
    html = open(INDEX, encoding="utf-8").read()
    if "__V224_ITEMS__" in html:
        print("[skip] index.html 已含 __V224_ITEMS__，不重复注入")
        return 0
    pos = html.rfind(ANCHOR)
    if pos < 0:
        print("[fail] 找不到 上一轮注入接缝")
        return 1

    works = json.load(open(os.path.join(V224, "works.json"), encoding="utf-8"))
    import json as _j
    _wi = _j.loads(re.search(r'<script id="workInfo" type="application/json">(.*?)</script>', html, re.S).group(1))
    ids = [int(x) for x in re.findall(r'"id":\s*"c(\d+)"', html)]
    nxt = (max(ids) + 1) if ids else 143324
    print("现有最大 c-id = c%d，新条目从 c%d 开始" % (nxt - 1, nxt))

    # ---------- 1. 组装条目 ----------
    all_items = []
    for cat in CATS:
        items = json.load(open(os.path.join(V224, "items_%s.json" % cat), encoding="utf-8"))
        color, icon = CAT_STYLE[cat]
        for row in items:
            work, name, title, role, tagline, bio, rarity = row
            if work not in works and work not in _wi:
                print("[fail] 条目 %s 的作品 %s 既不在 works.json 也不在 workInfo" % (name, work))
                return 1
            if rarity not in STARS:
                print("[fail] 非法稀有度 %s (%s)" % (rarity, name))
                return 1
            if not (60 <= len(bio) <= 125):
                print("[fail] 简介字数越界 %d (%s)" % (len(bio), name))
                return 1
            h = hashlib.md5(name.encode("utf-8")).digest()
            base = BASE_STAT[rarity]
            stats = []
            for i in range(6):
                v = base + (h[i] % 21) - 8
                stats.append(max(42, min(99, v)))
            it = {
                "id": "c%d" % nxt,
                "name": name, "zh": name,
                "from": work, "fromZh": work,
                "rarity": rarity, "stars": STARS[rarity],
                "title": title, "role": role,
                "tagline": tagline, "bio": bio,
                "cls": "anime", "clsName": "动画 · 漫画",
                "channel": "动画 · 漫画",
                "color": color, "icon": icon,
                "img": "", "al": "%s,%s,%s,%s" % (name, work, title, role),
                "src": "暂无立绘 · 程序化档案卡（待补官方公开立绘）；文字资料由本项目按公开资料整理",
                "faction": work, "stats": stats,
                "cat": cat,
            }
            all_items.append(it)
            nxt += 1

    payload = json.dumps(all_items, ensure_ascii=False, separators=(",", ":"))
    payload = payload.replace("</", "<\\/")

    pool = ("CURATED.concat(ARCHIVE, EXTRA_CHARS, __V182_FORMS__, __V183_FORMS__, __V184_NEW__, __V185_NEW__, __V186_NEW__, "
            "__V187_NEW__, __V188_NEW__, __V189_NEW__, __V190_NEW__, __V191_NEW__, __V192_NEW__, __V193_NEW__, __V194_NEW__, "
            "__V195_NEW__, __V196_NEW__, __V197_NEW__, __V199_NEW__, __V200_NEW__, __V201_NEW__, __V202_NEW__, __V203_NEW__, "
            "__V204_NEW__, __V205_NEW__, __V206_NEW__, __V207_NEW__, __V208_NEW__, __V211_NEW__, __V212_NEW__, __V213_NEW__, __V215_NEW__, __V216_NEW__, __V217_NEW__, __V219_NEW__, __V220_NEW__, __V221_NEW__)")
    block = (
        "\n/* ===================== v224 · 六品类大扩充第十一轮（%d 条 / %d 部作品档案） ===================== */\n"
        "const __V224_ITEMS__ = %s;\n"
        "const __V224_NEW__ = [];\n"
        "(function () {\n"
        "  const pool = %s;\n"
        "  const t = pool.find((x) => x && x.id === 'c141135') || pool.find((x) => x && x.id === 'm07');\n"
        "  if (!t) return;\n"
        "  const proto = Object.getPrototypeOf(t);\n"
        "  const set = (o, k, v) => Object.defineProperty(o, k, { value: v, writable: true, configurable: true, enumerable: true });\n"
        "  for (const o of __V224_ITEMS__) {\n"
        "    const it = Object.create(proto);\n"
        "    Object.assign(it, t);\n"
        "    set(it, 'id', o.id); set(it, 'cardKey', o.id); set(it, 'name', o.name); set(it, 'zh', o.zh);\n"
        "    set(it, 'from', o.from); set(it, 'work', o.fromZh); set(it, 'zhFrom', o.fromZh);\n"
        "    set(it, 'fav', 0); set(it, 'al', o.al); set(it, 'artUrl', ''); set(it, 'portrait', ''); set(it, 'img', ''); set(it, 'portraitFile', '');\n"
        "    set(it, 'rarity', o.rarity); set(it, 'stars', o.stars); set(it, 'base', ''); set(it, 'form', ''); set(it, 'kind', ''); set(it, 'grade', ''); set(it, '__formAlias', 1);\n"
        "    set(it, 'cls', o.cls); set(it, 'clsName', o.clsName); set(it, 'curated', true); set(it, 'cat', 'curated');\n"
        "    set(it, 'title', o.title); set(it, 'role', o.role); set(it, 'bio', o.bio); set(it, 'description', o.bio); set(it, 'quote', ''); set(it, 'tagline', o.tagline);\n"
        "    set(it, 'jp', ''); set(it, 'cv', ''); set(it, 'stand', '\\u2014'); set(it, 'page', '');\n"
        "    set(it, 'meme', ''); set(it, 'weight', 1); set(it, 'color', o.color); set(it, 'icon', o.icon);\n"
        "    set(it, 'nameSub', ''); set(it, 'zhSub', ''); set(it, 'faction', o.faction); set(it, 'stats', o.stats); set(it, 'skills', []);\n"
        "    set(it, 'source', Object.assign({}, t.source, { channel: o.channel, art: o.src, image: o.src,\n"
        "      rights: '\\u89d2\\u8272\\u4e0e\\u4f5c\\u54c1\\u7248\\u6743\\u5f52\\u539f\\u4f5c\\u8005\\u53ca\\u7248\\u6743\\u65b9\\u6240\\u6709\\uff1b\\u672c\\u6761\\u6682\\u65e0\\u7acb\\u7ed8\\uff0c\\u4f7f\\u7528\\u7a0b\\u5e8f\\u5316\\u661f\\u8f68\\u6863\\u6848\\u5361\\u5c55\\u793a\\u3002',\n"
        "      text: '\\u6761\\u76ee\\u4ecb\\u7ecd\\u4e3a\\u672c\\u9879\\u76ee\\u6309\\u516c\\u5f00\\u8d44\\u6599\\u6574\\u7406\\u6f14\\u7ece\\uff0c\\u975e\\u5b98\\u65b9\\u8bbe\\u5b9a\\u3002' }));\n"
        "    __V224_NEW__.push(it);\n"
        "  }\n"
        "})();\n"
        "CONFIG.items = CONFIG.items.concat(__V224_NEW__).filter((it) => !__PRUNE_IDS__.has(it.id));\n"
        "/* v224-fix：确保 v224 自定义条目 source 不带 BLEACH/卍解形态 */\n"
        "(function () {\n"
        "  try {\n"
        "    for (const it of CONFIG.items) {\n"
        "      const s = it && it.source;\n"
        "      if (!s || s.form !== '\\u534d\\u89e3\\u5f62\\u6001' || it.form) continue;\n"
        "      s.form = ''; s.kind = ''; s.work = it.work || it.faction || '';\n"
        "      if (s.channel === '\\u516c\\u5f00\\u56fe\\u7247\\u641c\\u7d22\\uff08\\u6c11\\u95f4\\u6d41\\u901a\\u7acb\\u7ed8\\uff09') s.channel = '\\u516d\\u54c1\\u7c7b\\u56fe\\u9274 \\u00b7 \\u7a0b\\u5e8f\\u5316\\u6863\\u6848\\u5361';\n"
        "    }\n"
        "  } catch (e) {}\n"
        "})();\n"
    ) % (len(all_items), len(works), payload, pool)

    html = html[:pos + len(ANCHOR)] + block + html[pos + len(ANCHOR):]

    # ---------- 2. 作品档案 WORK_INFO ----------
    m = re.search(r'(<script id="workInfo" type="application/json">)(.*?)(</script>)', html, re.S)
    if not m:
        print("[fail] 找不到 workInfo 脚本块")
        return 1
    wi = json.loads(m.group(2))
    added, skipped = [], []
    for k, v in works.items():
        if k in wi and str(wi[k].get("d", "")).strip():
            skipped.append(k)
            continue
        wi[k] = {"t": v["t"], "d": v["d"], "w": v["w"], "k": v["k"]}
        added.append(k)
    new_wi = json.dumps(wi, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    html = html[:m.start(2)] + new_wi + html[m.end(2):]

    open(INDEX, "w", encoding="utf-8").write(html)

    # ---------- 3. 统计 ----------
    h16 = hashlib.sha256(open(INDEX, "rb").read()).hexdigest()[:16]
    from collections import Counter
    cc = Counter(x["cat"] for x in all_items)
    print("== v224 注入完成 ==")
    print("条目总数: %d  新增: %d" % (209727 + len(all_items), len(all_items)))
    print("按品类:", dict(cc))
    print("新写入作品档案: %d 部；已有档案跳过: %d 部" % (len(added), len(skipped)))
    print("index.html sha256[:16] =", h16, " size =", os.path.getsize(INDEX))
    return 0


if __name__ == "__main__":
    sys.exit(main())