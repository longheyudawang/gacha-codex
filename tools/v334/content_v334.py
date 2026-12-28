# -*- coding: utf-8 -*-
"""v334 内容数据：六品类新增 300 条 + 55 个新作品/名人合集档案。"""
import os, json, importlib.util
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
def _load(fn, base=D):
    spec = importlib.util.spec_from_file_location(fn[:-3] + '_' + str(abs(hash(base)) % 9999), os.path.join(base, fn))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
W = _load('works_v334.py').WORKS
_raw = []
for line in _load('data_all_v334.py').DATA.splitlines():
    line = line.strip()
    if not line: continue
    p = line.split('|')
    assert len(p) == 9, p[:3]
    _raw.append(tuple(p))
CATMAP = {'movie': 'film', 'celeb': 'celebrity'}
WORKS = W
ROOT = '/home/user/Doubao/chats/38460879645333506'
_old = json.load(open(ROOT + '/work/v332/existing_now.json', encoding='utf-8'))
_v333 = json.load(open(ROOT + '/work/v333/inventory_v333.json', encoding='utf-8'))
OLD_NAMES = set(_old['allNames']) | set(_v333['names'])
ALL_W_OLD = set(_old['allWorks']) | set(_old['workInfoKeys'])
_inv334 = ROOT + '/work/v334/existing_before.json'
if os.path.exists(_inv334):
    _inv = json.load(open(_inv334, encoding='utf-8'))
    OLD_NAMES |= set(_inv.get('allNames', []))
    ALL_W_OLD |= set(_inv.get('allWorks', [])) | set(_inv.get('workInfoKeys', []))
REGION = {k: v['r'] for k, v in W.items()}
SHORT = {
 '小淘气尼古拉':'尼古','波斯波利斯':'波斯','学院救援团':'学救','黑社会的超能力女儿':'超女','晚安，布布':'布布','我家大师兄脑子有坑':'兄坑','猫妖的诱惑':'猫妖',
 '萩萩公主':'萩萩','星界的纹章':'星纹','不吉波普':'不吉','拽妹黛薇儿':'黛薇','无限列车':'无列','我是江小白':'江白','大护法之黑花生':'黑花','秦岭神树':'秦岭','武神主宰':'武神','斗罗大陆3龙王传说':'龙王3',
 '长江图':'长江','练习曲':'练习','童年往事':'童往','笼民':'笼民','小森林 冬春篇':'小森冬','浅草小子':'浅草','第三个人':'三人','公寓':'公寓','荒蛮故事':'荒蛮','生人勿近':'生人','世界上最糟糕的人':'最糟',
 '敬启，父亲大人':'敬父','多谢款待':'多谢','来自北国':'北国','借枪':'借枪','青青河边草':'河草','Voice':'Voice','Life':'Life','巴里':'巴里','我为喜剧狂':'我喜',
 '火焰纹章：命运':'火纹命','北欧女神：蕾娜斯':'北女蕾','尼尔：伪装者':'尼伪','宵星传奇':'宵星','雨中冒险2':'雨冒2','武士零':'武零','战舰少女':'舰少','元气骑士前传':'元前','神魔之塔':'神魔','边狱巴士':'边狱',
 '中国体坛名将群像':'中体群','中国影视实力派群像':'中影群','中华戏曲曲艺名家群像':'戏曲群','日本体育明星群像':'日体群','日本影视音乐名家群像':'日影群','韩国体坛与演艺群像':'韩娱群','欧美电影导演名匠群像':'欧导群','世界体坛传奇群像':'世体群',
}
SHORT.update({k: v for k, v in {k: (''.join(ch for ch in k if ch.isalnum())[:4] or 'v334') for k in W}.items() if k not in SHORT})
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
        suf0 = SHORT.get(work, 'v334')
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
    print('renamed sample', [r[2] for r in ROWS if r[2] != r[9]][:25])
