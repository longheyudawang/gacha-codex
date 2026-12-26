# -*- coding: utf-8 -*-
"""v309 内容数据：读取 data_a/b/c.json（311 条）与 works_v309.json（74 个新作品/名人合集）。"""
import os, json
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
WORKS = json.load(open(os.path.join(D, 'works_v309.json'), encoding='utf-8'))
REGION_ALIAS = {'麻辣教师GTO': '日本', '火焰纹章：Engage': '日本', '异度神剑3': '日本', '最终幻想16': '日本'}
ROWS = []
def _grp(r):
    if r in ('中国香港', '中国澳门', '中国台湾', '中国港澳台', '中国港台'): return '港澳台'
    if r in ('中国大陆', '日本', '韩国'): return r
    return '欧美及其他'
for fn in ('data_a.json', 'data_b.json', 'data_c.json'):
    for x in json.load(open(os.path.join(D, fn), encoding='utf-8')):
        assert x['rarity'] in ('legendary', 'epic', 'mythic'), x
        region = WORKS[x['work']]['r'] if x['work'] in WORKS else REGION_ALIAS[x['work']]
        ROWS.append((x['cat'], x['work'], x['name'], x['title'], x['role'], x['rarity'], x['tagline'], x['bio'], region, x['name']))
if __name__ == '__main__':
    print('total', len(ROWS), 'works', len(WORKS), 'cat', dict(Counter(x[0] for x in ROWS)))
    print('short/long', [(x[2], len(x[7])) for x in ROWS if not 60 <= len(x[7]) <= 120])
    print('dup name', [k for k, v in Counter(x[2] for x in ROWS).items() if v > 1])
    print('dup bio', len([k for k, v in Counter(x[7] for x in ROWS).items() if v > 1]))
    grc = Counter(_grp(x[8]) for x in ROWS)
    print('region', dict(grc), {k: round(v / len(ROWS) * 100, 1) for k, v in grc.items()}, 'ge25%', sum(1 for v in grc.values() if v >= len(ROWS) / 4))
