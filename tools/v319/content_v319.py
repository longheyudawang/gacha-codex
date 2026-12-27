# -*- coding: utf-8 -*-
"""v319 内容数据：六品类新增 + 新作品/名人合集档案。"""
import os, json, re, importlib.util
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
def _load(fn):
    spec = importlib.util.spec_from_file_location(fn[:-3], os.path.join(D, fn))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
W = _load('works_v319.py').WORKS
EXTRA = _load('extras_v319.py').EXTRA
_raw = []
for fn in ('data_manga_anime_v319.py', 'data_film_tv_v319.py', 'data_game_v319.py', 'data_celeb_v319.py'):
    _raw.extend(_load(fn).ROWS)
WORKS = W
INV = '/home/user/Doubao/chats/38460879645333506/work/v319/inventory_base.json'
OLD_NAMES = set(json.load(open(INV, encoding='utf-8'))['allNames'])
REGION = {k: v['r'] for k, v in W.items()}
SHORT = {
 # 漫画
 '阿宅的恋爱太难': '宅恋', '和歌子酒': '和歌子酒', '妙厨老爹': '妙厨', '登山少女': '登山', '庙不可言': '庙不可言', 'To Love': 'ToLove',
 # 动画
 '阿童木': '手冢', '海王子': '海王子', '小飞龙': '小飞龙', '装甲骑兵': '装甲骑兵', '面包超人': '面包超人', '伯爵千金': '伯爵千金',
 '兽王星': '兽王星', '遥远时空中': '遥空', '安琪莉可': '安琪莉可', '金色琴弦': '金色琴弦',
 # 电影
 '人在囧途': '人在囧途', '泰囧': '泰囧', '港囧': '港囧', '只有芸知道': '芸知道', '忠犬八公': '美版', '闪光少女': '闪光少女',
 '青春派': '青春派', '后来的我们': '后来的我们', '建国大业': '建国大业', '辛亥革命': '辛亥革命', '死亡游戏': '死亡游戏',
 '唐山大兄': '唐山大兄', '尖峰时刻': '尖峰时刻', '龙马精神': '龙马精神', '建党伟业': '建党伟业', '功夫瑜伽': '功夫瑜伽',
 # 电视剧
 '憨豆先生': '憨豆', '福尔摩斯历险记': '历险记', '马普尔小姐': '马普尔', '真爱如血': '真爱如血', '格林': '格林',
 '童话镇': '童话镇', '卡特特工': '卡特特工', '超级少女': '超女', '王子变青蛙': '王子变青蛙', '放羊的星星': '放羊',
 # 游戏
 '虐杀原形': '虐杀', '黑道圣徒': '黑道圣徒', '孤岛危机': '孤岛危机', '战地': '战地', '泰坦陨落': '泰坦', '绝地求生': 'PUBG',
 'QQ炫舞': '炫舞', '魔力宝贝': '魔力', '问道': '问道', '英雄传说': '英雄传说', '世界树迷宫': '世界树', '苍蓝雷霆': '苍蓝雷霆',
 '赤痕': '赤痕', '黑相集': '黑相集', '麻布仔大冒险': '手工世界', 'GT赛车': 'GT赛车', '宝可梦：朱紫': '朱紫',
 # 名人合集
 '中国内地实力派女演员群像': '实力女演员', '中国内地青年女演员群像': '青年女演员', '中国内地实力派男演员群像': '实力男演员',
 '中国内地青年男演员群像': '青年男演员', '中国内地流行音乐人群像': '流行音乐人', '中国当代文学名家群像': '文学名家',
 '中国夏奥冠军群像': '夏奥冠军', '中国戏曲曲艺名家群像': '戏曲曲艺', '中国香港女演员群像': '港女演员',
 '中国台湾导演群像': '台导演', '日本经典女演员群像': '日女演员', '日本经典男演员群像': '日男演员',
 '日本文学与漫画名家群像': '日文漫名家', '韩国忠武路男演员群像': '韩男演员', '韩国偶像歌手群像': '韩偶像歌手',
 '好莱坞男演员群像': '好莱坞男演员', '欧美音乐文学名家群像': '欧美音文名家',
}
ROWS = []
_seen = set()
for x in _raw:
    if len(x) != 9:
        raise ValueError(x)
    cat, work, name, orig, title, role, rarity, tagline, bio = x
    assert rarity in ('legendary', 'epic', 'mythic'), x
    assert work in REGION, work
    raw = name; nm = raw
    if len(bio) < 60:
        ex = EXTRA.get(work + '|' + name)
        if ex:
            bio = bio + ex
    assert 60 <= len(bio) <= 120, (name, len(bio))
    region = REGION[work]
    raw = name; nm = raw
    if nm in OLD_NAMES or nm in _seen:
        suf = SHORT.get(work, work)
        nm = '%s（%s）' % (raw, suf); n = 2
        while nm in OLD_NAMES or nm in _seen:
            nm = '%s（%s·%d）' % (raw, suf, n); n += 1
    _seen.add(nm)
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
    suf = [(x[9], x[2]) for x in ROWS if x[9] != x[2]]
    print('suffixed', len(suf), suf[:40])
    grc = Counter(_grp(x[8]) for x in ROWS)
    print('region', dict(grc), {k: round(v / len(ROWS) * 100, 1) for k, v in grc.items()}, 'ge25', sum(1 for v in grc.values() if v >= len(ROWS) / 4))
    print('cat x region', dict(Counter((x[0], _grp(x[8])) for x in ROWS)))
    print('works used', len(set(x[1] for x in ROWS)), 'works not used', [k for k in W if k not in set(x[1] for x in ROWS)])
    inv = json.load(open(INV, encoding='utf-8'))
    aw = set(inv['allWorks']); wi = set(inv['workInfoKeys'])
    print('work key collisions', [(k, k in aw, k in wi) for k in W if k in aw or k in wi])
    print('bio len dist', dict(Counter(len(x[7]) // 10 * 10 for x in ROWS)))