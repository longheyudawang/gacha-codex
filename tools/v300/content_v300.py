# -*- coding: utf-8 -*-
"""v300 内容数据：从 data_*.txt 解析（work|name|title|role|rarity|tagline|bio）。"""
import os, json
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
FILES = [('manga','data_manga.txt'),('anime','data_anime.txt'),('film','data_film.txt'),
         ('tv','data_tv.txt'),('game','data_game.txt'),('celebrity','data_celeb.txt')]
REGION_BY_WORK = {}
for w in ['斗罗大陆2','妖神记','万古神帝','灵契']: REGION_BY_WORK[w] = '中国大陆'
for w in ['转生公主与天才千金的魔法革命','亚托莉','虞美人盛开的山坡','长腿叔叔','小公主莎拉','太阳王子霍尔斯']: REGION_BY_WORK[w] = '日本'
REGION_BY_WORK['斩神'] = '中国大陆'
for w in ['烈日灼心','记忆大师','烈火英雄','紧急救援','我和我的父辈','莫斯科行动','目中无人','东北警察故事','催眠大师']: REGION_BY_WORK[w] = '中国大陆'
REGION_BY_WORK['僵尸叔叔'] = '中国香港'
for w in ['柳舟记','五福临门','度华年','为有暗香来','承欢记','要久久爱','你比星光美丽']: REGION_BY_WORK[w] = '中国大陆'
for w in ['Dota2']: REGION_BY_WORK[w] = '美国'
for w in ['逃离塔科夫','荣耀战魂','彩虹六号围攻']: REGION_BY_WORK[w] = '俄罗斯'
for w in ['胡闹厨房2','无人深空','刺客信条起源','刺客信条黑旗','战锤40K星际战士2']: REGION_BY_WORK[w] = '英国'
for w in ['偶像大师灰姑娘','催眠麦克风','偶像星愿 IDOLiSH7','扭曲仙境']: REGION_BY_WORK[w] = '日本'
for w in ['中国大陆导演群像','中国大陆演员群像','中国大陆运动员群像','中国大陆文学与科学名家群像','中国大陆流行音乐人群像']: REGION_BY_WORK[w] = '中国大陆'
for w in ['日本导演与动画人群像','日本演员群像','日本音乐人与声优群像','日本体坛名将群像']: REGION_BY_WORK[w] = '日本'
for w in ['韩国导演与演员群像','韩国偶像与歌手群像']: REGION_BY_WORK[w] = '韩国'
for w in ['欧美导演与演员群像','欧美音乐人与作家群像','欧美体育与科学名人群像']: REGION_BY_WORK[w] = '美国'
for w in ['港澳台影视演员群像','港澳台流行音乐人群像']: REGION_BY_WORK[w] = '中国香港'
REGION_OVERRIDE = {'林青霞':'中国台湾','舒淇':'中国台湾','周杰伦':'中国台湾','王菲':'中国香港'}
ORIG_OVERRIDE = {'艾妮丝菲亚·温·帕雷提亚':'アニスフィア・ウィン・パレッティア','尤菲莉亚·玛赞塔':'ユフィリア・マゼンタ','伊莉雅·克拉尔':'イリア・コーラル','蕾妮·奥尔索普':'レイニ・オルソープ','阿尔加德·冯·帕雷提亚':'アルガルド・フォン・パレッティア','亚托莉':'アトリ','斑鸠夏生':'斑鳩夏生','神白水菜萌':'神白水菜萌','野岛龙司':'野島竜司','凯瑟琳':'キャサリン','松崎海':'松崎海','风间俊':'風間俊','松崎花':'松崎花','水沼史郎':'水沼史郎','立花洋子':'立花洋子','加藤悠司':'加藤悠司','茱蒂·艾伯特':'ジュディ・アボット','杰维斯·彭德尔顿':'ジャーヴィス・ペンドルトン','萨莉·麦克布莱德':'サリー・マクブライド','茱莉亚·彭德尔顿':'ジュリア・ペンドルトン','莱蒙·欧文':'レモン・アーヴィン'}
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
WORKS = json.load(open(os.path.join(D, 'works_v300.json'), encoding='utf-8'))
ITEMS_NORM = ROWS
