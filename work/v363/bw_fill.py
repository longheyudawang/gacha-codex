# -*- coding: utf-8 -*-
"""v363：BWIKI 立绘抓取（补缺）。按名字尝试多种前缀，挑「……立绘.png」原图下载并体检。
用法: python3 bw_fill.py <wiki> <targets.json>
targets.json: [{"id","name","work","slug"?}]
产出 work/v363/fill_<wiki>.json
"""
import os, sys, json, re, time, requests
from PIL import Image

ROOT = '/home/user/Doubao/chats/38460879645333506/gacha-site/'
W = ROOT + 'work/v363/'
os.makedirs(W + 'bwimg', exist_ok=True)
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124 Safari/537.36'}
BAD = ['三视图', '图标', '涂鸦', '头像', '时装', '徽章', '边框', '设定', '剪影', '灰化', '表情', '海报', '壁纸', 'logo', 'Logo']


def allimg(wiki, prefix, limit=200):
    for a in range(3):
        try:
            r = requests.get('https://wiki.biligame.com/%s/api.php' % wiki,
                             params={'action': 'query', 'list': 'allimages', 'aiprefix': prefix,
                                     'ailimit': limit, 'aiprop': 'url|size', 'format': 'json'},
                             headers=UA, timeout=30)
            if r.status_code == 200:
                return r.json().get('query', {}).get('allimages') or []
        except Exception:
            pass
        time.sleep(0.6 + a)
    return []


def good(f):
    n = f['name']
    if '立绘' not in n:
        return False
    for b in BAD:
        if b in n:
            return False
    return True


def rank(f, nm):
    n = f['name']
    s = 0
    if n.replace('“', '').replace('”', '').startswith(nm): s += 20
    if n in ('%s立绘.png' % nm, '“%s”立绘.png' % nm): s += 60
    w, h = f.get('width', 0), f.get('height', 0)
    s += min(w * h / 400000, 40)
    if n.lower().endswith('.png'): s += 5
    return s


def main():
    wiki = sys.argv[1]
    tg = json.load(open(sys.argv[2], encoding='utf-8'))
    out = []
    for t in tg:
        nm = t.get('pref') or t['name']
        seen, cands = set(), []
        for p in [nm, '“%s”' % nm, t['name']] if t.get('pref') else [nm, '“%s”' % nm]:
            for f in allimg(wiki, p):
                if f['name'] in seen or not good(f):
                    continue
                seen.add(f['name']); cands.append(f)
        cands.sort(key=lambda f: -rank(f, nm))
        best = None
        for f in cands[:3]:
            fn = '%s_%s' % (wiki, re.sub(r'[^\w\u4e00-\u9fff.\-]+', '_', f['name']))
            dest = W + 'bwimg/' + fn
            if not os.path.exists(dest):
                try:
                    r = requests.get(f['url'], headers=UA, timeout=60)
                    if r.status_code == 200 and len(r.content) > 5000:
                        open(dest, 'wb').write(r.content)
                except Exception:
                    pass
            if os.path.exists(dest):
                try:
                    im = Image.open(dest); w, h = im.size
                except Exception:
                    continue
                if min(w, h) < 400:
                    continue
                best = {'id': t['id'], 'name': nm, 'work': t['work'], 'file': fn, 'fname': f['name'],
                        'url': f['url'], 'desc': f.get('descriptionurl', ''), 'w': w, 'h': h,
                        'mode': im.mode}
                break
        print(nm, '->', (best or {}).get('fname'), (best or {}).get('w'), (best or {}).get('h'), flush=True)
        if best:
            out.append(best)
    json.dump(out, open(W + 'fill_%s.json' % wiki, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('filled', len(out), '/', len(tg))


if __name__ == '__main__':
    main()
