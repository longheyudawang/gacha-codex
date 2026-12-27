# -*- coding: utf-8 -*-
"""v316 内容数据：六品类新增 + 新作品/名人合集档案。"""
import os, json, re, importlib.util
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
def _load(fn):
    spec = importlib.util.spec_from_file_location(fn[:-3], os.path.join(D, fn))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
D = os.path.dirname(os.path.abspath(__file__))
W = _load('works_v316.py').WORKS
_raw = []
for fn in ('data_manga_anime_v316.py', 'data_film_tv_v316.py', 'data_game_v316.py', 'data_celeb_v316.py'):
    _raw.extend(_load(fn).ROWS)
WORKS = W
INV = '/home/user/Doubao/chats/38460879645333506/work/v316/inventory_base.json'
OLD_NAMES = set(json.load(open(INV, encoding='utf-8'))['allNames'])
REGION = {k: v['r'] for k, v in W.items()}
SHORT = {
 # 漫画
 '飙马野郎': '飙马野郎', 'JOJOLands': 'JOJOLands', '机动战士高达 THE ORIGIN': 'THE ORIGIN', 'TRIGUN': 'TRIGUN',
 '圣斗士星矢 NEXT DIMENSION 冥王神话': 'ND冥王神话', '黑豹列传': '黑豹列传',
 # 动画
 '卫宫家今天的饭': '今天的饭', '君主埃尔梅罗二世事件簿': '埃尔梅罗二世', 'Fate/Extra Last Encore': 'Last Encore',
 '流汗吧！健身少女': '健身少女', '十二大战': '十二大战', '伤物语': '伤物语', '白蛇缘起': '白蛇缘起',
 '美少女战士Crystal': 'Crystal', '乐园追放': '乐园追放', '今天开始做魔王': '魔王',
 # 电影
 '罗曼蒂克消亡史': '罗曼蒂克', '十七岁的单车': '十七岁', '浮城谜事': '浮城', '春风沉醉的夜晚': '春风沉醉',
 '一个勺子': '一个勺子', '不见不散': '不见不散', '没完没了': '没完没了', '蝙蝠侠：侠影之谜': '侠影之谜',
 '美国队长：复仇者先锋': '复仇者先锋', '超人：钢铁之躯': '钢铁之躯', '沙丘：第二部': '沙丘2', '007：无暇赴死': '无暇赴死',
 '蜘蛛侠：英雄无归': '英雄无归', '指环王：王者无敌': '王者无敌', '星球大战：原力觉醒': '原力觉醒', '黑客帝国2：重装上阵': '重装上阵',
 # 电视剧
 '爱情公寓2': '爱情公寓2', '失恋33天': '失恋33天', '芝麻胡同': '芝麻胡同', '坂上之云': '坂上之云', '新选组！': '新选组',
 '威尔与格蕾丝': '威尔与格蕾丝', '惊奇女士': '惊奇女士', '秘密入侵': '秘密入侵', 'X战警97': 'X战警97',
 # 游戏
 '最终幻想：零式': '零式', '弹丸论破V3': 'V3', '女神异闻录5 魅影攻手': 'P5S', '赛马娘Pretty Derby': '赛马娘',
 '超级马里奥银河': '银河', '初音未来 Project DIVA': 'DIVA', '战国BASARA': 'BASARA', '刀剑神域：彼岸游境': '彼岸游境',
 '逆转裁判5': '逆转5', '生化危机5': '生化5', '永恒之柱2': '亡焰', '瘟疫传说': '瘟疫传说', '星球大战 绝地：陨落的武士团': '陨落的武士团',
 '声名狼藉：次子': '次子', '刺客信条：叛变': '叛变',
 # 名人合集
 '中国当代体操名将群像': '体操', '中国当代跳水名将群像': '跳水', '中国当代乒乓名将群像': '乒乓', '中国当代书法家群像': '书法',
 '中国当代画家群像': '画家', '中国当代戏曲名家群像': '戏曲', '中国当代配音演员群像': '配音', '中国当代主持人群像': '主持人',
 '中国当代舞蹈家群像': '舞蹈', '中国当代数学家群像': '数学家', '港台电影演员群像': '港台影人', '台湾流行音乐制作人群像': '台湾音乐',
 '香港乐坛词曲名家群像': '港乐词曲', '日本当代声优群像': '日声优', '日本当代音乐人群像': '日音乐人', '韩国影视演员名家群像': '韩影人',
 '韩国流行乐群像': '韩流行乐', '好莱坞配乐大师群像': '配乐', '欧美摇滚乐队群像': '摇滚', '欧美当代女演员群像': '女演员',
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