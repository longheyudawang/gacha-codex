# -*- coding: utf-8 -*-
import os, json, importlib.util, re
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
ROOT = '/home/user/Doubao/chats/38460879645333506'
def _load(fn):
    spec = importlib.util.spec_from_file_location(fn[:-3], os.path.join(D, fn))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
W = _load('works_v347.py').WORKS
_raw = []
for fn in ('chunk1_v347.py','chunk2_v347.py','chunk3_v347.py','chunk4_v347.py','chunk5_v347.py','chunk6_v347.py','chunk7_v347.py','chunk8_v347.py','chunk9_v347.py'):
    for line in _load(fn).DATA.splitlines():
        line = line.strip()
        if not line: continue
        p = line.split('|')
        assert len(p) == 9, (fn, len(p), p[:3])
        _raw.append(tuple(p))
CATMAP = {'movie': 'film', 'celeb': 'celebrity'}
_old = json.load(open(ROOT + '/work/v347/existing_v347.json', encoding='utf-8'))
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
 '原神':'中国大陆', '崩坏：星穹铁道':'中国大陆', '明日方舟':'中国大陆', '王者荣耀':'中国大陆', '英雄联盟':'中国大陆',
 '鸣潮':'中国大陆', '绝区零':'中国大陆', '宝可梦':'日本', 'Fate/Grand Order':'日本',
}
REGION.update(EXIST_REGION)
COLLIDE_KEYS = set()
WORKS = {k: v for k, v in W.items() if k not in COLLIDE_KEYS}
SHORT = {
 '我的朋友很少':'友少', '瓦尼塔斯的手札':'瓦尼', '鲁路修':'鲁路修', 'Angel Beats':'AB', '成神之日':'成神',
 '追龙2':'追龙2', '扫毒2':'扫毒2', '反贪风暴':'反贪', '蛇形刁手':'蛇形', '阿凡达 水之道':'水之道', '指环王3':'指环王', '复仇者联盟4':'复联', '哈利波特与魔法石':'魔法石',
 '败犬女王':'败犬', '律政强人':'律政', '深宫计':'深宫', '机场特警':'特警', '状王宋世杰':'状王', '万水千山总是情':'万水', '想你':'想你', '雪滴花':'雪滴花', '还魂2':'还魂2', '好搭档':'好搭档', '认识的妻子':'认识', '医生车贞淑':'车贞淑',
 '底特律 变人':'底特律', '零 濡鸦之巫女':'零', '异度神剑 决定版':'异度', 'AI 梦境档案':'AI', 'Little Busters':'LB', 'Summer Pockets':'SP', 'Rewrite':'Rewrite',
 '原神':'原神', '崩坏：星穹铁道':'星铁', '明日方舟':'方舟', '王者荣耀':'王者', '英雄联盟':'LOL', '宝可梦':'宝可梦', '鸣潮':'鸣潮', '绝区零':'绝区零', 'Fate/Grand Order':'FGO',
 '中国内地歌手群像':'内地歌手', '中国运动员群像':'运动员', '中国作家群像':'作家', '中国国画家群像':'国画', '中国书法家群像':'书法', '中国诗人群像':'诗人',
 '中国历史名将群像':'名将', '中国电视剧金牌导演群像':'电视剧导演', '中国配音界群像':'配音', '中国航天员英雄群像':'航天员', '京剧表演艺术家群像':'京剧', '中国冬奥冠军群像':'冬奥冠军',
 '台湾歌手群像':'台湾歌手', '日本歌手群像':'日本歌手', '日本导演群像':'日本导演', '日本作家群像':'日本作家', '日本演艺群像':'日本演员', '日本战国名将群像':'战国', '日本科学家群像':'日本科学', '韩国演员群像':'韩国演员',
 '欧美作家群像':'欧美作家', '欧美企业家群像':'企业家', '欧美喜剧演员群像':'喜剧', '世界网球明星群像':'网球', '世界田径明星群像':'田径', '世界游泳明星群像':'游泳', '世界历史名人群像':'历史', '世界建筑大师群像':'建筑', '欧洲足球名宿群像':'足球', '欧美童话作家群像':'童话', '世界时尚设计师群像':'时尚', '世界电影配乐大师群像':'配乐', '欧美摇滚名人堂群像':'摇滚', '世界拳击冠军群像':'拳击', '欧美科幻作家群像':'科幻',
}
ROWS = []; _seen = set()
for x in _raw:
    cat, work, name, orig, title, role, rarity, tagline, bio = x
    cat = CATMAP.get(cat, cat)
    assert rarity in ('legendary','epic','mythic'), (name, rarity)
    assert work in REGION, ('work?', work)
    assert 60 <= len(bio) <= 120, (name, len(bio), bio)
    region = REGION.get(work)
    assert region, ('no region', work)
    nm = name
    if nm in OLD_NAMES or nm in _seen:
        suf0 = SHORT.get(work, 'v347')
        cands = [suf0, suf0+'版', suf0+'组', suf0+'卷', suf0+'篇', suf0+'档', suf0+'集']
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
    if r in ('中国香港','中国澳门','中国台湾','中国港澳台','中国港台'): return '港澳台'
    if r in ('中国大陆','日本','韩国'): return r
    return '欧美及其他'
if __name__ == '__main__':
    print('rows', len(ROWS), 'works_new', len(WORKS), 'works_all', len(W))
    print('cat', dict(Counter(r[0] for r in ROWS)))
    print('region', dict(Counter(_grp(r[8]) for r in ROWS)))
    print('catxregion', dict(Counter((r[0], _grp(r[8])) for r in ROWS)))
    print('renamed', sum(1 for r in ROWS if r[2] != r[9]))
    print('renamed list', [r[2] for r in ROWS if r[2] != r[9]])
    print('dup bio', [b for b,c in Counter(r[7] for r in ROWS).items() if c>1][:5])
    print('dup names', len(set(r[2] for r in ROWS)) - len(ROWS))
    print('collide works', [k for k in W if k in ALL_W_OLD or k in _wi])
    print('works new', len(WORKS), list(WORKS))
    print('unreferenced works', [k for k in W if k not in set(r[1] for r in ROWS)])
    bad = [(r[2], len(r[7]), r[7]) for r in ROWS if not 60 <= len(r[7]) <= 120]
    print('bad bio len', len(bad)); [print(' ', b[0], b[1], b[2]) for b in bad]