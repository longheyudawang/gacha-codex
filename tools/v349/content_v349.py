# -*- coding: utf-8 -*-
import os, json, importlib.util, re
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
ROOT = '/home/user/Doubao/chats/38460879645333506'
def _load(fn):
    spec = importlib.util.spec_from_file_location(fn[:-3], os.path.join(D, fn))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
W = _load('works_v349.py').WORKS
CHUNKS = ['chunk1_v349.py', 'chunk2_v349.py', 'chunk3_v349.py', 'chunk4_v349.py', 'chunk5_v349.py', 'chunk6_v349.py']
_raw = []
for fn in CHUNKS:
    for line in _load(fn).DATA.splitlines():
        line = line.strip()
        if not line: continue
        p = line.split('|')
        assert len(p) == 9, (fn, len(p), p[:3])
        _raw.append(tuple(p))
CATMAP = {'movie': 'film', 'celeb': 'celebrity'}
_old = json.load(open(ROOT + '/work/v349/existing_v349.json', encoding='utf-8'))
OLD_NAMES = set(_old['names'])
ALL_W_OLD = set(_old['works']) | set(_old['workInfoKeys'])
_html = open(ROOT + '/gacha-site/web/index.html', encoding='utf-8').read()
OLD_NAMES |= set(re.findall(r'"name":"([^"]+)"', _html)) | set(re.findall(r'"zh":"([^"]+)"', _html))
_wi = json.loads(re.search(r'<script id="workInfo" type="application/json">(.*?)</script>', _html, re.S).group(1))
ALL_W_OLD |= set(_wi.keys())
for k in ('from', 'work', 'zhFrom'):
    ALL_W_OLD |= set(re.findall(r'"%s":"([^"]+)"' % k, _html))
REGION = {k: v['r'] for k, v in W.items()}
EXIST_REGION = {}
REGION.update(EXIST_REGION)
COLLIDE_KEYS = set()
WORKS = {k: v for k, v in W.items() if k not in COLLIDE_KEYS}
SHORT = {
 '蝙蝠侠：黑暗胜利': '黑暗胜利', '蝙蝠侠：猫头鹰法庭': '猫头鹰', '蜘蛛侠：蓝色': '蓝色', '夜魔侠：重生': '重生', 'X战警：黑凤凰传奇': '凤凰',
 '闪光的哈萨维': '哈萨维', '赛马娘 新时代之扉': '新时代', '少女乐队的呐喊': '呐喊', '吹响吧 誓言的终章': '誓言', '憧憬成为魔法少女': '憧憬', '孤独摇滚 剧场版': '孤独剧场',
 '乘风破浪': '乘风', '飞鹰计划': '飞鹰', '醉拳2': '醉拳', '饭戏攻心': '饭戏', '明日战记': '明日', '逆光飞翔': '逆光', '神探大战': '神探', '角头': '角头', '缉魂': '缉魂',
 '要听神明的话': '神明', '恶之教典': '教典', '银魂2': '银魂2', '王者天下真人': '王者真人', '史莱克': '史莱克', 'K-POP：猎魔女团': '猎魔',
 '大秦赋': '大秦赋', 'EU超时任务': 'EU', '海派甜心': '海派', '天黑请闭眼': '闭眼', 'VIVANT': 'VIVANT', '泽塔奥特曼': '泽塔', '热血司祭': '司祭', '大力女都奉顺': '奉顺',
 '波巴费特之书': '波巴', '十三个原因': '十三',
 '艾尔登法环 黄金树幽影': '幽影', '生化危机4 重制': 'RE4', '马力欧 奥德赛': '奥德赛', '动物森友会 新地平线': '动森', '宝可梦 钻石珍珠': '珍钻', '宝可梦 太阳月亮': '日月',
 '密特罗德 究极': '究极', '苍翼混沌效应': '苍翼', '艾尔登法环 黑夜君临': '黑夜', '漫威蜘蛛侠：迈尔斯': '迈尔斯', '蝙蝠侠：阿卡姆起源': '起源', '星球大战 绝地：幸存者': '幸存者',
 '死亡空间 重制': 'DS', '漫威银河护卫队': '护卫队', '使命召唤：现代战争2': 'MW2', '光环：战斗进化': '光环', '哥谭骑士': '哥谭',
 '中国科学与航天名家群像': '科学航天', '中国实业与商界名家群像': '实业商界', '中国体育功勋名将群像': '体育功勋', '中国戏剧与舞台艺术名家群像': '戏剧舞台',
 '港台影坛实力派群像': '港台影坛', '日本当代实力演员群像': '日本演员', '韩国当代电视剧演员群像': '韩剧演员', '欧美当代影坛名伶群像': '欧美影坛',
}
ROWS = []; _seen = set()
for x in _raw:
    cat, work, name, orig, title, role, rarity, tagline, bio = x
    cat = CATMAP.get(cat, cat)
    assert rarity in ('legendary', 'epic', 'mythic'), (name, rarity)
    assert 60 <= len(bio) <= 120, (name, len(bio), bio)
    region = REGION.get(work)
    assert region, ('no region', work)
    nm = name
    if nm in OLD_NAMES or nm in _seen:
        suf0 = SHORT.get(work, 'v349')
        cands = [suf0, suf0 + '版', suf0 + '组', suf0 + '卷', suf0 + '篇', suf0 + '档', suf0 + '集']
        nm = None
        for suf in cands:
            if suf == name: continue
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
    if r in ('中国香港', '中国澳门', '中国台湾', '中国港澳台', '中国港台'): return '港澳台'
    if r in ('中国大陆', '日本', '韩国'): return r
    return '欧美及其他'
if __name__ == '__main__':
    print('rows', len(ROWS), 'works_new', len(WORKS), 'works_all', len(W))
    print('cat', dict(Counter(r[0] for r in ROWS)))
    print('region', dict(Counter(_grp(r[8]) for r in ROWS)))
    print('catxregion', dict(Counter((r[0], _grp(r[8])) for r in ROWS)))
    print('renamed', sum(1 for r in ROWS if r[2] != r[9]))
    print('renamed list', [r[2] for r in ROWS if r[2] != r[9]])
    print('dup bio', [b for b, c in Counter(r[7] for r in ROWS).items() if c > 1][:5])
    print('dup names', len(ROWS) - len(set(r[2] for r in ROWS)))
    print('collide works', [k for k in W if k in ALL_W_OLD or k in _wi])
    print('works new', len(WORKS), list(WORKS))
    print('unreferenced works', [k for k in W if k not in set(r[1] for r in ROWS)])
    bad = [(r[2], len(r[7]), r[7]) for r in ROWS if not 60 <= len(r[7]) <= 120]
    print('bad bio len', len(bad)); [print(' ', b[0], b[1], b[2]) for b in bad]