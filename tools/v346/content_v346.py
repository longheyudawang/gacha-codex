# -*- coding: utf-8 -*-
import os, json, importlib.util, re
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
ROOT = '/home/user/Doubao/chats/38460879645333506'
def _load(fn):
    spec = importlib.util.spec_from_file_location(fn[:-3], os.path.join(D, fn))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
W = _load('works_v346.py').WORKS
_raw = []
for fn in ('chunk1_v346.py','chunk2_v346.py','chunk3_v346.py','chunk4_v346.py','chunk5_v346.py','chunk6_v346.py','chunk7_v346.py','chunk8_v346.py'):
    for line in _load(fn).DATA.splitlines():
        line = line.strip()
        if not line: continue
        p = line.split('|')
        assert len(p) == 9, (fn, len(p), p[:3])
        _raw.append(tuple(p))
CATMAP = {'movie': 'film', 'celeb': 'celebrity'}
_old = json.load(open(ROOT + '/work/v346/existing_v346.json', encoding='utf-8'))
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
 '原神':'中国大陆','崩坏：星穹铁道':'中国大陆','绝区零':'中国大陆','鸣潮':'中国大陆','明日方舟':'中国大陆','王者荣耀':'中国大陆',
 '英雄联盟':'中国大陆','第五人格':'中国大陆','阴阳师':'中国大陆','恋与深空':'中国大陆','光与夜之恋':'中国大陆','无限暖暖':'中国大陆',
 '重返未来1999':'中国大陆','宝可梦':'日本','塞尔达传说':'日本','仁医':'日本',
 '窃听风暴':'德国','博德之门3':'美国','巫师3':'波兰','赛博朋克2077':'波兰','荒野大镖客2':'美国','刺客信条':'法国','战神':'美国',
 '兹山鱼谱':'韩国','思悼':'韩国','王的男人':'韩国','暗杀':'韩国',
}
REGION.update(EXIST_REGION)

COLLIDE_KEYS = {'薰香花朵凛然绽放','女校之星','章鱼噼的原罪','一兆游戏'}
WORKS = {k: v for k, v in W.items() if k not in COLLIDE_KEYS}
SHORT = {
 '放学后失眠的你':'失眠','正相反的你与我':'正相反','小智是女孩啦':'小智','薰香花朵凛然绽放':'薰香','女校之星':'女校','章鱼噼的原罪':'章鱼噼','一兆游戏':'一兆',
 'BanG Dream MyGO':'MyGO','BanG Dream Ave Mujica':'Mujica','偶像大师 灰姑娘女孩':'灰姑娘','偶像大师 百万现场':'百万现场','LoveLive! 虹咲':'虹咲','LoveLive! Sunshine':'Sunshine',
 '赛马娘 第二季':'马娘2','假面骑士 龙骑':'龙骑','奥特曼 迪迦':'迪迦','雪中悍刀行 动画':'雪中动画','非人哉 大电影':'非人哉','罗小黑战记 电影':'罗小黑电影',
 '第一炉香':'炉香','草木人间':'草木','梅艳芳':'梅艳芳','临时劫案':'临时','永远的0':'永0','美国狙击手':'狙击手','学爸':'学爸',
 '窃听风暴':'窃听','兹山鱼谱':'鱼谱','思悼':'思悼','王的男人':'王男','暗杀':'暗杀',
 '招摇':'招摇','大唐荣耀':'唐荣','斛珠夫人':'斛珠','且试天下':'且试','安乐传':'安乐','骊歌行':'骊歌','听雪楼':'听雪','月上重火':'月火','两世欢':'两世',
 '天地剑心':'剑心','五月的青春':'五月','那年冬天风在吹':'那年冬','夜行书生':'夜行','公主的男人':'公主男','她的私生活':'私生活','黑色止血钳':'黑钳','花样少男少女':'花样','不结婚':'不婚','仁医':'仁医',
 '伊苏 菲尔盖纳':'菲尔盖纳','伊苏 塞尔塞塔':'塞尔塞塔','伊苏 达尔克':'达尔克','火焰纹章 无双':'FE无双','洛克王国 世界':'洛克世界','英雄传说 界之轨迹':'界轨',
 '宝可梦':'宝可梦','塞尔达传说':'塞尔达','博德之门3':'博德3','巫师3':'巫师3','赛博朋克2077':'2077','荒野大镖客2':'大镖客2','刺客信条':'刺客','战神':'战神',
 '中国建筑设计师群像':'建筑','中国数学名家群像':'数学','中国物理学家群像':'物理','中国相声演员群像':'相声','中国小品演员群像':'小品','中国编剧群像':'编剧','中国播音主持群像':'主持',
 '日本作曲家群像':'日作曲','日本推理作家群像':'日推理','日本建筑师群像':'日建筑','日本偶像团体群像':'日偶像','韩国作家群像':'韩作家',
 '拉美文学作家群像':'拉美文学','欧美哲学家群像':'哲学','欧美经济学家群像':'经济','欧美脱口秀演员群像':'脱口秀','世界魔术大师群像':'魔术',
 '世界拳坛名将群像':'拳坛','世界一级方程式车手群像':'F1','世界指挥家群像':'指挥','世界男高音群像':'男高音','世界钢琴家群像':'钢琴',
 '世界航海家群像':'航海','世界化学家群像':'化学','世界企业家群像':'企业家','世界探险家群像':'探险','世界设计师群像':'设计',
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
        suf0 = SHORT.get(work, 'v346')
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
    print('renamed', sum(1 for r in ROWS if r[2] != r[9]))
    print('dup bio', [b for b,c in Counter(r[7] for r in ROWS).items() if c>1][:5])
    print('dup names', len(set(r[2] for r in ROWS)) - len(ROWS))
    print('collide works', [k for k in W if k in ALL_W_OLD or k in _wi])
    print('works new', len(WORKS), list(WORKS))
    print('unreferenced works', [k for k in W if k not in set(r[1] for r in ROWS)])
    bad = [(r[2], len(r[7])) for r in ROWS if not 60 <= len(r[7]) <= 120]
    print('bad bio len', bad)