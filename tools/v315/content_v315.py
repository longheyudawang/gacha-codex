# -*- coding: utf-8 -*-
"""v315 内容数据：六品类新增 + 新作品/名人合集档案。"""
import os, json, re, importlib.util
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
def _load(fn):
    spec = importlib.util.spec_from_file_location(fn[:-3], os.path.join(D, fn))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
W = _load('works_v315.py').WORKS
_raw = []
for fn in ('data_manga_anime.py', 'data_film_tv.py', 'data_game.py', 'data_celeb_cn.py', 'data_celeb_world.py'):
    _raw.extend(_load(fn).ROWS)
WORKS = W
INV = '/home/user/Doubao/chats/38460879645333506/work/v315/inventory_final.json'
OLD_NAMES = set(json.load(open(INV, encoding='utf-8'))['allNames'])
REGION = {k: v['r'] for k, v in W.items()}
REGION.update({'全职高手': '中国大陆', '机动搜查队404': '日本'})
SHORT = {
 # 漫画
 '魔法少年贾修': '贾修', '最强弟子兼一': '兼一', '月刊少女野崎同学': '野崎同学', '沼泽怪物': '沼泽', '屠杀': '共生体', '金并': '金并篇',
 # 动画
 '恶魔人：哭泣之子': '恶魔人', '刀剑神域：序列之争': '序列之争', '刀语': '刀语', '全职高手': '全职高手', '山水情': '山水情', '牧笛': '牧笛',
 '怪物公司': '怪物公司', '守护者联盟': '守护者', '玩具总动员3': '玩具3', '波鲁鲁': '波鲁鲁',
 # 电影
 '老炮儿': '老炮儿', '致我们终将逝去的青春': '致青春', '失孤': '失孤', '同桌的你': '同桌的你', '北京遇上西雅图': '西雅图',
 '大话西游之月光宝盒': '月光宝盒', '大话西游之大圣娶亲': '大圣娶亲', '赌神2': '赌神2', '逃学威龙2': '逃学威龙2',
 '砂器': '砂器', '蒲田进行曲': '蒲田', '老千': '老千', '绿色奇迹': '绿色奇迹', '机械战警': '机械战警',
 # 电视剧
 '情深深雨蒙蒙': '情深深', '心术': '心术', '黑洞': '黑洞', '下一站幸福': '下一站', '机动搜查队404': 'MIU404', '鬼客': '鬼客',
 '夫妇的世界': '夫妇', '唐老鸭俱乐部': '唐老鸭', '我的小马驹': '小马驹', '少年泰坦出击': '泰坦出击',
 # 游戏
 '恶魔城X：月下夜想曲': '月下', '恶魔城：晓月圆舞曲': '晓月', '洛克人X4': 'X4', '洛克人ZERO': 'ZERO', '洛克人EXE2': 'EXE2',
 '赤痕：夜之仪式': '赤痕', '天使之翼2': '天使之翼2', '洛克人11': '洛克人11', '漫威复仇者': '复仇者', '中土世界：战争之影': '战争之影',
 '蝙蝠侠：阿卡姆之城': '阿卡姆之城', '蝙蝠侠：阿卡姆骑士': '阿卡姆骑士', '消逝的光芒2': '消光2',
 # 名人合集
 '中国当代散文名家群像': '散文', '中国当代诗人群像': '诗人', '中国当代科幻作家群像': '科幻作家', '中国当代推理作家群像': '推理作家',
 '中国网络文学大神群像': '网文', '中国当代建筑名家群像': '建筑', '中国当代钢琴家群像': '钢琴', '中国当代指挥家群像': '指挥',
 '中国航天工程总师群像': '航天总师', '中国当代平面设计名家群像': '平面设计', '中国当代短视频创作者群像': '短视频',
 '中国当代体育解说名家群像': '体育解说', '日本当代科幻与推理作家群像': '日推理', '日本当代动画导演群像': '日动画',
 '日本当代建筑设计名家群像': '日建筑', '日本当代棋士群像': '日棋士', '世界当代科幻作家群像': '科幻', '欧美当代推理作家群像': '推理',
 '世界当代建筑师群像': '建筑师', '世界当代指挥家群像': '指挥家', '世界当代钢琴家群像': '钢琴家', '世界当代企业家与投资家群像': '企业家',
 '世界当代网球与高尔夫名将群像': '网球', '港台当代平面与空间设计名家群像': '港台设计', '港台当代音乐创作与作词名家群像': '港台词曲',
 '港台当代体育名将群像': '港台体育', '韩国当代体育名将群像': '韩体育', '韩国当代棋坛与电竞名将群像': '韩棋电',
}
ROWS = []
for x in _raw:
    if len(x) != 9:
        raise ValueError(x)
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
    suf = [(x[9], x[2]) for x in ROWS if x[9] != x[2]]
    print('suffixed', len(suf), suf[:60])
    grc = Counter(_grp(x[8]) for x in ROWS)
    print('region', dict(grc), {k: round(v / len(ROWS) * 100, 1) for k, v in grc.items()}, 'ge25', sum(1 for v in grc.values() if v >= len(ROWS) / 4))
    print('cat x region', dict(Counter((x[0], _grp(x[8])) for x in ROWS)))
    print('works used', len(set(x[1] for x in ROWS)), 'works not used', [k for k in W if k not in set(x[1] for x in ROWS)])
    inv = json.load(open(INV, encoding='utf-8'))
    aw = set(inv['allWorks']); wi = set(inv['workInfoKeys'])
    print('work key collisions', [(k, k in aw, k in wi) for k in W if k in aw or k in wi])
    print('bio len dist', dict(Counter(len(x[7]) // 10 * 10 for x in ROWS)))