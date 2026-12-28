# -*- coding: utf-8 -*-
"""v331 内容数据：六品类新增 400 条 + 78 个新作品/名人合集档案。"""
import os, json, importlib.util
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
def _load(fn, base=D):
    spec = importlib.util.spec_from_file_location(fn[:-3] + '_' + str(abs(hash(base)) % 9999), os.path.join(base, fn))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
W = _load('works_v331.py').WORKS
_raw = []
for fn in ('data_manga_anime_v331.py', 'data_film_tv_v331.py', 'data_game_v331.py',
           'data_celeb_cn_v331.py', 'data_celeb_world_v331.py'):
    _raw.extend(_load(fn).ROWS)
CATMAP = {'movie': 'film', 'celeb': 'celebrity'}
WORKS = W
INV = '/home/user/Doubao/chats/38460879645333506/work/v331/existing_now.json'
_inv = json.load(open(INV, encoding='utf-8'))
OLD_NAMES = set(_inv['allNames'])
ALL_W_OLD = set(_inv['allWorks']) | set(_inv['workInfoKeys'])
REGION = {k: v['r'] for k, v in W.items()}
SHORT = {
 '19天':'19天','覆雨翻云':'覆雨翻云','边荒传说':'边荒','漫威丧尸':'丧尸','杀戮轮回':'杀戮轮回','冥王星':'冥王星','守望者前传':'守望前传','不义联盟':'不义',
 'BanG Dream 第一季':'BanG','攻壳机动队SAC':'攻壳SAC','机界战队全开者':'全开者','风语咒':'风语咒','青蛇劫起':'青蛇','新神榜杨戬':'新神榜','花园宝宝':'花园','希瑞':'希瑞',
 '松子被嫌弃的一生':'松子','南极物语':'南极','敦煌':'敦煌','八甲田山':'八甲田','高与低':'高与低','红胡子':'红胡子','砂之女':'砂之女','圣殇':'圣殇','莫比乌斯':'莫比乌斯','呼吸':'呼吸','雏菊':'雏菊','时间':'时间','兵临城下':'兵临城下','时时刻刻':'时时刻刻','圣鹿之死':'圣鹿','狗牙':'狗牙',
 '十八年后的终极告白':'终极告白','降魔的2.0':'降魔2','星空下的仁医':'仁医','隐形战队':'隐形战队','李算':'李算版','同伊':'同伊','大逃脱':'大逃脱','新西游记':'新西游','篤姬':'大河剧','镰仓殿的十三人':'镰仓殿','汉尼拔':'剧版','相对宇宙':'相对宇宙',
 '逆转裁判2':'逆转2','纸片马里奥：折纸国王':'纸片马里奥','塞尔达传说：大地的汽笛':'大地的汽笛','火焰之纹章：Engage':'火纹新章','零：濡鸦之巫女':'濡鸦之巫女','伊苏8：达娜的安魂曲':'伊苏8','英雄传说：空之轨迹FC':'空轨FC','伊苏：菲尔盖纳之誓约':'伊苏菲尔','伊苏起源':'伊苏起源','寒蝉奉':'寒蝉奉','使命召唤4':'COD4','三国杀移动版':'手杀',
 '中国影视导演群像':'导演群像','中国当代小说家群像':'作家群像','中国奥运跳水名将群像':'跳水群像','中国奥运游泳名将群像':'游泳群像','中国奥运举重名将群像':'举重群像','中国奥运射击名将群像':'射击群像','中国田径奥运名将群像':'田径群像','中国乒乓球奥运冠军群像':'乒乓群像','中国羽毛球奥运冠军群像':'羽球群像','中国现当代戏剧导演群像':'戏剧群像','中国现当代音乐人群像':'音乐群像',
 '中国台湾流行乐歌手群像':'台湾歌手群','中国香港电影导演群像':'港导群像','日本电影电视剧演员群像':'日剧演员群','韩国电影实力派演员群像':'韩影演员群',
 '欧美电影作者导演群像':'欧美导演群','欧美流行乐坛歌手群像':'欧美歌手群','欧美经典摇滚乐队群像':'摇滚群像','欧美文学经典作家群像':'文学群像','欧美科学史代表人物群像':'科学群像','欧美建筑师群像':'建筑群像','欧美好莱坞演员群像':'好莱坞群',
}
SHORT.update({k: v for k, v in {k: (''.join(ch for ch in k if ch.isalnum())[:4] or 'v331') for k in W}.items() if k not in SHORT})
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
        suf0 = SHORT.get(work, 'v331')
        cands = [suf0, suf0 + '版', suf0 + '组', suf0 + '卷', suf0 + '篇', suf0 + '档', suf0 + '集']
        nm = None
        for suf in cands:
            cand = '%s（%s）' % (name, suf)
            if cand not in OLD_NAMES and cand not in _seen:
                nm = cand; break
        if nm is None:
            n = 2
            suf = suf0
            while nm is None:
                cand = '%s（%s·%d）' % (name, suf, n)
                if cand not in OLD_NAMES and cand not in _seen: nm = cand
                n += 1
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