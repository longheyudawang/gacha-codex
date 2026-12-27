# -*- coding: utf-8 -*-
"""v326 内容数据：六品类新增 376 条 + 85 个新作品/名人合集档案。"""
import os, json, importlib.util
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
def _load(fn, base=D):
    spec = importlib.util.spec_from_file_location(fn[:-3] + '_' + str(abs(hash(base)) % 9999), os.path.join(base, fn))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
W = _load('works_v326.py').WORKS
_raw = []
for fn in ('data_manga_anime_v326.py', 'data_film_tv_v326.py', 'data_game_v326.py', 'data_celeb_v326.py'):
    _raw.extend(_load(fn).ROWS)
CATMAP = {'movie': 'film', 'celeb': 'celebrity'}
WORKS = W
INV = '/home/user/Doubao/chats/38460879645333506/work/v326/existing_now.json'
_inv = json.load(open(INV, encoding='utf-8'))
OLD_NAMES = set(_inv['names'])
ALL_W_OLD = set(_inv['allW']) | set(_inv['wi'])
REGION = {k: v['r'] for k, v in W.items()}
SHORT = {}
ROWS = []
_seen = set()
for x in _raw:
    if len(x) != 9:
        raise ValueError(x)
    cat, work, name, orig, title, role, rarity, tagline, bio = x
    cat = CATMAP.get(cat, cat)
    assert rarity in ('legendary', 'epic', 'mythic'), x
    assert work in REGION, work
    assert 60 <= len(bio) <= 120, (name, len(bio))
    region = REGION[work]
    nm = name
    if nm in OLD_NAMES or nm in _seen:
        suf = SHORT.get(work, work)
        nm = '%s（%s）' % (name, suf); n = 2
        while nm in OLD_NAMES or nm in _seen:
            nm = '%s（%s·%d）' % (name, suf, n); n += 1
    _seen.add(nm)
    ROWS.append((cat, work, nm, title, role, rarity, tagline, bio, region, name, orig))
def _grp(r):
    if r in ('中国香港', '中国澳门', '中国台湾', '中国港澳台', '中国港台'): return '港澳台'
    if r in ('中国大陆', '日本', '韩国'): return r
    return '欧美及其他'
if __name__ == '__main__':
    print('total', len(ROWS), 'works', len(WORKS), 'cat', dict(Counter(x[0] for x in ROWS)))
    print('bios bad', [(x[2], len(x[7])) for x in ROWS if not 60 <= len(x[7]) <= 120])
    print('dup name', [k for k, v in Counter(x[2] for x in ROWS).items() if v > 1])
    print('dup bio', [k for k, v in Counter(x[7] for x in ROWS).items() if v > 1])
    suf = [(x[9], x[2]) for x in ROWS if x[9] != x[2]]
    print('suffixed', len(suf), suf[:10])
    grc = Counter(_grp(x[8]) for x in ROWS)
    print('region', dict(grc), {k: round(v / len(ROWS) * 100, 1) for k, v in grc.items()}, 'ge25', sum(1 for v in grc.values() if v >= len(ROWS) / 4))
    print('cat x region', dict(Counter((x[0], _grp(x[8])) for x in ROWS)))
    used = set(x[1] for x in ROWS)
    print('works used', len(used), 'works not used', [k for k in W if k not in used])
    print('work key collisions', [(k, k in ALL_W_OLD) for k in W if k in ALL_W_OLD])
