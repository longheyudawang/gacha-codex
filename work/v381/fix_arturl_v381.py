#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""fix_arturl_v381.py — 修 v359–v381 各轮 art-fill 注入遗留下的「裸文件名」路径（"14555.webp"）。
   这些条目 it.img / it.portrait / it.artUrl 都是不带 art/ 前缀的文件名，浏览器会解析成 /web/14555.webp → 404，
   导致图鉴详情主图破图 + console 404。只对 artFixed 条目补前缀，不动其它条目与编号。"""
import hashlib, os, sys

ROOT = os.environ.get('GITHUB_WORKSPACE') or '/home/user/Doubao/chats/38460879645333506/gacha-site'
INDEX = os.path.join(ROOT, 'web', 'index.html')
ANCHOR = "\nboot().catch((err) => {"
MARK = '/* v381-art-path-fix'

BLOCK = r"""
/* v381-art-path-fix：v359–v381 各轮 art-fill 注入把新图路径存成裸文件名（"14555.webp"），
   浏览器会按 /web/14555.webp 解析 → 详情页主图 404、图鉴卡片取不到图。这里对所有 artFixed 条目统一补 'art/' 前缀。
   只动 artFixed 条目，不改编号、不改其它条目。 */
(function () {
  var n = 0;
  for (var i = 0; i < CONFIG.items.length; i += 1) {
    var it = CONFIG.items[i];
    if (!it || !it.artFixed) continue;
    var a = it.artUrl || it.img || it.portrait || '';
    if (!a || a.indexOf('/') >= 0) continue;
    var p = 'art/' + a.replace(/^art\//, '');
    it.img = p; it.portrait = p; it.artUrl = p; n += 1;
  }
  window.__ART_PATH_FIX__ = n;
})();
"""


def main():
    html = open(INDEX, encoding='utf-8').read()
    if MARK in html:
        print('[skip] index.html 已含 v381-art-path-fix'); return 0
    assert html.count(ANCHOR) == 1, 'boot anchor 不唯一：%d' % html.count(ANCHOR)
    html = html.replace(ANCHOR, BLOCK + ANCHOR, 1)
    open(INDEX, 'w', encoding='utf-8').write(html)
    h = hashlib.sha256(open(INDEX, 'rb').read()).hexdigest()
    print('index.html', os.path.getsize(INDEX), 'B sha16=' + h[:16])
    return 0


main()
