# -*- coding: utf-8 -*-
import os, json, importlib.util, re
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
ROOT = '/home/user/Doubao/chats/38460879645333506'
def _load(fn):
    spec = importlib.util.spec_from_file_location(fn[:-3], os.path.join(D, fn))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
W = _load('works_v340.py').WORKS
WORKS = W
_raw = []
for fn in ('chunk1_v340.py','chunk2_v340.py','chunk3_v340.py','chunk4_v340.py','chunk5_v340.py','chunk6_v340.py','chunk7_v340.py'):
    for line in _load(fn).DATA.splitlines():
        line = line.strip()
        if not line: continue
        p = line.split('|')
        assert len(p) == 9, (fn, len(p), p[:3])
        _raw.append(tuple(p))
CATMAP = {'movie': 'film', 'celeb': 'celebrity'}
_old = json.load(open(ROOT + '/work/v340/existing_v340.json', encoding='utf-8'))
OLD_NAMES = set(_old['names'])
ALL_W_OLD = set(_old['works']) | set(_old['workInfoKeys'])
_html = open(ROOT + '/gacha-site/web/index.html', encoding='utf-8').read()
OLD_NAMES |= set(re.findall(r'"name":"([^"]+)"', _html)) | set(re.findall(r'"zh":"([^"]+)"', _html))
_wi = json.loads(re.search(r'<script id="workInfo" type="application/json">(.*?)</script>', _html, re.S).group(1))
ALL_W_OLD |= set(_wi.keys())
for k in ('from', 'work', 'zhFrom'):
    ALL_W_OLD |= set(re.findall(r'"%s":"([^"]+)"' % k, _html))
REGION = {k: v['r'] for k, v in W.items()}
SHORT = {
 '小书痴的下克上':'小书痴','小樱牌':'小樱牌','魔法骑士雷阿斯':'雷阿斯','长门有希酱的消失':'长门','塔希里亚故事集':'塔希里亚','不是人':'不是人',
 '舰队收藏':'舰娘','谭雅战记':'谭雅','圣诞之吻':'圣诞','尼尔斯骑鹅旅行记':'骑鹅','那年那兔':'那兔','新神榜哪吒重生':'哪吒重生',
 '蝙蝠侠动画':'动画','X战警动画':'X战警','希瑞与非凡公主':'非凡公主','食梦者真人':'食梦者','浪矢杂货店':'浪矢','狗十三':'狗十三',
 '一声叹息':'一声叹息','后会无期':'后会无期','Lady Bird':'LadyBird','血色浪漫':'血色','棋魂真人版':'棋魂剧','仙剑奇侠传一':'仙剑一',
 '逃避可耻':'逃避','继承':'继承','了不起的麦瑟尔夫人':'麦瑟尔','指环王力量之戒':'力量之戒','原来是美男':'美男','梦幻情侣':'梦幻',
 '塞尔达传说王国之泪':'王国之泪','大乱斗':'大乱斗','火焰之纹章风花雪月':'风花雪月','星之卡比新星同盟':'新星同盟','超级马里奥银河2':'银河2',
 '天涯明月刀手游':'天刀手游','天下3':'天下3','乱斗西游':'乱斗','侠盗猎车手圣安地列斯':'圣安地列斯','刺客信条奥德赛':'奥德赛',
 '古墓丽影崛起':'崛起','使命召唤现代战争':'现代战争','使命召唤黑色行动':'黑色行动','使徒行者3':'使徒3',
 '中国影视与舞台名家群像':'影视舞台','中国文学学术与体育名家群像':'文学体育','港台影人与音乐名家群像':'港台',
 '日本文学与影视名家群像':'日文影视','韩国影人与音乐名家群像':'韩影音','欧美学与思想名家群像':'欧美思想','欧美音乐与银幕名家群像':'欧美音影',
}
ROWS = []; _seen = set()
for x in _raw:
    cat, work, name, orig, title, role, rarity, tagline, bio = x
    cat = CATMAP.get(cat, cat)
    assert rarity in ('legendary','epic','mythic'), (name, rarity)
    assert work in REGION, ('work?', work)
    assert 60 <= len(bio) <= 120, (name, len(bio), bio)
    region = REGION[work]
    nm = name
    if nm in OLD_NAMES or nm in _seen:
        suf0 = SHORT.get(work, 'v340')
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
    print('rows', len(ROWS), 'works', len(W))
    print('cat', dict(Counter(r[0] for r in ROWS)))
    print('region', dict(Counter(_grp(r[8]) for r in ROWS)))
    print('catxregion', dict(Counter((r[0], _grp(r[8])) for r in ROWS)))
    print('renamed', sum(1 for r in ROWS if r[2] != r[9]), [r[2] for r in ROWS if r[2] != r[9]])
    print('dup bio', [b for b,c in Counter(r[7] for r in ROWS).items() if c>1][:5])
    print('dup names', len(set(r[2] for r in ROWS)) - len(ROWS))
    print('collide works', [k for k in W if k in ALL_W_OLD])
    print('unreferenced works', [k for k in W if k not in set(r[1] for r in ROWS)])
    print('bad refs', [r[1] for r in ROWS if r[1] not in W])
    bad = [(r[2], len(r[7])) for r in ROWS if not 60 <= len(r[7]) <= 120]
    print('bad bio len', bad)
    dupb = [b for b,c in Counter(r[7] for r in ROWS).items() if c>1]
    print('dup bios', len(dupb), dupb[:2])
