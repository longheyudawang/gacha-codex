# -*- coding: utf-8 -*-
import os, json, importlib.util, re
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
ROOT = '/home/user/Doubao/chats/38460879645333506'
def _load(fn):
    spec = importlib.util.spec_from_file_location(fn[:-3], os.path.join(D, fn))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
W = _load('works_v344.py').WORKS
_raw = []
for fn in ('chunk1_v344.py','chunk2_v344.py','chunk3_v344.py','chunk4_v344.py','chunk5_v344.py','chunk6_v344.py','chunk7_v344.py','chunk8_v344.py'):
    for line in _load(fn).DATA.splitlines():
        line = line.strip()
        if not line: continue
        p = line.split('|')
        assert len(p) == 9, (fn, len(p), p[:3])
        _raw.append(tuple(p))
CATMAP = {'movie': 'film', 'celeb': 'celebrity'}
_old = json.load(open(ROOT + '/work/v344/existing_v344.json', encoding='utf-8'))
OLD_NAMES = set(_old['names'])
ALL_W_OLD = set(_old['works']) | set(_old['workInfoKeys'])
_html = open(ROOT + '/gacha-site/web/index.html', encoding='utf-8').read()
OLD_NAMES |= set(re.findall(r'"name":"([^"]+)"', _html)) | set(re.findall(r'"zh":"([^"]+)"', _html))
_wi = json.loads(re.search(r'<script id="workInfo" type="application/json">(.*?)</script>', _html, re.S).group(1))
ALL_W_OLD |= set(_wi.keys())
for k in ('from', 'work', 'zhFrom'):
    ALL_W_OLD |= set(re.findall(r'"%s":"([^"]+)"' % k, _html))
REGION = {k: v['r'] for k, v in W.items()}
EXIST_REGION = {
 'Fate/Grand Order':'日本','刀剑神域':'日本','葬送的芙莉莲':'日本','黄金神威':'日本','银魂':'日本','进击的巨人':'日本','鬼灭之刃':'日本',
 '咒术回战 0':'日本','女神异闻录3':'日本','女神异闻录4':'日本','女神异闻录5':'日本','塞尔达传说':'日本','宝可梦':'日本','尼尔：机械纪元':'日本',
 '怪物猎人':'日本','星之卡比':'日本','最终幻想':'日本','火焰之纹章风花雪月':'日本','只狼':'日本','艾尔登法环':'日本','赛马娘':'日本',
 '日本声优群像':'日本','Code Blue':'日本',
 '中国电竞名将群像':'中国大陆','天官赐福':'中国大陆','全职高手':'中国大陆','完美世界':'中国大陆','剑来':'中国大陆','原神':'中国大陆',
 '崩坏：星穹铁道':'中国大陆','绝区零':'中国大陆','鸣潮':'中国大陆','蔚蓝档案':'中国大陆','重返未来1999':'中国大陆','第五人格':'中国大陆',
 '阴阳师':'中国大陆','英雄联盟':'中国大陆','地下城与勇士':'中国大陆','黑神话：悟空':'中国大陆','王者荣耀':'中国大陆','活着':'中国大陆',
 '让子弹飞':'中国大陆','知否知否应是绿肥红瘦':'中国大陆','琅琊榜':'中国大陆','伪装者':'中国大陆','狂飙':'中国大陆','人世间':'中国大陆',
 '魔道祖师':'中国大陆',
 'X战警':'美国','钢铁侠':'美国','变形金刚':'美国','蜘蛛侠':'美国','海绵宝宝':'美国','泰坦尼克号':'美国','盗梦空间':'美国','星际穿越':'美国',
 '侠盗猎车手':'美国','刺客信条':'法国','博德之门3':'美国','巫师':'波兰','战神':'美国','赛博朋克2077':'波兰','荒野大镖客':'美国',
 '风云':'中国香港',
}
REGION.update(EXIST_REGION)
COLLIDE_KEYS = {'咒术回战 0'}
WORKS = {k: v for k, v in W.items() if k not in COLLIDE_KEYS}
SHORT = {
 'Dr.STONE':'石纪元','魔导少年':'妖尾','魔王学院的不适任者':'魔王学院','我的妹妹哪有这么可爱':'俺妹','风都侦探':'风都',
 '魔女之刃':'魔女刃','咒术回战 0':'咒术0','魔卡少女樱 透明牌篇':'透明牌','石黑龙传':'石黑龙','进击的巨人':'进击','鬼灭之刃':'鬼灭','X战警':'X战警','钢铁侠':'铁人',
 '变形金刚':'变形','蜘蛛侠':'蜘蛛','风云':'风云','天官赐福':'天官','魔道祖师':'魔道','全职高手':'全职',
 '鬼灭之刃无限列车篇':'无限列车','咒术回战 0':'咒术0','灌篮高手 THE FIRST SLAM DUNK':'灌篮剧场','紫罗兰永恒花园 外传':'紫罗兰外传',
 '魔法少女小圆 叛逆的物语':'小圆叛逆','葬送的芙莉莲':'芙莉莲','黄金神威':'黄金神威','银魂':'银魂','刀剑神域':'刀剑','DOTA：龙之血':'龙之血',
 '海绵宝宝':'海绵宝宝','完美世界':'完美','剑来':'剑来',
 '决战中途岛':'中途岛','电锯惊魂':'电锯','招魂':'招魂','午夜凶铃':'凶铃','恐怖游轮':'游轮','猩球崛起':'猩球','大侦探皮卡丘':'皮卡丘','达芬奇密码':'达芬奇',
 '泰坦尼克号':'泰坦尼克','盗梦空间':'盗梦','星际穿越':'星际','活着':'活着','让子弹飞':'子弹飞',
 'Code Blue':'CB','龙樱2':'龙樱2','流星之绊':'流星','Byplayers':'Byplayers','假面骑士极狐':'极狐','奥特曼泽塔':'泽塔','鱿鱼游戏第二季':'鱿鱼2',
 '知否知否应是绿肥红瘦':'知否','琅琊榜':'琅琊榜','伪装者':'伪装者','狂飙':'狂飙','人世间':'人世间',
 '森喜刚':'森喜刚','刺客信条幻景':'幻景','塞尔达传说御天之剑':'天剑','火焰之纹章engage':'Engage','少前2：追放':'少前2',
 '中国围棋名宿群像':'围棋名宿','华语配音演员群像':'配音演员','韩国偶像团体成员群像':'韩国偶像','欧美篮坛传奇群像':'篮坛传奇',
 '欧美足坛传奇群像':'足坛传奇','欧美网坛名宿群像':'网坛名宿','港台影视老戏骨群像':'港台戏骨','中国田径与格斗名将群像':'田径格斗',
}
ROWS = []; _seen = set()
for x in _raw:
    cat, work, name, orig, title, role, rarity, tagline, bio = x
    cat = CATMAP.get(cat, cat)
    assert rarity in ('legendary','epic','mythic'), (name, rarity)
    assert work in REGION, ('work?', work)
    assert 60 <= len(bio) <= 120, (name, len(bio), bio)
    region = REGION.get(work)
    assert region, ('no region', work)
    nm = name
    if nm in OLD_NAMES or nm in _seen:
        suf0 = SHORT.get(work, 'v344')
        cands = [suf0, suf0+'版', suf0+'组', suf0+'卷', suf0+'篇', suf0+'档', suf0+'集']
        nm = None
        for suf in cands:
            cand = '%s（%s）' % (name, suf)
            if cand not in OLD_NAMES and cand not in _seen:
                nm = cand; break
        if nm is None:
            n = 2
            while nm is None:
                cand = '%s（%s·%d）' % (name, suf0, n)
                if cand not in OLD_NAMES and cand not in _seen: nm = cand
                n += 1
    _seen.add(nm)
    ROWS.append((cat, work, nm, title, role, rarity, tagline, bio, region, name, orig))
def _grp(r):
    if r in ('中国香港','中国澳门','中国台湾','中国港澳台','中国港台'): return '港澳台'
    if r in ('中国大陆','日本','韩国'): return r
    return '欧美及其他'
if __name__ == '__main__':
    print('rows', len(ROWS), 'works_new', len(WORKS), 'works_all', len(W))
    print('cat', dict(Counter(r[0] for r in ROWS)))
    print('region', dict(Counter(_grp(r[8]) for r in ROWS)))
    print('catxregion', dict(Counter((r[0], _grp(r[8])) for r in ROWS)))
    print('renamed', sum(1 for r in ROWS if r[2] != r[9]))
    print('dup bio', [b for b,c in Counter(r[7] for r in ROWS).items() if c>1][:5])
    print('dup names', len(set(r[2] for r in ROWS)) - len(ROWS))
    print('collide works', [k for k in W if k in ALL_W_OLD or k in _wi])
    print('works new', len(WORKS), list(WORKS))
    print('unreferenced works', [k for k in W if k not in set(r[1] for r in ROWS)])
    bad = [(r[2], len(r[7])) for r in ROWS if not 60 <= len(r[7]) <= 120]
    print('bad bio len', bad)