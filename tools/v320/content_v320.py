# -*- coding: utf-8 -*-
"""v320 内容数据：六品类新增 + 新作品/名人合集档案。"""
import os, json, re, importlib.util
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
def _load(fn):
    spec = importlib.util.spec_from_file_location(fn[:-3], os.path.join(D, fn))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
W = _load('works_v320.py').WORKS
_raw = []
for fn in ('data_manga_anime_v320.py', 'data_film_tv_v320.py', 'data_game_v320.py', 'data_celeb_v320.py'):
    _raw.extend(_load(fn).ROWS)
WORKS = W
INV = '/home/user/Doubao/chats/38460879645333506/work/v319/inventory_v319.json'
OLD_NAMES = set(json.load(open(INV, encoding='utf-8'))['allNames'])
REGION = {k: v['r'] for k, v in W.items()}
SHORT = {
 # 漫画
 '山田君与7人魔女': '山田魔女', '今际之国的闯关者': '今际', '魔女守护者': '守护者',
 # 动画
 '天地无用': '天地', '天兵公园': '天兵', '杰森一家': '杰森', '仙履奇缘': '仙履', '战神金刚': '战神',
 '咕噜咕噜魔法阵': '咕噜', '达伊的大冒险': '达伊',
 # 电影
 'E.T.': '外星人', '荒岛余生': '荒岛', '第六感': '第六感', '小岛惊魂': '小岛', '伴我同行': '同行',
 '撞车': '撞车', '初恋50次': '初恋', '艋舺': '艋舺',
 # 电视剧
 '外科风云': '外科', '乔家的儿女': '乔家', '余罪': '余罪', '精绝古城': '精绝', '武媚娘传奇': '武媚娘',
 '毒枭（美剧）': '毒枭', '灵魂摆渡': '摆渡',
 # 游戏
 '尼尔：复制人': '复制人', '龙珠Z：卡卡罗特': '卡卡罗特', '鬼灭之刃：火神血风谭': '血风谭',
 '火影忍者：究极风暴': '究极风暴', '海贼王：时光旅诗': '时光旅诗', '初音未来：歌姬计划': '歌姬计划',
 '零：红蝶': '红蝶', '圣斗士星矢：斗士之魂': '斗士之魂', '北斗神拳：北斗无双': '北斗无双',
 '奥特曼：传奇英雄': '传奇英雄', '假面骑士：英雄寻忆': '英雄寻忆', '咒术回战：幻影夜行': '幻影夜行',
 '苍翼：混沌效应': '混沌效应',
 # 名人合集
 '中国电竞名将群像': '中电竞', '韩国电竞名将群像': '韩电竞', '中国足球名将群像': '国足', '中国篮球名将群像': '男篮',
 '中国搏击名将群像': '搏击', '世界拳击名将群像': '世界拳击', '世界斯诺克名将群像': '斯诺克',
 '中国香港斯诺克与摄影名家群像': '港斯摄', '国际象棋名家群像': '国象', '中国国际象棋名将群像': '中国国象',
 '日本声优名家群像（资深篇）': '日声优', '中国古典音乐名家群像': '古典乐', '中国舞蹈名家群像（当代篇）': '舞蹈',
 '日本平面设计名家群像': '日设计', '中国纪实摄影名家群像': '纪实', '中国台湾摄影名家群像': '台摄影',
 '日本摄影名家群像': '日摄影', '中国超模群像': '中模', '国际超模群像': '超模',
 '华语美食文化名家群像': '美食', '华语科普与经济学者群像': '科普经济',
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