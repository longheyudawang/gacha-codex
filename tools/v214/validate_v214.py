#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v214 内容自检：bio 长度 60–120、名不撞既有档案、条内不重名、bio 不重复、作品存在且全新。"""
import json, os, sys
V = os.path.dirname(os.path.abspath(__file__))
names = json.load(open('/tmp/names214.json', encoding='utf-8'))
works = json.load(open(os.path.join(V, 'works.json'), encoding='utf-8'))
wi_existing = set(json.load(open('/tmp/wi_keys214.json', encoding='utf-8')))
old_works = set(json.load(open('/tmp/works214.json', encoding='utf-8')))
CATS = ['manga', 'anime', 'film', 'tv', 'game', 'celebrity']
seen_names, seen_bio, problems = set(), set(), []
total = 0
for k in works:
    if k in wi_existing: problems.append('WORK-EXISTS(wi) %s' % k)
    if k in old_works: problems.append('WORK-EXISTS(works) %s' % k[:30])
    if k in names: problems.append('WORK-NAME-COLLIDE %s -> %s' % (k, names[k]))
for cat in CATS:
    p = os.path.join(V, 'items_%s.json' % cat)
    arr = json.load(open(p, encoding='utf-8'))
    total += len(arr)
    bad_len = cols = 0
    for r in arr:
        if len(r) != 7:
            problems.append('%s 字段数错 %r' % (cat, r[:2])); continue
        work, name, title, role, tag, bio, rar = r
        if not (60 <= len(bio) <= 120):
            problems.append('BIO %s %s len=%d | %s' % (cat, name, len(bio), bio))
            bad_len += 1
        if work not in works and work not in wi_existing:
            problems.append('WORK %s %s -> %s' % (cat, name, work))
        if name in names:
            problems.append('COLLIDE %s %s (%s)' % (cat, name, names[name][:2]))
            cols += 1
        if name in seen_names:
            problems.append('DUPNAME %s %s' % (cat, name))
        if bio in seen_bio:
            problems.append('DUPBIO %s %s' % (cat, name))
        seen_names.add(name); seen_bio.add(bio)
        if rar not in ('mythic', 'legendary', 'epic'):
            problems.append('RAR %s %s %s' % (cat, name, rar))
    print('%-10s %3d 条  bio越界 %d  撞名 %d' % (cat, len(arr), bad_len, cols))
print('TOTAL', total, ' problems', len(problems))
for p in problems:
    print(' -', p)
