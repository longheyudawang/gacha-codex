# -*- coding: utf-8 -*-
"""v308 内容数据：从 data_*.txt 解析（work|name|title|role|rarity|tagline|bio）。"""
import os, json, re
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
FILES = [('manga', 'data_manga.txt'), ('anime', 'data_anime.txt'), ('film', 'data_film.txt'),
         ('tv', 'data_tv.txt'), ('game', 'data_game.txt'), ('celebrity', 'data_celeb.txt')]
WORKS = json.load(open(os.path.join(D, 'works_v308.json'), encoding='utf-8'))
REGION_BY_WORK = {k: v['r'] for k, v in WORKS.items()}
REGION_ALIAS = {'PLUTO冥王':'日本','異国迷路のクロワーゼ':'日本','黄昏少女X失忆':'日本','SAMURAI DEEPER KYO':'日本','百变狸猫':'日本','岁月的童话':'日本','空中ブランコ':'日本','怪化猫':'日本','老人Ｚ':'日本','桃色公寓':'欧美及其他','天堂的颜色':'欧美及其他','没关系是爱情啊':'韩国','非自然死亡':'日本','东京大饭店':'日本','凪的新生活':'日本','如果30岁还是处男，似乎就能成为魔法师':'日本','我是大哥大':'日本','边狱公司':'韩国','皇家骑士团':'日本','星之海洋2':'日本','凯瑟琳：浓郁口感':'日本','北欧女神':'日本','热血无赖':'中国香港','蔚蓝':'欧美及其他','428：被封锁的涩谷':'日本','新弹丸论破V3':'日本','超侦探事件簿：雾雨谜宫':'日本'}
ROWS = []
def _grp(r):
    if r in ('中国香港', '中国澳门', '中国台湾', '中国港澳台', '中国港台'): return '港澳台'
    if r in ('中国大陆', '日本', '韩国'): return r
    return '欧美及其他'
for cat, fn in FILES:
    for ln, line in enumerate(open(os.path.join(D, fn), encoding='utf-8'), 1):
        line = line.strip()
        if not line or line.startswith('#'): continue
        p = [x.strip() for x in line.split('|')]
        assert len(p) == 7, (fn, ln, len(p), line[:40])
        work, name, title, role, rarity, tagline, bio = p
        assert rarity in ('legendary', 'epic', 'mythic'), (fn, ln, rarity)
        region = REGION_BY_WORK[work] if work in REGION_BY_WORK else REGION_ALIAS[work]
        ROWS.append((cat, work, name, title, role, rarity, tagline, bio, region, name))
if __name__ == '__main__':
    print('total', len(ROWS), 'works', len(WORKS))
    print('cat', dict(Counter(x[0] for x in ROWS)))
    short=[(x[0],x[1],x[2],len(x[7]),x[7]) for x in ROWS if len(x[7])<60]
    long=[(x[0],x[1],x[2],len(x[7]),x[7][:55]) for x in ROWS if len(x[7])>120]
    print('short', len(short))
    for x in short: print('SHORT', x[0], x[1], x[2], x[3], x[4])
    print('long', len(long))
    for x in long: print('LONG', x[0], x[1], x[2], x[3], x[4])
    dupn=[k for k,v in Counter(x[2] for x in ROWS).items() if v>1]
    print('dup names within', dupn[:30])
    dupb=[k for k,v in Counter(x[7] for x in ROWS).items() if v>1]
    print('dup bios', dupb[:10])
    grc=Counter(_grp(x[8]) for x in ROWS); print('region', dict(grc), {k: round(v/len(ROWS)*100,1) for k,v in grc.items()})
    grcat=Counter((x[0], _grp(x[8])) for x in ROWS)
    print('cat x region', {k:{g:v for (a,g),v in grcat.items() if a==k} for k in ('manga','anime','film','tv','game','celebrity')})
    s=open(os.path.join(D,'..','..','web','index.html'),encoding='utf-8').read()
    OLD=set(re.findall(r'"name":"([^"]+)"',s))
    dup_old=[(x[0],x[1],x[2]) for x in ROWS if x[2] in OLD]
    print('dup vs existing', len(dup_old), dup_old[:80])
    m0=re.search(r'<script id="workInfo" type="application/json">(.*?)</script>',s,re.S)
    wi=json.loads(m0.group(1))
    OLDW=set(wi.keys())
    old_runtime=set(json.load(open('/home/user/Doubao/chats/38460879645333506/work/v307/inventory.json',encoding='utf-8'))['allWorks'])
    dupw=[k for k in WORKS if k in OLDW or k in old_runtime]
    print('dup works', len(dupw), dupw)
    print('new work keys vs wi', len([k for k in WORKS if k not in wi]))