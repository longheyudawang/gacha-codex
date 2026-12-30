# -*- coding: utf-8 -*-
"""build_v363.py — v363 立绘专项：补缺（第五人格 14 / 阴阳师 7 / 料理次元 21 张官方公开立绘）
+ 纠错（火影忍者手游官方站 10 条低清→官方大图）。生成 web/art 新文件、art_map_v363.json、旧图归档。"""
import json, os, re, shutil, hashlib
from PIL import Image

ROOT = '/home/user/Doubao/chats/38460879645333506/gacha-site/'
WEB = ROOT + 'web/'
W = ROOT + 'work/v363/'
OUT_MAP = ROOT + 'tools/v363/art_map_v363.json'
RET = ROOT + 'work/artfill/retired/v363/'
os.makedirs(os.path.dirname(OUT_MAP), exist_ok=True)

IDV_OK = ['杰克', '医生', '佣兵', '红蝶', '祭司', '守墓人', '慈善家', '冒险家', '空军', '舞女', '大副', '邮差',
          '玩具商', '红夫人']
IDV_DESC = {
 '杰克': ('杰克（The Ripper）', '第五人格 wiki 文件:“杰克”立绘.png'),
 '医生': ('医生（艾米丽·黛儿）', '第五人格 wiki 文件:医生立绘.png'),
 '佣兵': ('佣兵（奈布·萨贝达）', '第五人格 wiki 文件:佣兵立绘.png'),
 '红蝶': ('红蝶（美智子）', '第五人格 wiki 文件:红蝶立绘.png'),
 '祭司': ('祭司（菲欧娜·吉尔曼）', '第五人格 wiki 文件:祭司立绘.png'),
 '守墓人': ('守墓人（安德鲁·克雷斯）', '第五人格 wiki 文件:守墓人立绘.png'),
 '慈善家': ('慈善家（库特·弗兰克）', '第五人格 wiki 文件:“慈善家”立绘.png'),
 '冒险家': ('冒险家（库特·弗兰克）', '第五人格 wiki 文件:冒险家立绘.png'),
 '空军': ('空军（玛尔塔·贝坦菲尔）', '第五人格 wiki 文件:空军立绘.png'),
 '舞女': ('舞女（玛格丽莎·泽莱）', '第五人格 wiki 文件:舞女立绘.png'),
 '大副': ('大副（何塞·巴登）', '第五人格 wiki 文件:大副立绘.png'),
 '邮差': ('邮差（维克多·格兰兹）', '第五人格 wiki 文件:邮差立绘.png'),
 '玩具商': ('玩具商（特雷西·列兹尼克）', '第五人格 wiki 文件:玩具商立绘.jpg'),
 '红夫人': ('红夫人（玛丽）', '第五人格 wiki 文件:红夫人立绘.png'),
}


def save_webp(src, num, long_side=None, q=90):
    im = Image.open(src)
    if im.mode not in ('RGBA', 'RGB'):
        im = im.convert('RGBA' if 'A' in im.mode or im.mode == 'P' else 'RGB')
    if long_side and max(im.size) > long_side:
        k = long_side / max(im.size)
        im = im.resize((max(1, int(im.size[0] * k)), max(1, int(im.size[1] * k))), Image.LANCZOS)
    if im.mode == 'RGBA':
        bg = Image.new('RGBA', im.size, (255, 255, 255, 255)); bg.alpha_composite(im); im = bg.convert('RGB')
    dest = WEB + 'art/%d.webp' % num
    im.save(dest, 'WEBP', quality=q, method=6)
    return 'art/%d.webp' % num, im.size, os.path.getsize(dest)


def main():
    # 清理上一次残留（保证编号连续）
    keep = set()
    files = sorted(os.listdir(WEB + 'art'))
    nums = [int(re.match(r'(\d+)\.webp', f).group(1)) for f in files if re.fullmatch(r'\d+\.webp', f)]
    NUM0 = max(nums) + 1
    print('NUM0', NUM0)
    for f in files:
        if re.fullmatch(r'\d+\.webp', f) and int(re.match(r'(\d+)\.webp', f).group(1)) >= NUM0:
            os.remove(WEB + 'art/' + f)

    fill, rebind = [], []
    num = NUM0

    # ---------- 补缺 ----------
    sel_idv = json.load(open(W + 'sel_idv.json', encoding='utf-8'))
    byfile = {}
    for x in sel_idv:
        byfile.setdefault(x['pref'], x)
    for pref in IDV_OK:
        x = byfile.get(pref)
        if not x:
            continue
        # 该 pref 对应的全部条目 id（含重复变体）
        ids = [y['id'] for y in sel_idv if y['pref'] == pref]
        f, size, nbytes = save_webp(W + 'bwimg/' + x['file'], num, long_side=1200, q=88)
        label, wiki_title = IDV_DESC[pref]
        src = 'wiki.biligame.com/dwrg/%s（第五人格 BWIKI 官方立绘，原文件 %s）' % (
            '文件:' + x['file'].split('_', 1)[1], x['file'].split('_', 1)[1])
        for i in ids:
            fill.append({'id': i, 'file': f, 'src': src, 'channel': 'BWIKI 第五人格',
                         'name': label, 'work': '第五人格'})
        print('fill', pref, f, size, nbytes, len(ids))
        num += 1

    other = json.load(open(W + 'sel_other.json', encoding='utf-8'))
    inv_missing = {x['name']: x for x in json.load(open(ROOT + 'work/v359/inventory.json'))['missing']}
    for o in other:
        if o['wiki'] == 'blhx':
            continue
        nm = o['name']
        f, size, nbytes = save_webp(W + 'bwimg/' + o['file'], num, long_side=None, q=90)
        work = {'yys': '阴阳师', 'llcy': '料理次元'}[o['wiki']]
        src = 'wiki.biligame.com/%s/文件:%s（%s BWIKI 官方立绘，原文件 %s）' % (o['wiki'], o['name'] + '.png', work, o['title'])
        ids = [v['id'] for v in inv_missing.values() if (v['name'] == nm or v['name'].startswith(nm)) and v['fromZh'] == work]
        for i in ids:
            fill.append({'id': i, 'file': f, 'src': src, 'channel': 'BWIKI ' + work, 'name': nm, 'work': work})
        print('fill', work, nm, f, size, nbytes, len(ids))
        num += 1

    # ---------- 纠错（火影官方站） ----------
    hy = json.load(open(W + 'sel_hyrz.json', encoding='utf-8'))
    os.makedirs(RET, exist_ok=True)
    rows = []
    for r in hy:
        oldrel = r['old'] if r['old'].startswith('art/') else 'art/' + os.path.basename(r['old'])
        oldpath = WEB + oldrel
        oldn = int(re.match(r'(\d+)', os.path.basename(oldrel)).group(1))
        shutil.copy2(oldpath, RET + 'old_%04d_%s.webp' % (oldn, r['id']))
        f, size, nbytes = save_webp(W + 'official/' + r['file'], num, long_side=None, q=92)
        src = 'hyrz.qq.com 火影忍者手游官网忍者图鉴 %s（官方立绘 bd1.png，%s）' % (r['url'], r['rzfmc'] or '常态')
        rebind.append({'id': r['id'], 'file': f, 'old': oldrel, 'old_n': oldn, 'old_w': r['ow'], 'old_h': r['oh'],
                       'new_w': size[0], 'new_h': size[1], 'bytes': nbytes, 'src': src,
                       'channel': 'hyrz.qq.com 官方', 'name': r['name'], 'work': '火影忍者'})
        rows.append((r, f, oldn, size, nbytes, oldpath))
        print('fix', r['id'], r['name'], r['ow'], r['oh'], '->', f, size, nbytes)
        num += 1

    data = {'version': 363, 'num0': NUM0, 'count': num - NUM0, 'fill': fill, 'rebind': rebind}
    json.dump(data, open(OUT_MAP, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('art files', num - NUM0, 'fill', len(fill), 'rebind', len(rebind))

    # MANIFEST
    L = ['# v363 立绘专项归档清单', '',
         '- 时间：2026-12-31', '- 本轮：补缺 %d 条 / %d 张；纠错 %d 条 / %d 张；新 art 编号 art/%04d.webp … art/%04d.webp' % (
             len(fill), len({x['file'] for x in fill}), len(rebind), len(rebind), NUM0, num - 1), '',
         '## 一、纠错（旧图已复制归档到此目录，web/art 原文件未删）', '',
         '| 条目 id | 名称 | 旧 art | 旧尺寸 | 新 art | 新尺寸 | 来源 |', '|---|---|---|---|---|---|---|']
    for r, f, oldn, size, nbytes, _ in rows:
        L.append('| %s | %s | art/%04d.webp | %dx%d | %s | %dx%d | %s |' % (
            r['id'], r['name'], oldn, r['ow'], r['oh'], f, size[0], size[1], r['url']))
    L += ['', '## 二、补缺（原为「暂无立绘 · 程序化档案卡」）', '',
          '| 条目 id | 名称 | 作品 | 新 art | 来源 |', '|---|---|---|---|---|']
    for x in fill:
        L.append('| %s | %s | %s | %s | %s |' % (x['id'], x['name'], x['work'], x['file'], x['src']))
    open(RET + 'MANIFEST.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('MANIFEST ok')


if __name__ == '__main__':
    main()
