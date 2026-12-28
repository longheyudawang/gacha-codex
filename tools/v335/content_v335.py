# -*- coding: utf-8 -*-
"""v335 内容数据：六品类新增 300 条 + 55 个新作品/名人合集档案。"""
import os, json, importlib.util
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
def _load(fn, base=D):
    spec = importlib.util.spec_from_file_location(fn[:-3] + '_' + str(abs(hash(base)) % 9999), os.path.join(base, fn))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
W = _load('works_v335.py').WORKS
_raw = []
for fn in ('chunk1_v335.py', 'chunk2a_v335.py', 'chunk2b_v335.py', 'chunk3_v335.py', 'chunk4_v335.py', 'chunk_fix_v335.py'):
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
for tag in ('v333', 'v334'):
    inv = json.load(open('%s/work/%s/inventory_%s.json' % (ROOT, tag, tag), encoding='utf-8'))
    for x in inv['missing']:
        OLD_NAMES.add(x.get('name') or x.get('zh') or '')
        if x.get('fromZh') or x.get('from'): ALL_W_OLD.add(x.get('fromZh') or x.get('from'))
import re
_html = open(ROOT + '/gacha-site/web/index.html', encoding='utf-8').read()
_wi = json.loads(re.search(r'<script id="workInfo" type="application/json">(.*?)</script>', _html, re.S).group(1))
ALL_W_OLD |= set(_wi.keys())
REGION = {k: v['r'] for k, v in W.items()}
SHORT = {
 '安达与岛村':'安岛','国王游戏':'王游','最游记':'最游','仙界传':'仙界','狼与香辛料':'狼香','死囚乐园':'死囚','浮生物语':'浮生',
 '吊带袜天使':'吊带','宇宙浪子':'浪子','特别的她':'特她','他和她的故事':'他她','魔神凯撒':'凯撒','虚构推理':'虚构','重启咲良田':'咲良','最终兵器彼女':'彼女','千子':'千子','彩虹小马':'小马','伍六七之玄武国篇':'伍六七',
 '罗马不设防':'罗马','游戏规则':'规则','晒后假日':'晒后','西线无战事':'西线','这时对那时错':'这时','独自在夜晚的海边':'夜晚','蓝莓之夜':'蓝莓','戏梦人生':'戏梦','风柜来的人':'风柜','三枪拍案惊奇':'三枪','里斯本丸沉没':'里斯本',
 '书剑恩仇录':'书剑','武林外史':'外史','直美与加奈子':'直美','黑暗中的十个女人':'黑十','三年A班':'3A','金科长':'金科','坏家伙们':'坏家','幽灵':'幽灵','公园男孩':'公园',
 '造梦西游':'造梦','洛克王国手游':'洛手','质量效应传奇版':'质量','星球大战旧共和国武士':'星战','全面战争：战锤':'全战','古墓丽影：崛起':'古墓','尼尔：机械纪元':'尼尔','洛克人DASH':'DASH','星之卡比：新星同盟':'卡比',
 '中国文坛名家群像':'文坛','中国科学与教育名家群像':'科教','中国商界与实业先驱群像':'实业','华语乐坛创作歌手群像':'华乐','日本文豪与漫画名家群像':'日文','韩国影坛与乐坛名家群像':'韩娱','欧美乐坛与文坛名家群像':'欧美','世界科学与思想名家群像':'世科',
}
SHORT.update({k: v for k, v in {k: (''.join(ch for ch in k if ch.isalnum())[:4] or 'v335') for k in W}.items() if k not in SHORT})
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
        suf0 = SHORT.get(work, 'v335')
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
    print('renamed', sum(1 for r in ROWS if r[2] != r[9]))
    dup_bio = [b for b, c in Counter(r[7] for r in ROWS).items() if c > 1]
    print('dup bio', len(dup_bio), 'dup names', len(set(r[2] for r in ROWS)) - len(ROWS))
    print('max name len', max(len(r[2]) for r in ROWS))
    print('renamed sample', [r[2] for r in ROWS if r[2] != r[9]][:30])
    print('unreferenced works', [k for k in WORKS if k not in set(r[1] for r in ROWS)])
    print('bad work refs', [r[1] for r in ROWS if r[1] not in WORKS])
