# -*- coding: utf-8 -*-
"""v321 内容数据：六品类新增 + 新作品/名人合集档案。"""
import os, json, re, importlib.util
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
def _load(fn):
    spec = importlib.util.spec_from_file_location(fn[:-3], os.path.join(D, fn))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
W = _load('works_v321.py').WORKS
_raw = []
for fn in ('data_manga_anime_v321.py', 'data_film_tv_v321.py', 'data_game_v321.py', 'data_celeb_v321.py', 'data_celeb2_v321.py', 'data_celeb3_v321.py'):
    _raw.extend(_load(fn).ROWS)
WORKS = W
INV = '/home/user/Doubao/chats/38460879645333506/work/v320/inventory_v320.json'
OLD_NAMES = set(json.load(open(INV, encoding='utf-8'))['allNames'])
REGION = {k: v['r'] for k, v in W.items()}
SHORT = {
 '彼氏彼女的事情': '彼氏彼女', '学园爱丽丝': '爱丽丝', '完美小姐进化论': '完美小姐', '淘气小亲亲': '淘气', '橘子酱男孩': '橘子酱',
 '弦音': '弦音', '雀斑公主': '雀斑', '空中杀手': '空中', '创圣的大天使': '创圣', '英雄时代': '英雄', '布雷斯塔警长': '布雷斯塔',
 '火星鼠骑士': '火星鼠', '夜行神龙': '神龙', '慢活开始': '慢活', '神探加罗特': '加罗特',
 '盗火线': '盗火线', '珍珠港': '珍珠港', '铁拳男人': '铁拳', '百万美元宝贝': '百万宝贝', '阿波罗13号': '阿波罗13', '登月第一人': '登月',
 '蔑视': '蔑视', '嫌疑人X的献身': '嫌疑人X', '回魂夜': '回魂夜', '百变星君': '百变', '名侦探波洛': '波洛', '大侦探福尔摩斯': '福尔摩斯',
 '请讲普通话': '普通话', '幸福谷': '幸福谷', '人人都爱雷蒙德': '雷蒙德', '黄金女郎': '黄金女郎', '杰西卡琼斯': '杰西卡', '大群': '大群',
 '超女': '超女', '一起来看流星雨': '流星雨', '终极一班': '终极一班', '检察官内传': '检察官',
 '真三国无双': '无双', '战国无双': '战国无双', '无双大蛇': '大蛇', '无主之地': '无主', '昆特牌': '昆特牌', '卧龙：苍天陨落': '卧龙',
 '无限传说': '无限传说', '夜下降生': '夜降', '碧蓝幻想Versus': '碧蓝VS', '告别回忆': '告别回忆', '侦探歌剧少女福尔摩斯': '侦探歌剧',
 '影之刃': '影之刃', 'AI梦境档案': '梦境', '死亡爱丽丝': '死亡爱丽丝', '路易吉洋馆': '洋馆',
 '华语电影导演群像（名家篇）': '华语导演', '日本电影导演群像（大师篇）': '日导演', '韩国影视名家群像': '韩影视', '欧美电影导演群像（大师篇）': '欧美导演',
 '日本音乐人群像（配乐篇）': '日音乐', '韩国音乐人群像': '韩音乐', '网球名将群像': '网球', 'F1名将群像': 'F1', 'NBA名将群像': 'NBA',
 '世界足球名将群像': '足球', '科学名家群像': '科学', '世界文学名家群像（经典篇）': '世界文学', '中国现当代作家群像': '中国作家', '中国流行音乐人群像': '华语音乐', '中国企业家群像（实业篇）': '企业家', '中国体育名将群像（综合篇）': '体育', '中国曲艺与主持名家群像': '曲艺',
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
    print('suffixed', len(suf), suf[:40])
    grc = Counter(_grp(x[8]) for x in ROWS)
    print('region', dict(grc), {k: round(v / len(ROWS) * 100, 1) for k, v in grc.items()}, 'ge25', sum(1 for v in grc.values() if v >= len(ROWS) / 4))
    print('cat x region', dict(Counter((x[0], _grp(x[8])) for x in ROWS)))
    print('cat counts', dict(Counter(x[0] for x in ROWS)))
    print('works used', len(set(x[1] for x in ROWS)), 'works not used', [k for k in W if k not in set(x[1] for x in ROWS)])
    inv = json.load(open(INV, encoding='utf-8'))
    aw = set(inv['allWorks']); wi = set(inv['workInfoKeys'])
    print('work key collisions', [(k, k in aw, k in wi) for k in W if k in aw or k in wi])
    print('bio len dist', dict(Counter(len(x[7]) // 10 * 10 for x in ROWS)))