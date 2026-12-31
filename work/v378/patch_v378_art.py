#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""patch_v378_art.py — 把 v378 立绘专项（50 张（补缺 46 + 低清替换 4）/ 55 条绑定）注入 web/index.html 与 sw.js"""
import json, os, re, hashlib
ROOT = os.environ.get('GITHUB_WORKSPACE') or '/home/user/Doubao/chats/38460879645333506/gacha-site'
INDEX = os.path.join(ROOT, "web", "index.html")
ART = os.path.join(ROOT, "web", "art")
MAP = os.path.join(ROOT, "tools", "v378", "art_map_v378.json")
SW = os.path.join(ROOT, "web", "sw.js")
MARK = "/* v378-art-fill："
ANCHOR = "\nboot().catch((err) => {"

BLOCK = r"""
/* v378-art-fill：v378 立绘专项第二十一轮（冻结内容新增，纯补缺）——
   46 张为萌娘百科角色词条主图，另 4 张为既有低清立绘的同源高清替换（storage.moegirl.org.cn 原图，非 AI、非二创、非玩家截图；
   逐条记词条页、文件名与原件 URL，pixiv/yande.re 等投稿编号图与带水印/带字图一律剔除），
   art/14403-14452，绑定 55 条（缺图 50 + 低清替换 5）；
   旧低清图已归档 work/artfill/retired/v378，art 编号不复用不改名 */
const __V378_ART__ = %s;
(function () {
  try {
    var bound = 0, seen = 0;
    for (var i = 0; i < CONFIG.items.length; i += 1) {
      var it = CONFIG.items[i];
      if (!it) continue;
      var v = __V378_ART__[it.id];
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
    window.__V378_ART_BOUND__ = bound; window.__V378_ART_SEEN__ = seen;
  } catch (e) {}
})();
window.__V378_ART_BOUND__ = (window.__V378_ART_BOUND__ || 0); window.__V378_ART_SEEN__ = (window.__V378_ART_SEEN__ || 0);
"""


def main():
    html = open(INDEX, encoding="utf-8").read()
    data = json.load(open(MAP, encoding="utf-8"))
    if MARK in html:
        print("[skip] index.html 已含 v378-art-fill"); return 0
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
    sw2 = re.sub(r"v\d+ · Service Worker", "v378 · Service Worker", sw)
    sw2 = re.sub(r"把 \d+ 张立绘", "把 %d 张立绘" % total, sw2)
    keep = int(total * 1.04 // 100 * 100 + 100)
    sw2 = re.sub(r"const KEEP_MAX = \d+;[^\n]*",
                 "const KEEP_MAX = %d; /* v378：覆盖当前全部 %d 张立绘，给后续扩充留余量并避免滚动图鉴时反复淘汰重下 */" % (keep, total), sw2)
    open(SW, "w", encoding="utf-8").write(sw2)
    print("index.html %d B sha16=%s" % (len(html.encode("utf-8")), hashlib.sha256(html.encode("utf-8")).hexdigest()[:16]))
    print("sw.js %d B sha16=%s" % (len(sw2.encode("utf-8")), hashlib.sha256(sw2.encode("utf-8")).hexdigest()[:16]))


if __name__ == "__main__":
    main()
