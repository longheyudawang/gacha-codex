# -*- coding: utf-8 -*-
"""v336 内容数据：六品类新增 311 条 + 40 个新作品/名人合集档案。"""
import os, json, importlib.util, re
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
def _load(fn, base=D):
    spec = importlib.util.spec_from_file_location(fn[:-3] + '_' + str(abs(hash(base)) % 9999), os.path.join(base, fn))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
W = _load('works_v336.py').WORKS
_raw = []
for fn in ('chunk1_v336.py', 'chunk2_v336.py', 'chunk3_v336.py', 'chunk4_v336.py', 'chunk5_v336.py', 'chunk6_v336.py', 'chunk7_v336.py'):
    for line in _load(fn).DATA.splitlines():
        line = line.strip()
        if not line: continue
        p = line.split('|')
        assert len(p) == 9, (fn, p[:3])
        _raw.append(tuple(p))
CATMAP = {'movie': 'film', 'celeb': 'celebrity'}
WORKS = W
ROOT = '/home/user/Doubao/chats/38460879645333506'
_old = json.load(open(ROOT + '/work/v332/existing_now.json', encoding='utf-8'))
OLD_NAMES = set(_old['allNames'])
ALL_W_OLD = set(_old['allWorks']) | set(_old['workInfoKeys'])
for tag in ('v333', 'v334', 'v335'):
    inv = json.load(open('%s/work/%s/inventory_%s.json' % (ROOT, tag, tag), encoding='utf-8'))
    for x in inv['missing']:
        OLD_NAMES.add(x.get('name') or x.get('zh') or '')
        if x.get('fromZh') or x.get('from'): ALL_W_OLD.add(x.get('fromZh') or x.get('from'))
_html = open(ROOT + '/gacha-site/web/index.html', encoding='utf-8').read()
OLD_NAMES |= set(re.findall(r'"name":"([^"]+)"', _html)) | set(re.findall(r'"zh":"([^"]+)"', _html))
_wi = json.loads(re.search(r'<script id="workInfo" type="application/json">(.*?)</script>', _html, re.S).group(1))
ALL_W_OLD |= set(_wi.keys())
REGION = {k: v['r'] for k, v in W.items()}
SHORT = {}
for k in W:
    if k in ('超市后门吸烟的二人',): SHORT[k] = '超市'
    elif k in ('女子高中生虚度日常',): SHORT[k] = '女高'
    elif k in ('古见同学有交流障碍',): SHORT[k] = '古见'
    elif k in ('更衣人偶',): SHORT[k] = '更衣'
    elif k in ('好球双物语',): SHORT[k] = '好球'
    elif k in ('日本沉没2020',): SHORT[k] = '沉没'
    elif k in ('DECA-DENCE',): SHORT[k] = 'DECA'
    elif k in ('向阳素描',): SHORT[k] = '向阳'
    elif k in ('A频道',): SHORT[k] = 'A频'
    elif k in ('Free!',): SHORT[k] = 'Free'
    elif k in ('SK8',): SHORT[k] = 'SK8'
    elif k in ('高达00',): SHORT[k] = '高达'
    elif k in ('LoveLive',): SHORT[k] = 'LL'
    elif k in ('Macross',): SHORT[k] = '马库'
    elif k in ('偷拐抢骗',): SHORT[k] = '偷抢'
    elif k in ('湮灭',): SHORT[k] = '湮灭'
    elif k in ('本杰明·巴顿奇事',): SHORT[k] = '本杰'
    elif k in ('偶然与想象',): SHORT[k] = '偶然'
    elif k in ('听到传闻',): SHORT[k] = '传闻'
    elif k in ('女王的棋局',): SHORT[k] = '棋局'
    elif k in ('糟糕历史',): SHORT[k] = '糟糕'
    elif k in ('见证者',): SHORT[k] = '见证'
    elif k in ('巴巴是你',): SHORT[k] = '巴巴'
    elif k in ('影子工厂',): SHORT[k] = '影子'
    elif k in ('毁灭战士永恒',): SHORT[k] = 'DOOM'
    elif k in ('微软飞行模拟',): SHORT[k] = '模拟'
    elif k in ('我的世界地下城',): SHORT[k] = '地下'
    elif k in ('怪物火车',): SHORT[k] = '火车'
    elif k in ('土豆兄弟',): SHORT[k] = '土豆'
    elif k in ('英灵神殿',): SHORT[k] = '英灵'
    elif k in ('禁闭求生',): SHORT[k] = '禁闭'
    elif k in ('极限竞速：地平线5',): SHORT[k] = '地平'
    elif k in ('再刷一把',): SHORT[k] = '再刷'
    elif k in ('晶核',): SHORT[k] = '晶核'
    elif k in ('地下城与勇士起源',): SHORT[k] = 'DNF'
    elif k in ('命运方舟',): SHORT[k] = '方舟'
    elif k == '中国影视导演与演员群像': SHORT[k] = '影导'
    elif k == '中国音乐与体育人物群像': SHORT[k] = '音体'
    elif k == '欧美名导群像': SHORT[k] = '欧导'
    elif k == '韩国影坛名家群像': SHORT[k] = '韩影'
    elif k == '港台影坛名家群像': SHORT[k] = '港台'
ROWS = []
_seen = set()
for x in _raw:
    cat, work, name, orig, title, role, rarity, tagline, bio = x
    cat = CATMAP.get(cat, cat)
    assert rarity in ('legendary', 'epic', 'mythic'), x
    assert work in REGION, work
    assert 60 <= len(bio) <= 120, (name, len(bio), bio)
    region = REGION[work]
    nm = name
    if nm in OLD_NAMES or nm in _seen:
        suf0 = SHORT.get(work, 'v336')
        cands = [suf0, suf0 + '版', suf0 + '组', suf0 + '卷', suf0 + '篇', suf0 + '档', suf0 + '集']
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
    if r in ('中国香港', '中国澳门', '中国台湾', '中国港澳台', '中国港台'): return '港澳台'
    if r in ('中国大陆', '日本', '韩国'): return r
    return '欧美及其他'
if __name__ == '__main__':
    print('rows', len(ROWS), 'works', len(WORKS))
    print('cat', dict(Counter(r[0] for r in ROWS)))
    print('region', dict(Counter(_grp(r[8]) for r in ROWS)))
    print('catxregion', dict(Counter((r[0], _grp(r[8])) for r in ROWS)))
    print('renamed', sum(1 for r in ROWS if r[2] != r[9]), [r[2] for r in ROWS if r[2] != r[9]][:20])
    print('dup bio', [b for b, c in Counter(r[7] for r in ROWS).items() if c > 1])
    print('dup names', len(set(r[2] for r in ROWS)) - len(ROWS))
    print('collide works', [k for k in WORKS if k in ALL_W_OLD])
    print('unreferenced works', [k for k in WORKS if k not in set(r[1] for r in ROWS)])
    print('bad refs', [r[1] for r in ROWS if r[1] not in WORKS])
