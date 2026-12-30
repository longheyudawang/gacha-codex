# -*- coding: utf-8 -*-
"""v359 立绘采集器（萌娘百科 zh / mzh）：精确标题 → opensearch → 导语身份校验 → 下载体检 → pHash 查重 → WebP + 1:1 对比表
fix 模式（纠错）：要求新图面积 >= 旧图 1.5 倍、短边 >= 500，跳过与自身旧图的 pHash 判重
fill 模式（补缺）：要求短边 >= 400，pHash 与已入库全部立绘判重
用法: python3 collect_v359.py --pool fix --work 火影忍者 --limit 70
"""
import os, sys, json, re, io, time, argparse, unicodedata, glob, subprocess, tempfile, collections
import requests
from PIL import Image, ImageOps, ImageDraw, ImageFont
from concurrent.futures import ThreadPoolExecutor

ROOT = '/home/user/Doubao/chats/38460879645333506/gacha-site/'
WEB = ROOT + 'web/'
WORK = ROOT + 'work/v359/'
INV = WORK + 'inventory.json'
H = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124 Safari/537.36'}
APIS = ['https://zh.moegirl.org.cn/api.php', 'https://mzh.moegirl.org.cn/api.php']


def norm(s):
    s = unicodedata.normalize('NFKC', s or '').lower()
    return re.sub(r'[\s·•・:：\-—_/\\()（）\[\]【】《》<>「」『』!！?？.,，、~～\'"’“”]+', '', s)


def dhash(im):
    im = im.convert('L').resize((9, 8), Image.BILINEAR)
    px = list(im.getdata()); bits = 0
    for r in range(8):
        for c in range(8):
            bits = (bits << 1) | (1 if px[r * 9 + c] > px[r * 9 + c + 1] else 0)
    return bits


def _hash_one(p):
    try:
        return dhash(Image.open(p))
    except Exception:
        return None


def build_hash_cache(cp):
    if os.path.exists(cp):
        try:
            return json.load(open(cp))
        except Exception:
            pass
    files = sorted(glob.glob(WEB + 'art/*.webp'))
    with ThreadPoolExecutor(max_workers=6) as ex:
        hs = [h for h in ex.map(_hash_one, files, chunksize=64) if h is not None]
    json.dump(hs, open(cp, 'w'))
    return hs


def api(params, timeout=25):
    for a in range(3):
        for base in APIS:
            try:
                r = requests.get(base, params=params, headers=H, timeout=timeout)
                if r.status_code == 200:
                    return r.json()
            except Exception:
                pass
            time.sleep(0.4 + a)
    return {}


def opensearch(q):
    j = api({'action': 'opensearch', 'search': q, 'limit': 6, 'format': 'json'})
    return j[1] if isinstance(j, list) and len(j) > 1 else []


def intro(title):
    j = api({'action': 'query', 'titles': title, 'prop': 'extracts', 'exintro': 1, 'explaintext': 1,
             'format': 'json', 'formatversion': 2})
    try:
        return j['query']['pages'][0].get('extract', '') or ''
    except Exception:
        return ''


def pageimage(title):
    j = api({'action': 'query', 'titles': title, 'prop': 'pageimages', 'piprop': 'original', 'format': 'json'})
    try:
        p = list(j['query']['pages'].values())[0]
        return (p.get('original') or {}).get('source')
    except Exception:
        return None


def fetch(url, page=''):
    h = dict(H)
    if page:
        h['Referer'] = page
    for hh in (h, H):
        try:
            r = requests.get(url, headers=hh, timeout=30)
            if r.status_code == 200 and len(r.content) > 2000:
                return r.content
        except Exception:
            pass
    return None


def ocr(im):
    try:
        t = tempfile.NamedTemporaryFile(suffix='.png', delete=False); t.close()
        im.convert('RGB').save(t.name)
        out = subprocess.run(['tesseract', t.name, 'stdout', '-l', 'chi_sim+eng', '--psm', '11'],
                             capture_output=True, text=True, timeout=40).stdout
        os.unlink(t.name)
        return re.sub(r'\s+', '', out)
    except Exception:
        return ''


def work_key(work):
    w = re.sub(r'（[^）]*）|\([^)]*\)', '', work or '')
    w = re.split(r'[：:·,，、/]', w)[0].strip()
    return w[:6]


def process(x, hs, bound_imgs, outdir, mode):
    base = x['base']; work = x.get('fromZh') or ''
    rec = {'id': x['id'], 'name': x['name'], 'work': work, 'mode': mode,
           'old': x.get('art', ''), 'old_w': x.get('w', 0), 'old_h': x.get('h', 0)}
    cands = []
    j = api({'action': 'query', 'titles': base, 'prop': 'pageimages', 'piprop': 'original',
             'redirects': 1, 'format': 'json'})
    for p in ((j.get('query') or {}).get('pages') or {}).values():
        if p.get('missing') is not None and p.get('missing') == '':
            continue
        if 'missing' in p:
            continue
        src = (p.get('original') or {}).get('source')
        if src:
            cands.append((3, p.get('title') or base, src))
    if not cands:
        t = norm(base)
        for title in opensearch(base):
            tt = norm(title)
            sim = 0
            if tt == t: sim = 3
            elif t and (t in tt or tt in t) and abs(len(t) - len(tt)) <= 3: sim = 2
            if sim:
                src = pageimage(title)
                if src: cands.append((sim, title, src))
    if not cands:
        rec['reason'] = '无词条或无主图'; return None, rec
    wk = work_key(work)
    best = None
    for sim, title, src in sorted(cands, reverse=True)[:3]:
        tx = intro(title)
        if wk and wk in tx:
            best = (3, title, src, tx); break
        if best is None and norm(base)[:4] and norm(base)[:4] in norm(tx):
            best = (2, title, src, tx)
    if best is None:
        rec['reason'] = '导语未能校验身份'; return None, rec
    conf, title, src, tx = best
    rec.update(page='https://zh.moegirl.org.cn/' + requests.utils.quote(title), title=title, imgurl=src,
               conf=conf, intro=tx[:70], verified=bool(wk and wk in tx))
    if src in bound_imgs:
        rec['reason'] = '该图已入库'; return None, rec
    data = fetch(src, 'https://zh.moegirl.org.cn/')
    if not data:
        rec['reason'] = '图片下载失败'; return None, rec
    try:
        im = ImageOps.exif_transpose(Image.open(io.BytesIO(data))); im.load()
    except Exception:
        rec['reason'] = '解码失败'; return None, rec
    if im.format == 'GIF' and getattr(im, 'n_frames', 1) > 1:
        rec['reason'] = '动图'; return None, rec
    w, h = im.size
    mins = 400 if mode == 'fill' else 500
    if min(w, h) < mins:
        rec['reason'] = '短边 %d<%d' % (min(w, h), mins); return None, rec
    if mode == 'fix':
        olda = (x.get('w') or 0) * (x.get('h') or 0)
        if olda and w * h < olda * 1.5:
            rec['reason'] = '新图面积 %dx%d 不足旧图 1.5 倍' % (w, h); return None, rec
    if im.mode in ('RGBA', 'LA') or (im.mode == 'P' and 'transparency' in im.info):
        rgba = im.convert('RGBA'); base_im = Image.new('RGB', rgba.size, (255, 255, 255))
        base_im.paste(rgba, mask=rgba.getchannel('A'))
    else:
        base_im = im.convert('RGB')
    hh = dhash(base_im)
    if mode == 'fill':
        dup = sum(1 for v in hs if bin(v ^ hh).count('1') <= 4)
        if dup:
            rec['reason'] = 'pHash 与已入库重复'; return None, rec
    flags = []
    sm = base_im.resize((64, 64))
    g = sum(1 for px in sm.getdata() if px[1] > 170 and px[0] < 90 and px[2] < 110) / 4096.0
    if g > 0.30: flags.append('green%.0f%%' % (g * 100))
    sc = base_im.resize((min(1400, w), max(1, int(h * min(1400, w) / w))))
    txt = ocr(sc)
    if len(txt) >= 10: flags.append('OCR:' + txt[:20])
    fn = os.path.join(outdir, 'staging', x['id'] + '.webp')
    save_im = base_im
    if max(w, h) > 1800:
        r = 1800.0 / max(w, h); save_im = base_im.resize((round(w * r), round(h * r)), Image.LANCZOS)
    save_im.save(fn, 'WEBP', quality=88, method=6)
    rec.update(w=w, h=h, saved=list(save_im.size), bytes=os.path.getsize(fn), flags=flags,
               file='staging/%s.webp' % x['id'])
    return rec, None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--pool', default='fix', choices=['fix', 'fill'])
    ap.add_argument('--work', default='')
    ap.add_argument('--limit', type=int, default=70)
    ap.add_argument('--threads', type=int, default=6)
    ap.add_argument('--tag', default='run1')
    ap.add_argument('--ids', default='')
    a = ap.parse_args()
    outdir = WORK + 'collect_%s/' % a.tag
    os.makedirs(outdir + 'staging', exist_ok=True); os.makedirs(outdir + 'sheets', exist_ok=True)
    inv = json.load(open(INV, encoding='utf-8'))
    rows = [x for x in inv['all'] if (x['has'] if a.pool == 'fix' else not x['has'])]
    if a.ids:
        want = set(a.ids.split(','))
        rows = [x for x in rows if x['id'] in want]
    if a.work:
        want = set(a.work.split(','))
        rows = [x for x in rows if x.get('fromZh') in want]
    if a.pool == 'fix':
        rows = [x for x in rows if x['art'].startswith('art/') and x['w'] * x['h'] < 260000]
        rows.sort(key=lambda x: x['w'] * x['h'])
    else:
        rows.sort(key=lambda x: x['id'])
    rows = rows[:a.limit]
    print('pool', len(rows), flush=True)
    hs = build_hash_cache(WORK + 'art_hash.json')
    acc, rej = [], []
    t0 = time.time()
    with ThreadPoolExecutor(max_workers=a.threads) as ex:
        futs = [ex.submit(process, x, hs, set(), outdir, a.pool) for x in rows]
        for k, f in enumerate(futs):
            ok, bad = f.result()
            (acc if ok else rej).append(ok or bad)
            if (k + 1) % 10 == 0:
                print('done', k + 1, 'acc', len(acc), '%.0fs' % (time.time() - t0), flush=True)
    with open(outdir + 'cands.jsonl', 'w', encoding='utf-8') as f:
        for r in acc: f.write(json.dumps(r, ensure_ascii=False) + '\n')
    with open(outdir + 'reject.jsonl', 'w', encoding='utf-8') as f:
        for r in rej: f.write(json.dumps(r, ensure_ascii=False) + '\n')
    # 1:1 对比表（旧图 | 新图），fix 模式左右对照
    font2 = ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc', 12)
    CW, CH, COLS, ROWS = 700, 420, 2, 3; PER = COLS * ROWS
    for si in range(0, len(acc), PER):
        chunk = acc[si:si + PER]; sh = Image.new('RGB', (CW * COLS, CH * ROWS), (24, 24, 30))
        d = ImageDraw.Draw(sh)
        for j, e in enumerate(chunk):
            ox = (j % COLS) * CW; oy = (j // COLS) * CH
            half = (CW - 20) // 2
            if e['old']:
                try:
                    old = Image.open(WEB + e['old']).convert('RGB'); old.thumbnail((half, 300))
                    sh.paste(old, (ox + 6 + (half - old.width) // 2, oy + 6))
                except Exception:
                    pass
            im = Image.open(outdir + e['file']).convert('RGB'); im.thumbnail((half, 300))
            sh.paste(im, (ox + 14 + half + (half - im.width) // 2, oy + 6))
            d.text((ox + 6, oy + 320), '%s %s | %s' % (e['id'], (e['name'] or '')[:14], (e['work'] or '')[:10]),
                   font=font2, fill=(240, 225, 170))
            d.text((ox + 6, oy + 338), '旧 %dx%d → 新 %dx%d | %dKB | conf%d %s' % (
                e['old_w'], e['old_h'], e['w'], e['h'], e['bytes'] // 1024, e['conf'],
                'V' if e['verified'] else '-'), font=font2, fill=(180, 210, 240))
            d.text((ox + 6, oy + 356), (';'.join(e['flags']))[:60], font=font2, fill=(240, 160, 160))
            d.text((ox + 6, oy + 374), '→ %s' % e['title'][:26], font=font2, fill=(150, 220, 180))
            d.text((ox + 6, oy + 392), (e.get('intro') or '')[:52], font=font2, fill=(200, 200, 200))
        sh.save(outdir + 'sheets/cmp_%02d.jpg' % (si // PER + 1), quality=88)
    print(json.dumps({'pool': len(rows), 'acc': len(acc), 'rej': len(rej),
                      'sheets': (len(acc) + PER - 1) // PER,
                      'rej_reason': collections.Counter(r.get('reason', '') for r in rej).most_common(8),
                      'verified': sum(1 for r in acc if r['verified']),
                      'flags': sum(1 for r in acc if r['flags']),
                      'secs': round(time.time() - t0)}, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
