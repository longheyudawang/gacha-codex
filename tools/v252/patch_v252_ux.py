#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""patch_v252_ux.py — v252 体验优化：图鉴「立绘」筛选（有立绘/暂无立绘）、预览缓存、作品跳转筛选复位、aria-live、移动端触控"""
import os, sys, re, hashlib
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
INDEX = os.path.join(ROOT, "web", "index.html")
MARK = "id=\"v252-ux\""

def rep(s, old, new, count=1):
    assert s.count(old) >= 1, "missing: " + old[:120]
    return s.replace(old, new, count)

def main():
    html = open(INDEX, encoding="utf-8").read()
    if MARK in html:
        print("[skip] already applied"); return 0

    # 1) HTML: 立绘筛选 + aria-live
    old_kind = '''      <label class="cx-kind">品类
        <select id="codexKind" aria-label="按六大品类筛选">
          <option value="all">全部品类</option>
          <option value="漫画">漫画</option>
          <option value="动画">动画</option>
          <option value="电影">电影</option>
          <option value="电视剧">电视剧</option>
          <option value="游戏">游戏</option>
          <option value="名人">名人</option>
        </select>
      </label>'''
    new_kind = old_kind + '''
      <label class="cx-kind cx-art">立绘
        <select id="codexArt" aria-label="按立绘状态筛选">
          <option value="all">全部立绘</option>
          <option value="has">有立绘</option>
          <option value="none">暂无立绘</option>
        </select>
      </label>'''
    html = rep(html, old_kind, new_kind)
    html = rep(html, '<span class="cx-shown" id="codexShown">0 位</span>',
               '<span class="cx-shown" id="codexShown" aria-live="polite" aria-atomic="true">0 位</span>')
    html = rep(html, '<span class="cx-shown" id="worksShown">0 部</span>',
               '<span class="cx-shown" id="worksShown" aria-live="polite" aria-atomic="true">0 部</span>')

    # 2) CSS: 两枚筛选下拉在桌面/手机均不挤压；手机保持 40px 触控
    css = '''<style id="v252-ux">
/* v252-ux：图鉴立绘状态筛选与双下拉移动端适配 */
.cx-kind.cx-art select{min-width:96px}
@media (max-width:820px){
  .cx-kind.cx-art{flex:.85}
  .cx-kind.cx-art select{min-width:0}
  .cx-shown[aria-live]{font-variant-numeric:tabular-nums}
}
</style>
'''
    assert html.count('</head>') == 1
    html = html.replace('</head>', css + '</head>', 1)

    # 3) Store 字段补全
    html = rep(html, "  clsFilter: 'all',\n  scope: 'all',\n  search: '',",
               "  clsFilter: 'all',\n  kindFilter: 'all',\n  artFilter: 'all',\n  scope: 'all',\n  search: '',")

    # 4) 预计算 hasArt（一次性），避免每次筛选重复校验 21.8 万条
    html = rep(html, "        it._kn = className(it);\n",
               "        it._kn = className(it);\n        /* v252-ux：一次性缓存立绘有无，立绘筛选不重复解析 artUrl */\n        it._ha = validArt(it.artUrl) ? 1 : 0;\n")

    # 5) buildCodex 增加 artF
    html = rep(html, "    const kind = Store.kindFilter || 'all';\n",
               "    const kind = Store.kindFilter || 'all';\n    const artF = Store.artFilter || 'all';\n")
    html = rep(html, "      && (kind === 'all' || String(it._kn || className(it)).includes(kind))\n",
               "      && (kind === 'all' || String(it._kn || className(it)).includes(kind))\n      && (artF === 'all' || (artF === 'has' ? !!(it._ha === undefined ? validArt(it.artUrl) : it._ha) : !(it._ha === undefined ? validArt(it.artUrl) : it._ha)))\n")

    # 6) 筛选角标与重置
    html = rep(html, "    if ((Store.kindFilter || 'all') !== 'all') n += 1;\n",
               "    if ((Store.kindFilter || 'all') !== 'all') n += 1;\n    if ((Store.artFilter || 'all') !== 'all') n += 1;\n")
    html = rep(html, "    Store.search = ''; Store.filter = 'all'; Store.clsFilter = 'all'; Store.scope = 'all'; Store.kindFilter = 'all';\n",
               "    Store.search = ''; Store.filter = 'all'; Store.clsFilter = 'all'; Store.scope = 'all'; Store.kindFilter = 'all'; Store.artFilter = 'all';\n    const sa = document.getElementById('codexArt'); if (sa) sa.value = 'all';\n")
    html = rep(html, "  const sk = document.getElementById('codexKind'); if (sk) sk.value = 'all';\n",
               "  const sk = document.getElementById('codexKind'); if (sk) sk.value = 'all';\n    const sa = document.getElementById('codexArt'); if (sa) sa.value = 'all';\n")

    # 7) openCodexForItem / openCodexForWork 重置全部筛选
    html = rep(html, "Store.search = name; Store.clsFilter = 'all'; Store.filter = 'all'; Store.scope = 'all'; Store.kindFilter = 'all'; const __sk0 = document.getElementById('codexKind'); if (__sk0) __sk0.value = 'all';",
               "Store.search = name; Store.clsFilter = 'all'; Store.filter = 'all'; Store.scope = 'all'; Store.kindFilter = 'all'; Store.artFilter = 'all'; const __sk0 = document.getElementById('codexKind'); if (__sk0) __sk0.value = 'all'; const __sa0 = document.getElementById('codexArt'); if (__sa0) __sa0.value = 'all';")
    html = rep(html, "Store.search = workName || ''; Store.clsFilter = 'all'; Store.filter = 'all'; Store.scope = 'all';",
               "Store.search = workName || ''; Store.clsFilter = 'all'; Store.filter = 'all'; Store.scope = 'all'; Store.kindFilter = 'all'; Store.artFilter = 'all'; const __sk1 = document.getElementById('codexKind'); if (__sk1) __sk1.value = 'all'; const __sa1 = document.getElementById('codexArt'); if (__sa1) __sa1.value = 'all';")

    # 8) 绑定 #codexArt change
    html = rep(html, '''    if (el.codexKind) {
      el.codexKind.addEventListener('change', () => {
        Store.kindFilter = el.codexKind.value;
        this.buildCodex();
        el.codexGrid.scrollTop = 0;
        Audio.click();
      });
    }
''', '''    if (el.codexKind) {
      el.codexKind.addEventListener('change', () => {
        Store.kindFilter = el.codexKind.value;
        this.buildCodex();
        el.codexGrid.scrollTop = 0;
        Audio.click();
      });
    }
    const __artSel = document.getElementById('codexArt');
    if (__artSel) {
      __artSel.addEventListener('change', () => {
        Store.artFilter = __artSel.value || 'all';
        this.buildCodex();
        el.codexGrid.scrollTop = 0;
        Audio.click();
      });
    }
''')
    open(INDEX, "w", encoding="utf-8").write(html)
    print("v252-ux applied; index %d B sha16=%s" % (len(html.encode("utf-8")), hashlib.sha256(html.encode("utf-8")).hexdigest()[:16]))

if __name__ == '__main__':
    main()
