# -*- coding: utf-8 -*-
"""v312 内容数据：340 条六品类新增 + 64 个新作品/名人合集档案。"""
import os, json, re, importlib.util
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
def _load(fn):
    spec = importlib.util.spec_from_file_location(fn[:-3], os.path.join(D, fn))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
W = _load('works_v312.py').WORKS
_raw = []
for fn in ('data_manga_anime.py', 'data_film_tv.py', 'data_game.py', 'data_celeb.py'):
    _raw.extend(_load(fn).ROWS)
WORKS = W
INV = '/home/user/Doubao/chats/38460879645333506/work/v311/inventory.json'
OLD_NAMES = set(json.load(open(INV, encoding='utf-8'))['allNames'])
REGION = {k: v['r'] for k, v in W.items()}
REGION.update({'英雄联盟': '美国', '魔兽世界': '美国', '守望先锋': '美国', '赛博朋克2077': '美国', '第五人格': '中国大陆', '永劫无间': '中国大陆', '崩坏3': '中国大陆'})
SHORT = {
 'REAL': 'REAL', '足球风云': '足球风云', '鬼眼狂刀': '鬼眼狂刀', '新撰组异闻录': '新撰组',
 '机动战舰抚子号': '抚子号', '樱花任务': '樱花任务', '女高中生的虚度日常': '虚度日常', '心连·情结': '心连情结', '我立于百万生命之上': '百万生命',
 '极恶非道': '极恶非道', '铁道员': '铁道员', '天国与地狱': '天国地狱', '战国英豪': '战国英豪', '人证': '人证',
 '图雅的婚事': '图雅', '孔雀': '孔雀', '林家铺子': '林家铺子', '英雄儿女': '英雄儿女',
 '码头风云': '码头风云', '欲望号街车': '欲望号街车', '地下': '地下', '豹': '豹',
 '泰德·拉索': '泰德拉索', '星际迷航：下一代': '星际迷航TNG', '波士顿法律': '波士顿法律', '妙警贼探': '妙警贼探',
 '回家的诱惑': '回家的诱惑', '何以笙箫默': '何以笙箫默', '杉杉来了': '杉杉', '豪杰春香': '豪杰春香', '天国的阶梯': '天国阶梯',
 '破冰行动': '破冰行动', '精英律师': '精英律师',
 '真·三国无双': '真三国无双', '火焰纹章：封印之剑': '封印之剑', '火焰纹章：烈火之剑': '烈火之剑', '火焰纹章：圣魔之光石': '圣魔之光石',
 '火焰纹章：苍炎之轨迹': '苍炎之轨迹', '火焰纹章：晓之女神': '晓之女神',
 '宝可梦 太阳/月亮': '宝可梦日月', '宝可梦 欧米伽红宝石/阿尔法蓝宝石': '宝可梦ORAS', '宝可梦 金/银': '宝可梦金银',
 '马力欧派对': '马力欧派对', '星之卡比 镜之大迷宫': '镜之大迷宫', '塞尔达传说：梅祖拉的面具': '梅祖拉面具', '荒野兵器': '荒野兵器', '最终幻想5': 'FF5',
 '世界绘画名家群像': '绘画名家', '世界现代艺术名家群像': '现代艺术', '世界文学名家群像': '世界文学', '欧洲文学与思想名家群像': '欧洲文学',
 '世界音乐与配乐名家群像': '音乐名家', '世界戏剧名家群像': '戏剧名家',
 '中国学术与国学名家群像': '国学名家', '中国戏曲表演艺术家群像': '戏曲名家', '中国实业与科技企业家群像': '实业企业家',
 '中国当代体育名家群像': '体育名家', '中国游戏制作人群像': '游戏制作人',
 '日本漫画名家群像': '日本漫画家', '日本游戏制作人群像': '日本游戏人', '日本声优名家群像': '日本声优',
 '韩国电影人群像': '韩国电影人', '韩国围棋名家群像': '韩国围棋', '香港电影名家群像': '香港影人',
}
ROWS = []
for x in _raw:
    cat, work, name, orig, title, role, rarity, tagline, bio = x
    assert rarity in ('legendary', 'epic', 'mythic'), x
    assert work in REGION, work
    region = REGION[work]
    raw = name; nm = raw
    if nm in OLD_NAMES:
        suf = SHORT.get(work, work)
        nm = '%s（%s）' % (raw, suf); n = 2
        while nm in OLD_NAMES:
            nm = '%s（%s·%d）' % (raw, suf, n); n += 1
    ROWS.append((cat, work, nm, title, role, rarity, tagline, bio, region, raw, orig))
def _grp(r):
    if r in ('中国香港', '中国澳门', '中国台湾', '中国港澳台', '中国港台'): return '港澳台'
    if r in ('中国大陆', '日本', '韩国'): return r
    return '欧美及其他'
if __name__ == '__main__':
    print('total', len(ROWS), 'works', len(WORKS), 'cat', dict(Counter(x[0] for x in ROWS)))
    print('bios bad', [(x[2], len(x[7])) for x in ROWS if not 60 <= len(x[7]) <= 120])
    print('dup name', [k for k, v in Counter(x[2] for x in ROWS).items() if v > 1])
    print('dup bio', [k for k, v in Counter(x[7] for x in ROWS).items() if v > 1])
    print('suffixed', [(x[9], x[2]) for x in ROWS if x[9] != x[2]])
    grc = Counter(_grp(x[8]) for x in ROWS)
    print('region', dict(grc), {k: round(v / len(ROWS) * 100, 1) for k, v in grc.items()}, 'ge25', sum(1 for v in grc.values() if v >= len(ROWS) / 4))
    print('cat x region', Counter((x[0], _grp(x[8])) for x in ROWS))
    print('works used', len(set(x[1] for x in ROWS)), 'works not used', [k for k in W if k not in set(x[1] for x in ROWS)])
    # works key vs allWorks/workInfo
    inv = json.load(open(INV, encoding='utf-8'))
    aw = set(inv['allWorks']); wi = set(json.load(open('/home/user/Doubao/chats/38460879645333506/work/v311/wi_keys.json', encoding='utf-8')))
    print('work key collisions', [(k, k in aw, k in wi) for k in W if k in aw or k in wi])