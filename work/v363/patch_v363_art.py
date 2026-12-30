#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""patch_v363_art.py — v363 立绘专项：补缺 48 条（第五人格/阴阳师/料理次元官方公开立绘）+ 纠错 10 条（火影忍者手游官网官方立绘）"""
import json, os, re, hashlib
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
INDEX = os.path.join(ROOT, "web", "index.html")
ART = os.path.join(ROOT, "web", "art")
MAP = os.path.join(ROOT, "tools", "v363", "art_map_v363.json")
SW = os.path.join(ROOT, "web", "sw.js")
MARK = "/* v363-art-fill："
ANCHOR = "\nboot().catch((err) => {"

BLOCK = r"""
/* v363-art-fill：v363 立绘专项（冻结内容新增）——
   ① 补缺 48 条：第五人格 19、阴阳师 8、料理次元 21 → 42 张 BWIKI（biligame）官方立绘原图；
   ② 纠错 10 条：火影忍者手游官网忍者图鉴官方立绘 bd1.png（原图偏小/被裁）；
   旧图 10 个文件已复制归档 work/artfill/retired/v363/ 并附 MANIFEST.md，web/art 原文件未删、编号不复用） */
const __V363_ART__ = %s;
(function () {
  try {
    var bound = 0, seen = 0;
    for (var i = 0; i < CONFIG.items.length; i += 1) {
      var it = CONFIG.items[i];
      if (!it) continue;
      var v = __V363_ART__[it.id];
      if (!v) continue;
      seen += 1;
      var u = v[0];
      it.img = u; it.portrait = u; it.artUrl = u;
      it.src = v[1];
      if (!it.source) it.source = {};
      it.source.art = v[1]; it.source.image = v[1]; it.source.channel = v[2];
      it.source.rights = '角色与图片版权归原作者及版权方所有；图片为作品官方公开立绘（游戏官网/BWIKI 图鉴存档原图），本地存档仅作个人本地展示，不二次分发。';
      it.artFixed = true;
      bound += 1;
    }
    window.__V363_ART_BOUND__ = bound; window.__V363_ART_SEEN__ = seen;
  } catch (e) {}
})();
window.__V363_ART_BOUND__ = (window.__V363_ART_BOUND__ || 0); window.__V363_ART_SEEN__ = (window.__V363_ART_SEEN__ || 0);
"""


def main():
    html = open(INDEX, encoding="utf-8").read()
    data = json.load(open(MAP, encoding="utf-8"))
    if "const __V363_ART__" in html or MARK in html:
        print("[skip] index.html 已含 v363-art-fill"); return 0
    assert html.count(ANCHOR) == 1, "anchor count %d" % html.count(ANCHOR)
    NUM0 = int(data["num0"]); NFILES = int(data["count"])
    table = {}
    for m in data["rebind"] + data["fill"]:
        assert os.path.isfile(os.path.join(ROOT, "web", m["file"])), m["file"]
        table[m["id"]] = [m["file"], m["src"], m["channel"], m["name"], m["work"]]
    nums = list(range(NUM0, NUM0 + NFILES))
    js_t = json.dumps(table, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    block = "\n" + (BLOCK % js_t)
    html = html.replace(ANCHOR, block + ANCHOR, 1)
    m = re.search(r'(<script id="artIdx" type="application/json">)(\[.*?\])(</script>)', html, re.S)
    assert m, "no artIdx"
    arr = json.loads(m.group(2))
    assert len(arr) == NUM0, (len(arr), NUM0)
    off = arr[-1][0] + arr[-1][1]; start = len(arr)
    for num in nums:
        p = os.path.join(ART, "%04d.webp" % num)
        ln = ((os.path.getsize(p) + 2) // 3) * 4
        arr.append([off, ln]); off += ln
    html = html[:m.start(2)] + json.dumps(arr, separators=(",", ":")) + html[m.end(2):]
    print("artIdx %d → %d" % (start, len(arr)))
    open(INDEX, "w", encoding="utf-8").write(html)
    sw = open(SW, encoding="utf-8").read(); total = len(arr)
    sw2 = re.sub(r"v\d+ · Service Worker", "v363 · Service Worker", sw)
    sw2 = re.sub(r"把 \d+ 张立绘", "把 %d 张立绘" % total, sw2)
    keep = int(total * 1.04 // 100 * 100 + 100)
    sw2 = re.sub(r"const KEEP_MAX = \d+;[^\n]*",
                 "const KEEP_MAX = %d; /* v363：覆盖当前全部 %d 张立绘，给后续扩充留余量并避免滚动图鉴时反复淘汰重下 */" % (keep, total), sw2)
    open(SW, "w", encoding="utf-8").write(sw2)
    print("index.html %d B sha16=%s" % (len(html.encode("utf-8")), hashlib.sha256(html.encode("utf-8")).hexdigest()[:16]))
    print("sw.js %d B sha16=%s" % (len(sw2.encode("utf-8")), hashlib.sha256(sw2.encode("utf-8")).hexdigest()[:16]))


if __name__ == "__main__":
    main()
