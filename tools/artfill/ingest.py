# -*- coding: utf-8 -*-
"""收件箱机械预筛：其他 AI 交回的 JSONL → 下载/体检/查重/OCR/对比表。
用法: python3 accept_return.py [inbox目录=inbox]
输入每行: {"id":"c163475","name":"...","work":"...","src":"https://...","alt":["..."],"page":"https://...","channel":"...","note":"","conf":"high"}
输出: staging/<id>.webp  accepted.jsonl  rejected.jsonl  sheets/cmp_XX.jpg  report.txt
不做终审：错配/同人/群像/带字仍需助手看 sheets 逐张确认。
"""
import os, sys, json, io, re, glob, hashlib, subprocess, tempfile
import requests
from PIL import Image, ImageOps, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
WORK = '/home/user/Doubao/chats/38460879645333506/work/artfill/ingest/'
WEB = '/home/user/Doubao/chats/38460879645333506/gacha-site/web/'
INV = '/home/user/Doubao/chats/38460879645333506/work/v273/inventory.json'
inv = {x['id']: x for x in json.load(open(INV, encoding='utf-8'))['missing']}
# 已入库 id 与 imgurl
bound_ids, bound_urls = set(), set()
for mp in glob.glob('/home/user/Doubao/chats/38460879645333506/gacha-site/tools/*/art_map.json'):
    try:
        for e in json.load(open(mp, encoding='utf-8')):
            if e.get('id'): bound_ids.add(e['id'])
            if e.get('imgurl'): bound_urls.add(e['imgurl'])
    except Exception:
        pass
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124 Safari/537.36'}
MIN_SIDE = 300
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
def build_hash_cache():
    cp = HERE + '/state/art_hash.json'
    files = sorted(glob.glob(WEB + 'art/*.webp'))
    if os.path.exists(cp) and os.path.getmtime(cp) >= max(os.path.getmtime(f) for f in files[-5:]):
        return json.load(open(cp))
    from concurrent.futures import ProcessPoolExecutor
    os.makedirs(HERE + '/state', exist_ok=True)
    with ProcessPoolExecutor(max_workers=8) as ex:
        hs = []
        for h in ex.map(_hash_one, files, chunksize=64):
            if h is not None: hs.append(h)
    json.dump(hs, open(cp, 'w'))
    return hs
def ham(a, b):
    return bin(a ^ b).count('1')
def ocr(im):
    try:
        tmp = tempfile.NamedTemporaryFile(suffix='.png', delete=False); tmp.close()
        im.convert('RGB').save(tmp.name)
        out = subprocess.run(['tesseract', tmp.name, 'stdout', '-l', 'chi_sim+eng', '--psm', '11'], capture_output=True, text=True, timeout=40).stdout
        os.unlink(tmp.name)
        txt = re.sub(r'\s+', '', out)
        return txt
    except Exception:
        return ''
def fetch(url, page=None):
    h = dict(UA)
    if page: h['Referer'] = page
    try:
        r = requests.get(url, headers=h, timeout=25, allow_redirects=True)
        if r.status_code == 200 and len(r.content) > 2000:
            return r.content, ''
    except Exception as e:
        err = str(e)[:80]
    else:
        err = 'HTTP %s' % r.status_code
    if page:
        try:
            r = requests.get(url, headers=UA, timeout=25, allow_redirects=True)
            if r.status_code == 200 and len(r.content) > 2000: return r.content, ''
        except Exception:
            pass
    return None, err or 'empty'
def main(indir):
    inbox = sorted(glob.glob(REPO + '/' + indir + '/*.jsonl')) + sorted(glob.glob(REPO + '/' + indir + '/*.json'))
    if not inbox:
        inbox = sorted(glob.glob(HERE + '/' + indir + '/*.jsonl')) + sorted(glob.glob(HERE + '/' + indir + '/*.json'))
    rows = []
    for fp in inbox:
        for ln in open(fp, encoding='utf-8'):
            ln = ln.strip()
            if not ln: continue
            try: rows.append(json.loads(ln))
            except Exception: pass
    print('inbox rows', len(rows), flush=True)
    hs = build_hash_cache() if rows else []
    os.makedirs(WORK + 'staging', exist_ok=True); os.makedirs(WORK + 'sheets', exist_ok=True)
    acc, rej, seen = [], [], set()
    for r in rows:
        i = str(r.get('id', '')).strip(); nm = r.get('name', '')
        if not i or i in seen: continue
        seen.add(i)
        if i not in inv: rej.append({'id': i, 'name': nm, 'reason': 'id 不在缺图清单'}); continue
        if i in bound_ids: rej.append({'id': i, 'name': nm, 'reason': 'id 已入库'}); continue
        urls = [u for u in [r.get('src')] + list(r.get('alt') or []) if u]
        ok = None; errs = []
        for u in urls[:3]:
            if u in bound_urls: errs.append('imgurl 已入库'); continue
            data, err = fetch(u, r.get('page'))
            if not data: errs.append(err); continue
            try:
                im = ImageOps.exif_transpose(Image.open(io.BytesIO(data)))
                im.load()
            except Exception:
                errs.append('decode'); continue
            w, h = im.size
            if min(w, h) < MIN_SIDE: errs.append('min_side %d<%d' % (min(w, h), MIN_SIDE)); continue
            rgba = im.convert('RGBA') if (im.mode in ('RGBA', 'LA') or (im.mode == 'P' and 'transparency' in im.info)) else None
            base = Image.new('RGB', im.size, (255, 255, 255)); base.paste(rgba, mask=rgba.getchannel('A')) if rgba else base.paste(im.convert('RGB'))
            hh = dhash(base); dup = sum(1 for x in hs if ham(x, hh) <= 4)
            if dup: errs.append('pHash 与已入库重复(%d)' % dup); continue
            flags = []
            # 绿幕/纯色占位
            small = base.resize((64, 64)); g = sum(1 for px in small.getdata() if px[1] > 170 and px[0] < 90 and px[2] < 110) / 4096.0
            if g > 0.30: flags.append('green%.0f%%' % (g * 100))
            txt = ocr(base.resize((min(1400, w), int(h * min(1400, w) / w)))) if max(w, h) >= 300 else ''
            if len(txt) >= 10: flags.append('OCR:%s' % txt[:24])
            if im.format == 'GIF' and getattr(im, 'n_frames', 1) > 1: flags.append('gif')
            if w < 400 or h < 400: flags.append('small')
            ok = dict(r, src=u, w=w, h=h, bytes=len(data), flags=flags, ocr=len(txt), fmt=im.format)
            # 存 staging webp
            if max(w, h) > 1600:
                rr = 1600.0 / max(w, h); base = base.resize((round(w * rr), round(h * rr)), Image.LANCZOS)
            base.save(WORK + 'staging/%s.webp' % i, 'WEBP', quality=82, method=6)
            ok['saved'] = list(base.size)
            break
        if ok: acc.append(ok)
        else: rej.append({'id': i, 'name': nm, 'work': r.get('work', ''), 'reason': '；'.join(errs) or '无可用 URL'})
    for fn, data in (('accepted.jsonl', acc), ('rejected.jsonl', rej)):
        with open(HERE + '/' + fn, 'w', encoding='utf-8') as f:
            for x in data: f.write(json.dumps(x, ensure_ascii=False) + '\n')
    # 对比表：6 张/页，左原图右 staging webp
    font = ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc', 14)
    font2 = ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc', 12)
    CW, CH, COLS, ROWS = 640, 360, 2, 3; PER = COLS * ROWS
    for f in glob.glob(HERE + '/sheets/cmp_*.jpg'): os.remove(f)
    for si in range(0, len(acc), PER):
        chunk = acc[si:si + PER]; sh = Image.new('RGB', (CW * COLS, CH * ROWS), (24, 24, 30)); d = ImageDraw.Draw(sh)
        for j, e in enumerate(chunk):
            ox = (j % COLS) * CW; oy = (j // COLS) * CH
            raw = Image.new('RGB', (e['w'], e['h']), (255, 255, 255)); raw.paste(Image.open(WORK + 'staging/%s.webp' % e['id']).convert('RGB'))
            raw.thumbnail((CW // 2 - 8, 310))
            sh.paste(raw, (ox + 4 + (CW // 2 - 8 - raw.width) // 2, oy + 6))
            sh.paste(raw, (ox + CW // 2 + 4 + (CW // 2 - 8 - raw.width) // 2, oy + 6))
            d.text((ox + 6, oy + 322), '%s %s | %s | %dx%d | %dKB | %s' % (e['id'], (e.get('name') or '')[:10], (e.get('work') or '')[:8], e['w'], e['h'], e['bytes'] // 1024, (';'.join(e['flags']))[:26]), font=font2, fill=(240, 225, 170))
        sh.save(HERE + '/sheets/cmp_%02d.jpg' % (si // PER + 1), quality=88)
    with open(WORK + 'report.txt', 'w', encoding='utf-8') as f:
        f.write('inbox=%d accepted=%d rejected=%d sheets=%d\n' % (len(rows), len(acc), len(rej), (len(acc) + PER - 1) // PER))
        for x in rej: f.write('REJ %s %s :: %s\n' % (x['id'], x.get('name', ''), x['reason']))
    print(open(WORK + 'report.txt', encoding='utf-8').read()[:3000])
if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'artfill/inbox')
