# -*- coding: utf-8 -*-
import os, json, importlib.util, re
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
ROOT = '/home/user/Doubao/chats/38460879645333506'
def _load(fn):
    spec = importlib.util.spec_from_file_location(fn[:-3], os.path.join(D, fn))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
W = _load('works_v348.py').WORKS
CHUNKS = ['chunk1_v348.py', 'chunk2_v348.py', 'chunk3_v348.py', 'chunk4_v348.py', 'chunk5_v348.py', 'chunk6_v348.py']
_raw = []
for fn in CHUNKS:
    for line in _load(fn).DATA.splitlines():
        line = line.strip()
        if not line: continue
        p = line.split('|')
        assert len(p) == 9, (fn, len(p), p[:3])
        _raw.append(tuple(p))
CATMAP = {'movie': 'film', 'celeb': 'celebrity'}
_old = json.load(open(ROOT + '/work/v348/existing_v348.json', encoding='utf-8'))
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
 '原神': '中国大陆', '崩坏：星穹铁道': '中国大陆', '明日方舟': '中国大陆', '王者荣耀': '中国大陆', '英雄联盟': '中国大陆',
 '鸣潮': '中国大陆', '绝区零': '中国大陆', '第五人格': '中国大陆', '永劫无间': '中国大陆', '黑神话：悟空': '中国大陆',
 '宝可梦': '日本', 'Fate/Grand Order': '日本', '孤独摇滚': '日本', '咒术回战': '日本',
 '流浪地球2': '中国大陆', '封神第一部': '中国大陆', '九龙城寨之围城': '中国香港', '周处除三害': '中国台湾',
 '寄生虫': '韩国', '釜山行': '韩国', '鱿鱼游戏': '韩国',
 '星际穿越': '欧美及其他', '盗梦空间': '欧美及其他', '沙丘2': '欧美及其他', '奥本海默': '欧美及其他',
 '繁花': '中国大陆', '狂飙': '中国大陆', '漫长的季节': '中国大陆',
 '莉可丽丝': '日本', '日本影视演员群像': '日本', '韩国影视演员群像': '韩国', '欧美流行乐坛群像': '欧美及其他', '中国体育名将群像': '中国大陆',
}
REGION.update(EXIST_REGION)
COLLIDE_KEYS = {'莉可丽丝', '日本影视演员群像', '韩国影视演员群像', '欧美流行乐坛群像', '中国体育名将群像'}
WORKS = {k: v for k, v in W.items() if k not in COLLIDE_KEYS}
SHORT = {
 '电锯人 第二部': '电锯2', '咒术回战 死灭回游': '死灭回游', '蝙蝠侠 元年': '元年', '日月同错': '日月', '咒术回战': '咒术',
 '不时用俄语小声说真心话的邻桌艾莉同学': '俄语', '弱角友崎同学': '弱角', '86 -不存在的战区-': '86', "Vivy -Fluorite Eye's Song-": 'Vivy',
 '莉可丽丝': '莉可', '前辈是男孩子': '前辈', '孤独摇滚': '孤独',
 '蝙蝠侠 黑暗骑士': '黑暗骑士', '速度与激情10': '速激10', '疾速追杀4': '疾速4', '马戏之王': '马戏', '人生路不熟': '路不熟',
 '流浪地球2': '球2', '封神第一部': '封神', '九龙城寨之围城': '九龙', '周处除三害': '周处', '寄生虫': '寄生虫', '釜山行': '釜山行',
 '星际穿越': '星际', '盗梦空间': '盗梦', '沙丘2': '沙丘2', '奥本海默': '奥本',
 '大江大河之岁月如歌': '大江3', '狐妖小红娘 月红篇': '月红', '你好，旧时光': '旧时光', '棋魂 真人版': '棋魂', '仙剑四': '仙剑四', '怪侠一枝梅': '一枝梅', '有翡': '有翡',
 '繁花': '繁花', '狂飙': '狂飙', '漫长的季节': '漫长', '鱿鱼游戏': '鱿鱼',
 '尼尔 自动人形': '尼尔', '女神异闻录5 乱战': 'P5S', '碧蓝幻想 Relink': 'Relink', '彩虹六号 围攻': 'R6', '刺客信条 奥德赛': '奥德赛',
 '龙腾世纪 审判': '审判', 'Arcaea': 'Arcaea', '地铁 离乡': '地铁', '原神': '原神', '崩坏：星穹铁道': '星铁', '鸣潮': '鸣潮',
 '绝区零': '绝区零', '明日方舟': '方舟', '王者荣耀': '王者', '英雄联盟': 'LOL', '宝可梦': '宝可梦', 'Fate/Grand Order': 'FGO',
 '黑神话：悟空': '悟空', '永劫无间': '永劫', '第五人格': '五人格',
 '华语影视男演员群像': '华语男演员', '华语影视女演员群像': '华语女演员', '华语流行乐坛群像': '华语乐坛', '华语新生代偶像群像': '华语新偶像',
 '日本影视演员群像': '日本演员', '日本歌手与乐队群像': '日本音乐', '韩国影视演员群像': '韩国演员', '韩国偶像组合群像': '韩国偶像',
 '好莱坞电影演员群像': '好莱坞', '欧美流行乐坛群像': '欧美音乐', '世界体坛冠军群像': '体坛冠军', '中国体育名将群像': '中国体育',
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
        suf0 = SHORT.get(work, 'v348')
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