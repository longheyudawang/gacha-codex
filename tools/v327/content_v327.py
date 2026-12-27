# -*- coding: utf-8 -*-
"""v327 内容数据：六品类新增 376 条 + 85 个新作品/名人合集档案。"""
import os, json, importlib.util
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
def _load(fn, base=D):
    spec = importlib.util.spec_from_file_location(fn[:-3] + '_' + str(abs(hash(base)) % 9999), os.path.join(base, fn))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
W = _load('works_v327.py').WORKS
_raw = []
for fn in ('data_manga_anime_v327.py', 'data_film_tv_v327.py', 'data_game_v327.py', 'data_celeb_v327.py'):
    _raw.extend(_load(fn).ROWS)
CATMAP = {'movie': 'film', 'celeb': 'celebrity'}
WORKS = W
INV = '/home/user/Doubao/chats/38460879645333506/work/v327/existing_now.json'
_inv = json.load(open(INV, encoding='utf-8'))
OLD_NAMES = set(_inv['names'])
ALL_W_OLD = set(_inv['allW']) | set(_inv['wi'])
REGION = {k: v['r'] for k, v in W.items()}
SHORT = {
 '龙珠GT':'龙珠GT','妖精的尾巴 百年任务':'百年任务','鬼灭之刃 刀匠村篇':'刀匠村','七大罪 启示录四骑士':'四骑士',
 '足球小将 初中篇':'初中篇','新网球王子':'新网王','风舞高中弓道部':'风舞','高卢英雄传':'高卢',
 '小马王':'小马王','钢铁巨人':'钢铁巨人','皮皮鲁和鲁西西':'皮皮鲁','阿凡提':'阿凡提','时光代理人2':'时光2',
 '刺客伍六七之记忆碎片':'记忆碎片','雾山五行之犀川幻紫林':'犀川','机魂末世录':'机魂','猫汤':'猫汤','美国老爸':'美国老爸',
 '大北方':'大北方','日常工作':'日常工作','亚特兰蒂斯：失落的帝国':'亚特兰蒂斯','不成问题的问题':'不成问题',
 '志愿军：雄兵出击':'志愿军','盗马贼':'盗马贼','小花':'小花','南征北战':'南征北战','彼岸花':'彼岸花',
 '女人步上楼梯时':'女人步上','情迷意乱':'情迷意乱','泥之河':'泥之河','天才枪手':'天才枪手','初恋这件小事':'初恋',
 '暹罗之恋':'暹罗之恋','潘神的迷宫':'潘神','爱情是狗娘':'狗娘','通天塔':'通天塔','小萝莉的猴神大叔':'猴神大叔',
 '鹿角男孩':'鹿角男孩','巴比伦柏林':'巴比伦','权力的堡垒':'堡垒','黑暗':'黑暗','羞耻':'羞耻','亚森·罗宾':'亚森',
 '火炬木小组':'火炬木','大侦探波罗':'波罗','路德':'路德','万能管家':'万能管家','我在故宫修文物':'修文物','四个春天':'四个春天',
 '海贼王热血航线':'热血航线','梦三国':'梦三国','小冰冰传奇':'小冰冰','万国觉醒':'万国','重返帝国':'重返帝国','曙光英雄':'曙光',
 '最终幻想 纷争':'纷争','英雄传说 闪之轨迹':'闪轨','伊苏6':'伊苏6','交响乐之雨':'交响雨','大图书馆的牧羊人':'牧羊人',
 '一拳超人正义执行':'一拳','寄生前夜2':'寄生前夜2','超级食肉男孩':'食肉男孩','重返德军总部':'德军总部','Control':'Control',
 '中国大陆夏季运动名将群像':'夏运','中国科学家群像（现代篇）':'科学家','中国实业企业家群像':'企业家',
 '中国大陆男演员群像（实力篇）':'男演员','中国大陆女演员群像（实力篇）':'女演员','中国网络文学名家群像':'网文',
 '中国综艺导演群像':'综艺','日本体育名将群像（现代篇）':'日体育','日本漫画大师群像':'日漫','日本音乐名家群像':'日音',
 '韩国电影名导群像':'韩影','韩国实力男演员群像':'韩男演','韩国综艺名主持群像':'韩综艺',
 '欧美经典电影导演群像':'欧美导','欧美电影男演员群像（经典篇）':'欧美男演','欧美女演员群像（经典篇）':'欧美女演',
 '港台电影名导群像':'港台导','香港经典男演员群像':'港男演',
}
ROWS = []
_seen = set()
for x in _raw:
    if len(x) != 9:
        raise ValueError(x)
    cat, work, name, orig, title, role, rarity, tagline, bio = x
    cat = CATMAP.get(cat, cat)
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
    print('rows', len(ROWS), 'works', len(WORKS))
    print('cat', dict(Counter(r[0] for r in ROWS)))
    print('region', dict(Counter(_grp(r[8]) for r in ROWS)))
    print('catxregion', dict(Counter((r[0], _grp(r[8])) for r in ROWS)))
    print('renamed', sum(1 for r in ROWS if r[2] != r[9]))
    dup_bio = [b for b, c in Counter(r[7] for r in ROWS).items() if c > 1]
    print('dup bio', len(dup_bio), 'dup names', len(set(r[2] for r in ROWS)) - len(ROWS))
