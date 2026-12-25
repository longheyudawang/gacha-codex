# -*- coding: utf-8 -*-
"""v301 内容数据：从 data_*.txt 解析（work|name|title|role|rarity|tagline|bio）。"""
import os, json
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
FILES = [('manga','data_manga.txt'),('anime','data_anime.txt'),('film','data_film.txt'),
         ('tv','data_tv.txt'),('game','data_game.txt'),('celebrity','data_celeb.txt')]
REGION_BY_WORK = {}
for w in ['斗罗大陆4 终极斗罗','万相之王','斗罗大陆：龙王传说','灵契','六爻','哈利波特：魔法觉醒','穿越火线：枪战王者','少前：云图计划','中国影视戏剧名家群像','中国音乐与舞蹈名家群像','中国文学与科学名家群像']: REGION_BY_WORK[w] = '中国大陆'
for w in ['Dr.STONE 石纪元','K-ON!','我家的女仆有够烦','鹿乃子乃子虎视眈眈','佐贺偶像是传奇 卷土重来','D4DJ First Mix','IDOLY PRIDE','终末列车去哪里？','恰如细语般的恋歌','祭品公主与兽之王','逆转检事2','逆转裁判456','拳皇13','饿狼传说：狼之城','月华剑士','最终幻想13','最终幻想7 核心危机 重聚','恶魔城 苍月十字架','侍魂 晓','凯瑟琳：浓郁口感','圣剑传说3 重制版','日本艺能与文体名家群像']: REGION_BY_WORK[w] = '日本'
REGION_BY_WORK['韩国影视与音乐名家群像'] = '韩国'
REGION_BY_WORK['港澳台影坛与乐坛名家群像'] = '中国香港'
for w in ['蓝甲虫','黑亚当','暗夜博士','蜘蛛夫人','猎人克莱文','巴比伦','时光之轮','暗影与骨','副总统','亢奋','美国恐怖故事','德军总部2：新巨像','死亡空间2','质量效应：传奇版','龙腾世纪2','恶灵附身2','欧美影坛与乐坛名家群像']: REGION_BY_WORK[w] = '美国'
REGION_BY_WORK['心跳漏一拍'] = '英国'
REGION_BY_WORK['巫师2：国王刺客'] = '波兰'
ORIG_OVERRIDE = {}
REGION_BY_WORK['赛博朋克2077'] = '波兰'
REGION_BY_WORK['黑神话：悟空'] = '中国大陆'
REGION_OVERRIDE = {}
ROWS = []
for cat, fn in FILES:
    for ln, line in enumerate(open(os.path.join(D, fn), encoding='utf-8'), 1):
        line = line.strip()
        if not line or line.startswith('#'): continue
        p = [x.strip() for x in line.split('|')]
        assert len(p) == 7, (fn, ln, len(p), line[:40])
        work, name, title, role, rarity, tagline, bio = p
        assert rarity in ('legendary','epic'), (fn, ln, rarity)
        if cat != 'celebrity':
            bio = '在《%s》的故事里，' % work + bio
        assert 60 <= len(bio) <= 120, (fn, ln, name, len(bio), bio)
        region = REGION_OVERRIDE.get(name) or REGION_BY_WORK.get(work)
        assert region, (fn, ln, work)
        ROWS.append((cat, work, name, title, role, rarity, tagline, bio, region, ORIG_OVERRIDE.get(name, name)))
assert len(set(x[2] for x in ROWS)) == len(ROWS), [k for k,v in Counter(x[2] for x in ROWS).items() if v>1]
assert len(set(x[7] for x in ROWS)) == len(ROWS), 'dup bio'
WORKS = json.load(open(os.path.join(D, 'works_v301.json'), encoding='utf-8'))
ITEMS_NORM = ROWS
