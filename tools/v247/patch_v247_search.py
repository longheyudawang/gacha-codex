# -*- coding: utf-8 -*-
"""v247 体验优化：图鉴搜索让「作品名精确命中」排在「角色名包含命中」之前（修搜《墨魂》被钟馗「锁墨魂」皮肤压首屏）。"""
import hashlib, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
P = os.path.join(ROOT, 'web', 'index.html')
s = open(P, encoding='utf-8').read()
assert '__V247_WORK_EXACT__' not in s, '已打过 v247 搜索优化补丁'
old = """        if (n === q || raw === q || (nk && nk === __sqKey)) s = 0;
        else if (n.startsWith(q) || raw.startsWith(q) || (nk && nk.startsWith(__sqKey))) s = 1;
        else if (n.includes(q) || raw.includes(q) || (nk && nk.includes(__sqKey))) s = 2;
        else s = 3;"""
new = """        /* __V247_WORK_EXACT__ 作品名精确命中排在角色名包含命中之前（搜「墨魂」先出《墨魂》而非「锁墨魂」皮肤） */
        const wk = String(zhFrom(it) || it.from || it.work || '').toLowerCase();
        const wkn = __sqKey.length >= 2 ? wk.replace(__SQ_SEP, '') : '';
        if (n === q || raw === q || (nk && nk === __sqKey)) s = 0;
        else if (n.startsWith(q) || raw.startsWith(q) || (nk && nk.startsWith(__sqKey))) s = 1;
        else if (wk === q || (wkn && wkn === __sqKey)) s = 1.5;
        else if (n.includes(q) || raw.includes(q) || (nk && nk.includes(__sqKey))) s = 2;
        else if (wk.includes(q) || (wkn && wkn.includes(__sqKey))) s = 2.5;
        else s = 3;"""
assert s.count(old) == 1, s.count(old)
s = s.replace(old, new, 1)
_oldp = "return s + (hasLocal ? 0 : (s === 0 ? 0.25 : s === 1 ? 0.5 : s === 2 ? 0.25 : 1));"
_newp = "return s + (hasLocal ? 0 : (s === 0 ? 0.25 : s === 1 ? 0.5 : s < 3 ? 0.25 : 1));"
assert s.count(_oldp) == 1, s.count(_oldp)
s = s.replace(_oldp, _newp, 1)
open(P, 'w', encoding='utf-8').write(s)
print('patched; bytes', len(s.encode()), 'sha16', hashlib.sha256(s.encode()).hexdigest()[:16])
