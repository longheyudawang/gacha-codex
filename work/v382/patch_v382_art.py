#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""patch_v382_art.py — v382 立绘专项第二十六轮：46 张补缺 / 88 条绑定 注入 index.html 与 sw.js"""
import json, os, re, hashlib
ROOT = os.environ.get('GITHUB_WORKSPACE') or '/home/user/Doubao/chats/38460879645333506/gacha-site'
INDEX = os.path.join(ROOT, "web", "index.html")
ART = os.path.join(ROOT, "web", "art")
MAP = os.path.join(ROOT, "tools", "v382", "art_map_v382.json")
SW = os.path.join(ROOT, "web", "sw.js")
MARK = "/* v382-art-fill："
ANCHOR = "\nboot().catch((err) => {"

BLOCK = r"""
/* v382-art-fill：v382 立绘专项第二十六轮（冻结内容新增，纯立绘补缺）——
   46 张，全部为官方/权威站点的公开角色主图与官方渲染图，逐条记页面 URL 与文件名：
   · 胆大党官方动画站 anime-dandadan.com/character/ 的角色 visual 9 张（透明底官方立绘）
   · bg3.wiki（博德之门3 官方游戏渲染/角色创建肖像）11 张 + 影心 1 张
   · zeldawiki.wiki（塞尔达传说官方渲染图）10 张
   · thwiki.cc 东方人妖名鉴（ZUN 官方设定集插画）9 张
   · one-piece.com/character/ 官方角色页主图 7 张
   art/14595-14640，编号不复用不改名；同一角色多形态共用一张主图时按条目分开绑定 */
const __V382_ART__ = %s;
(function () {
  try {
    var bound = 0, seen = 0, fixed = 0;
    for (var i = 0; i < CONFIG.items.length; i += 1) {
      var it = CONFIG.items[i];
      if (!it) continue;
      var v = __V382_ART__[it.id];
      if (v) {
        seen += 1;
        var u = v[0];
        if (u.indexOf('/') < 0) { u = 'art/' + u; }
        it.img = u; it.portrait = u; it.artUrl = u;
        it.src = v[1];
        if (!it.source) it.source = {};
        it.source.art = v[1]; it.source.image = v[1]; it.source.channel = v[2];
        it.source.rights = '角色与图片版权归原作者及版权方所有；图片为官方/权威站点公开主图，本地存档仅作个人本地展示，不二次分发。';
        it.artFixed = true;
        bound += 1;
      }
    }
    /* 历史轮次残留的裸文件名一次性归一化，避免 /web/NNNN.webp 404 */
    for (var j = 0; j < CONFIG.items.length; j += 1) {
      var t = CONFIG.items[j];
      if (!t || !t.artFixed) continue;
      var p = t.img || t.artUrl || '';
      if (p && p.indexOf('/') < 0 && /^\d+\.webp$/.test(p)) {
        t.img = 'art/' + p; t.portrait = 'art/' + p; t.artUrl = 'art/' + p; fixed += 1;
      }
    }
    window.__V382_ART_BOUND__ = bound; window.__V382_ART_SEEN__ = seen; window.__ART_PATH_FIX_V382__ = fixed;
  } catch (e) {}
})();
"""


def main():
    html = open(INDEX, encoding="utf-8").read()
    data = json.load(open(MAP, encoding="utf-8"))
    if MARK in html:
        print("[skip] index.html 已含 v382-art-fill"); return 0
    assert html.count(ANCHOR) == 1, "anchor count %d" % html.count(ANCHOR)
    NUM0 = int(data["num0"]); NFILES = int(data["count"])
    table = {}
    for m in data["bind"]:
        assert os.path.isfile(os.path.join(ROOT, "web", m["file"])), m["file"]
        table[m["id"]] = [m["file"], m["src"], m["channel"], m["name"], m["work"]]
    assert len(table) == int(data["fill"]), (len(table), data["fill"])
    nums = list(range(NUM0, NUM0 + NFILES))
    js_t = json.dumps(table, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    html = html.replace(ANCHOR, "\n" + (BLOCK % js_t) + ANCHOR, 1)
    m = re.search(r'(<script id="artIdx" type="application/json">)(\[.*?\])(</script>)', html, re.S)
    assert m, "no artIdx"
    arr = json.loads(m.group(2))
    assert len(arr) == NUM0, (len(arr), NUM0)
    off = arr[-1][0] + arr[-1][1]; start = len(arr)
    for num in nums:
        p = os.path.join(ART, "%d.webp" % num)
        ln = ((os.path.getsize(p) + 2) // 3) * 4
        arr.append([off, ln]); off += ln
    html = html[:m.start(2)] + json.dumps(arr, separators=(",", ":")) + html[m.end(2):]
    print("artIdx %d → %d" % (start, len(arr)))
    open(INDEX, "w", encoding="utf-8").write(html)
    sw = open(SW, encoding="utf-8").read(); total = len(arr)
    sw2 = re.sub(r"v\d+ · Service Worker", "v382 · Service Worker", sw)
    sw2 = re.sub(r"把 \d+ 张立绘", "把 %d 张立绘" % total, sw2)
    keep = int(total * 1.04 // 100 * 100 + 100)
    sw2 = re.sub(r"const KEEP_MAX = \d+;[^\n]*",
                 "const KEEP_MAX = %d; /* v382：覆盖当前全部 %d 张立绘，给后续扩充留余量并避免滚动图鉴时反复淘汰重下 */" % (keep, total), sw2)
    open(SW, "w", encoding="utf-8").write(sw2)
    print("index.html %d B sha16=%s" % (len(html.encode("utf-8")), hashlib.sha256(html.encode("utf-8")).hexdigest()[:16]))

if __name__ == "__main__":
    raise SystemExit(main())
