# -*- coding: utf-8 -*-
"""v363：从火影忍者手游官方站（hyrz.qq.com / ninja.hyrz.qq.com）取官方立绘 bd1.png，
与现有 art 做尺寸 + pHash 比对，产出候选清单与 1:1 对照表。"""
import os, json, re, time, unicodedata, collections
import requests
from PIL import Image
from concurrent.futures import ThreadPoolExecutor

ROOT = '/home/user/Doubao/chats/38460879645333506/gacha-site/'
WEB = ROOT + 'web/'
W = ROOT + 'work/v363/'
OUT = W + 'official/'
os.makedirs(OUT, exist_ok=True)
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124 Safari/537.36'}


def norm(s):
    s = unicodedata.normalize('NFKC', s or '')
    return re.sub(r'[\s·•・:：\-—_/\\()（）\[\]【】《》<>「」『』!！?？.,，、~～\'"’“”]+', '', s).lower()


def load(p):
    s = open(p, encoding='utf-8', errors='ignore').read()
    return json.loads(s[s.index('(') + 1:s.rindex(')')])['list']


def dhash(im):
    im = im.convert('L').resize((9, 8), Image.BILINEAR)
    px = list(im.getdata()); bits = 0
    for r in range(8):
        for c in range(8):
            bits = (bits << 1) | (1 if px[r * 9 + c] > px[r * 9 + c + 1] else 0)
    return bits


def ham(a, b):
    return bin(a ^ b).count('1')


def get(url, dest):
    for a in range(3):
        try:
            r = requests.get(url, headers=UA, timeout=30)
            if r.status_code == 200 and len(r.content) > 3000:
                open(dest, 'wb').write(r.content)
                im = Image.open(dest)
                return im.size, im.mode
        except Exception:
            pass
        time.sleep(0.5 + a)
    return None, None


def main():
    nin = load(W + 'nl_prod.json'); fash = load(W + 'fl_prod.json')
    pool = json.load(open(ROOT + 'work/v359/pool_v362_ids.json'))
    inv = {x['id']: x for x in json.load(open(ROOT + 'work/v359/inventory.json'))['all']}
    rows = [inv[i] for i in pool if i in inv and inv[i]['fromZh'] == '火影忍者']
    N, F = collections.defaultdict(list), collections.defaultdict(list)
    for e in nin:
        N[norm(e['rzzmc'])].append(e)
    for e in fash:
        F[norm(e['rzzmc'])].append(e)
    jobs = []
    for r in rows:
        nm = r['name']
        base, form = ([x.strip() for x in nm.split('·', 1)] + [''])[:2] if '·' in nm else (nm, '')
        c = []
        for e in N.get(norm(base), []):
            fmc = norm(e['rzfmc'])
            if not form or fmc == norm(form) or (fmc and fmc in norm(form)) or (norm(form) and norm(form) in fmc):
                c.append(('ninja', e))
        for e in F.get(norm(form), []):
            if norm(base) in norm(e['rzfmc']):
                c.append(('fashion', e))
        seen, uniq = set(), []
        for t, e in c:
            k = (t, str(e['rzwyID']))
            if k not in seen:
                seen.add(k); uniq.append((t, e))
        if uniq:
            jobs.append((r, uniq))
    print('matched', len(jobs), flush=True)

    def work(job):
        r, cands = job
        out = {'id': r['id'], 'name': r['name'], 'old': r['art'], 'old_w': r['w'], 'old_h': r['h'], 'cands': []}
        try:
            oldim = Image.open(WEB + r['art']); oh = dhash(oldim)
        except Exception:
            oh = None
        for t, e in cands:
            nid = str(e['rzwyID'])
            seg = 'ninja' if t == 'ninja' else 'shizhuang'
            url = 'https://ninja.hyrz.qq.com/hyrz/prod/%s/%s/bd1.png' % (seg, nid)
            dest = OUT + '%s_%s_%s.png' % (r['id'], seg, nid)
            size, mode = (None, None)
            if os.path.exists(dest):
                try:
                    im = Image.open(dest); size, mode = im.size, im.mode
                except Exception:
                    size = None
            if not size:
                size, mode = get(url, dest)
            if not size:
                continue
            nh = dhash(Image.open(dest))
            d = ham(oh, nh) if oh is not None else -1
            out['cands'].append({'type': t, 'nid': nid, 'url': url, 'file': os.path.basename(dest),
                                 'w': size[0], 'h': size[1], 'mode': mode, 'phash_d': d,
                                 'rzfmc': e.get('rzfmc'), 'rzzmc': e.get('rzzmc'), 'zx': e.get('rzzxd')})
        return out

    with ThreadPoolExecutor(max_workers=6) as ex:
        res = list(ex.map(work, jobs))
    json.dump(res, open(W + 'match_v363.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('done', len(res), 'with cands', sum(1 for x in res if x['cands']))
    print(json.dumps(collections.Counter(
        ('same' if x['cands'] and min(c['phash_d'] for c in x['cands']) <= 6 else
         'diff' if x['cands'] else 'none') for x in res), ensure_ascii=False))


if __name__ == '__main__':
    main()
