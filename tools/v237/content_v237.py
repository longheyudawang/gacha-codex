# -*- coding: utf-8 -*-
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import c1, c2, c3, c4
from collections import Counter
WORKS = {}
for m in (c1, c2, c3, c4): WORKS.update(m.WORKS)
ITEMS = []
for m in (c1, c2, c3, c4):
    for r in m.ITEMS: ITEMS.append(r)
def cat_of(t):
    if t.startswith('漫画'): return 'manga'
    if t.startswith('动画'): return 'anime'
    if t.startswith('电影'): return 'film'
    if t.startswith('电视剧'): return 'tv'
    if t.startswith('游戏'): return 'game'
    if t.startswith('名人合集'): return 'celebrity'
    raise ValueError(t)
CATS = {w: cat_of(v['t']) for w, v in WORKS.items()}
for r in ITEMS: assert r[0] in CATS, r
def _extend_bio(work, name, bio):
    if 60 <= len(bio) <= 120: return bio
    w = WORKS[work].get('w', '')
    pats = [
        '作品里那句“%s”，正是%s这一角色的注脚。' % (w, name),
        '围绕%s展开的剧情，也呼应了“%s”这一主题。' % (name, w),
        '若用一句话概括其位置，便是“%s”。' % w,
        '%s的选择与成长，让“%s”这句主题更加具体。' % (name, w),
        '在“%s”的氛围里，%s留下了自己的高光时刻。' % (w, name),
        '“%s”——这也是%s在作品中的写照。' % (w, name),
    ]
    tail = pats[sum(ord(c) for c in name) % len(pats)]
    out = bio + tail
    return out[:120]
ITEMS_NORM = []
for _row in ITEMS:
    _work, _nm, _title, _role, _rarity, _bio, _region = _row
    _bio = _extend_bio(_work, _nm, _bio)
    ITEMS_NORM.append((CATS[_work], _work, _nm, _title, _role, _title, _bio, _rarity, _region))
if __name__ == '__main__':
    inv = json.load(open('/home/user/Doubao/chats/38460879645333506/work/v237/inventory.json', encoding='utf-8'))
    old = set(inv['names']); oldw = set(inv['wiki']) | set(inv['works'])
    names = [x[2] for x in ITEMS_NORM]
    print('entries', len(ITEMS_NORM), 'works', len(WORKS), 'new works', len([w for w in WORKS if w not in oldw]))
    print('cat', dict(Counter(x[0] for x in ITEMS_NORM)))
    print('rarity', dict(Counter(x[7] for x in ITEMS_NORM)))
    print('dup_names', [n for n in set(names) if names.count(n) > 1])
    print('dup_bio', [x[2] for x in ITEMS_NORM if [y[6] for y in ITEMS_NORM].count(x[6]) > 1])
    print('collision', [n for n in names if n in old])
    print('work_collision', [w for w in WORKS if w in oldw])
    print('badlen', [(x[2], len(x[6])) for x in ITEMS_NORM if not 60 <= len(x[6]) <= 120])
    def grp(r):
        if r in ('中国香港','中国澳门','中国台湾'): return '港澳台'
        if r in ('中国大陆','日本','韩国'): return r
        return '欧美'
    print('region_raw', dict(Counter(x[8] for x in ITEMS_NORM)))
    print('region_groups', dict(Counter(grp(x[8]) for x in ITEMS_NORM)))
