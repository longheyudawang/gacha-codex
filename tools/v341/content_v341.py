# -*- coding: utf-8 -*-
import os, json, importlib.util, re
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
ROOT = '/home/user/Doubao/chats/38460879645333506'
def _load(fn):
    spec = importlib.util.spec_from_file_location(fn[:-3], os.path.join(D, fn))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
W = _load('works_v341.py').WORKS
WORKS = W
_raw = []
for fn in ('chunk1_v341.py','chunk2_v341.py','chunk3_v341.py','chunk4_v341.py','chunk5_v341.py','chunk6_v341.py','chunk7_v341.py'):
    for line in _load(fn).DATA.splitlines():
        line = line.strip()
        if not line: continue
        p = line.split('|')
        assert len(p) == 9, (fn, len(p), p[:3])
        _raw.append(tuple(p))
CATMAP = {'movie': 'film', 'celeb': 'celebrity'}
_old = json.load(open(ROOT + '/work/v341/existing_v341.json', encoding='utf-8'))
OLD_NAMES = set(_old['names'])
ALL_W_OLD = set(_old['works']) | set(_old['workInfoKeys'])
_html = open(ROOT + '/gacha-site/web/index.html', encoding='utf-8').read()
OLD_NAMES |= set(re.findall(r'"name":"([^"]+)"', _html)) | set(re.findall(r'"zh":"([^"]+)"', _html))
_wi = json.loads(re.search(r'<script id="workInfo" type="application/json">(.*?)</script>', _html, re.S).group(1))
ALL_W_OLD |= set(_wi.keys())
for k in ('from', 'work', 'zhFrom'):
    ALL_W_OLD |= set(re.findall(r'"%s":"([^"]+)"' % k, _html))
REGION = {k: v['r'] for k, v in W.items()}
COLLIDE_KEYS = {'四叠半神话大系', '知否知否应是绿肥红瘦', '香蜜沉沉烬如霜', '三生三世十里桃花', '血污：夜之仪式'}
WORKS = {k: v for k, v in W.items() if k not in COLLIDE_KEYS}
SHORT = {
 '欢迎来到实力至上主义教室':'实力至上','转生史莱姆':'史莱姆','Re从零开始':'Re零','盾之勇者':'盾勇','莽荒纪':'莽荒纪','极恶王':'极恶王',
 '赛博朋克边缘行者':'边缘行者','四叠半神话大系':'四叠半','元气囡仔':'元气','吊带袜天使':'吊带袜','NOIR':'NOIR','逆境无赖开司':'开司',
 '乱步奇谭':'乱步','钢琴之森':'钢琴之森','魔法少女育成计划':'魔育','血钻':'血钻','卢旺达饭店':'卢旺达','独行杀手':'独行杀手',
 '新桥恋人':'新桥','戏梦巴黎':'戏梦','绝美之城':'绝美之城','知否知否应是绿肥红瘦':'知否','香蜜沉沉烬如霜':'香蜜','三生三世十里桃花':'三生',
 '巨轮':'巨轮','萧十一郎':'萧十一郎','我的兄弟叫顺溜':'顺溜','永不磨灭的番号':'番号','黑狐':'黑狐','告密者':'告密者','新结婚时代':'新结婚',
 '恶魔城月下夜想曲':'月下','血污：夜之仪式':'血污','塞尔达传说时之笛':'时之笛','最终幻想7重制':'FF7重制','侍魂晓':'侍魂晓','辐射3':'辐射3',
 '龙腾世纪审判':'龙腾审判','上古卷轴4湮灭':'上古4','地平线零之曙光':'地平线','刺客信条英灵殿':'英灵殿','中土世界暗影魔多':'中土世界',
 '忍者必须死3':'忍3','镇魂街天生为王':'镇魂街','镖人手游':'镖人手游','奥比岛':'奥比岛','中国影视表演名家群像':'影视表演',
 '中国音乐与舞台名家群像':'音乐舞台','港台影视与乐坛名家群像':'港台影乐','日本影人与文坛名家群像':'日本影文','韩国歌谣与银幕名家群像':'韩国歌影',
 '欧美银幕与舞台名家群像':'欧美银幕','欧美文学与科学名家群像':'欧美文科',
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
        suf0 = SHORT.get(work, 'v341')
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
    print('renamed', sum(1 for r in ROWS if r[2] != r[9]), [r[2] for r in ROWS if r[2] != r[9]])
    print('dup bio', [b for b,c in Counter(r[7] for r in ROWS).items() if c>1][:5])
    print('dup names', len(set(r[2] for r in ROWS)) - len(ROWS))
    print('collide works', [k for k in W if k in ALL_W_OLD])
    print('works new', list(WORKS))
    print('unreferenced works', [k for k in W if k not in set(r[1] for r in ROWS)])
    print('new works used', len(set(r[1] for r in ROWS) & set(WORKS)))
    print('bad refs', [r[1] for r in ROWS if r[1] not in W])
    bad = [(r[2], len(r[7])) for r in ROWS if not 60 <= len(r[7]) <= 120]
    print('bad bio len', bad)
    dupb = [b for b,c in Counter(r[7] for r in ROWS).items() if c>1]
    print('dup bios', len(dupb), dupb[:2])
