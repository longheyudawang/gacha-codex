# -*- coding: utf-8 -*-
"""v332 内容数据：六品类新增 400 条 + 89 个新作品/名人合集档案。"""
import os, json, importlib.util
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
def _load(fn, base=D):
    spec = importlib.util.spec_from_file_location(fn[:-3] + '_' + str(abs(hash(base)) % 9999), os.path.join(base, fn))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
W = _load('works_v332.py').WORKS
_raw = []
for fn in ('data_manga_anime_v332.py', 'data_film_tv_v332.py', 'data_game_v332.py',
           'data_celeb_cn_v332.py', 'data_celeb_world_v332.py'):
    _raw.extend(_load(fn).ROWS)
CATMAP = {'movie': 'film', 'celeb': 'celebrity'}
WORKS = W
INV = '/home/user/Doubao/chats/38460879645333506/work/v332/existing_now.json'
_inv = json.load(open(INV, encoding='utf-8'))
OLD_NAMES = set(_inv['allNames'])
ALL_W_OLD = set(_inv['allWorks']) | set(_inv['workInfoKeys'])
REGION = {k: v['r'] for k, v in W.items()}
SHORT = {
 '山海逆战':'山海','诸葛四郎':'四郎','无能的奈奈':'奈奈','勇者死了':'勇者死','宝石商理查德的谜鉴定':'宝石商','童话诸国':'童话','Y：最后一个男人':'末男','绿灯侠：重生':'灯侠重生','闪电侠：闪点':'闪点','神精榜':'神精榜',
 '叶罗丽':'叶罗丽','星学院':'星学院','围棋少年2':'围棋2','封神榜传奇':'封神','隋唐英雄传':'隋唐','续终物语':'续终','凭物语':'凭物语','亡念之扎姆德':'扎姆德','比利和曼迪':'比曼','星球大战：克隆人战争':'克隆战',
 '武士的一分':'武士一分','啊，荒野':'荒野','澄沙之味':'澄沙','古都':'古都','春琴抄':'春琴抄','潮骚':'潮骚','现在去见你':'见你','霜花店':'霜花店','奸臣':'奸臣','米纳里':'米纳里','只有你':'只有你','追风筝的人':'追风筝','革命之路':'革命路','美国X档案':'X档案','英国病人':'英病人','狗镇':'狗镇',
 '玛嘉烈与大卫':'玛嘉烈','爱·回家之开心速递':'开心速递','刑侦日记':'刑侦','还魂：光与影':'还魂','双甲路边摊':'双甲','便利店新星':'便利店','军师官兵卫':'官兵卫','国盗物语':'国盗','都市女孩':'都市女孩','星际迷航：发现号':'发现号','无垠的太空':'无垠','超市特工':'超市特工',
 '纸人2':'纸人2','百闻牌':'百闻牌','沙加开拓者':'沙加','龙战士3':'龙战士3','樱花大战3':'樱花3','大航海时代2':'大航海2','太阁立志传4':'太阁4','三国志9':'三国9','三国志10':'三国10','三国志12':'三国12','梦幻模拟战1':'梦战1','光明力量2':'光明2','梦幻模拟战5':'梦战5','女神异闻录Q':'女神Q','上古卷轴4：湮没':'湮没','德军总部：新秩序':'新秩序',
 '中国民营科技企业家群像':'民企群','中国航天员群像':'航天群','中国当代科学领军人物群像':'科学群','中国建筑与设计群像':'建筑群','中国电视节目主持人群像':'主持群','中国相声与曲艺名家群像':'曲艺群','中国舞蹈与舞台艺术家群像':'舞蹈群','中国电竞选手群像':'电竞群','中国男演员群像':'男演群','中国女演员群像':'女演群',
 '中国影视编剧群像':'编剧群','中国职业体育名将群像':'体坛群','中国网络文艺与科普创作者群像':'网创群','中国香港乐坛群星':'港乐群','中国台湾文学与剧场群像':'台文群','日本推理小说家群像':'日推群','韩国作者电影导演群像':'韩导群','美国科技企业家群像':'美科群','欧美现代艺术家群像':'艺术群','欧美当代设计大师群像':'设计群',
 '欧美流行天后群像':'天后群','欧美摇滚传奇群像':'摇滚群','欧美电影原声配乐名家群像':'配乐群','欧美高级时装设计师群像':'时装群','欧美体育传奇群像':'体育群',
}
SHORT.update({k: v for k, v in {k: (''.join(ch for ch in k if ch.isalnum())[:4] or 'v332') for k in W}.items() if k not in SHORT})
ROWS = []
_seen = set()
for x in _raw:
    if len(x) != 9:
        raise ValueError(x)
    cat, work, name, orig, title, role, rarity, tagline, bio = x
    cat = CATMAP.get(cat, cat)
    assert rarity in ('legendary', 'epic', 'mythic'), x
    assert work in REGION, work
    assert 60 <= len(bio) <= 120, (name, len(bio))
    region = REGION[work]
    nm = name
    if nm in OLD_NAMES or nm in _seen:
        suf0 = SHORT.get(work, 'v332')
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
    print('renamed sample', [r[2] for r in ROWS if r[2] != r[9]][:12])
