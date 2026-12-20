# -*- coding: utf-8 -*-
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import m1, m1_ext, m5, m5_ext, m6a, m6b
from collections import Counter
INV = '/home/user/Doubao/chats/38460879645333506/work/v239/inventory.json'
_inv = json.load(open(INV, encoding='utf-8'))
OLD_NAMES = set(n.strip() for n in _inv['names']); OLD_WORKS = set(_inv['wiki']) | set(_inv['works'])
WORKS = dict(m1.WORKS)
assert len(WORKS) == 26

def cat_of(t):
    if t.startswith('漫画'): return 'manga'
    if t.startswith('动画'): return 'anime'
    if t.startswith('电影'): return 'film'
    if t.startswith('电视剧'): return 'tv'
    if t.startswith('游戏'): return 'game'
    if t.startswith('名人合集'): return 'celebrity'
    raise ValueError(t)

CATS = {w: cat_of(v['t']) for w, v in WORKS.items()}
# 既有作品归类（仅用于条目的 clsName 字段与统计）
EXIST_MANGA = ['鬼灭之刃','咒术回战','海贼王','火影忍者','名侦探柯南','间谍过家家','电锯人','葬送的芙莉莲','药屋少女的呢喃','银魂','全职猎人','我的英雄学院','JOJO的奇妙冒险','一拳超人','钢之炼金术师','龙珠','排球少年!!','蓝色监狱','文豪野犬','东京复仇者','物理魔法使马修','坂本日常','胆大党','迷宫饭','我推的孩子','孤独摇滚！','死神','进击的巨人']
EXIST_ANIME = ['莉可丽丝']
EXIST_GAME = ['赛马娘','王者荣耀','永劫无间','第五人格']
EXIST_CELEB = ['欧美电影名家','欧美音乐人','欧美文学名家','欧美科学先驱','欧美商业巨子','世界体坛名将','中国当代演员','中国当代音乐人','中国当代作家','中国当代科学家','港台影视名家','港台音乐与文学','日本动画与音乐人','日本名人','韩国影视名家','韩国偶像与音乐人','韩国体育与文学']
for w in EXIST_MANGA: CATS[w] = 'manga'
for w in EXIST_ANIME: CATS[w] = 'anime'
for w in EXIST_GAME: CATS[w] = 'game'
for w in EXIST_CELEB: CATS[w] = 'celebrity'

ROWS = []
def add(work, name, title, role, rarity, bio, region):
    ROWS.append((work, name, title, role, rarity, bio, region))

# 1) m1：26 部新作品的 114 条 + 既有日漫中未撞名的 61 条
for work, name, title, role, rarity, bio, region in m1.ITEMS:
    if work in WORKS:
        if len(bio) < 60: bio = bio + m1_ext.EXT[name]
        reg = WORKS[work]['r']
        add(work, name, title, role, rarity, bio, reg)
    elif name not in OLD_NAMES:
        w = '进击的巨人' if work == '进击的巨人 最终季' else work
        if len(bio) < 60: bio = bio + m1_ext.EXT[name]
        add(w, name, title, role, rarity, bio, '日本')
# 2) m5：既有国产游戏补 26 条（王者荣耀 6 + 永劫无间 9 + 第五人格 11）
KEEP_GAME = ('王者荣耀', '永劫无间', '第五人格')
for work, name, title, role, rarity, bio, _ in m5.ITEMS:
    if work not in KEEP_GAME: continue
    if len(bio) < 60: bio = bio + m5_ext.EXT[name]
    add(work, name, title, role, rarity, bio, '中国大陆')
# 3) 名人 110 条
for m in (m6a, m6b):
    for work, name, title, role, rarity, bio, region in m.ITEMS:
        add(work, name, title, role, rarity, bio, region)

# 过滤撞名、内部去重、长度校验
seen = set(); ITEMS = []
for r in ROWS:
    work, name = r[0], r[1]
    if name in OLD_NAMES or name in seen: continue
    assert work in CATS, work
    assert 60 <= len(r[5]) <= 120, (name, len(r[5]))
    seen.add(name); ITEMS.append(r)
assert len(set(x[5] for x in ITEMS)) == len(ITEMS), 'bio duplicate'

ITEMS_NORM = []
for _work, _nm, _title, _role, _rarity, _bio, _region in ITEMS:
    ITEMS_NORM.append((CATS[_work], _work, _nm, _title, _role, _title, _bio, _rarity, _region))

if __name__ == '__main__':
    cc = Counter(x[0] for x in ITEMS_NORM)
    print('entries', len(ITEMS_NORM), 'works', len(WORKS), 'new works', len(WORKS))
    print('cat', dict(cc))
    print('region_raw', dict(Counter(x[8] for x in ITEMS_NORM)))
    def grp(r):
        if r in ('中国香港','中国澳门','中国台湾'): return '港澳台'
        if r in ('中国大陆','日本','韩国'): return r
        return '欧美'
    grc = Counter(grp(x[8]) for x in ITEMS_NORM)
    print('region_groups', dict(grc), 'quarter>=', sum(1 for k,v in grc.items() if v >= len(ITEMS_NORM)/4), 'quarter', len(ITEMS_NORM)/4)
    print('rarity', dict(Counter(x[7] for x in ITEMS_NORM)))
    print('free existing dropped', len(ROWS)-len(ITEMS_NORM))
