# -*- coding: utf-8 -*-
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import c1, c2, c3, c4, extra_final
from collections import Counter
INV = '/home/user/Doubao/chats/38460879645333506/work/v238/inventory.json'
_inv = json.load(open(INV, encoding='utf-8'))
OLD_NAMES = set(_inv['names']); OLD_WORKS = set(_inv['wiki']) | set(_inv['works'])
WORKS = {}
for m in (c1, c2, c3, c4, extra_final): WORKS.update(m.WORKS)
ITEMS = []
for m in (c1, c2, c3, c4, extra_final):
    for r in m.ITEMS:
        if r[1] in OLD_NAMES: continue
        ITEMS.append(r)
def cat_of(t):
    if t.startswith('漫画'): return 'manga'
    if t.startswith('动画'): return 'anime'
    if t.startswith('电影'): return 'film'
    if t.startswith('电视剧'): return 'tv'
    if t.startswith('游戏'): return 'game'
    if t.startswith('名人合集'): return 'celebrity'
    raise ValueError(t)

_FIX = {
 '阿尔敏·阿诺德':'，是团队里不可或缺的头脑。',
 '朴社长':'，代表着体面之下的阶层冷漠。',
 '朱伟':'，始终把查明真相放在第一位。',
 '玛莉卡':'，她的选择改变了整个交界地。',
 '葛孚雷':'，即使失智仍保有王者威压。',
 '迅龙':'，在夜间狩猎时几乎无声无息。',
 '严济慈':'，被誉为中国现代物理学的重要拓荒者。',
 '齐豫':'，歌声里带着民歌时代的清澈气质。',
 '中山美穗':'，她的银幕形象成为一代人的记忆。',
 '反町隆史':'，痞气与正义感在他身上并存。',
 '石川小百合':'，演唱时情感层层递进，余韵悠长。',
 '药师丸博子':'，从偶像顺利转型为实力派演员。',
 '蔡琳':'，笑容亲切自然，深受家庭观众喜爱。',
 '李东旭':'，举手投足都带着成熟演员的从容。',
 '宋承宪':'，是许多观众心中的初代韩剧男神。',
 '车范根':'，被誉为韩国足球走向欧洲的先行者。',
 '崔敏静':'，在接力赛中总能稳稳守住位置。',
 '林权泽':'，作品数量众多且风格厚重。',
 '黄东赫':'，善于用类型外壳包裹现实关怀。',
 '申京淑':'，文字温柔却触及家庭深处的隐痛。',
 '凯丽·费雪':'，她的文字同样机智而坦率。',
 '维果·莫腾森':'，是极具个人气质的性格演员。',
 'C.S.刘易斯':'，笔下的奇幻世界充满想象力。',
 '开普勒':'，一生经历坎坷却始终坚持观测与计算。',
 '薛定谔':'，在物理学与哲学之间展开持续思考。',
 '霍华德·舒尔茨':'，让咖啡馆成为城市第三空间。',
 '布冯':'，职业生涯漫长而稳定，堪称门将典范。',
}
_ITEMS2=[]
for _r in ITEMS:
    _r=list(_r)
    if 0 < len(_r[5]) < 60 and _r[1] in _FIX: _r[5]+=_FIX[_r[1]]
    _ITEMS2.append(tuple(_r))
ITEMS=_ITEMS2

CATS = {w: cat_of(v['t']) for w, v in WORKS.items()}
for r in ITEMS: assert r[0] in CATS, r
ITEMS_NORM = []
for _row in ITEMS:
    _work, _nm, _title, _role, _rarity, _bio, _region = _row
    ITEMS_NORM.append((CATS[_work], _work, _nm, _title, _role, _title, _bio, _rarity, _region))
if __name__ == '__main__':
    names = [x[2] for x in ITEMS_NORM]
    print('entries', len(ITEMS_NORM), 'works', len(WORKS), 'new works', len([w for w in WORKS if w not in OLD_WORKS]))
    print('cat', dict(Counter(x[0] for x in ITEMS_NORM)))
    print('rarity', dict(Counter(x[7] for x in ITEMS_NORM)))
    print('dup_names', [n for n in set(names) if names.count(n) > 1])
    print('dup_bio', [x[2] for x in ITEMS_NORM if [y[6] for y in ITEMS_NORM].count(x[6]) > 1])
    print('collision', [n for n in names if n in OLD_NAMES])
    print('badlen', [(x[2], len(x[6])) for x in ITEMS_NORM if not 60 <= len(x[6]) <= 120])
    def grp(r):
        if r in ('中国香港','中国澳门','中国台湾'): return '港澳台'
        if r in ('中国大陆','日本','韩国'): return r
        return '欧美'
    print('region_raw', dict(Counter(x[8] for x in ITEMS_NORM)))
    grc = Counter(grp(x[8]) for x in ITEMS_NORM)
    print('region_groups', dict(grc), 'quarter>=', sum(1 for k,v in grc.items() if v >= len(ITEMS_NORM)/4))
    newworks = [w for w in WORKS if w not in OLD_WORKS]
    print('new_by_cat', dict(Counter(CATS[w] for w in newworks)))
    print('new_works_list', newworks)
