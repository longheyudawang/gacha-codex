# -*- coding: utf-8 -*-
"""v314 内容数据：六品类新增 + 新作品/名人合集档案。"""
import os, json, re, importlib.util
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
def _load(fn):
    spec = importlib.util.spec_from_file_location(fn[:-3], os.path.join(D, fn))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
W = _load('works_v314.py').WORKS
_raw = []
for fn in ('data_manga_anime.py', 'data_film_tv.py', 'data_game.py', 'data_celeb_cn.py', 'data_celeb_world.py'):
    _raw.extend(_load(fn).ROWS)
WORKS = W
INV = '/home/user/Doubao/chats/38460879645333506/work/v313/inventory_final.json'
OLD_NAMES = set(json.load(open(INV, encoding='utf-8'))['allNames'])
REGION = {k: v['r'] for k, v in W.items()}
REGION.update({'大金刚': '日本', '宝可梦 金/银': '日本', '宝可梦 朱/紫': '日本', '火焰纹章 圣战之系谱': '日本'})
SHORT = {
 # 漫画
 '湘南纯爱组': '湘南', '加油！吉塔斯': '吉塔斯', '灵异教师神眉': '神眉', '科学超电磁炮': '超电磁炮', '忍空': '忍空', '植木的法则': '植木',
 '魔奇少年': 'MAGI', '百分百感觉': '百分百', '雷神托尔': '雷神', '恶灵骑士': '恶灵', '刀锋战士': '刀锋',
 # 动画
 '宇宙海盗哈洛克': '哈洛克', '名侦探福尔摩斯': '名侦探', '蝙蝠侠：动画系列': '蝙蝠侠TAS', '超人：动画系列': '超人TAS', '霹雳猫': '霹雳猫',
 '希曼': '巨人', '马丁的早晨': '早晨', '神偷卡门': '卡门', '兔八哥': '乐一通', '三个和尚': '三个和尚',
 # 电影
 '李双双': '李双双', '祝福': '祝福', '我们村里的年轻人': '村里的年轻人', '最佳拍档': '最佳拍档', '古惑仔之人在江湖': '古惑仔',
 '风云雄霸天下': '风云', '赛德克·巴莱': '赛德克', '大菩萨岭': '大菩萨岭', '宫本武藏': '武藏', '望乡': '望乡', '热天午后': '热天午后',
 '将军号': '将军号', '西区故事': '西区故事',
 # 电视剧
 '篱笆·女人和狗': '篱笆', '便衣警察': '便衣', '过把瘾': '过把瘾', '冰上恋人': 'PRIDE', '东京仙履奇缘': '东京仙履', '101次求婚': '101次',
 '跟我说爱我': '说我爱你', '爱情白皮书': '白皮书', '魔女幼熙': '幼熙', '福尔摩斯探案集': '探案集', '星际之门': '星门', '绝望的主妇': '主妇',
 # 游戏
 '吃豆人': '吃豆人', '大金刚': '森喜刚', '最终幻想VI': 'FF6', '最终幻想XIV': 'FF14', '最终幻想XVI': 'FF16', '重装机兵': '重装机兵',
 '流星洛克人': '流星', '宝可梦 金/银': '金银', '宝可梦 朱/紫': '朱紫', '塞尔达传说：天空之剑': '天空之剑', '火焰纹章 圣战之系谱': '系谱',
 '暗黑破坏神III': '暗黑3', '星际争霸II': '星际2', '魔兽争霸III': '魔兽3', '创之轨迹': '创轨', '天之痕': '天之痕',
 # 名人合集
 '中国奥运冠军群像': '奥运冠军', '中国女排群像': '女排', '中国电影演员群像': '影人', '中国主持人群像': '主持人', '中国歌手群像': '歌手', '中国话剧演员群像': '话剧',
 '香港电影演员群像': '港影', '香港导演群像': '港导', '台湾电影导演群像': '台导', '日本电影演员群像': '日影', '日本音乐人群像': '日音',
 '韩国影视演员群像': '韩影', '韩国电影导演群像': '韩导', '世界足球明星群像': '足球', '世界篮球明星群像': '篮球', '世界网球名将群像': '网球',
 '欧美流行音乐人群像': '欧美音乐', '世界电影演员群像': '世界影人', '世界发明家与企业家群像': '发明家', '世界宇航员群像': '宇航员',
 '世界田径名将群像': '田径', '世界赛车手群像': '赛车', '英国演员群像': '英伦', '法国电影演员群像': '法国影人',
}
ROWS = []
for x in _raw:
    if len(x) != 9:
        continue
    cat, work, name, orig, title, role, rarity, tagline, bio = x
    assert rarity in ('legendary', 'epic', 'mythic'), x
    assert work in REGION, work
    region = REGION[work]
    raw = name; nm = raw
    if nm in OLD_NAMES:
        suf = SHORT.get(work, work)
        nm = '%s（%s）' % (raw, suf); n = 2
        while nm in OLD_NAMES:
            nm = '%s（%s·%d）' % (raw, suf, n); n += 1
    ROWS.append((cat, work, nm, title, role, rarity, tagline, bio, region, raw, orig))
def _grp(r):
    if r in ('中国香港', '中国澳门', '中国台湾', '中国港澳台', '中国港台'): return '港澳台'
    if r in ('中国大陆', '日本', '韩国'): return r
    return '欧美及其他'
if __name__ == '__main__':
    print('total', len(ROWS), 'works', len(WORKS), 'cat', dict(Counter(x[0] for x in ROWS)))
    print('bios bad', [(x[2], len(x[7])) for x in ROWS if not 60 <= len(x[7]) <= 120])
    print('dup name', [k for k, v in Counter(x[2] for x in ROWS).items() if v > 1])
    print('dup bio', [k for k, v in Counter(x[7] for x in ROWS).items() if v > 1])
    print('suffixed', len([(x[9], x[2]) for x in ROWS if x[9] != x[2]]), [(x[9], x[2]) for x in ROWS if x[9] != x[2]][:60])
    grc = Counter(_grp(x[8]) for x in ROWS)
    print('region', dict(grc), {k: round(v / len(ROWS) * 100, 1) for k, v in grc.items()}, 'ge25', sum(1 for v in grc.values() if v >= len(ROWS) / 4))
    print('cat x region', Counter((x[0], _grp(x[8])) for x in ROWS))
    print('works used', len(set(x[1] for x in ROWS)), 'works not used', [k for k in W if k not in set(x[1] for x in ROWS)])
    inv = json.load(open(INV, encoding='utf-8'))
    aw = set(inv['allWorks']); wi = set(inv['workInfoKeys'])
    print('work key collisions', [(k, k in aw, k in wi) for k in W if k in aw or k in wi])
    print('bio len dist', Counter(len(x[7]) // 10 * 10 for x in ROWS))