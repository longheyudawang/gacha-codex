#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""patch_v389_art.py — v389 立绘专项第三十三轮：
19 张新增文件（art/14873–14891）+ 97 张复用已入库同图，绑定 359 条缺图条目。
注入 index.html（绑定块 + artIdx）与 sw.js（v389 版本号/张数）。"""
import json, os, re, hashlib
ROOT = '/home/user/Doubao/chats/38460879645333506/gacha-site'
INDEX = os.path.join(ROOT, "web", "index.html")
ART = os.path.join(ROOT, "web", "art")
MAP = os.path.join(ROOT, "tools", "v389", "art_map_v389.json")
SW = os.path.join(ROOT, "web", "sw.js")
MARK = "/* v389-art-fill："
ANCHOR = "\nboot().catch((err) => {"

BLOCK = r"""
/* v389-art-fill：v389 立绘专项第三十三轮（冻结内容新增，纯立绘补缺）——
   116 张候选逐张目检后落定：19 张为新增文件（art/14873-14891）、97 张经像素级比对确认与库内已有图同图，
   改为改绑已入库高清图（不重复落盘、不涨体积）；合计绑定 359 条缺图条目。
   来源：zh.moegirl.org.cn 精确标题 pageimages 主图（storage.moegirl.org.cn 托管），逐条记录件名与直链；旧图一律保留不删，编号不复用不改名。 */
const __V389_ART__ = %s;
(function () {
  try {
    var bound = 0, seen = 0, reuse = 0;
    for (var i = 0; i < CONFIG.items.length; i += 1) {
      var it = CONFIG.items[i];
      if (!it) continue;
      var v = __V389_ART__[it.id];
      if (v) {
        seen += 1;
        var u = v[0];
        if (u.indexOf('/') < 0) { u = 'art/' + u; }
        it.img = u; it.portrait = u; it.artUrl = u;
        it.src = v[1];
        if (!it.source) it.source = {};
        it.source.art = v[1]; it.source.image = v[1]; it.source.channel = v[2];
        it.source.rights = '角色与图片版权归原作者及版权方所有；图片为官方/公开站点主图，本地存档仅作个人本地展示，不二次分发。';
        it.artFixed = true;
        if (v[3] === 'reuse') reuse += 1;
        bound += 1;
      }
    }
    window.__V389_ART_BOUND__ = bound; window.__V389_ART_SEEN__ = seen; window.__V389_ART_REUSE__ = reuse;
  } catch (e) {}
})();
"""


def main():
    html = open(INDEX, encoding="utf-8").read()
    data = json.load(open(MAP, encoding="utf-8"))
    if MARK in html:
        print("[skip] index.html 已含 v389-art-fill")
        return 0
    assert html.count(ANCHOR) == 1, "anchor count %d" % html.count(ANCHOR)
    NUM0 = int(data["num0"]); NFILES = int(data["count"])
    table = {}
    for m in data["bind"]:
        p = os.path.join(ROOT, "web", m["art"])
        assert os.path.isfile(p), m["art"]
        table[m["id"]] = [m["art"], m.get("src") or "moegirl pageimages",
                          "zh.moegirl.org.cn", m.get("kind", "fill")]
    assert len(table) == len(data["bind"]), (len(table), len(data["bind"]))
    js_t = json.dumps(table, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    html = html.replace(ANCHOR, "\n" + (BLOCK % js_t) + ANCHOR, 1)
    m = re.search(r'(<script id="artIdx" type="application/json">)(\[.*?\])(</script>)', html, re.S)
    assert m, "no artIdx"
    arr = json.loads(m.group(2))
    assert len(arr) == NUM0, (len(arr), NUM0)
    off = arr[-1][0] + arr[-1][1]; start = len(arr)
    for num in range(NUM0, NUM0 + NFILES):
        p = os.path.join(ART, "%d.webp" % num)
        ln = ((os.path.getsize(p) + 2) // 3) * 4
        arr.append([off, ln]); off += ln
    html = html[:m.start(2)] + json.dumps(arr, separators=(",", ":")) + html[m.end(2):]
    print("artIdx %d → %d" % (start, len(arr)))
    open(INDEX, "w", encoding="utf-8").write(html)
    sw = open(SW, encoding="utf-8").read(); total = len(arr)
    sw2 = re.sub(r"v\d+ · Service Worker", "v389 · Service Worker", sw)
    sw2 = re.sub(r"把 \d+ 张立绘", "把 %d 张立绘" % total, sw2)
    keep = int(total * 1.04 // 100 * 100 + 100)
    sw2 = re.sub(r"const KEEP_MAX = \d+;[^\n]*",
                 "const KEEP_MAX = %d; /* v389：覆盖当前全部 %d 张立绘，给后续扩充留余量并避免滚动图鉴时反复淘汰重下 */" % (keep, total), sw2)
    open(SW, "w", encoding="utf-8").write(sw2)
    print("index.html %d B sha16=%s" % (len(html.encode("utf-8")), hashlib.sha256(html.encode("utf-8")).hexdigest()[:16]))


if __name__ == "__main__":
    raise SystemExit(main())
