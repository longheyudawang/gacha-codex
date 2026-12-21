#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""patch_v251_ux.py — v251 体验优化轮：六品类筛选、搜索清空/重置、空态、详情滚动恢复与长文折叠、回到顶部、移动端触控与筛选角标"""
import os, sys, re, hashlib
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
INDEX = os.path.join(ROOT, "web", "index.html")
MARK = "/* v251-ux */"
def rep(s, old, new, count=1):
    assert s.count(old) >= 1, "missing: " + old[:90]
    return s.replace(old, new, count)
def main():
    html = open(INDEX, encoding="utf-8").read()
    if "id=\"v251-ux\"" in html:
        print("[skip] already applied"); return 0
    # 1. HTML: 搜索清空按钮 + 品类筛选 + 重置按钮 + 回到顶部
    old_search = '''        <input id="codexSearch" type="search" placeholder="搜中文名 / 原名 / 作品 / 来源" autocomplete="off" spellcheck="false" aria-label="搜索角色：中文名、原名、作品或来源" enterkeyhint="search"/>
      </label>'''
    new_search = '''        <input id="codexSearch" type="search" placeholder="搜中文名 / 原名 / 作品 / 来源" autocomplete="off" spellcheck="false" aria-label="搜索角色：中文名、原名、作品或来源" enterkeyhint="search"/>
        <button type="button" class="cx-clear" id="btnCodexClear" aria-label="清空搜索内容" title="清空搜索" hidden>×</button>
      </label>
      <label class="cx-opt">品类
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
    html = rep(html, old_search, new_search)
    html = rep(html, '<span class="cx-shown" id="codexShown">0 位</span>\n    </div>',
               '<span class="cx-shown" id="codexShown">0 位</span>\n      <button class="btn-rand cx-reset" id="btnCodexReset" type="button" hidden>↺ 重置筛选</button>\n    </div>')
    html = rep(html, '''      <button class="btn-ghost" id="btnCodexBack">返回街机厅</button>
    </footer>''', '''      <button class="btn-ghost" id="btnCodexBack">返回街机厅</button>
    </footer>
    <button type="button" class="codex-top" id="btnCodexTop" aria-label="回到列表顶部" hidden>↑ 顶部</button>''')
    # 2. CSS
    css = '''<style id="v251-ux">
/* v251-ux：搜索清空、筛选角标、空态、长文折叠、回到顶部与移动端触控 */
.cx-search{position:relative}
.cx-search input::-webkit-search-cancel-button{-webkit-appearance:none;display:none}
.cx-clear{flex:0 0 auto;width:24px;height:24px;border-radius:50%;border:1px solid var(--line-2,rgba(120,150,190,.35));background:rgba(120,150,190,.12);color:var(--ink-2,#3c5677);font:500 15px/1 system-ui,sans-serif;cursor:pointer;display:inline-flex;align-items:center;justify-content:center;padding:0}
.cx-clear[hidden],.cx-reset[hidden],.codex-top[hidden]{display:none!important}
.cx-clear:hover{background:rgba(22,119,207,.14);border-color:rgba(22,119,207,.45);color:#1677cf}
.cx-reset{border-color:rgba(22,119,207,.32)!important;color:#1677cf!important}
.codex-top{position:absolute;right:18px;bottom:64px;z-index:8;display:inline-flex;align-items:center;gap:4px;min-height:36px;padding:7px 12px;border-radius:999px;border:1px solid rgba(22,119,207,.32);background:rgba(255,255,255,.94);color:#1677cf;font-size:11px;font-weight:600;letter-spacing:.04em;cursor:pointer;box-shadow:0 8px 24px -10px rgba(20,60,120,.35);-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px)}
.codex-top:hover{background:#1677cf;color:#fff;border-color:#1677cf}
.codex-panel.detail-mode .codex-top{display:none!important}
.codex-empty{grid-column:1/-1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:7px;padding:34px 16px 44px;text-align:center}
.codex-empty .ce-ico{font-size:30px;line-height:1;opacity:.75}
.codex-empty .ce-title{font-size:14px;font-weight:700;color:var(--ink,#16263c)}
.codex-empty .ce-sub{font-size:11.5px;line-height:1.65;color:var(--dim,#6a7f9c);max-width:330px}
.codex-empty .ce-reset{margin-top:6px;min-height:38px;padding:8px 18px;border-radius:10px;border:1px solid rgba(22,119,207,.35);background:rgba(22,119,207,.08);color:#1677cf;font-size:12px;font-weight:600;cursor:pointer}
.codex-empty .ce-reset:hover{background:#1677cf;color:#fff}
.cc-bio.bio-fold{display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:4;overflow:hidden}
.cc-bio-toggle{display:block;margin:2px 0 8px;padding:4px 0;border:0;background:transparent;color:#1677cf;font:600 11px/1.4 inherit;letter-spacing:.04em;cursor:pointer;touch-action:manipulation}
@media (max-width:820px){
  .cx-search{height:44px}
  .cx-clear{width:30px;height:30px;font-size:17px}
  .filters button{min-height:40px}
  .cx-opt select,.btn-rand{min-height:40px}
  .cx-cls button{min-height:38px}
  .codex-top{bottom:calc(70px + env(safe-area-inset-bottom,0px));right:12px;min-height:40px;padding:8px 14px;font-size:12px}
  .cc-bio-toggle{min-height:36px;font-size:12px}
}
</style>
'''
    assert html.count('</head>') == 1
    html = html.replace('</head>', css + '</head>', 1)
    # 3. elements map
    html = rep(html, "    e.codexScope = $('#codexScope');\n", "    e.codexScope = $('#codexScope');\n    e.codexKind = $('#codexKind');\n")
    # 4. 新增 UI 方法
    methods = '''  /* v251-ux：筛选按钮角标 / 重置按钮 / 搜索清空按钮联动 */
  syncFilterToggle() {
    const ft = document.getElementById('btnCodexFilters');
    const panel = document.querySelector('.codex-panel');
    if (!ft || !panel) return;
    let n = 0;
    if ((Store.filter || 'all') !== 'all') n += 1;
    if ((Store.clsFilter || 'all') !== 'all') n += 1;
    if ((Store.kindFilter || 'all') !== 'all') n += 1;
    if ((Store.scope || 'all') !== 'all') n += 1;
    if ((Store.search || '').trim()) n += 1;
    const collapsed = panel.classList.contains('filters-collapsed');
    ft.textContent = '筛选' + (n ? (' (' + n + ')') : '') + (collapsed ? ' ▴' : ' ▾');
    ft.setAttribute('aria-expanded', String(!collapsed));
    const rb = document.getElementById('btnCodexReset');
    if (rb) rb.hidden = !n;
    const cb = document.getElementById('btnCodexClear');
    const si = document.getElementById('codexSearch');
    if (cb && si) cb.hidden = !si.value;
  },

  /* v251-ux：一键重置全部筛选条件 */
  resetCodexFilters() {
    Store.search = ''; Store.filter = 'all'; Store.clsFilter = 'all'; Store.scope = 'all'; Store.kindFilter = 'all';
    const si = document.getElementById('codexSearch'); if (si) si.value = '';
    const sk = document.getElementById('codexKind'); if (sk) sk.value = 'all';
    const ss = document.getElementById('codexScope'); if (ss) ss.value = 'all';
    const cf = this.els.codexCatFilters;
    if (cf) [...cf.querySelectorAll('button[data-cls]')].forEach((x) => {
      const on = x.dataset.cls === 'all';
      x.classList.toggle('on', on);
      x.setAttribute('aria-selected', on ? 'true' : 'false');
    });
    const fl = this.els.codexFilters;
    if (fl) [...fl.children].forEach((b) => {
      if (!b.dataset || !b.dataset.filter) return;
      const on = b.dataset.filter === 'all';
      b.classList.toggle('on', on);
      b.setAttribute('aria-selected', on ? 'true' : 'false');
    });
    const panel = document.querySelector('.codex-panel');
    if (panel) panel.classList.remove('detail-mode');
    this.buildCodex();
    if (this.els.codexGrid) this.els.codexGrid.scrollTop = 0;
    Audio.click();
  },

'''
    anchor_methods = "  /* ---------------------------- 图鉴（合并版） ---------------------------- */\n  buildCodex() {"
    html = rep(html, anchor_methods, "  /* ---------------------------- 图鉴（合并版） ---------------------------- */\n" + methods + "  buildCodex() {")
    # 5. buildCodex: kind 变量 + 过滤条件
    html = rep(html, "    const scope = Store.scope || 'all';\n    const grid = this.els.codexGrid;\n",
               "    const scope = Store.scope || 'all';\n    const kind = Store.kindFilter || 'all';\n    const grid = this.els.codexGrid;\n")
    html = rep(html, "      && (cls === 'all' || it.cls === cls)\n",
               "      && (cls === 'all' || it.cls === cls)\n      && (kind === 'all' || String(className(it)).includes(kind))\n")
    # 6. buildCodex: 空态
    old_more = "    more();\n    this._codexMore = more;\n"
    new_more = '''    /* v251-ux：空结果给出明确提示与一键重置，避免误以为图鉴空白 */
    if (!list.length) {
      const empty = document.createElement('div');
      empty.className = 'codex-empty';
      empty.innerHTML = `<div class="ce-ico" aria-hidden="true">🔍</div><div class="ce-title">没有找到匹配的角色</div><div class="ce-sub">试试更短的关键词，或放宽稀有度、品类、来源与范围条件</div><button type="button" class="ce-reset">↺ 重置全部筛选</button>`;
      grid.appendChild(empty);
      const er = empty.querySelector('.ce-reset');
      if (er) er.addEventListener('click', () => this.resetCodexFilters());
    }
    more();
    this._codexMore = more;
'''
    html = rep(html, old_more, new_more)
    # 7. buildCodex: 滚动时显示回到顶部 + 末尾同步筛选角标
    old_scroll = '''        try { adoptVisibleArt(); } catch (e) { /* 忽略 */ }
      }, 16);
    };
'''
    new_scroll = '''        try { adoptVisibleArt(); } catch (e) { /* 忽略 */ }
        const __tb0 = document.getElementById('btnCodexTop');
        if (__tb0) __tb0.hidden = !(_panel && !_panel.classList.contains('detail-mode') && grid.scrollTop > 560);
      }, 16);
    };
'''
    html = rep(html, old_scroll, new_scroll)
    old_tail = "    this.updateClassInfo();\n    if (!this.els.codexDetail.dataset.touched) {"
    new_tail = "    this.updateClassInfo();\n    if (window.__gacha || true) { try { this.syncFilterToggle(); } catch (e) {} }\n    const __tb1 = document.getElementById('btnCodexTop'); if (__tb1) __tb1.hidden = !(grid.scrollTop > 560);\n    if (!this.els.codexDetail.dataset.touched) {"
    html = rep(html, old_tail, new_tail)
    # 8. openCodex: 折叠状态交给 syncFilterToggle
    old_open = '''    if (panelEl0 && toggleBtn0) {
      const narrow = window.matchMedia('(max-width:820px)').matches;
      panelEl0.classList.toggle('filters-collapsed', narrow);
      toggleBtn0.textContent = narrow ? '筛选 ▴' : '筛选 ▾';
    }'''
    new_open = '''    if (panelEl0 && toggleBtn0) {
      const narrow = window.matchMedia('(max-width:820px)').matches;
      panelEl0.classList.toggle('filters-collapsed', narrow);
      this.syncFilterToggle();
    }'''
    html = rep(html, old_open, new_open)
    # 9. toggle 点击同步角标
    old_toggle = '''      const collapsed = panel.classList.toggle('filters-collapsed');
      filterToggle.textContent = collapsed ? '筛选 ▴' : '筛选 ▾';
      Audio.click();'''
    new_toggle = '''      panel.classList.toggle('filters-collapsed');
      this.syncFilterToggle();
      Audio.click();'''
    html = rep(html, old_toggle, new_toggle)
    # 10. 事件：品类选择 + 重置按钮 + 搜索清空/Esc/Enter
    old_scope = '''    if (el.codexScope) {
      el.codexScope.addEventListener('change', () => {
        Store.scope = el.codexScope.value;
        this.buildCodex();
        el.codexGrid.scrollTop = 0;
        Audio.click();
      });
    }
'''
    new_scope = old_scope + '''    if (el.codexKind) {
      el.codexKind.addEventListener('change', () => {
        Store.kindFilter = el.codexKind.value;
        this.buildCodex();
        el.codexGrid.scrollTop = 0;
        Audio.click();
      });
    }
    const __rb = document.getElementById('btnCodexReset');
    if (__rb) __rb.addEventListener('click', () => this.resetCodexFilters());
    const __topBtn = document.getElementById('btnCodexTop');
    if (__topBtn) __topBtn.addEventListener('click', () => {
      try { el.codexGrid.scrollTo({ top: 0, behavior: 'smooth' }); } catch (e) { el.codexGrid.scrollTop = 0; }
      __topBtn.hidden = true;
      Audio.click();
    });
'''
    html = rep(html, old_scope, new_scope)
    old_input = '''    if (el.codexSearch) {
      let tid = 0;
      el.codexSearch.addEventListener('input', () => {
        clearTimeout(tid);
        tid = setTimeout(() => {'''
    new_input = '''    if (el.codexSearch) {
      let tid = 0;
      const __clr = document.getElementById('btnCodexClear');
      const __syncClr = () => { if (__clr) __clr.hidden = !el.codexSearch.value; };
      el.codexSearch.addEventListener('input', __syncClr);
      el.codexSearch.addEventListener('keydown', (ev) => {
        if (ev.key === 'Escape' && el.codexSearch.value) {
          ev.preventDefault(); ev.stopPropagation();
          el.codexSearch.value = ''; Store.search = ''; clearTimeout(tid);
          this.buildCodex(); el.codexGrid.scrollTop = 0; __syncClr();
          return;
        }
        if (ev.key === 'Enter') {
          clearTimeout(tid); Store.search = el.codexSearch.value;
          this.buildCodex(); el.codexGrid.scrollTop = 0; el.codexSearch.blur();
        }
      });
      if (__clr) __clr.addEventListener('click', (ev) => {
        ev.preventDefault(); ev.stopPropagation();
        el.codexSearch.value = ''; Store.search = ''; clearTimeout(tid);
        this.buildCodex(); el.codexGrid.scrollTop = 0; __syncClr(); el.codexSearch.focus();
      });
      el.codexSearch.addEventListener('input', () => {
        clearTimeout(tid);
        tid = setTimeout(() => {'''
    html = rep(html, old_input, new_input)
    # 11. openCodexForItem 重置品类筛选
    old_foritem = "Store.search = name; Store.clsFilter = 'all'; Store.filter = 'all'; Store.scope = 'all';"
    new_foritem = "Store.search = name; Store.clsFilter = 'all'; Store.filter = 'all'; Store.scope = 'all'; Store.kindFilter = 'all'; const __sk0 = document.getElementById('codexKind'); if (__sk0) __sk0.value = 'all';"
    html = rep(html, old_foritem, new_foritem)
    # 12. 详情：保存/恢复列表滚动位置 + 长简介折叠
    old_open_detail = '''      const panel = document.querySelector('.codex-panel');
      if (panel) panel.classList.add('detail-mode');
      this._codexIndex = index;'''
    new_open_detail = '''      const panel = document.querySelector('.codex-panel');
      if (panel && !panel.classList.contains('detail-mode')) this._codexScroll = grid.scrollTop;
      if (panel) panel.classList.add('detail-mode');
      const __tb2 = document.getElementById('btnCodexTop'); if (__tb2) __tb2.hidden = true;
      this._codexIndex = index;'''
    html = rep(html, old_open_detail, new_open_detail)
    old_close_detail = '''        if (b.dataset.action === 'close') {
          if (panel) panel.classList.remove('detail-mode');
          det.textContent = '点开一张卡：中文名、来源、出自与六维数据';
          det.dataset.touched = '';
          grid.querySelectorAll('.codex-card.selected').forEach((c) => c.classList.remove('selected'));
          Audio.click();
          return;
        }'''
    new_close_detail = '''        if (b.dataset.action === 'close') {
          if (panel) panel.classList.remove('detail-mode');
          det.textContent = '点开一张卡：中文名、来源、出自与六维数据';
          det.dataset.touched = '';
          grid.querySelectorAll('.codex-card.selected').forEach((c) => c.classList.remove('selected'));
          if (typeof this._codexScroll === 'number') grid.scrollTop = this._codexScroll;
          const __tb3 = document.getElementById('btnCodexTop'); if (__tb3) __tb3.hidden = !(grid.scrollTop > 560);
          Audio.click();
          return;
        }'''
    html = rep(html, old_close_detail, new_close_detail)
    old_det_scroll = '''      det.scrollTop = 0;
      Audio.click();
    };
    this._openCodexDetail = openDetail;'''
    new_det_scroll = '''      det.scrollTop = 0;
      /* v251-ux：长简介默认折叠 4 行，可展开全文，避免详情首屏被文字挤满 */
      try {
        const __bio = det.querySelector('.cc-bio:not(.cc-bio-sub)');
        if (__bio && (__bio.textContent || '').trim().length > 130) {
          __bio.classList.add('bio-fold');
          const __bt = document.createElement('button');
          __bt.type = 'button'; __bt.className = 'cc-bio-toggle';
          __bt.textContent = '展开全文 ▾'; __bt.setAttribute('aria-expanded', 'false');
          __bt.addEventListener('click', () => {
            const folded = __bio.classList.toggle('bio-fold');
            __bt.textContent = folded ? '展开全文 ▾' : '收起 ▴';
            __bt.setAttribute('aria-expanded', String(!folded));
          });
          __bio.insertAdjacentElement('afterend', __bt);
        }
      } catch (e) {}
      Audio.click();
    };
    this._openCodexDetail = openDetail;'''
    html = rep(html, old_det_scroll, new_det_scroll)
    # 13. 全局 / 快捷键聚焦搜索
    kb = '''<script id="v251-kbd">
(function(){
  try {
    document.addEventListener('keydown', function(ev){
      if (ev.key !== '/' || ev.ctrlKey || ev.metaKey || ev.altKey) return;
      var ae = document.activeElement;
      if (ae && /^(INPUT|TEXTAREA|SELECT)$/.test(ae.tagName)) return;
      var g = window.__gacha, cx = document.getElementById('codex');
      if (!g || !g.Store || !g.Store.codexOpen || !cx || cx.hidden) return;
      var s = document.getElementById('codexSearch');
      if (s) { ev.preventDefault(); s.focus(); try { s.select(); } catch (e) {} }
    });
  } catch (e) {}
})();
</script>
'''
    html = html + '\n' + kb
    open(INDEX, 'w', encoding='utf-8').write(html)
    b = html.encode('utf-8')
    print('ux patched; bytes', len(b), 'sha16', hashlib.sha256(b).hexdigest()[:16])
    return 0
if __name__ == '__main__':
    sys.exit(main())
