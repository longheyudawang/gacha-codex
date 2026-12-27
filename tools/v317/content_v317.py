# -*- coding: utf-8 -*-
"""v317 内容数据：六品类新增 + 新作品/名人合集档案。"""
import os, json, re, importlib.util
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
def _load(fn):
    spec = importlib.util.spec_from_file_location(fn[:-3], os.path.join(D, fn))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
D = os.path.dirname(os.path.abspath(__file__))
W = _load('works_v317.py').WORKS
_raw = []
for fn in ('data_manga_anime_v317.py', 'data_film_tv_v317.py', 'data_game_v317.py', 'data_celeb_v317.py'):
    _raw.extend(_load(fn).ROWS)
WORKS = W
INV = '/home/user/Doubao/chats/38460879645333506/work/v317/inventory_base.json'
OLD_NAMES = set(json.load(open(INV, encoding='utf-8'))['allNames'])
REGION = {k: v['r'] for k, v in W.items()}
SHORT = {
 # 漫画
 '龙之谜': '龙之谜', '爆音少女': '爆音少女', '蓝色巨星': '蓝色巨星', '命运强手': '命运强手', '再见，我的克拉默': '克拉默', '灌篮少年': '灌篮少年',
 # 动画
 '超能力女儿': '超能力女儿', '三颗星彩色冒险': '三颗星', '日常系的异能战斗': '日常系', '死神 千年血战篇': '千年血战',
 '电光超人古立特': '古立特', '工作细胞BLACK': 'BLACK', '我叫MT': '我叫MT', '喜羊羊与灰太狼之筐出未来': '筐出未来', '百妖谱·京师篇': '百妖谱', '熊出没·伴我熊芯': '伴我熊芯',
 # 电影
 '复仇者联盟3：无限战争': '复联3', '蜘蛛侠：英雄远征': '英雄远征', '雷神3：诸神黄昏': '雷神3', '金刚狼3：殊死一战': '金刚狼3', '星球大战前传3：西斯的复仇': '西斯的复仇',
 '侠盗一号': '侠盗一号', '指环王2：双塔奇兵': '双塔奇兵', '霍比特人3：五军之战': '五军之战', '哈利波特与阿兹卡班的囚徒': '阿兹卡班', '阿凡达2：水之道': '水之道',
 '黑客帝国3：矩阵革命': '矩阵革命', '夺命金': '夺命金', '无极': '无极', '过春天': '过春天', '风中有朵雨做的云': '风雨云', '气球': '气球', '帝一之国': '帝一之国',
 # 电视剧
 '流氓大亨': '流氓大亨', '天与地': '天与地', '雷霆扫毒': '雷霆扫毒', '义海豪情': '义海豪情', '八仙过海': '八仙过海', '胜利即是正义': '胜利即是正义',
 '逃跑可耻但有用': '逃跑可耻', '洛基2': '洛基2', '假如…？': '假如', '亲爱的，热爱的': '亲爱的热爱的', '走西口': '走西口', '大汉天子': '大汉天子',
 # 游戏
 '最终幻想VIII': 'FF8', '最终幻想IX': 'FF9', '最终幻想XII': 'FF12', '最终幻想XIII-2': 'FF13-2', '女神异闻录5 对决：幽灵先锋': 'P5S', '逆转裁判3': '逆转3',
 '逆转裁判4': '逆转4', '大逆转裁判2': '大逆转2', '生化危机6': '生化6', '生化危机：启示录2': '启示录2', '街头霸王4': '街霸4', '偶像大师 闪耀色彩': '闪耀色彩',
 '世界计划 缤纷舞台！': '世界计划', '梦幻新诛仙': '新诛仙', '奥特曼传奇英雄': '奥特曼', '阴阳师：百闻牌': '百闻牌', 'Dota 2': 'Dota2', '刺客信条：枭雄': '枭雄',
 '光环3': '光环3', '光环：无限': '光环无限', 'Brawl Stars': '荒野乱斗',
 # 名人合集
 '中国当代流行歌手群像': '流行歌手', '中国当代摇滚音乐人群像': '摇滚', '中国当代奥运冠军群像': '奥运冠军', '中国当代作家群像': '作家', '中国当代科学家群像': '科学家',
 '中国当代曲艺演员群像': '曲艺', '香港电影导演群像': '港导', '台湾流行歌手群像': '台湾歌手', '日本影视演员群像': '日演员', '韩国男演员群像': '韩男演员',
 '韩国综艺主持人群像': '韩主持', '欧美电影男演员群像': '欧美男演员', '欧美流行歌手群像': '欧美歌手', '欧美体育明星群像': '欧美体育', '欧美科学家群像': '欧美科学家',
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
    print('suffixed', len(suf), suf[:50])
    grc = Counter(_grp(x[8]) for x in ROWS)
    print('region', dict(grc), {k: round(v / len(ROWS) * 100, 1) for k, v in grc.items()}, 'ge25', sum(1 for v in grc.values() if v >= len(ROWS) / 4))
    print('cat x region', dict(Counter((x[0], _grp(x[8])) for x in ROWS)))
    print('works used', len(set(x[1] for x in ROWS)), 'works not used', [k for k in W if k not in set(x[1] for x in ROWS)])
    inv = json.load(open(INV, encoding='utf-8'))
    aw = set(inv['allWorks']); wi = set(inv['workInfoKeys'])
    print('work key collisions', [(k, k in aw, k in wi) for k in W if k in aw or k in wi])
    print('bio len dist', dict(Counter(len(x[7]) // 10 * 10 for x in ROWS)))
    print('cat x region x works', sum(1 for x in ROWS))
