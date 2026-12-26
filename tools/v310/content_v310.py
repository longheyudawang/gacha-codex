# -*- coding: utf-8 -*-
"""v310 内容数据：读取 data_a..e.json（354 条）与 works_v310.json（57 个新作品/合集），并对撞名条目加限定后缀。"""
import os, json, re
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
WORKS = json.load(open(os.path.join(D, 'works_v310.json'), encoding='utf-8'))
WORKS_ALL = json.load(open(os.path.join(D, 'works_all.json'), encoding='utf-8'))
INV = '/home/user/Doubao/chats/38460879645333506/work/v309/inventory.json'
OLD_NAMES = set(json.load(open(INV, encoding='utf-8'))['allNames'])
SHORT = {
 '火鸟':'火鸟','魔术快斗':'魔术快斗','四叠半神话大系':'四叠半','春宵苦短，少女前进吧！':'春宵苦短',
 '蝙蝠侠：黑暗骑士归来':'黑暗骑士归来','蝙蝠侠：致命玩笑':'致命玩笑','攻壳机动队1995':'1995',
 '海贼王 FILM RED':'FILM RED','电锯人 蕾塞篇':'蕾塞篇','灌篮高手 THE FIRST':'THE FIRST',
 'Dr.STONE 石纪元':'石纪元','芙莉莲':'芙莉莲','唐老鸭':'唐老鸭','恐龙战队':'恐龙战队','新哥斯拉':'新哥斯拉',
 '东方红魔乡':'红魔乡','东方妖妖梦':'妖妖梦','塞尔达传说：风之杖':'风之杖','超级马力欧阳光':'阳光',
 '火焰纹章 if':'火纹if','火焰纹章 圣魔之光石':'圣魔','勇者斗恶龙：创世小玩家2':'DQB2',
 '天地劫：神魔至尊传':'天地劫','孤岛惊魂4':'孤岛惊魂4','刺客信条：启示录':'启示录',
 '质量效应：仙女座':'仙女座','龙背上的骑兵3':'龙背3','极限脱出：9小时9人9扇门':'极限脱出',
 '银河战士 Prime':'Prime','英雄联盟':'英雄联盟','原神':'原神','崩坏：星穹铁道':'星穹铁道','明日方舟':'明日方舟',
 '中国电影导演群像':'导演','中国当代电视剧导演群像':'电视剧导演','中国当代音乐人群体':'音乐人',
 '中国现当代文学名家群像':'文学','中国科技与工程名家群像':'科学家','中国商业与互联网创新者群像':'企业家',
 '香港影视与文化名家群像':'香港影人','台湾流行音乐与文艺名家群像':'台湾艺人',
 '日本当代影视导演与演员群像':'日本影人','韩国当代影坛名家群像':'韩国影人','欧美电影名家群像':'欧美影人',
 '世界体育传奇群像':'体育传奇',
}
for k in WORKS_ALL:
    SHORT.setdefault(k, k)
ROWS = []
for fn in ('data_a.json','data_b.json','data_c.json','data_d.json','data_e.json'):
    for x in json.load(open(os.path.join(D, fn), encoding='utf-8')):
        assert x['rarity'] in ('legendary','epic','mythic'), x
        assert x['work'] in WORKS_ALL, x['work']
        region = WORKS_ALL[x['work']]['r']
        raw = x['name']
        name = raw
        if name in OLD_NAMES:
            suf = SHORT.get(x['work'], x['work'])
            name = '%s（%s）' % (raw, suf)
            n = 2
            while name in OLD_NAMES:
                name = '%s（%s·%d）' % (raw, suf, n); n += 1
        ROWS.append((x['cat'], x['work'], name, x['title'], x['role'], x['rarity'], x['tagline'], x['bio'], region, raw))
def _grp(r):
    if r in ('中国香港', '中国澳门', '中国台湾', '中国港澳台', '中国港台'): return '港澳台'
    if r in ('中国大陆', '日本', '韩国'): return r
    return '欧美及其他'
if __name__ == '__main__':
    print('total', len(ROWS), 'works', len(WORKS), 'cat', dict(Counter(x[0] for x in ROWS)))
    print('short/long', [(x[2], len(x[7])) for x in ROWS if not 60 <= len(x[7]) <= 120])
    print('dup name', [k for k, v in Counter(x[2] for x in ROWS).items() if v > 1])
    print('dup bio', len([k for k, v in Counter(x[7] for x in ROWS).items() if v > 1]))
    grc = Counter(_grp(x[8]) for x in ROWS)
    print('region', dict(grc), {k: round(v / len(ROWS) * 100, 1) for k, v in grc.items()}, 'ge25%', sum(1 for v in grc.values() if v >= len(ROWS) / 4))
    print('cat x region', Counter((x[0], _grp(x[8])) for x in ROWS))
