# -*- coding: utf-8 -*-
import sys, os, json, re
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import c_manga, c_anime, c_film, c_tv, c_game, c_celeb1, c_celeb2, c_celeb3
INV = '/home/user/Doubao/chats/38460879645333506/work/v242/inventory.json'
_inv = json.load(open(INV, encoding='utf-8'))
OLD_NAMES = set(n.strip() for n in _inv['names'])
OLD_WORKS = set(_inv['wiki']) | set(_inv['works'])
_HTML = '/home/user/Doubao/chats/38460879645333506/gacha-site/web/index.html'
_s = open(_HTML, encoding='utf-8').read()
_m = re.search(r'const __V242_ITEMS__ = (\[.*?\]);\nconst __V242_CONTENT_NEW__', _s, re.S)
if _m:
    for _it in json.loads(_m.group(1)): OLD_NAMES.add(_it['name'])
_wm = re.search(r'<script id="workInfo" type="application/json">(.*?)</script>', _s, re.S)
if _wm:
    OLD_WORKS |= set(json.loads(_wm.group(1)).keys())

WORKS = {
'伍六七': {'t': '漫画 · 动作/喜剧', 'r': '中国大陆', 'y': '2018', 'd': '失去记忆的刺客伍六七在小鸡岛经营理发店，与伙伴们一起接下各种离奇委托。', 'w': '剪刀在手，任务不愁。', 'k': '国漫 / 刺客 / 喜剧 / 治愈'},
'五等分的新娘': {'t': '漫画 · 恋爱/校园', 'r': '日本', 'y': '2017', 'd': '成绩优秀的家庭教师与五胞胎姐妹相遇，在日常相处中一起寻找各自的未来。', 'w': '五份心意，一样珍贵。', 'k': '日漫 / 恋爱 / 校园 / 五胞胎'},
'政宗君的复仇': {'t': '漫画 · 恋爱/复仇', 'r': '日本', 'y': '2012', 'd': '曾因体弱被嘲笑的少年改头换面归来，想向当年的千金大小姐完成一场复仇。', 'w': '复仇计划，敌不过真心。', 'k': '日漫 / 恋爱 / 校园 / 喜剧'},
'哥布林杀手': {'t': '漫画 · 奇幻/冒险', 'r': '日本', 'y': '2016', 'd': '只接受哥布林讨伐委托的银级冒险者，用谨慎与战术保护新人、对抗巢穴。', 'w': '再弱小的敌人，也不能轻视。', 'k': '日漫 / 奇幻 / 冒险 / 哥布林'},
'樱花庄的宠物女孩': {'t': '漫画 · 青春/恋爱', 'r': '日本', 'y': '2010', 'd': '问题学生聚集的樱花庄迎来天才画家，少年少女在创作与生活中彼此扶持。', 'w': '樱花树下，每个人都有一场成长。', 'k': '日漫 / 青春 / 创作 / 恋爱'},
'我心里危险的东西': {'t': '漫画 · 校园/恋爱', 'r': '日本', 'y': '2018', 'd': '沉浸在黑暗幻想里的少年，与校园人气少女在图书室相遇，展开笨拙而真挚的初恋。', 'w': '危险的心动，悄悄靠近。', 'k': '日漫 / 校园 / 初恋 / 日常'},
'斩！赤红之瞳': {'t': '动画 · 奇幻/战斗', 'r': '日本', 'y': '2014', 'd': '少年加入夜袭暗杀组织，在腐败帝国的阴影中寻找改变国家的道路。', 'w': '以刀锋，斩开黑暗。', 'k': '日番 / 暗杀 / 帝具 / 战斗'},
'末日时在做什么？有没有空？可以来拯救吗？': {'t': '动画 · 奇幻/恋爱', 'r': '日本', 'y': '2017', 'd': '浮空岛武器仓库的管理员与妖精少女们，在注定短暂的时光里寻找幸福。', 'w': '哪怕结局注定，也想认真活过。', 'k': '日番 / 奇幻 / 妖精 / 治愈'},
'路人女主的养成方法': {'t': '动画 · 恋爱/喜剧', 'r': '日本', 'y': '2015', 'd': '高中生决心制作同人游戏，与画师、作家和不起眼的女主角一起追逐创作梦想。', 'w': '把心动，做成一部游戏。', 'k': '日番 / 恋爱 / 同人创作 / 校园'},
'埃罗芒阿老师': {'t': '动画 · 恋爱/喜剧', 'r': '日本', 'y': '2017', 'd': '轻小说作家与足不出户的少女插画师，在创作与日常中展开热闹的家庭喜剧。', 'w': '哥哥写小说，妹妹画插画。', 'k': '日番 / 轻小说 / 插画师 / 日常'},
'心理测量者': {'t': '动画 · 科幻/犯罪', 'r': '日本', 'y': '2012', 'd': '由系统量化心理状态的社会里，公安刑事课追查偏离指标的犯罪与人性阴影。', 'w': '当正义可以被测量。', 'k': '日番 / 科幻 / 刑侦 / 反乌托邦'},
'佛罗里达乐园': {'t': '电影 · 剧情/成长', 'r': '美国', 'y': '2017', 'd': '廉价汽车旅馆里的孩子与年轻母亲，在佛罗里达的夏日乐园边缘艰难生活。', 'w': '乐园之外，是现实的边界。', 'k': '欧美电影 / 独立电影 / 童年 / 社会'},
'迷失东京': {'t': '电影 · 剧情/爱情', 'r': '美国', 'y': '2003', 'd': '过气影星与迷茫的年轻女子在东京相遇，在陌生城市里分享短暂的孤独与理解。', 'w': '在异乡，听见彼此的心事。', 'k': '欧美电影 / 东京 / 孤独 / 都市'},
'婚姻故事': {'t': '电影 · 剧情/家庭', 'r': '美国', 'y': '2019', 'd': '一对戏剧工作者夫妻决定分开，在律师、孩子与回忆之间经历漫长而真实的离婚过程。', 'w': '爱过的人，如何好好告别。', 'k': '欧美电影 / 婚姻 / 家庭 / 表演'},
'伯德小姐': {'t': '电影 · 剧情/青春', 'r': '美国', 'y': '2017', 'd': '叛逆的高三女生渴望离开家乡，在友情、恋爱与母女冲突中摸索成长。', 'w': '想飞的心情，和舍不得的家。', 'k': '欧美电影 / 青春 / 母女 / 成长'},
'聚焦': {'t': '电影 · 剧情/新闻', 'r': '美国', 'y': '2015', 'd': '调查记者团队突破阻力，追查一桩被长期掩盖的宗教丑闻，并面对受害者的创伤。', 'w': '真相，需要有人坚持记录。', 'k': '欧美电影 / 新闻调查 / 群像 / 真实事件'},
'银翼杀手2049': {'t': '电影 · 科幻/悬疑', 'r': '美国', 'y': '2017', 'd': '复制人警探在追查旧案时发现身世线索，踏上寻找记忆与生命意义的旅程。', 'w': '记忆会骗人，心呢？', 'k': '欧美电影 / 赛博朋克 / 科幻 / 复制人'},
'焦土之城': {'t': '电影 · 剧情/战争', 'r': '加拿大', 'y': '2010', 'd': '双胞胎姐弟遵照母亲遗愿前往中东寻亲，在战乱记忆中揭开家族难以承受的真相。', 'w': '战争留下的，不只是废墟。', 'k': '欧美电影 / 战争 / 家庭 / 文学改编'},
'追击者': {'t': '电影 · 犯罪/惊悚', 'r': '韩国', 'y': '2008', 'd': '前刑警因手下接连失踪而独自追查，与冷酷凶手展开一场争分夺秒的追击。', 'w': '时间在流逝，生命也是。', 'k': '韩国电影 / 犯罪 / 追击 / 惊悚'},
'杀死伊芙': {'t': '电视剧 · 惊悚/谍战', 'r': '英国', 'y': '2018', 'd': '情报人员与职业女杀手彼此追踪、彼此吸引，在猫鼠游戏中展开危险又微妙的较量。', 'w': '追捕你的人，最懂你。', 'k': '欧美剧 / 谍战 / 女性 / 心理'},
'心灵猎人': {'t': '电视剧 · 犯罪/心理', 'r': '美国', 'y': '2017', 'd': '探员通过走访在押罪犯，研究连环犯罪心理，逐步建立行为分析的方法。', 'w': '理解黑暗，不等于成为黑暗。', 'k': '美剧 / 犯罪心理 / 访谈 / 纪实'},
'人生切割术': {'t': '电视剧 · 科幻/悬疑', 'r': '美国', 'y': '2022', 'd': '员工接受记忆分割手术，工作与生活成为两个互不相知的世界，直到异常开始出现。', 'w': '你愿意把一半自己交给公司吗？', 'k': '美剧 / 科幻 / 职场 / 悬疑'},
'我们的蓝调': {'t': '电视剧 · 生活/群像', 'r': '韩国', 'y': '2022', 'd': '济州岛上的居民与外来者在海边小镇相遇，各自承受生活的苦甜，也彼此温暖。', 'w': '海风很大，日子慢慢过。', 'k': '韩剧 / 群像 / 济州岛 / 治愈'},
'魔兽争霸3': {'t': '游戏 · 即时战略', 'r': '美国', 'y': '2002', 'd': '艾泽拉斯大陆上的联盟、部落与亡灵天灾交锋，英雄与军队共同书写史诗战役。', 'w': '王座之上，寒冰不化。', 'k': 'PC游戏 / RTS / 魔兽 / 经典'},
'彩虹六号：围攻': {'t': '游戏 · 战术射击', 'r': '美国', 'y': '2015', 'd': '攻防两队围绕加固墙面与人质目标展开室内战术对抗，干员技能与地图破坏是核心。', 'w': '每一面墙，都可能改变战局。', 'k': 'PC游戏 / 战术射击 / 干员 / 电竞'},
'马里奥奥德赛': {'t': '游戏 · 动作/平台', 'r': '日本', 'y': '2017', 'd': '马力欧与帽子精灵凯皮环游世界，借助附身能力阻止酷霸王的婚礼计划。', 'w': '戴上帽子，去世界的每个角落。', 'k': '主机游戏 / 马力欧 / 平台动作 / 冒险'},
'宝可梦 朱紫': {'t': '游戏 · 角色扮演/冒险', 'r': '日本', 'y': '2022', 'd': '帕底亚地区的学院生踏上寻宝之旅，在开放世界中收集宝可梦并挑战道馆。', 'w': '你的宝物，要自己去寻找。', 'k': '主机游戏 / 宝可梦 / 开放世界 / 收集'},
'火焰纹章：觉醒': {'t': '游戏 · 战略角色扮演', 'r': '日本', 'y': '2012', 'd': '伊里斯王子库洛姆率领自警团对抗外敌，与来自未来的战士共同改变命运。', 'w': '羁绊，就是改变未来的力量。', 'k': '掌机游戏 / 战棋 / 奇幻 / 群像'},
'鬼泣5': {'t': '游戏 · 动作/奇幻', 'r': '日本', 'y': '2019', 'd': '但丁、尼禄与V在恶魔树肆虐的城市中战斗，追查家族与恶魔力量的根源。', 'w': '恶魔猎人，不需要优雅。', 'k': '主机游戏 / 动作 / 恶魔 / 连招'},
'生化危机8': {'t': '游戏 · 生存恐怖', 'r': '日本', 'y': '2021', 'd': '伊森为了找回女儿深入神秘村庄，面对城堡领主与各种恐怖生物的追击。', 'w': '为了家人，普通人也会战斗到底。', 'k': '主机游戏 / 生存恐怖 / 村庄 / 第一人称'},
'霍格沃茨之遗': {'t': '游戏 · 动作角色扮演', 'r': '美国', 'y': '2023', 'd': '霍格沃茨学生探索古代魔法秘密，在课堂、禁林与村庄之间展开魔法冒险。', 'w': '城堡之外，还有更大的秘密。', 'k': '主机游戏 / 魔法世界 / 开放世界 / 冒险'},
}

def cat_of(t):
    if t.startswith('漫画'): return 'manga'
    if t.startswith('动画'): return 'anime'
    if t.startswith('电影'): return 'film'
    if t.startswith('电视剧'): return 'tv'
    if t.startswith('游戏'): return 'game'
    if t.startswith('名人合集'): return 'celebrity'
    raise ValueError(t)
CATS = {w: cat_of(v['t']) for w, v in WORKS.items()}
EXISTING_CATS = {'火凤燎原':'manga','伍六七':'manga','Re:从零开始的异世界生活':'anime','刀剑神域':'anime','教父':'film','泰坦尼克号':'film','盗梦空间':'film','星际穿越':'film','肖申克的救赎':'film','黑暗荣耀':'tv','鱿鱼游戏':'tv','琅琊榜':'tv','甄嬛传':'tv','知否知否应是绿肥红瘦':'tv','觉醒年代':'tv','父母爱情':'tv','原神':'game','崩坏：星穹铁道':'game','英雄联盟':'game','王者荣耀':'game','中国当代演员':'celebrity','中国当代体育名将':'celebrity','日本当代演艺名家':'celebrity','世界体坛名将':'celebrity','韩国影视名家':'celebrity','韩国偶像与音乐人':'celebrity','港台影视名家':'celebrity','港台流行乐坛名家':'celebrity','欧美当代演员群像':'celebrity','欧美当代导演群像':'celebrity','欧美当代乐坛新声':'celebrity'}
CATS.update(EXISTING_CATS)

ROWS = []
def parse(mod):
    out=[]
    for line in mod.ROWS.strip().splitlines():
        if not line.strip(): continue
        p=line.split('|'); assert len(p)==7, (mod.__name__, line[:40], len(p))
        out.append(tuple(p))
    return out
ROWS += parse(c_manga); ROWS += parse(c_anime)[:-2]; ROWS += parse(c_film)[:-2]; ROWS += parse(c_tv)
ROWS += parse(c_game); ROWS += parse(c_celeb1); ROWS += parse(c_celeb2); ROWS += parse(c_celeb3)

seen=set(); ITEMS=[]; DROPPED=[]; BAD=[]
for work,name,title,role,rarity,bio,region in ROWS:
    if name in OLD_NAMES or name in seen:
        DROPPED.append(name); continue
    if work not in CATS:
        BAD.append(('work',name,work)); continue
    if not (60 <= len(bio) <= 120): BAD.append(('len',name,len(bio))); continue
    seen.add(name); ITEMS.append((work,name,title,role,rarity,bio,region))
assert not BAD, BAD[:20]
assert len(set(x[5] for x in ITEMS)) == len(ITEMS), 'bio dup'
ITEMS_NORM=[]
for _work,_nm,_title,_role,_rarity,_bio,_region in ITEMS:
    ITEMS_NORM.append((CATS[_work], _work, _nm, _title, _role, _title, _bio, _rarity, _region))
USED_WORKS = {x[1] for x in ITEMS_NORM}

if __name__ == '__main__':
    cc=Counter(x[0] for x in ITEMS_NORM)
    print('rows',len(ROWS),'entries',len(ITEMS_NORM),'dropped',len(DROPPED),DROPPED[:20],'works',len(USED_WORKS),'new works',len(USED_WORKS-OLD_WORKS))
    print('cat',dict(cc)); print('region',dict(Counter(x[8] for x in ITEMS_NORM)))
    def grp(r):
        if r in ('中国香港','中国澳门','中国台湾'): return '港澳台'
        if r in ('中国大陆','日本','韩国'): return r
        return '欧美'
    grc=Counter(grp(x[8]) for x in ITEMS_NORM); print('groups',dict(grc),'quarter',len(ITEMS_NORM)/4,'>=q',sum(1 for v in grc.values() if v>=len(ITEMS_NORM)/4))
    print('rarity',dict(Counter(x[7] for x in ITEMS_NORM)))
    print('new works keys',sorted(USED_WORKS-OLD_WORKS))
    print('unused new works',sorted(set(WORKS)-OLD_WORKS-USED_WORKS))
