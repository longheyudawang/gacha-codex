# -*- coding: utf-8 -*-
"""v328 内容数据：六品类新增条目 + 97 个新作品/名人合集档案。"""
import os, json, importlib.util
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
def _load(fn, base=D):
    spec = importlib.util.spec_from_file_location(fn[:-3] + '_' + str(abs(hash(base)) % 9999), os.path.join(base, fn))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
W = _load('works_v328.py').WORKS
_raw = []
for fn in ('data_manga_anime_v328.py', 'data_film_tv_v328.py', 'data_game_v328.py', 'data_celeb_v328.py'):
    _raw.extend(_load(fn).ROWS)
CATMAP = {'movie': 'film', 'celeb': 'celebrity'}
WORKS = W
INV = '/home/user/Doubao/chats/38460879645333506/work/v328/existing_now.json'
_inv = json.load(open(INV, encoding='utf-8'))
OLD_NAMES = set(_inv['names'])
ALL_W_OLD = set(_inv['allW']) | set(_inv['wi'])
REGION = {k: v['r'] for k, v in W.items()}
SHORT = {
 '怪物王子':'怪物','天才少爷':'天才','宇宙海贼哈洛克':'哈洛克','不吉波普不笑':'不吉波','战国妖狐':'妖狐','蓝宝石王子':'蓝宝','波族传奇':'波族',
 '黑锤':'黑锤','拉撒路':'拉撒路','佐佐木与宫野':'佐宫','到了30岁还是处男，似乎会变成魔法师':'30岁',
 '鬼太郎诞生':'鬼诞','朝花之誓':'朝花','镜花缘':'镜花','渔童':'渔童','人参娃娃':'人参','金色的海螺':'海螺',
 '草原英雄小姐妹':'小姐妹','鹬蚌相争':'鹬蚌','南郭先生':'南郭','小鲤鱼跳龙门':'鲤鱼','骄傲的将军':'将军','过猴山':'过猴山',
 '怪物史莱克2':'史莱克2','小黄人大眼萌':'小黄人','爱宠大机密':'爱宠','二分之一的魔法':'二分一','猫物语':'猫物语',
 '极限逃生':'极限逃生','看见恶魔':'看恶魔','蝙蝠':'蝙蝠','我能说':'我能说','外婆的家':'外婆家','非常主播':'主播',
 '丑女大翻身':'丑女','恋夏500天':'500天','你丫闭嘴':'你闭嘴','暴力街区':'13区','我的个神啊':'我的神','RRR':'RRR',
 '追随':'追随','梦之安魂曲':'安魂曲','被解放的姜戈':'姜戈','飞行家':'飞行家','亚历山大大帝':'亚历山大','三色：红':'三色红',
 '两生花':'两生花','钢琴教师':'钢教','舞台春秋':'舞台',
 '初代吸血鬼':'初代','千谎百计':'千谎','社区大学':'社区','超能英雄':'超英','我是僵尸':'僵尸','鬼庄园':'鬼庄园',
 '午夜弥撒':'弥撒','卢克·凯奇':'卢克','星际大战：残次品':'残次品','怒晴湘西':'怒晴','云南虫谷':'虫谷','昆仑神宫':'神宫','南海归墟':'归墟','日版花样男子':'花男',
 '宝可梦大师':'大师','宝可梦大集结':'大集结','宝可梦咖啡厅':'咖啡厅','宝可梦Sleep':'Sleep','Pokémon GO':'GO',
 '纸片马力欧':'纸马','超级马力欧兄弟惊奇':'惊奇','底特律变人':'底特律','行尸走肉游戏':'行尸','文明5':'文明5',
 '使命召唤手游':'CODM','汤姆猫':'汤姆猫','世界弹射物语':'弹射','暖暖环游世界':'暖暖','月下夜想曲':'月下','生化危机2':'生化2','梦幻模拟战手游':'梦战',
 '中国游泳名将群像':'游泳','中国举重名将群像':'举重','中国跳水名将群像':'跳水','中国短道速滑名将群像':'短道','中国羽毛球名将群像':'羽球',
 '中国影视男演员群像（中生代）':'男演员','中国影视女演员群像（中生代）':'女演员','中国电影导演群像（第六代）':'六代导',
 '华语流行音乐人群像':'华语乐','日本声优群像（经典篇）':'声优','日本实力派演员群像':'日演员','韩国编剧群像':'韩编剧',
 '韩国歌手群像':'韩歌手','欧美女歌手群像':'女歌手','欧美摇滚音乐人群像':'摇滚','欧美体育名人群像':'体育',
 '港台音乐人群像':'港台乐','港台女演员群像':'港台女','世界科学名家群像':'科学家','中国排球名将群像':'排球',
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
