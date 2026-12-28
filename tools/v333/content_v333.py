# -*- coding: utf-8 -*-
"""v333 内容数据：六品类新增 300 条 + 56 个新作品/名人合集档案。"""
import os, json, importlib.util
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
def _load(fn, base=D):
    spec = importlib.util.spec_from_file_location(fn[:-3] + '_' + str(abs(hash(base)) % 9999), os.path.join(base, fn))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
W = _load('works_v333.py').WORKS
_raw = []
for fn in ('data_manga_anime_v333.py', 'data_film_tv_v333.py', 'data_game_v333.py',
           'data_celeb_cn_v333.py', 'data_celeb_world_v333.py'):
    _raw.extend(_load(fn).ROWS)
CATMAP = {'movie': 'film', 'celeb': 'celebrity'}
WORKS = W
INV = '/home/user/Doubao/chats/38460879645333506/work/v332/existing_now.json'
_inv = json.load(open(INV, encoding='utf-8'))
OLD_NAMES = set(_inv['allNames'])
ALL_W_OLD = set(_inv['allWorks']) | set(_inv['workInfoKeys'])
REGION = {k: v['r'] for k, v in W.items()}
SHORT = {
 '魔法帽的工作室':'魔帽','单身宿舍连环泡':'单宿','武器种族传说':'武器','豌豆笑传':'豌豆','西游':'西游','Watchmen':'守望','V for Vendetta':'V字','Preacher':'传教','Sin City':'罪恶城',
 '魔神英雄传2':'魔神2','失落的宇宙':'失宇','热血最强':'热血强','蓝猫淘气3000问':'蓝猫','小糊涂神':'糊神','小虎还乡':'小虎','啵乐乐':'啵乐','The Owl House':'猫屋','Gravity Falls':'怪镇',
 '一点就到家':'一点','青红':'青红','破地狱':'破狱','小森林 夏秋篇':'小森','谈谈情跳跳舞':'跳舞','平成狸合战':'狸战','正义辩护人':'正辩','道熙呀':'道熙','十二怒汉1957':'怒汉57','辛德勒名单':'辛名单','曼克':'曼克',
 '天外飞仙':'飞仙','乌龙闯情关':'乌龙','陆小凤':'陆凤','人间四月天':'四月','利家与松':'利松','夏娃的诱惑':'夏娃','明成皇后':'明后','白宫群英':'白宫','无耻家庭':'无耻',
 '超级机器人大战α':'机战α','机战Z':'机战Z','机战OG':'机战OG','最终幻想：战略版':'FFT','勇者斗恶龙7':'DQ7','圣女战旗':'圣旗','部落与弯刀':'弯刀','轩辕剑外传：天之痕':'天痕','Nikke':'Nikke','骑马与砍杀':'骑砍',
 '中国现代文学名家群像':'现文群','中国流行乐坛实力唱将群像':'唱将群','中国导演群像':'中导群','日本当代作家群像':'日作群','韩流音乐与影视群像':'韩流群','欧美当代作家群像':'欧作群','欧美歌手群像':'欧歌群','好莱坞银幕名角群像':'好莱坞群',
}
SHORT.update({k: v for k, v in {k: (''.join(ch for ch in k if ch.isalnum())[:4] or 'v333') for k in W}.items() if k not in SHORT})
ROWS = []
_seen = set()
for x in _raw:
    if len(x) != 9:
        raise ValueError((x[2] if len(x) > 2 else x, len(x), x))
    cat, work, name, orig, title, role, rarity, tagline, bio = x
    cat = CATMAP.get(cat, cat)
    assert rarity in ('legendary', 'epic', 'mythic'), x
    assert work in REGION, work
    assert 60 <= len(bio) <= 120, (name, len(bio), bio)
    region = REGION[work]
    nm = name
    if nm in OLD_NAMES or nm in _seen:
        suf0 = SHORT.get(work, 'v333')
        cands = [suf0, suf0 + '版', suf0 + '组', suf0 + '卷', suf0 + '篇', suf0 + '档', suf0 + '集']
        nm = None
        for suf in cands:
            cand = '%s（%s）' % (name, suf)
            if cand not in OLD_NAMES and cand not in _seen:
                nm = cand; break
        if nm is None:
            n = 2
            suf = suf0
            while nm is None:
                cand = '%s（%s·%d）' % (name, suf, n)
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
    print('renamed sample', [r[2] for r in ROWS if r[2] != r[9]][:20])