# -*- coding: utf-8 -*-
"""全自动立绘采集器（萌娘百科：精确标题 → opensearch 搜索 → 导语身份校验 → 下载体检 → pHash 查重 → WebP + 对比表）

用法：
  python3 tools/artfill/collect_moe.py --limit 600 [--pool new|all] [--threads 8] [--tag v274]
产出（work/artfill/<tag>/）：
  cands.jsonl   通过的候选（含 id/name/work/page/imgurl/w/h/flags/verified）
  reject.jsonl  被剔除及原因
  sheets/cmp_XX.jpg  6 张/页 1:1 对比表（助手终审用）
不写 web/、不改 index.html：终审通过后才由 patch 脚本统一编号注入。
"""
import os, sys, json, re, io, time, argparse, unicodedata, glob, subprocess, tempfile
import requests
from PIL import Image, ImageOps, ImageDraw, ImageFont
from concurrent.futures import ThreadPoolExecutor

ROOT = '/home/user/Doubao/chats/38460879645333506/gacha-site/'
INV = '/home/user/Doubao/chats/38460879645333506/work/v273/inventory.json'
WEB = ROOT + 'web/'
H = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124 Safari/537.36'}
API = 'https://mzh.moegirl.org.cn/api.php'
MIN_SIDE = 300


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


def build_hash_cache(cache_path):
    files = sorted(glob.glob(WEB + 'art/*.webp'))
    if os.path.exists(cache_path):
        try:
            return json.load(open(cache_path))
        except Exception:
            pass
    with ThreadPoolExecutor(max_workers=8) as ex:
        hs = [h for h in ex.map(_hash_one, files, chunksize=64) if h is not None]
    json.dump(hs, open(cache_path, 'w'))
    return hs


def api(params, timeout=25):
    for a in range(3):
        try:
            r = requests.get(API, params=params, headers=H, timeout=timeout)
            return r.json()
        except Exception:
            time.sleep(0.6 + a)
    return {}


def opensearch(q):
    j = api({'action': 'opensearch', 'search': q, 'limit': 6, 'format': 'json'})
    return j[1] if isinstance(j, list) and len(j) > 1 else []


def intro(title):
    j = api({'action': 'query', 'titles': title, 'prop': 'extracts', 'exintro': 1, 'explaintext': 1, 'format': 'json', 'formatversion': 2})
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


def process(x, hs, bound_imgs, outdir):
    name = x['name']; base = name.split(' · ')[0].strip()
    work = x.get('fromZh') or ''
    rec = {'id': x['id'], 'name': name, 'work': work, 'cls': x.get('clsName', '')}
    # 1) 精确标题
    cands = []
    j = api({'action': 'query', 'titles': base, 'prop': 'pageimages', 'piprop': 'original', 'redirects': 1, 'format': 'json'})
    pages = (j.get('query') or {}).get('pages') or {}
    for p in pages.values():
        if p.get('missing') is not None or p.get('missing') == '':
            continue
        src = (p.get('original') or {}).get('source')
        if src:
            cands.append((3, p.get('title') or base, src))
    # 2) opensearch 前缀搜索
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
    # 3) 导语身份校验：优先导语含作品名，其次导语含角色名
    wk = work_key(work)
    best = None
    for sim, title, src in sorted(cands, reverse=True)[:3]:
        tx = intro(title)
        if wk and wk in tx: best = (3, title, src, tx); break
        if best is None and norm(base)[:4] and norm(base)[:4] in norm(tx): best = (2, title, src, tx)
    if best is None:
        best = (1, cands[0][1], cands[0][2], '')
    conf, title, src, tx = best
    strict_title = (title == base) or title.startswith(base + '(') or title.startswith(base + '（') or title.startswith(base + '·')
    rec.update(page='https://zh.moegirl.org.cn/' + requests.utils.quote(title), title=title, imgurl=src, conf=conf,
               intro=tx[:60], verified=bool(wk and wk in tx), strict_title=bool(strict_title))
    if src in bound_imgs:
        rec['reason'] = '该图已入库'; return None, rec
    data = fetch(src, 'https://zh.moegirl.org.cn/')
    if not data:
        rec['reason'] = '图片下载失败'; return None, rec
    try:
        im = ImageOps.exif_transpose(Image.open(io.BytesIO(data))); im.load()
    except Exception:
        rec['reason'] = '解码失败'; return None, rec
    w, h = im.size
    if min(w, h) < MIN_SIDE:
        rec['reason'] = '短边 %d<%d' % (min(w, h), MIN_SIDE); return None, rec
    if im.mode in ('RGBA', 'LA') or (im.mode == 'P' and 'transparency' in im.info):
        rgba = im.convert('RGBA'); base_im = Image.new('RGB', rgba.size, (255, 255, 255)); base_im.paste(rgba, mask=rgba.getchannel('A'))
    else:
        base_im = im.convert('RGB')
    hh = dhash(base_im)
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
    if w < 500 or h < 500: flags.append('small')
    fn = os.path.join(outdir, 'staging', x['id'] + '.webp')
    save_im = base_im
    if max(w, h) > 1600:
        r = 1600.0 / max(w, h); save_im = base_im.resize((round(w * r), round(h * r)), Image.LANCZOS)
    save_im.save(fn, 'WEBP', quality=82, method=6)
    rec.update(w=w, h=h, saved=list(save_im.size), bytes=os.path.getsize(fn), flags=flags, file='staging/%s.webp' % x['id'])
    return rec, None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--limit', type=int, default=600)
    ap.add_argument('--pool', default='new', choices=['new', 'all'])
    ap.add_argument('--threads', type=int, default=8)
    ap.add_argument('--tag', default='v274')
    ap.add_argument('--inv', default=INV)
    ap.add_argument('--tried', action='store_true', help='跳过 work/artfill 其他 tag 已尝试过的 id')
    ap.add_argument('--keep-order', action='store_true', help='保持 inventory 中 missing 的顺序')
    ap.add_argument('--ids', default='', help='只处理逗号分隔的 id 列表')
    ap.add_argument('--id-from', default='', help='只处理 id >= 该值的条目')
    a = ap.parse_args()
    outdir = '/home/user/Doubao/chats/38460879645333506/work/artfill/%s/' % a.tag
    os.makedirs(outdir + 'staging', exist_ok=True); os.makedirs(outdir + 'sheets', exist_ok=True)
    inv = json.load(open(a.inv, encoding='utf-8'))['missing']
    bound_ids, bound_imgs = set(), set()
    for mp in glob.glob(ROOT + 'tools/*/art_map.json') + glob.glob(ROOT + 'tools/artfill/*/art_map.json'):
        try:
            for e in json.load(open(mp, encoding='utf-8')):
                if e.get('id'): bound_ids.add(e['id'])
                if e.get('imgurl'): bound_imgs.add(e['imgurl'])
        except Exception:
            pass
    pool = [x for x in inv if x['id'] not in bound_ids]
    if a.tried:
        tried_ids = set()
        base_dir = '/home/user/Doubao/chats/38460879645333506/work/artfill/'
        for pth in glob.glob(base_dir + '*/cands.jsonl') + glob.glob(base_dir + '*/reject.jsonl'):
            if pth.startswith(outdir):
                continue
            try:
                for line in open(pth, encoding='utf-8'):
                    try: tried_ids.add(json.loads(line)['id'])
                    except Exception: pass
            except Exception: pass
        pool = [x for x in pool if x['id'] not in tried_ids]
        print('tried_skip', len(tried_ids), flush=True)
    if a.id_from:
        pool = [x for x in pool if x['id'] >= a.id_from]
    if a.ids:
        want = set(a.ids.split(','))
        pool = [x for x in pool if x['id'] in want]
    if a.pool == 'new':
        pool = [x for x in pool if x['id'] >= 'c160000']
    if not a.keep_order:
        pool.sort(key=lambda x: x['id'], reverse=True)
    pool = pool[:a.limit]
    print('pool', len(pool), flush=True)
    hs = build_hash_cache('/home/user/Doubao/chats/38460879645333506/work/artfill_kit/state/art_hash.json')
    acc, rej = [], []
    t0 = time.time()
    with ThreadPoolExecutor(max_workers=a.threads) as ex:
        futs = [ex.submit(process, x, hs, bound_imgs, outdir) for x in pool]
        for k, f in enumerate(futs):
            ok, bad = f.result()
            if ok: acc.append(ok)
            else: rej.append(bad)
            if (k + 1) % 100 == 0:
                print('done', k + 1, 'acc', len(acc), '%.0fs' % (time.time() - t0), flush=True)
    with open(outdir + 'cands.jsonl', 'w', encoding='utf-8') as f:
        for r in acc: f.write(json.dumps(r, ensure_ascii=False) + '\n')
    with open(outdir + 'reject.jsonl', 'w', encoding='utf-8') as f:
        for r in rej: f.write(json.dumps(r, ensure_ascii=False) + '\n')
    # 对比表
    font2 = ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc', 12)
    CW, CH, COLS, ROWS = 640, 380, 2, 3; PER = COLS * ROWS
    for si in range(0, len(acc), PER):
        chunk = acc[si:si + PER]; sh = Image.new('RGB', (CW * COLS, CH * ROWS), (24, 24, 30)); d = ImageDraw.Draw(sh)
        for j, e in enumerate(chunk):
            ox = (j % COLS) * CW; oy = (j // COLS) * CH
            im = Image.open(outdir + e['file']).convert('RGB'); im.thumbnail((CW - 16, 300))
            sh.paste(im, (ox + (CW - im.width) // 2, oy + 6))
            d.text((ox + 8, oy + 312), '%s %s' % (e['id'], (e['name'] or '')[:14]), font=font2, fill=(240, 225, 170))
            d.text((ox + 8, oy + 330), '%s | %dx%d | %dKB | conf%d %s' % ((e['work'] or '')[:10], e['w'], e['h'], e['bytes'] // 1024, e['conf'], 'V' if e['verified'] else '-'), font=font2, fill=(180, 210, 240))
            d.text((ox + 8, oy + 348), (';'.join(e['flags']))[:52], font=font2, fill=(240, 160, 160))
            d.text((ox + 8, oy + 364), '→ %s' % e['title'][:24], font=font2, fill=(150, 220, 180))
        sh.save(outdir + 'sheets/cmp_%02d.jpg' % (si // PER + 1), quality=88)
    import collections
    print(json.dumps({'pool': len(pool), 'acc': len(acc), 'rej': len(rej),
                      'sheets': (len(acc) + PER - 1) // PER,
                      'rej_reason': collections.Counter(r.get('reason', '') for r in rej).most_common(6),
                      'verified': sum(1 for r in acc if r['verified']),
                      'with_flags': sum(1 for r in acc if r['flags']),
                      'secs': round(time.time() - t0)}, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
