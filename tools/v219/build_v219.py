# -*- coding: utf-8 -*-
"""v219 数据构建 + 自检：从 _<cat>.py 生成 items_<cat>.json 与 works.json，按撞名快照校验。"""
import json, os, sys, importlib

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

CATS = ['manga', 'anime', 'film', 'tv', 'game', 'celebrity']
names = set(json.load(open('/tmp/v219/names.json', encoding='utf-8')))
wi = set(json.load(open('/tmp/v219/wi_keys.json', encoding='utf-8')))
wr = set(json.load(open('/tmp/v219/works_ref.json', encoding='utf-8')))

from _works import WORKS as _W
from _works_jp import WORKS_JP
WORKS = dict(_W); WORKS.update(WORKS_JP)
rows_all = {}
errs = []
seen_names, seen_bios = set(), set()
for cat in CATS:
    m = importlib.import_module('_' + cat)
    rows = list(m.ROWS)
    if cat == 'anime':
        rows += list(importlib.import_module('_japan').ROWS)
    rows_all[cat] = rows
    for i, r in enumerate(rows):
        if len(r) != 7:
            errs.append(f'{cat}[{i}] len={len(r)}'); continue
        work, name, title, role, tagline, bio, rarity = r
        if work not in WORKS and work not in wi:
            errs.append(f'{cat}:{name} work 缺档案: {work}')
        if name in names:
            errs.append(f'{cat}:{name} 撞名')
        if name in seen_names:
            errs.append(f'{cat}:{name} 条目内重名')
        seen_names.add(name)
        if bio in seen_bios:
            errs.append(f'{cat}:{name} 重复 bio')
        seen_bios.add(bio)
        L = len(bio)
        if L < 60 or L > 120:
            errs.append(f'{cat}:{name} bio 长度 {L}')
        if rarity not in ('mythic', 'legendary', 'epic'):
            errs.append(f'{cat}:{name} rarity {rarity}')
        if not tagline or len(tagline) > 20:
            errs.append(f'{cat}:{name} tagline 异常 {tagline!r}')

# 新作品必须不在 wi_keys 与 works_ref
bad_works = []
for w in WORKS:
    if w in wi or w in wr:
        bad_works.append(w)
if bad_works:
    print('WORKS_COLLIDE:', bad_works)

# 每个新作品都要有角色
used = set(r[0] for rs in rows_all.values() for r in rs)
orphan = [w for w in WORKS if w not in used]
if orphan:
    print('WORKS_ORPHAN:', orphan)

if errs:
    print('ERRORS', len(errs))
    for e in errs[:60]:
        print(' -', e)
    sys.exit(1)

for cat in CATS:
    json.dump([list(r) for r in rows_all[cat]], open(os.path.join(HERE, f'items_{cat}.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
json.dump(WORKS, open(os.path.join(HERE, 'works.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

print('COUNTS', {c: len(rows_all[c]) for c in CATS}, 'TOTAL', sum(len(v) for v in rows_all.values()))
print('WORKS', len(WORKS))
allb = [r[5] for rs in rows_all.values() for r in rs]
print('BIO_LEN min/max/avg', min(map(len, allb)), max(map(len, allb)), round(sum(map(len, allb)) / len(allb), 1))
from collections import Counter
print('RARITY', Counter(r[6] for rs in rows_all.values() for r in rs))
ws = set(r[0] for rs in rows_all.values() for r in rs)
print('WORKS_USED', len(ws))