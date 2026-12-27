# -*- coding: utf-8 -*-
"""v322 内容数据：六品类新增 + 新作品/名人合集档案。"""
import os, json, re, importlib.util
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
def _load(fn):
    spec = importlib.util.spec_from_file_location(fn[:-3], os.path.join(D, fn))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
W = _load('works_v322.py').WORKS
_raw = []
for fn in ('data_manga_anime_v322.py', 'data_film_tv_v322.py', 'data_game_v322.py', 'data_celeb_v322.py', 'data_celeb2_v322.py', 'data_celeb3_v322.py'):
    _raw.extend(_load(fn).ROWS)
WORKS = W
INV = '/home/user/Doubao/chats/38460879645333506/work/v321/inventory_v321.json'
OLD_NAMES = set(json.load(open(INV, encoding='utf-8'))['allNames'])
REGION = {k: v['r'] for k, v in W.items()}
SHORT = {
 '傀儡师左近': '傀儡师', '极速方程式': '极速', '北海道辣妹': '北海道', '橙色': '橙色', '干物妹': '干物妹',
 '铁胆火车侠': '火车侠', '忍者哈特利': '哈特利', '体操武士': '体操', '蓝猫龙骑团': '龙骑团', '超兽武装之仁者无敌': '超兽',
 '境界线上的地平线': '境界线', '鹡鸰女神': '鹡鸰', '巨人中学校': '巨人中学', '冥王': '冥王', '奥术': '奥术',
 '十三刺客': '十三刺客', '浪客剑心真人版': '剑心', '银魂真人版': '银魂', '王者天下真人版': '王者', '金福南杀人事件': '金福南',
 '大叔': '大叔', '火箭人': '火箭人', '黑衣人': '黑衣人', '谜一样的双眼': '双眼', '痛苦与荣耀': '痛苦',
 '旋风少女': '旋风', '青云志': '青云志', '古灵精探': '古灵', '读心神探': '读心', '终极三国': '终极三国',
 '麻醉风暴': '麻醉', '篮球火': '篮球火', '嗜血法医': '嗜血', '鬼入侵': '鬼入侵', '路西法': '路西法',
 '孤单又灿烂的神鬼怪': '鬼怪', '暴君的厨师': '暴君',
 '仙剑奇侠传7': '仙剑7', '纸片马里奥': '纸马', '瓦里奥制造': '瓦里奥', '血污：夜之仪式': '血污', '杰克与达斯特': '杰克',
 '恶名昭彰': '恶名', '皇家骑士团：重生': '皇骑', '巧克力与香子兰': '猫娘', '混沌头': '混沌头', '地铁离去': '地铁',
 '龙腾世纪起源': '龙腾', '生化奇兵无限': '生化奇兵', '黑手党': '黑手党', '新美妙世界': '美妙', '新樱花大战': '樱花',
 '中国电影演员群像（实力篇）': '电影演员', '中国电视剧演员群像（国民篇）': '剧演员', '中国独立音乐与民谣群像': '民谣', '中国篮坛名将群像': '篮坛',
 '中国田径与游泳名将群像': '田径游泳', '中国喜剧与小品名家群像': '喜剧', '中国网络文学作家群像': '网文', '中国建筑与设计名家群像': '建筑',
 '欧美电影演员群像（经典篇）': '欧美影人', '欧美摇滚与流行乐队群像': '欧美乐队', '欧美电视剧演员群像': '美剧演员', '欧美建筑师与设计师群像': '欧美建筑',
 '欧美体育名将群像（篮球与田径篇）': '欧美体育', '日本声优群像（实力篇）': '日本声优', '日本漫画家群像（经典篇）': '日本漫画', '韩国电影演员群像': '韩国影人',
 '韩国偶像与唱作人群像': '韩流',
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
    print('suffixed', len(suf))
    grc = Counter(_grp(x[8]) for x in ROWS)
    print('region', dict(grc), {k: round(v / len(ROWS) * 100, 1) for k, v in grc.items()}, 'ge25', sum(1 for v in grc.values() if v >= len(ROWS) / 4))
    print('cat x region', dict(Counter((x[0], _grp(x[8])) for x in ROWS)))
    print('cat counts', dict(Counter(x[0] for x in ROWS)))
    print('works used', len(set(x[1] for x in ROWS)), 'works not used', [k for k in W if k not in set(x[1] for x in ROWS)])
    inv = json.load(open(INV, encoding='utf-8'))
    aw = set(inv['allWorks']); wi = set(inv['workInfoKeys'])
    print('work key collisions', [(k, k in aw, k in wi) for k in W if k in aw or k in wi])
