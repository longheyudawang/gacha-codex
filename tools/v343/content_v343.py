# -*- coding: utf-8 -*-
import os, json, importlib.util, re
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
ROOT = '/home/user/Doubao/chats/38460879645333506'
def _load(fn):
    spec = importlib.util.spec_from_file_location(fn[:-3], os.path.join(D, fn))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
W = _load('works_v343.py').WORKS
_raw = []
for fn in ('chunk1_v343.py','chunk2_v343.py','chunk3_v343.py','chunk4_v343.py','chunk5_v343.py','chunk6_v343.py','chunk7_v343.py','chunk8_v343.py'):
    for line in _load(fn).DATA.splitlines():
        line = line.strip()
        if not line: continue
        p = line.split('|')
        assert len(p) == 9, (fn, len(p), p[:3])
        _raw.append(tuple(p))
CATMAP = {'movie': 'film', 'celeb': 'celebrity'}
_old = json.load(open(ROOT + '/work/v343/existing_v343.json', encoding='utf-8'))
OLD_NAMES = set(_old['names'])
ALL_W_OLD = set(_old['works']) | set(_old['workInfoKeys'])
_html = open(ROOT + '/gacha-site/web/index.html', encoding='utf-8').read()
OLD_NAMES |= set(re.findall(r'"name":"([^"]+)"', _html)) | set(re.findall(r'"zh":"([^"]+)"', _html))
_wi = json.loads(re.search(r'<script id="workInfo" type="application/json">(.*?)</script>', _html, re.S).group(1))
ALL_W_OLD |= set(_wi.keys())
for k in ('from', 'work', 'zhFrom'):
    ALL_W_OLD |= set(re.findall(r'"%s":"([^"]+)"' % k, _html))
REGION = {k: v['r'] for k, v in W.items()}
COLLIDE_KEYS = {'机动战士高达UC','百英雄传','控制','心灵杀手2','欧美体育传奇群像','欧美电影导演群像','韩国偶像团体群像'}
WORKS = {k: v for k, v in W.items() if k not in COLLIDE_KEYS}
SHORT = {
 '家庭教师HITMAN REBORN':'家教','凉宫春日':'凉宫','反叛的鲁鲁修':'鲁鲁修','蒙面超人':'蒙面','钻石皇牌':'钻A','骨王':'骨王','超胆侠':'超胆侠',
 '86':'86','机动战士高达 水星魔女':'水星','机动战士高达UC':'高达UC','请问您今天要来点兔子吗':'点兔','歌剧少女':'歌剧','双斩少女':'双斩',
 '真实的谎言':'真实的谎言','独立日':'独立日','环太平洋':'环太平洋','源代码':'源代码','水门桥':'水门桥','射雕英雄传之侠之大者':'射雕',
 '黑吃黑':'黑吃黑','末日孤舰':'末日孤舰','天皇的御厨':'御厨','深夜食堂2':'深夜食堂2','三生三世枕上书':'枕上书','锦心似玉':'锦心似玉','对不起我爱你':'对不起',
 '英雄传说 创之轨迹':'创轨','英雄传说 闪之轨迹4':'闪轨4','伊苏 起源':'伊苏起源','超级马里奥 惊奇':'马里奥惊奇','星际火狐64':'火狐64','真女神转生3':'真女3','百英雄传':'百英雄传','龙之信条 黑暗觉者':'龙信','东方永夜抄':'永夜抄','偶像大师闪耀色彩':'闪耀色彩','Fate/Samurai Remnant':'FSR','控制':'控制','心灵杀手2':'心灵杀手2','GTA 圣安地列斯':'圣安地列斯','不良人3':'不良人3','斗罗大陆：魂师对决':'斗罗魂师','剑网3无界':'剑网3',
 '中国体育新生代群像':'体育新生代','中国影视中坚演员群像':'影视演员','中国企业家与科技创业者群像':'企业家','中国作家与学者群像':'作家学者','欧美流行音乐人新声群像':'欧美音乐','欧美体育传奇群像':'体育传奇','欧美电影导演群像':'欧美导演','日本声优名人堂':'日本声优','港台唱作音乐人群像':'港台音乐','韩国偶像团体群像':'韩国偶像',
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
        suf0 = SHORT.get(work, 'v343')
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
    print('works new', len(WORKS), list(WORKS))
    print('unreferenced works', [k for k in W if k not in set(r[1] for r in ROWS)])
    bad = [(r[2], len(r[7])) for r in ROWS if not 60 <= len(r[7]) <= 120]
    print('bad bio len', bad)
    dupb = [b for b,c in Counter(r[7] for r in ROWS).items() if c>1]
    print('dup bios', len(dupb))