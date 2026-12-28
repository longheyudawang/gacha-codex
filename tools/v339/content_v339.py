# -*- coding: utf-8 -*-
import os, json, importlib.util, re
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
ROOT = '/home/user/Doubao/chats/38460879645333506'
def _load(fn):
    spec = importlib.util.spec_from_file_location(fn[:-3], os.path.join(D, fn))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
W = _load('works_v339.py').WORKS
WORKS = W
_raw = []
for fn in ('chunk1_v339.py','chunk2_v339.py','chunk3_v339.py','chunk4_v339.py','chunk5_v339.py','chunk6_v339.py','chunk7_v339.py'):
    for line in _load(fn).DATA.splitlines():
        line = line.strip()
        if not line: continue
        p = line.split('|')
        assert len(p) == 9, (fn, len(p), p[:3])
        _raw.append(tuple(p))
CATMAP = {'movie': 'film', 'celeb': 'celebrity'}
_old = json.load(open(ROOT + '/work/v339/existing_v339.json', encoding='utf-8'))
OLD_NAMES = set(_old['names'])
ALL_W_OLD = set(_old['works']) | set(_old['workInfoKeys'])
_html = open(ROOT + '/gacha-site/web/index.html', encoding='utf-8').read()
OLD_NAMES |= set(re.findall(r'"name":"([^"]+)"', _html)) | set(re.findall(r'"zh":"([^"]+)"', _html))
_wi = json.loads(re.search(r'<script id="workInfo" type="application/json">(.*?)</script>', _html, re.S).group(1))
ALL_W_OLD |= set(_wi.keys())
REGION = {k: v['r'] for k, v in W.items()}
SHORT = {
 '打了300年的史莱姆':'史莱姆300','怕痛的我点满防御力':'防点满','熊熊勇闯异世界':'熊熊','调教咖啡厅':'调教',
 '珈百璃的堕落':'珈百璃','绿山墙的安妮':'安妮','悲惨世界少女珂赛特':'珂赛特','神秘花园':'神秘园',
 '爵迹':'爵迹','墓王之王':'墓王','史蒂芬宇宙':'史蒂芬','小马宝莉：友谊就是魔法':'小马',
 '宇宙的巨人希曼':'希曼','小小的家':'小家','隐剑鬼爪':'鬼爪','双旗镇刀客':'双旗镇','高山下的花环':'花环',
 '逃狱三王':'三王','阅后即焚':'阅后','王的男人':'王男','半生缘':'半生缘','胜利即正义':'正义',
 '救命病栋24小时':'救命24','少年游之一寸相思':'一寸相思','侠探简不知':'简不知','精神病患者日记':'精神病日记',
 '巴黎恋人':'巴黎','中产家庭':'中产','极品老妈':'极品','公主小妹':'公主小妹','尼尔机械纪元':'尼尔',
 '马力欧赛车8':'马车8','宝可梦心金魂银':'心魂','宝可梦绿宝石':'绿宝石','斗破苍穹手游':'斗破手游',
 '轩辕剑外传汉之云':'汉之云','诛仙手游':'诛仙','倩女幽魂手游':'倩女','光环致远星':'致远星','脑航员2':'脑航员',
 '刺客信条兄弟会':'兄弟会','辐射新维加斯':'新维加斯','姜饼人王国':'姜饼人','中国戏曲与曲艺名家群像':'戏曲曲艺',
 '中国舞蹈与舞台名家群像':'舞蹈舞台','中国体育与实业名家群像':'体育实业','港台演艺与音乐名家群像':'港台演艺',
 '日本文学与影艺名家群像':'日文影艺','韩国文学与影艺名家群像':'韩文影艺','欧美哲学与科学名家群像':'欧美哲科',
}
ROWS = []; _seen = set()
for x in _raw:
    cat, work, name, orig, title, role, rarity, tagline, bio = x
    cat = CATMAP.get(cat, cat)
    assert rarity in ('legendary','epic','mythic'), (name, rarity)
    assert work in REGION, work
    assert 60 <= len(bio) <= 120, (name, len(bio), bio)
    region = REGION[work]
    nm = name
    if nm in OLD_NAMES or nm in _seen:
        suf0 = SHORT.get(work, 'v339')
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