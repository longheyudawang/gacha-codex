# -*- coding: utf-8 -*-
"""v313 内容数据：六品类新增 + 新作品/名人合集档案。"""
import os, json, re, importlib.util
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
def _load(fn):
    spec = importlib.util.spec_from_file_location(fn[:-3], os.path.join(D, fn))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
W = _load('works_v313.py').WORKS
_raw = []
for fn in ('data_manga_anime.py', 'data_film_tv.py', 'data_game.py', 'data_celeb_cn.py', 'data_celeb_world.py', 'data_celeb_asia.py'):
    _raw.extend(_load(fn).ROWS)
WORKS = W
INV = '/home/user/Doubao/chats/38460879645333506/work/v312/inventory_final.json'
OLD_NAMES = set(json.load(open(INV, encoding='utf-8'))['allNames'])
REGION = {k: v['r'] for k, v in W.items()}
SHORT = {
 '带子雄狼': '带子雄狼', '修罗雪姬': '修罗雪姬', '小拳王': '小拳王', '热拳本色': '热拳本色', '美雪美雪': '美雪美雪', '虹色辣椒': '虹色辣椒', '铁人28号': '铁人28号',
 'Touch': 'Touch', 'Tari Tari': 'TariTari', '鸦KARAS': 'KARAS', '甜心战士': '甜心战士', '再造人卡辛': '再造人', '科学小飞侠': '小飞侠',
 '小兵张嘎': '小兵张嘎', '鸡毛信': '鸡毛信', '青春之歌': '青春之歌', '甲午风云': '甲午风云', '老井': '老井', '冰山上的来客': '冰山来客', '阿诗玛': '阿诗玛',
 '跛豪': '跛豪', '五亿探长雷洛传': '雷洛传', '阿郎的故事': '阿郎', '旺角卡门': '旺角卡门', '狮王争霸': '狮王争霸', '新警察故事': '新警察故事', '神话': '神话',
 '一夜风流': '一夜风流', '史密斯先生到华盛顿': '史密斯先生', '精神病患者': '精神病患者', '爱德华大夫': '爱德华大夫', '再见列宁': '再见列宁', '德州巴黎': '德州巴黎',
 '索拉里斯': '索拉里斯', '乡愁': '乡愁', '邮差': '邮差', '野菊之墓': '野菊之墓', '二十四只眼睛': '二十四只眼睛', '啊，野麦岭': '野麦岭', '夺命剑': '夺命剑', '无仁义之战': '无仁义',
 '上错花轿嫁对郎': '花轿', '鬼吹灯之精绝古城': '精绝古城', '血疑': '血疑', '排球女将': '排球女将', '同一屋檐下': '同一屋檐下', '小海女': '小海女',
 '我叫金三顺': '三顺', '咖啡王子1号店': '咖啡王子', '商道': '商道', '黄真伊': '黄真伊', '爱上女主播': '女主播',
 '超级马里奥兄弟': '马里奥兄弟', '街头霸王II': '街霸2', 'VR战士': 'VR战士', 'F-Zero': 'F-Zero', '瓦力欧制造': '瓦力欧制造', '光之神话': '光神话', '零': '零', '装甲核心': '装甲核心',
 '怒之铁拳': '怒之铁拳', '塞尔达传说：众神的三角力量': '众神三角', '火焰纹章外传': '火纹外传', '塞尔达传说：梦见岛': '梦见岛', '塞尔达传说：缩小帽': '缩小帽', '超级忍': '超级忍',
 '中国近现代文学名家群像': '现代文学', '中国电影导演名家群像': '华语导演', '中国配音演员群像': '配音', '中国摇滚音乐人群像': '摇滚', '中国书法名家群像': '书法',
 '中国航天科学家群像': '航天', '中国历史学家群像': '史学', '中国现当代画家群像': '国画', '中国作曲家群像': '作曲家', '中国建筑师群像': '建筑', '中国舞蹈名家群像': '舞蹈', '中国数学家群像': '数学',
 '世界建筑名家群像': '世界建筑', '世界物理学家群像': '物理', '世界数学名家群像': '世界数学', '世界哲学家群像': '哲学', '法国文学名家群像': '法国文学', '俄国文学名家群像': '俄国文学',
 '拉美文学名家群像': '拉美文学', '欧美作曲家群像': '古典音乐', '欧美时尚设计师群像': '时尚', '世界摄影师群像': '摄影', '世界音乐剧名家群像': '音乐剧', '美国文学名家群像': '美国文学',
 '英国文学名家群像': '英国文学', '德国文学名家群像': '德语文学', '日本文学名家群像': '日本文学', '日本电影导演群像': '日本导演', '日本动画导演群像': '动画导演', '韩国文学名家群像': '韩国文学',
 '香港歌手群像': '香港歌手', '台湾流行音乐人群像': '台湾音乐', '欧美及其他': '欧美',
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
    print('suffixed', [(x[9], x[2]) for x in ROWS if x[9] != x[2]])
    grc = Counter(_grp(x[8]) for x in ROWS)
    print('region', dict(grc), {k: round(v / len(ROWS) * 100, 1) for k, v in grc.items()}, 'ge25', sum(1 for v in grc.values() if v >= len(ROWS) / 4))
    print('cat x region', Counter((x[0], _grp(x[8])) for x in ROWS))
    print('works used', len(set(x[1] for x in ROWS)), 'works not used', [k for k in W if k not in set(x[1] for x in ROWS)])
    inv = json.load(open(INV, encoding='utf-8'))
    aw = set(inv['allWorks']); wi = set(inv['workInfoKeys'])
    print('work key collisions', [(k, k in aw, k in wi) for k in W if k in aw or k in wi])
    print('bio len dist', Counter(len(x[7]) // 10 * 10 for x in ROWS))