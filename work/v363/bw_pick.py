# -*- coding: utf-8 -*-
"""v363：BWIKI（biligame）MediaWiki allimages 按词条名前缀找「立绘」文件，下载并体检。
用法: python3 bw_pick.py <wiki> <kind>   kind: idv | wukong | llcy
产出 work/v363/bw_<kind>.json 与 work/v363/bwimg/<file>
"""
import os, sys, json, re, time, requests, urllib.parse
from PIL import Image

ROOT = '/home/user/Doubao/chats/38460879645333506/gacha-site/'
W = ROOT + 'work/v363/'
os.makedirs(W + 'bwimg', exist_ok=True)
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124 Safari/537.36'}
API = 'https://wiki.biligame.com/%s/api.php'

IDV = ['杰克', '医生', '佣兵', '奥尔菲斯', '桑格莉娅', '红蝶', '祭司', '囚徒', '守墓人', '慈善家', '冒险家', '空军',
       '舞女', '大副', '邮差', '玩具商', '心理医生', '小说家', '哭泣小丑', '古董商', '作曲家', '啦啦队员', '使徒',
       '守夜人', '歌剧演员', '红夫人']
WUKONG = ['二郎神杨戬', '蜘蛛精', '百眼魔君', '弥勒佛', '亢金龙', '广谋', '灵虚子', '黑熊精', '天命人', '白衣秀士',
          '唐僧', '四妹', '黄风大圣', '紫蛛儿', '四姐', '金池长老', '虎先锋', '毒敌大王', '小黄龙', '灵吉菩萨']
LLCY = ['宫保鸡丁', '佛跳墙', '北京烤鸭', '麻婆豆腐', '龙井虾仁', '鱼香肉丝', '叫花鸡', '东坡肉', '回锅肉', '松鼠鳜鱼',
        '小笼包', '烧麦', '寿司', '天妇罗', '咖喱', '披萨', '汉堡', '薯条', '提拉米苏', '马卡龙', '布丁', '章鱼烧',
        '生鱼片', '饺子']


def api(wiki, params):
    for a in range(3):
        try:
            r = requests.get(API % wiki, params=params, headers=UA, timeout=30)
            if r.status_code == 200:
                return r.json()
        except Exception:
            pass
        time.sleep(0.6 + a)
    return {}


def files(wiki, prefix, limit=200):
    j = api(wiki, {'action': 'query', 'list': 'allimages', 'aiprefix': prefix, 'ailimit': limit,
                   'aiprop': 'url|size|mime', 'format': 'json'})
    return [x for x in (j.get('query', {}).get('allimages') or [])]


def score(name, want):
    """按文件名打分：优先「立绘」，排除三视图/图标/时装/涂鸦/头像等。"""
    n = name
    s = 0
    if '立绘' in n: s += 100
    if '海报' in n: s += 30
    if '角色' in n: s += 10
    bad = ['三视图', '图标', '涂鸦', '头像', '时装', '徽章', '涂鸦', '边框', '海报背景', '设定', '原画集', '剪影', '灰化', '表情']
    for b in bad:
        if b in n: s -= 200
    if want and n.startswith(want): s += 20
    if n.lower().endswith('.png'): s += 5
    return s


def main():
    wiki, kind = sys.argv[1], sys.argv[2]
    names = {'idv': IDV, 'wukong': WUKONG, 'llcy': LLCY}[kind]
    out = []
    for nm in names:
        fl = files(wiki, nm)
        fl.sort(key=lambda x: -score(x['name'], nm))
        cand = [x for x in fl if '立绘' in x['name'] and score(x['name'], nm) > 0][:4]
        rec = {'name': nm, 'cands': []}
        for f in cand:
            fn = re.sub(r'[^\w\u4e00-\u9fff.\-]+', '_', f['name'])
            dest = W + 'bwimg/%s_%s' % (kind, fn)
            size = None
            if not os.path.exists(dest):
                try:
                    r = requests.get(f['url'], headers=UA, timeout=40)
                    if r.status_code == 200 and len(r.content) > 5000:
                        open(dest, 'wb').write(r.content)
                except Exception:
                    pass
            if os.path.exists(dest):
                try:
                    im = Image.open(dest); size = im.size
                except Exception:
                    size = None
            if size:
                rec['cands'].append({'file': os.path.basename(dest), 'name': f['name'], 'url': f['url'],
                                     'desc': f.get('descriptionurl', ''), 'w': size[0], 'h': size[1]})
        print(nm, len(fl), '->', [(c['name'], c['w'], c['h']) for c in rec['cands']], flush=True)
        out.append(rec)
    json.dump(out, open(W + 'bw_%s.json' % kind, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
