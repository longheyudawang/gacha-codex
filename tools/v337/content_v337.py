# -*- coding: utf-8 -*-
import os, json, importlib.util, re
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
def _load(fn):
    spec = importlib.util.spec_from_file_location(fn[:-3], os.path.join(D, fn))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
W = _load('works_v337.py').WORKS
WORKS = W
_raw = []
for fn in ('chunk1_v337.py','chunk2_v337.py','chunk3_v337.py','chunk4_v337.py','chunk5_v337.py','chunk6_v337.py','chunk7_v337.py'):
    for line in _load(fn).DATA.splitlines():
        line = line.strip()
        if not line: continue
        p = line.split('|')
        assert len(p) == 9, (fn, len(p), p[:3])
        _raw.append(tuple(p))
CATMAP = {'movie': 'film', 'celeb': 'celebrity'}
ROOT = '/home/user/Doubao/chats/38460879645333506'
_old = json.load(open(ROOT + '/work/v332/existing_now.json', encoding='utf-8'))
OLD_NAMES = set(_old['allNames'])
ALL_W_OLD = set(_old['allWorks']) | set(_old['workInfoKeys'])
for tag in ('v333','v334','v335','v336'):
    inv = json.load(open('%s/work/%s/inventory_%s.json' % (ROOT, tag, tag), encoding='utf-8'))
    for x in inv['missing']:
        OLD_NAMES.add(x.get('name') or x.get('zh') or '')
        if x.get('fromZh') or x.get('from'): ALL_W_OLD.add(x.get('fromZh') or x.get('from'))
_html = open(ROOT + '/gacha-site/web/index.html', encoding='utf-8').read()
OLD_NAMES |= set(re.findall(r'"name":"([^"]+)"', _html)) | set(re.findall(r'"zh":"([^"]+)"', _html))
_wi = json.loads(re.search(r'<script id="workInfo" type="application/json">(.*?)</script>', _html, re.S).group(1))
ALL_W_OLD |= set(_wi.keys())
REGION = {k: v['r'] for k, v in W.items()}
SHORT = {
 '摇滚新乐团':'摇滚','xxxHOLiC':'xxx','怪盗贞德':'贞德','十宗罪':'十宗','变态王子与不举猫':'不举猫',
 '机动战舰':'机动','百兽王':'百兽','星方武侠':'星方','春宵苦短，少女前进吧！':'春宵','Another':'Another',
 '无头骑士异闻录':'无头','凉宫春日的忧郁':'凉宫','School Days':'SD','神无月的巫女':'神无月',
 '借东西的阿莉埃蒂':'阿莉','云之彼端':'云彼','人生':'人生','海鸥食堂':'海鸥','幸福的面包':'幸福面包','小森林夏秋篇':'小森',
 '生存家族':'生存','佐贺的超级阿嬷':'阿嬷','寄生兽电影':'寄生兽','黄金大劫案':'黄金','暖':'暖',
 '昼颜工作日午后':'昼颜','校对女孩':'校对','深夜食堂电视剧':'深夜','黑色皮革手册':'黑革','时效警察':'时效','小巨人':'小巨人',
 '神探摩斯':'摩斯','六人行':'六人','马尔科姆的一家':'马尔科姆','纸房子':'纸房','杀人者的难堪':'难堪',
 '隐形守护者':'隐形','中国式家长':'家长','波西亚时光':'波西亚','风色幻想':'风色','美少女梦工厂':'梦工场',
 '模拟城市':'模拟城市','都市：天际线':'天际线','欧洲卡车模拟':'欧卡','美国卡车模拟':'美卡','坦克世界':'坦克',
 '战舰世界':'战舰','战争雷霆':'战雷','过山车大亨':'过山车','动物园之星':'动物园','海岛奇兵':'海岛','卡通农场':'卡通',
 '工人物语':'工人','模拟农场':'模拟农场',
 '中国当代文艺与体育名家群像':'中艺','港台文艺与演艺名家群像':'港台艺','日本当代文艺名家群像':'日艺','韩国演艺与音乐名家群像':'韩艺','欧美文艺与体育名家群像':'欧美艺',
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
        suf0 = SHORT.get(work, 'v337')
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
    print('renamed', sum(1 for r in ROWS if r[2] != r[9]), [r[2] for r in ROWS if r[2] != r[9]][:30])
    print('dup bio', [b for b,c in Counter(r[7] for r in ROWS).items() if c>1][:5])
    print('dup names', len(set(r[2] for r in ROWS)) - len(ROWS))
    print('collide works', [k for k in W if k in ALL_W_OLD])
    print('unreferenced works', [k for k in W if k not in set(r[1] for r in ROWS)])
    print('bad refs', [r[1] for r in ROWS if r[1] not in W])
