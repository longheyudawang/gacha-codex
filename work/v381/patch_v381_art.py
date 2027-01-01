#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""patch_v381_art.py — 把 v381 立绘专项（40 张补缺 / 40 条绑定）注入 web/index.html 与 sw.js"""
import json, os, re, hashlib
ROOT = os.environ.get('GITHUB_WORKSPACE') or '/home/user/Doubao/chats/38460879645333506/gacha-site'
INDEX = os.path.join(ROOT, "web", "index.html")
ART = os.path.join(ROOT, "web", "art")
MAP = os.path.join(ROOT, "tools", "v381", "art_map_v381.json")
SW = os.path.join(ROOT, "web", "sw.js")
MARK = "/* v381-art-fill："
ANCHOR = "\nboot().catch((err) => {"

BLOCK = r"""
/* v381-art-fill：v381 立绘专项第二十五轮（冻结内容新增，纯补缺）——
   40 张：35 张来自萌娘百科词条图片（prop=images 逐页枚举 + md5 规则直取 storage.moegirl.org.cn 原图），
   5 张来自 bilibili wiki 原图（patchwiki.biligame.com：无期迷途赫卡蒂/兰利、雾境序列罗塞尔、新月同行鸦、斯普拉遁3 小拟）；
   逐条记词条页、文件名与原件 URL；非 AI、非二创、非玩家截图；
   带标题字的封面/海报、资料卡与设定表、群像、三视图、水印与版权小字、真人 cos、Q 版、booru 同人图一律剔除；
   art/14555-14594，编号不复用不改名 */
const __V381_ART__ = %s;
(function () {
  try {
    var bound = 0, seen = 0;
    for (var i = 0; i < CONFIG.items.length; i += 1) {
      var it = CONFIG.items[i];
      if (!it) continue;
      var v = __V381_ART__[it.id];
      if (!v) continue;
      seen += 1;
      var u = v[0];
      it.img = u; it.portrait = u; it.artUrl = u;
      it.src = v[1];
      if (!it.source) it.source = {};
      it.source.art = v[1]; it.source.image = v[1]; it.source.channel = v[2];
      it.source.rights = '角色与图片版权归原作者及版权方所有；图片为公开官方/权威词条主图，本地存档仅作个人本地展示，不二次分发。';
      it.artFixed = true;
      bound += 1;
    }
    window.__V380_ART_BOUND__ = bound; window.__V380_ART_SEEN__ = seen;
  } catch (e) {}
})();
window.__V380_ART_BOUND__ = (window.__V380_ART_BOUND__ || 0); window.__V380_ART_SEEN__ = (window.__V380_ART_SEEN__ || 0);
"""


def main():
    html = open(INDEX, encoding="utf-8").read()
    data = json.load(open(MAP, encoding="utf-8"))
    if MARK in html:
        print("[skip] index.html 已含 v381-art-fill"); return 0
    assert html.count(ANCHOR) == 1, "anchor count %d" % html.count(ANCHOR)
    NUM0 = int(data["num0"]); NFILES = int(data["count"])
    table = {}
    for m in data["bind"]:
        assert os.path.isfile(os.path.join(ART, m["file"])), m["file"]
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
    sw2 = re.sub(r"v\d+ · Service Worker", "v381 · Service Worker", sw)
    sw2 = re.sub(r"把 \d+ 张立绘", "把 %d 张立绘" % total, sw2)
    keep = int(total * 1.04 // 100 * 100 + 100)
    sw2 = re.sub(r"const KEEP_MAX = \d+;[^\n]*",
                 "const KEEP_MAX = %d; /* v381：覆盖当前全部 %d 张立绘，给后续扩充留余量并避免滚动图鉴时反复淘汰重下 */" % (keep, total), sw2)
    open(SW, "w", encoding="utf-8").write(sw2)
    print("index.html %d B sha16=%s" % (len(html.encode("utf-8")), hashlib.sha256(html.encode("utf-8")).hexdigest()[:16]))
    print("sw.js %d B sha16=%s" % (len(sw2.encode("utf-8")), hashlib.sha256(sw2.encode("utf-8")).hexdigest()[:16]))


if __name__ == "__main__":
    main()
