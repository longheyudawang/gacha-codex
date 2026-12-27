# -*- coding: utf-8 -*-
"""v325 内容数据：六品类新增 + 新作品/名人合集档案。"""
import os, json, importlib.util
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
def _load(fn, base=D):
    spec = importlib.util.spec_from_file_location(fn[:-3] + '_' + str(abs(hash(base)) % 9999), os.path.join(base, fn))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
W = _load('works_v325.py').WORKS
W324 = _load('works_v324.py', os.path.join(D, '..', 'v324')).WORKS
C324 = _load('content_v324.py', os.path.join(D, '..', 'v324')).ROWS
_raw = []
for fn in ('data_manga_anime_v325.py', 'data_film_tv_v325.py', 'data_game_v325.py', 'data_celeb_v325.py'):
    _raw.extend(_load(fn).ROWS)
WORKS = W
INV = '/home/user/Doubao/chats/38460879645333506/work/v324/inventory_v324.json'
OLD_NAMES = set(json.load(open(INV, encoding='utf-8'))['allNames']) | set(x[2] for x in C324)
REGION = {k: v['r'] for k, v in W.items()}
SHORT = {
 '新选组异闻录': '新选', '金肉人': '金肉', '薄樱鬼': '薄樱', '东大特训班': '东大', '浪漫追星社': '追星', '少年犯之七人': '七人',
 '心里的声音': '心声', '300勇士': '300', '特种部队': '特种', '火云邪神': '火云', '壳中少女': '壳中', '战斗妖精雪风': '雪风',
 '数码暴龙': '数码', '银河骑士传': '骑士', '爆走兄弟': '爆走', '高智能方程式': '高智', '通灵王 2021': '通灵', '游戏王5D\'s': '5DS',
 '灵笼 火种': '火种', '疯狂约会美丽都': '美丽都', '机械心': '机械心', '丛林大反攻': '丛林', '至爱梵高': '梵高', '天狗': '天狗', '暴雪将至': '暴雪',
 '解救吾先生': '吾先生', '听说': '听说', '消失的情人节': '情人节', '比悲伤更悲伤的故事': '悲伤', '美国女孩': '美国女孩', '在车上': '车上', '釜山行2': '釜山行2',
 '悲情三角': '悲情', '方形': '方形', '拆弹部队': '拆弹', '壮志凌云2': '凌云', '太阳帝国': '太阳', '黑暗中的舞者': '舞者',
 '破浪': '破浪', '治愈者': '治愈', '宫心计2深宫计': '宫心', '降魔的': '降魔', '岁月风云': '岁云', '三叉戟': '三叉', '圆桌派': '圆桌',
 '奇葩说': '奇葩', '脱口秀大会': '脱口秀', '乐队的夏天': '乐队', '向往的生活': '向往', '我的婆婆怎么那么可爱': '婆婆', '用九柑仔店': '用九',
 '勇者斗恶龙 创世小玩家2': 'DQB2', '火焰纹章：engage': '火纹Engage', '审判之逝': '审判', '黑暗之魂2': '魂2', '铁拳7': '铁拳',
 '罪恶装备Xrd': 'GGXrd', '穿越火线手游': 'CFM', '轩辕剑叁': '轩叁', '轩辕剑外传天之痕': '天之痕', '剑侠情缘三': '剑三', '一人之下手游': '一人手游',
 '跑跑卡丁车手游': '跑跑', '我独自升级：崛起': '升级', '战神2': '战神2', '神秘海域3': '神海3', '开拓者：正义之怒': '正义之怒',
 '中国电影导演群像（第五代）': '五代导演', '中国男演员群像（中生代）': '男演', '中国女演员群像（中生代）': '女演',
 '中国男歌手群像（创作篇）': '男歌', '中国体育名将群像（乒乓球篇）': '乒乓', '中国体育名将群像（羽毛球篇）': '羽球',
 '中国科幻作家群像': '科幻', '中国设计师群像': '设计', '香港男演员群像': '港男', '日本运动员群像（足球篇）': '日足',
 '日本作家群像（推理篇）': '日推', '欧美运动员群像（篮球篇）': 'NBA', '欧美运动员群像（网球篇）': '网球',
 '欧美歌手群像（女声篇）': '女声', '欧美歌手群像（男声篇）': '男声', '欧美科学家群像（物理篇）': '物理',
 '韩国偶像团体群像': 'KPOP', '韩国运动员群像（足球篇）': '韩足',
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
    print('suffixed', len(suf), suf[:10])
    grc = Counter(_grp(x[8]) for x in ROWS)
    print('region', dict(grc), {k: round(v / len(ROWS) * 100, 1) for k, v in grc.items()}, 'ge25', sum(1 for v in grc.values() if v >= len(ROWS) / 4))
    print('cat x region', dict(Counter((x[0], _grp(x[8])) for x in ROWS)))
    used = set(x[1] for x in ROWS)
    print('works used', len(used), 'works not used', [k for k in W if k not in used])
    inv = json.load(open(INV, encoding='utf-8'))
    aw = set(inv['allWorks']) | set(W324); wi = set(inv['workInfoKeys']) | set(W324)
    print('work key collisions', [(k, k in aw, k in wi) for k in W if k in aw or k in wi])
