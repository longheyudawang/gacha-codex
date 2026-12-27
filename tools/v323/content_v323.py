# -*- coding: utf-8 -*-
"""v323 内容数据：六品类新增 + 新作品/名人合集档案。"""
import os, json, re, importlib.util
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
def _load(fn, base=D):
    spec = importlib.util.spec_from_file_location(fn[:-3], os.path.join(base, fn))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
W = _load('works_v323.py').WORKS
W322 = _load('works_v322.py', os.path.join(D, '..', 'v322')).WORKS
_raw = []
for fn in ('data_manga_anime_v323.py', 'data_film_tv_v323.py', 'data_game_v323.py', 'data_celeb_v323.py', 'data_celeb2_v323.py'):
    _raw.extend(_load(fn).ROWS)
WORKS = W
INV = '/home/user/Doubao/chats/38460879645333506/work/v322/inventory_v322.json'
OLD_NAMES = set(json.load(open(INV, encoding='utf-8'))['allNames'])
REGION = {k: v['r'] for k, v in W.items()}
SHORT = {
 '圣传': '圣传', '四月一日灵异事件簿': '四月一日', '史上最强弟子兼一': '兼一', '彼岸岛': '彼岸岛', '高校铁拳传': '铁拳传',
 '忍者神龟1987': '神龟', '蜘蛛侠纵横宇宙': '纵横宇宙', '鲁邦三世卡里奥斯特罗之城': '卡城', '小妖怪的夏天': '小妖怪', '鹅鹅鹅': '鹅鹅鹅', '美国老爹': '美国老爹', '睡衣小英雄': '睡衣', '勇者王GaoGaiGar': '勇者王',
 '丽贝卡': '丽贝卡', '三十九级台阶': '三十九级', '卡里加里博士的小屋': '卡里加里', '大幻影': '大幻影', '爱': '爱', '蜘蛛侠平行宇宙': '平行宇宙', '蝙蝠侠侠影之谜': '侠影', '超人钢铁之躯': '钢铁之躯', '日本沉没': '日本沉没',
 '黑道律师文森佐': '文森佐', '哲仁王后': '哲仁', '机智牢房生活': '牢房', '海岸村恰恰恰': '海岸村', '甜蜜家园3': '甜蜜3', '黑客军团': '黑客军团', 'V世代': 'V世代', '明日传奇': '明日', '末日巡逻队': '末日',
 '蓓优妮塔': '蓓优妮塔', '洛克人Zero': 'Zero', '最终幻想2': 'FF2', '最终幻想3': 'FF3', '数码恶魔传说': '数码恶魔', '枪弹辩驳': '枪弹', '中土世界：暗影魔多': '暗影魔多', '星球大战绝地': '绝地', '乐高哈利波特': '乐高', '地铁最后的曙光': '曙光', '勇者斗恶龙：英雄': 'DQ英雄', '挺进地牢': '地牢',
 '中国电影导演群像（代际篇）': '电影导演', '中国电视剧导演群像': '剧导演', '中国配音演员群像（影视动画篇）': '配音', '中国科幻与推理作家群像': '科幻推理', '中国体育名将群像（乒乓球与跳水）': '乒跳', '港澳台电影演员群像': '港台演员', '欧美导演群像（经典篇）': '欧美导演', '日本动画导演群像（作者篇）': '动画导演', '日本演员群像（日剧篇）': '日本演员', '韩国导演与编剧群像': '韩导演', '韩国电视剧演员群像': '韩剧演员', '中国戏曲名家群像（典藏篇）': '戏曲', '中国现当代文学作家群像': '文学',
}
ROWS = []
_seen = set()
for x in _raw:
    if len(x) != 9:
        raise ValueError(x)
    cat, work, name, orig, title, role, rarity, tagline, bio = x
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
    print('suffixed', len(suf), suf[:20])
    grc = Counter(_grp(x[8]) for x in ROWS)
    print('region', dict(grc), {k: round(v / len(ROWS) * 100, 1) for k, v in grc.items()}, 'ge25', sum(1 for v in grc.values() if v >= len(ROWS) / 4))
    print('cat x region', dict(Counter((x[0], _grp(x[8])) for x in ROWS)))
    print('cat counts', dict(Counter(x[0] for x in ROWS)))
    print('works used', len(set(x[1] for x in ROWS)), 'works not used', [k for k in W if k not in set(x[1] for x in ROWS)])
    inv = json.load(open(INV, encoding='utf-8'))
    aw = set(inv['allWorks']) | set(W322); wi = set(inv['workInfoKeys']) | set(W322)
    print('work key collisions', [(k, k in aw, k in wi) for k in W if k in aw or k in wi])
