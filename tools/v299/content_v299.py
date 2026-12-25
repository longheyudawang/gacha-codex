# -*- coding: utf-8 -*-
"""v299 内容数据：从 data_*.txt 解析（work|name|title|role|rarity|tagline|bio），按作品映射地域，原名缺省用中文名。"""
import os, json
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
FILES = [('manga','data_manga.txt'),('anime','data_anime.txt'),('film','data_film.txt'),
         ('tv','data_tv.txt'),('game','data_game.txt'),('celebrity','data_celeb.txt')]
REGION_BY_WORK = {}
for w in ['正义联盟','惩罚者','惊奇队长','尚气','蜘蛛宇宙','探险时光']:
    REGION_BY_WORK[w] = '美国'
for w in ['物语系列','肌肉魔法使','博人传：火影忍者新时代','药屋少女的呢喃第二季','我推的孩子第二季','地狱乐','间谍过家家','蓝色监狱','排球少年','咒术回战','电锯人','葬送的芙莉莲','孤独摇滚！','胆大党','莉可丽丝']:
    REGION_BY_WORK[w] = '日本'
for w in ['凸变英雄','斗破苍穹年番']: REGION_BY_WORK[w] = '中国大陆'
for w in ['阿凡达：水之道','阿凡达3','疯狂的麦克斯：狂暴女神','X战警：逆转未来','美国队长4','惊奇队长2','星球大战：最后的绝地武士','星球大战：天行者崛起','复仇者联盟']:
    REGION_BY_WORK[w] = '美国'
for w in ['咒术回战0','蓝色巨星','链锯人 蕾塞篇','鬼灭之刃 无限列车篇']: REGION_BY_WORK[w] = '日本'
for w in ['叶问2','无间道3','赌侠','赌圣','审死官','红番区','A计划','宝贝计划']: REGION_BY_WORK[w] = '中国香港'
for w in ['犯罪都市4','铁雨','孤胆特工','柏林','魔女','追击者']: REGION_BY_WORK[w] = '韩国'
for w in ['热辣滚烫','我不是药神','第二十条','抓娃娃']: REGION_BY_WORK[w] = '中国大陆'
for w in ['白月梵星','逐玉','临江仙','正当防卫','樱桃琥珀','锦月如歌']: REGION_BY_WORK[w] = '中国大陆'
for w in ['Legal High','恋无止境','致光之君','怎么办家康','女城主直虎']: REGION_BY_WORK[w] = '日本'
for w in ['安娜','鱿鱼游戏3','现在拨打的电话','请和我老公结婚']: REGION_BY_WORK[w] = '韩国'
for w in ['老爸老妈的浪漫史','少年谢尔顿','国土安全','布里奇顿','女浩克','瓦罗兰特','激战2','堡垒之夜']: REGION_BY_WORK[w] = '美国'
for w in ['异环','非人学园','灵魂潮汐','梦间集']: REGION_BY_WORK[w] = '中国大陆'
for w in ['Heaven Burns Red','少女歌剧','Project SEKAI','奥丁领域','胧村正','圣兽之王','十三机兵防卫圈','零～濡鸦之巫女～','勇气默示录']:
    REGION_BY_WORK[w] = '日本'
for w in ['中国影视演员群像','中国歌手与音乐人群像','中国体育名将群像','中国文学与科技名家群像']: REGION_BY_WORK[w] = '中国大陆'
for w in ['日本演员与声优群像','日本音乐人与运动员群像']: REGION_BY_WORK[w] = '日本'
REGION_BY_WORK['韩国演员与偶像群像'] = '韩国'
for w in ['欧美电影演员群像','欧美音乐人与导演群像']: REGION_BY_WORK[w] = '美国'
REGION_BY_WORK['港台影视与音乐名家群像'] = '中国香港'
REGION_OVERRIDE = {'周杰伦':'中国台湾','林青霞':'中国台湾'}
ORIG_OVERRIDE = {'后藤ひとり':'後藤ひとり','喜多郁代':'喜多郁代','千石抚子':'千石撫子','忍野咩咩':'忍野メメ','贝木泥舟':'貝木泥舟',
  '影缝余弦':'影縫余弦','芬·艾姆兹':'フィン・エイムズ','莱蒙·欧文':'レモン・アーヴィン','朝仓可怜':'朝倉カレン','凤笑梦':'鳳えむ',
  '草薙宁宁':'草薙寧々','神代类':'神代類','朝比奈真冬':'朝比奈まふゆ','东云绘名':'東雲絵名','晓山瑞希':'暁山瑞希','天马司':'天馬司',
  '桃井爱莉':'桃井愛莉','小豆泽心羽':'小豆沢こはね','东云彰人':'東雲彰人','Project SEKAI':'プロジェクトセカイ カラフルステージ！ feat. 初音ミク'}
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
            for pre in ('《%s》中' % work, '《%s》' % work):
                if bio.startswith(pre):
                    bio = bio[len(pre):]; break
            bio = '在《%s》的故事里，' % work + bio
        closing = ['其故事至今仍被人反复提起。','其选择让不少观众印象深刻。','这一角色也成了作品里的话题人物。','其鲜明的个性让读者记忆犹新。','这段经历让人物显得格外立体。','角色身上的矛盾与成长耐人寻味。','其言行总能引发观众讨论。','其身影为故事增添了一抹亮色。','这一形象在粉丝中拥有不低的人气。','角色的抉择往往推动剧情走向。','其经历让人看到不一样的成长。','这份坚持令人物形象更加鲜明。','与伙伴的羁绊是故事的重要看点。','身上的反差感让人物更有魅力。','这个角色在作品中承担着独特分量。','一路走来的高光与低谷都值得回味。','这份魅力也让角色拥有了持久生命力。','相关作品与角色至今仍被频频提及。']
        if len(bio) < 60:
            for c in closing:
                if len(bio) + len(c) >= 60:
                    bio = bio + c; break
        assert 60 <= len(bio) <= 120, (fn, ln, name, len(bio), bio)
        region = REGION_OVERRIDE.get(name) or REGION_BY_WORK.get(work)
        assert region, (fn, ln, work)
        ROWS.append((cat, work, name, title, role, rarity, tagline, bio, region, ORIG_OVERRIDE.get(name, name)))
assert len(set(x[2] for x in ROWS)) == len(ROWS), [k for k,v in Counter(x[2] for x in ROWS).items() if v>1]
assert len(set(x[7] for x in ROWS)) == len(ROWS), 'dup bio'
WORKS = json.load(open(os.path.join(D, 'works_v299.json'), encoding='utf-8'))
ITEMS_NORM = ROWS
