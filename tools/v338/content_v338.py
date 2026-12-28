# -*- coding: utf-8 -*-
import os, json, importlib.util, re
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
ROOT = '/home/user/Doubao/chats/38460879645333506'
def _load(fn):
    spec = importlib.util.spec_from_file_location(fn[:-3], os.path.join(D, fn))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
W = _load('works_v338.py').WORKS
WORKS = W
_raw = []
for fn in ('chunk1_v338.py','chunk2_v338.py','chunk3_v338.py','chunk4_v338.py','chunk5_v338.py','chunk6_v338.py'):
    for line in _load(fn).DATA.splitlines():
        line = line.strip()
        if not line: continue
        p = line.split('|')
        assert len(p) == 9, (fn, len(p), p[:3])
        _raw.append(tuple(p))
CATMAP = {'movie': 'film', 'celeb': 'celebrity'}
_old = json.load(open(ROOT + '/work/v338/existing_v338.json', encoding='utf-8'))
OLD_NAMES = set(_old['names'])
ALL_W_OLD = set(_old['works']) | set(_old['workInfoKeys'])
inv337 = json.load(open(ROOT + '/work/v337/inventory_v337.json', encoding='utf-8'))
for x in inv337['missing']:
    OLD_NAMES.add(x.get('name') or x.get('zh') or '')
    if x.get('fromZh') or x.get('from'): ALL_W_OLD.add(x.get('fromZh') or x.get('from'))
_html = open(ROOT + '/gacha-site/web/index.html', encoding='utf-8').read()
OLD_NAMES |= set(re.findall(r'"name":"([^"]+)"', _html)) | set(re.findall(r'"zh":"([^"]+)"', _html))
_wi = json.loads(re.search(r'<script id="workInfo" type="application/json">(.*?)</script>', _html, re.S).group(1))
ALL_W_OLD |= set(_wi.keys())
REGION = {k: v['r'] for k, v in W.items()}
SHORT = {
 '喧嚣学院':'喧嚣','南家三姐妹':'南家','我叫坂本':'坂本','王家的纹章':'王家纹章','滚蛋吧肿瘤君':'肿瘤君',
 '空中秋千':'秋千','星界战旗':'星界','返乡战士':'返乡','魅影巨神':'巨神','精灵世纪':'精灵世纪',
 '幸福小镇':'幸福','约翰尼布拉沃':'布拉沃','比利和曼迪的恐怖冒险':'比利曼迪','奇迹':'奇迹','小森林冬春篇':'小森冬春',
 '左耳':'左耳','从你的全世界路过':'全世界','百万英镑':'百万','人工智能':'AI','江边旅馆':'江边','似水流年':'似水',
 '魔女的条件':'魔女','大和抚子':'抚子','孽债':'孽债','十六岁的花季':'花季','推奴':'推奴','风之画员':'画员',
 '毒枭墨西哥':'毒枭墨','傲骨之战':'傲骨战','通灵少女':'通灵','精灵宝可梦传说阿尔宙斯':'阿尔宙斯','零刺青之声':'零刺青',
 '魔塔大陆':'魔塔','纸片马里奥千年之门':'千年门','轩辕剑叁外传天之痕':'天之痕','黑神话悟空':'黑神话','梦幻西游手游':'梦幻手游',
 '狡狐大冒险':'狡狐','班卓熊大冒险':'班卓','战斗蛙':'战蛙','蚯蚓吉姆':'蚯蚓','黄金眼007':'黄金眼','胜利女神':'胜利',
 '中国当代文艺与学术名家群像':'文艺学术','中国实业与体育名家群像':'实业体育','港台影坛与乐坛名家群像':'港台影乐',
 '日本文学与艺术名家群像':'日文艺术','韩国文学与艺术名家群像':'韩文艺术','欧美思想与学术名家群像':'欧美思想','欧美学与社会理论名家群像':'欧美社会',
}
ROWS = []; _seen = set()
for x in _raw:
    cat, work, name, orig, title, role, rarity, tagline, bio = x
    cat = CATMAP.get(cat, cat)
    assert rarity in ('legendary','epic','mythic'), x
    assert work in REGION, work
    assert 60 <= len(bio) <= 120, (name, len(bio), bio)
    region = REGION[work]
    nm = name
    if nm in OLD_NAMES or nm in _seen:
        suf0 = SHORT.get(work, 'v338')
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
