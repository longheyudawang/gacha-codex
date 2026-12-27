# -*- coding: utf-8 -*-
"""v318 内容数据：六品类新增 + 新作品/名人合集档案。"""
import os, json, re, importlib.util
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
def _load(fn):
    spec = importlib.util.spec_from_file_location(fn[:-3], os.path.join(D, fn))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
D = os.path.dirname(os.path.abspath(__file__))
W = _load('works_v318.py').WORKS
_raw = []
for fn in ('data_manga_anime_v318.py', 'data_film_tv_v318.py', 'data_game_v318.py', 'data_celeb_v318.py'):
    _raw.extend(_load(fn).ROWS)
WORKS = W
INV = '/home/user/Doubao/chats/38460879645333506/work/v318/inventory_base.json'
OLD_NAMES = set(json.load(open(INV, encoding='utf-8'))['allNames'])
REGION = {k: v['r'] for k, v in W.items()}
SHORT = {
 # 漫画
 '咲-Saki': '咲', '竹剑少女': '竹剑', '萌菌物语': '萌菌', '映像研': '映像研', '内衣教父': '内衣教父', '游戏王GX': 'GX',
 # 动画
 '数码宝贝大冒险': '数码', '心欲呼喊': '心呼', '革命机': '革命机', '高达SEED': 'SEED', '一休和尚': '和尚', '回忆中的玛妮': '回忆篇',
 '西游记动画版': '动画西游', '葫芦小金刚': '葫芦', '天上掉下个猪八戒': '八戒', '神笔马良': '神笔',
 # 电影
 '007': '007', '疯狂的麦克斯': '麦克斯', '宿醉': '宿醉', '极速车王': '极速车王', '铁甲钢拳': '铁甲钢拳', '弱点': '弱点',
 '误杀瞒天记': '误杀', '巴霍巴利王': '巴霍巴利', '龙争虎斗': '龙争虎斗', '家有喜事': '家有喜事', '叶问3': '叶问3', '叶问4': '叶问4',
 '男儿当自强': '黄飞鸿2', '怒火': '怒火', '十二生肖': '十二生肖', '英伦对决': '英伦对决',
 # 电视剧
 '海贼王真人版': '真人海贼', '空中急诊英雄': 'CODEBLUE', '新选组': '新选组', '风林火山': '风林火山', '麒麟来了': '麒麟',
 '为了N': '为了N', '致命女人': '致命女人', '良善之地': '良善之地', '反恐24小时': '24', '神医喜来乐': '喜来乐',
 # 游戏
 '对马岛之鬼': '对马岛', '血源诅咒': '血源', '神秘海域：盗贼传奇合辑': '神海合集', '杀手3': '杀手3', '怒之铁拳4': '怒铁4',
 '全面战争：战锤3': '战锤3', '灵魂能力6': 'SC6', '碧蓝幻想：Relink': 'GBFR', '偶像梦幻祭2': '偶像梦幻祭', '歌之王子殿下': '歌王子',
 '生化危机2重制版': 'RE2', '生化危机3重制版': 'RE3', '猎天使魔女2': '魔女2', '最后生还者第一部': '美末1', '索尼克未知边境': '索尼克',
 '古墓丽影：暗影': '暗影', '命令与征服': 'C&C',
 # 名人合集
 '中国内地女演员群像': '女演员', '中国内地男演员群像': '男演员', '中国内地导演群像': '导演', '中国体育名人群像': '体育',
 '中国科技与制造企业家群像': '企业家', '中国近现代科学家群像': '科学家', '中国历史文化名人群像': '历史名人', '中国内地综艺主持人群像': '主持人',
 '中国香港男演员群像': '港男演员', '中国台湾音乐人群像': '台湾音乐人', '日本殿堂级漫画家群像': '日漫画家', '日本作曲家与歌手群像': '日音乐人',
 '日本体育名人群像': '日体育', '韩国女演员群像': '韩女演员', '韩国导演群像': '韩导', '欧美导演群像': '欧美导演', '好莱坞女演员群像': '好莱坞女演员',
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
