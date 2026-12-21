#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v246 体验优化：图鉴搜索容忍间隔符（· / 空格 / 连字符 / 间隔号），输入「亚当简森」可命中「亚当·简森」"""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
P = os.path.join(ROOT, "web", "index.html")
s = open(P, encoding="utf-8").read()
MARK = "/* v246-search："
if MARK in s:
    print("[skip] already patched"); sys.exit(0)
old1 = "    const q = (Store.search || '').trim().toLowerCase();\n"
new1 = old1 + """    /* v246-search：名字搜索容忍间隔符，输入「亚当简森」也能命中「亚当·简森」；不新增常驻内存缓存 */
    const __SQ_SEP = /[\\s·•.\\-—_・'"“”‘’()（）[\\]]/g;
    const __sqKey = q ? q.replace(__SQ_SEP, '') : '';
    const __sqName = (it) => `${displayName(it)} ${it.name || ''} ${it.al || ''}`.toLowerCase().replace(__SQ_SEP, '');
"""
assert s.count(old1) == 1, s.count(old1)
s = s.replace(old1, new1, 1)
old2 = "      && (!q || hayOf(it).includes(q)));\n"
new2 = "      && (!q || hayOf(it).includes(q) || (__sqKey.length >= 2 && __sqName(it).includes(__sqKey))));\n"
assert s.count(old2) == 1, s.count(old2)
s = s.replace(old2, new2, 1)
old3 = """      const score = (it) => {
        const n = String(displayName(it) || '').toLowerCase();
        const raw = String(it.name || '').toLowerCase();
        let s;
        if (n === q || raw === q) s = 0;
        else if (n.startsWith(q) || raw.startsWith(q)) s = 1;
        else if (n.includes(q) || raw.includes(q)) s = 2;
        else s = 3;
"""
new3 = """      const score = (it) => {
        const n = String(displayName(it) || '').toLowerCase();
        const raw = String(it.name || '').toLowerCase();
        const nk = __sqKey.length >= 2 ? __sqName(it) : '';
        let s;
        if (n === q || raw === q || (nk && nk === __sqKey)) s = 0;
        else if (n.startsWith(q) || raw.startsWith(q) || (nk && nk.startsWith(__sqKey))) s = 1;
        else if (n.includes(q) || raw.includes(q) || (nk && nk.includes(__sqKey))) s = 2;
        else s = 3;
"""
assert s.count(old3) == 1, s.count(old3)
s = s.replace(old3, new3, 1)
open(P, "w", encoding="utf-8").write(s)
print("patched search, bytes", len(s.encode("utf-8")))
