# -*- coding: utf-8 -*-
import os, json, importlib.util, re
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
ROOT = '/home/user/Doubao/chats/38460879645333506'
def _load(fn):
    spec = importlib.util.spec_from_file_location(fn[:-3], os.path.join(D, fn))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
W = _load('works_v342.py').WORKS
_raw = []
for fn in ('chunk1_v342.py','chunk2_v342.py','chunk3_v342.py','chunk4_v342.py','chunk5_v342.py','chunk6_v342.py'):
    for line in _load(fn).DATA.splitlines():
        line = line.strip()
        if not line: continue
        p = line.split('|')
        assert len(p) == 9, (fn, len(p), p[:3])
        _raw.append(tuple(p))
CATMAP = {'movie': 'film', 'celeb': 'celebrity'}
_old = json.load(open(ROOT + '/work/v342/existing_v342.json', encoding='utf-8'))
OLD_NAMES = set(_old['names'])
ALL_W_OLD = set(_old['works']) | set(_old['workInfoKeys'])
_html = open(ROOT + '/gacha-site/web/index.html', encoding='utf-8').read()
OLD_NAMES |= set(re.findall(r'"name":"([^"]+)"', _html)) | set(re.findall(r'"zh":"([^"]+)"', _html))
_wi = json.loads(re.search(r'<script id="workInfo" type="application/json">(.*?)</script>', _html, re.S).group(1))
ALL_W_OLD |= set(_wi.keys())
for k in ('from', 'work', 'zhFrom'):
    ALL_W_OLD |= set(re.findall(r'"%s":"([^"]+)"' % k, _html))
REGION = {k: v['r'] for k, v in W.items()}
COLLIDE_KEYS = {'格兰蒂亚'}
WORKS = {k: v for k, v in W.items() if k not in COLLIDE_KEYS}
SHORT = {
 '天上天下':'天上','GANTZ':'GANTZ','World Trigger':'WT','黄昏少女×失忆':'黄昏乙女','武装炼金':'武装炼金','魔术士欧菲':'魔术士',
 '鸦-KARAS-':'鸦','春宵苦短':'春宵','可曾记得爱':'可曾记得','吹响吧上低音号 第三季':'京吹3','魔法少女伊莉雅':'伊莉雅',
 'Fate/Grand Order 绝对魔兽战线':'绝对魔兽','天空之艾斯嘉科尼':'艾斯嘉科尼','幻灵镇魂曲':'幻灵',
 '八美图':'八美图','罪恶之城2':'罪恶之城2','穷街陋巷':'穷街','不羁夜':'不羁夜','木兰花':'木兰花','机器战警':'机器战警','全面回忆':'全面回忆','异形：契约':'契约',
 '空战群英':'空战群英','企鹅人':'企鹅人','德国八三年':'八三年','从海底出击':'从海底','纸钞屋：柏林':'柏林','皆大欢喜':'皆大欢喜','大宋宫词':'大宋宫词',
 '露娜银河之星':'银河之星','格兰蒂亚':'格兰蒂亚','永恒的阿卡迪亚':'阿卡迪亚','梦幻之星4':'梦幻之星4','圣恩传说F':'圣恩F','无限传说2':'无限2',
 '妖精战士2':'妖精战士2','荒野兵器2':'荒野2','银河之星2':'银河之星2','天外魔境':'天外','诛仙3':'诛仙3','笑傲江湖OL':'笑傲OL','天龙八部手游':'天龙手游',
 '中国青年配音演员群像':'青年配音','华语音乐剧演员群像':'音乐剧','中国动画导演新锐群像':'动画导演','中国科技与实业创新者群像':'科技实业',
 '中国当代文学与学术新锐群像':'文学学术','日本动画配乐作曲家群像':'动画配乐','韩国独立音乐人群像':'韩国独立','港台电影配乐与词曲名家群像':'港台配乐',
 '欧美现代舞与芭蕾名家群像':'现代舞','欧美当代科幻与类型文学名家群像':'科幻文学','欧美影视与音乐新锐群像':'欧美新锐',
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
        suf0 = SHORT.get(work, 'v342')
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
