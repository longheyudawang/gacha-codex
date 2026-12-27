# -*- coding: utf-8 -*-
"""v324 内容数据：六品类新增 + 新作品/名人合集档案。"""
import os, json, re, importlib.util
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
def _load(fn, base=D):
    spec = importlib.util.spec_from_file_location(fn[:-3], os.path.join(base, fn))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
W = _load('works_v324.py').WORKS
W323 = _load('works_v323.py', os.path.join(D, '..', 'v323')).WORKS
_raw = []
for fn in ('data_manga_anime_v324.py', 'data_film_tv_v324.py', 'data_game_v324.py', 'data_celeb_v324.py', 'data_celeb2_v324.py', 'data_celeb3_v324.py'):
    _raw.extend(_load(fn).ROWS)
WORKS = W
INV = '/home/user/Doubao/chats/38460879645333506/work/v323/inventory_v323.json'
OLD_NAMES = set(json.load(open(INV, encoding='utf-8'))['allNames'])
REGION = {k: v['r'] for k, v in W.items()}
SHORT = {
 '战国鬼才传': '战国', '诚如神之所说': '诚如', '血色星期一': '血色', '零秒出手': '零秒', '铁将纵横': '铁将', '霸刀': '霸刀',
 '天国降临': '天国', '内战': '内战', '无限手套': '手套', '阿斯特里克斯历险记': '阿斯特', '天使之卵': '天使卵', '地。关于地球的运动': '地。',
 '无限滑板': '滑板', '从零开始的异世界生活': 'Re0', '机动战士高达 闪光的哈萨维 剧场版': '哈萨维', '尼尔自动人形': '尼尔', '在下坂本有何贵干': '坂本',
 '彼方的阿斯特拉': '阿斯特拉', '爱死机': '爱死机', '杀破狼': '杀破狼', '导火线': '导火线', '新喜剧之王': '新喜', '刻在你心底的名字': '刻在',
 '瀑布': '瀑布', '月老': '月老', '1987：黎明到来的那一天': '1987', '铁线虫入侵': '铁线虫', '流感': '流感', '阿丽塔': '阿丽塔', '神奇动物': '神奇动物',
 '费城故事': '费城', '日落黄沙': '日落', '虎豹小霸王': '虎豹', '假面女郎': '假面', '寂静之海': '寂静', '海妖的呼唤': '海妖', '三时三餐': '三餐',
 '平清盛': '平清盛', '七人的秘书': '七秘书', '绝叫': '绝叫', 'dele': 'dele', '初恋': '初恋', '大山的女儿': '文秀', '唐朝诡事录之西行': '唐诡',
 '难兄难弟': '难兄', '新闻女王2': '新闻2', '影后': '影后', '八尺门的辩护人': '八尺门', '人选之人-造浪者': '造浪者',
 '最终幻想7：重制版': 'FF7R', '最终幻想7：重生': 'FF7RB', '合金装备崛起：复仇': '崛起', '塞尔达传说：织梦岛': '织梦岛', '银河战士Prime': 'Prime',
 '喷射战士2': '喷2', '真·三国无双：起源': '起源', '元梦之星': '元梦', '忘却前夜': '忘却', '异象回声': '异象', '超级马里奥：奥德赛': '奥德赛',
 '羊蹄山之魂': '羊蹄', '我的世界：地下城': 'MC地下', '火焰纹章：if': '火纹if', '宝可梦 剑': '剑', '宝可梦 紫': '紫',
 '中国电影演员群像（实力派篇）': '演员', '中国歌手群像（华语流行篇）': '歌手', '中国体育名将群像（田径游泳篇）': '田径游泳', '中国科学家与教育家群像': '科学家',
 '中国实业家群像': '实业家', '中国网络创作者群像': '创作者', '中国电视主持人群像': '主持人', '港澳台歌手与音乐人群像': '港台音乐',
 '日本声优群像（男声篇）': '日本声优', '日本流行音乐人群像': '日本音乐', '日本文学作家群像（近现代篇）': '日本文学', '韩国电影实力演员群像': '韩影演员',
 '韩国K-POP偶像群像': '韩偶像', '欧美电影演员群像（当代篇）': '欧美演员', '欧美音乐人群像（流行与摇滚）': '欧美音乐', '欧美文学作家群像': '欧美文学', '世界科学家群像': '科学家',
}
DROP = {'织田信长','丰臣秀吉','加藤明','折原玛雅','阿努','大鱼','格拉肖','拉法尔','约兰达','暗影','拉姆','碧翠丝','雷恩·艾姆','波德','帕斯卡','久世','凯特丽·拉法埃利','待贤门院璋子','常盘御前','委托人','恒美','杰西','扎克斯·菲尔','孙坚','宝琳','卡米拉','索妮亚','牡丹','饭田','下野纮','福山润','星野源','玉置浩二'}
_raw = [x for x in _raw if x[2] not in DROP]
ROWS = []
_seen = set()
for x in _raw:
    if len(x) != 9:
        raise ValueError(x)
    cat, work, name, orig, title, role, rarity, tagline, bio = x
    assert rarity in ('legendary', 'epic', 'mythic'), x
    assert work in REGION, work
    assert 60 <= len(bio) <= 120, (name, len(bio))
    region = REGION[work]
    nm = name
    if nm in OLD_NAMES or nm in _seen:
        suf = SHORT.get(work, work)
        nm = '%s（%s）' % (name, suf); n = 2
        while nm in OLD_NAMES or nm in _seen:
            nm = '%s（%s·%d）' % (name, suf, n); n += 1
    _seen.add(nm)
    ROWS.append((cat, work, nm, title, role, rarity, tagline, bio, region, name, orig))
def _grp(r):
    if r in ('中国香港', '中国澳门', '中国台湾', '中国港澳台', '中国港台'): return '港澳台'
    if r in ('中国大陆', '日本', '韩国'): return r
    return '欧美及其他'
if __name__ == '__main__':
    print('total', len(ROWS), 'works', len(WORKS), 'cat', dict(Counter(x[0] for x in ROWS)))
    print('bios bad', [(x[2], len(x[7])) for x in ROWS if not 60 <= len(x[7]) <= 120])
    print('dup name', [k for k, v in Counter(x[2] for x in ROWS).items() if v > 1])
    print('dup bio', [k for k, v in Counter(x[7] for x in ROWS).items() if v > 1])
    suf = [(x[9], x[2]) for x in ROWS if x[9] != x[2]]
    print('suffixed', len(suf), suf[:20])
    grc = Counter(_grp(x[8]) for x in ROWS)
    print('region', dict(grc), {k: round(v / len(ROWS) * 100, 1) for k, v in grc.items()}, 'ge25', sum(1 for v in grc.values() if v >= len(ROWS) / 4))
    print('cat x region', dict(Counter((x[0], _grp(x[8])) for x in ROWS)))
    print('cat counts', dict(Counter(x[0] for x in ROWS)))
    print('works used', len(set(x[1] for x in ROWS)), 'works not used', [k for k in W if k not in set(x[1] for x in ROWS)])
    inv = json.load(open(INV, encoding='utf-8'))
    aw = set(inv['allWorks']) | set(W323); wi = set(inv['workInfoKeys']) | set(W323)
    print('work key collisions', [(k, k in aw, k in wi) for k in W if k in aw or k in wi])