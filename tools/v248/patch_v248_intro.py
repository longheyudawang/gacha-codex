# -*- coding: utf-8 -*-
"""v248 介绍优化轮：150 条既有条目（v247 新增 300 条中的 150 条）逐条深化至 150–260 字"""
import json, os, re, sys, hashlib, importlib.util
D = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(D, '..', '..'))
W = os.path.abspath(os.path.join(ROOT, '..', 'work', 'v248'))
HTML = os.path.join(ROOT, 'web', 'index.html')
s = open(HTML, encoding='utf-8').read()
assert '__V248_INTRO_OPTIMIZED__' not in s, '已注入介绍优化'
def load(p):
    sp = importlib.util.spec_from_file_location('m', p); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m.E
ext = {}
for fn in ('ext_intro_v248.py', 'ext_intro_v248b.py', 'ext_intro_c2a.py', 'ext_intro_c2b.py', 'ext_intro_c3.py', 'ext_intro_c4.py'):
    e = load(os.path.join(W, fn))
    for k, v in e.items():
        ext[k] = ext.get(k, '') + v
newbio = {}
for line in open(os.path.join(W, 'v247_150.txt'), encoding='utf-8'):
    p = line.rstrip('\n').split('|')
    i, cid, cat, work, name, ln, bio = p[0], p[1], p[2], p[3], p[4], int(p[5]), p[6]
    assert cid in ext, cid + name
    b = bio + ext[cid]
    assert 150 <= len(b) <= 260, (name, len(b))
    newbio[cid] = b
assert len(newbio) == 150, len(newbio)
assert len(set(newbio.values())) == 150
for cid in newbio:
    assert ('"id":"%s"' % cid) in s, cid
js = json.dumps(newbio, ensure_ascii=False, separators=(',', ':'))
block = '''
/* v248-intro-opt：介绍优化轮，150 条既有条目逐条深化重写至 150–260 字（不改编号/稀有度/立绘绑定） */
(function () {
  const m = %s;
  let n = 0;
  for (const it of CONFIG.items) {
    if (!it || !m[it.id]) continue;
    const b = m[it.id];
    it.bio = b; it.description = b; n += 1;
  }
  window.__V248_INTRO_OPTIMIZED__ = n;
})();
''' % js
anchor = 'window.__V248_CONTENT_ADDED__ = __V248_CONTENT_NEW__.length;'
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + '\n' + block, 1)
open(HTML, 'w', encoding='utf-8').write(s)
print('optimized', len(newbio), 'min', min(len(x) for x in newbio.values()), 'max', max(len(x) for x in newbio.values()))
print('index %d B sha16=%s' % (len(s.encode('utf-8')), hashlib.sha256(s.encode('utf-8')).hexdigest()[:16]))
