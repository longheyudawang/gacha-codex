# -*- coding: utf-8 -*-
"""v307 内容注入：六品类新条目与新增作品/合集档案。防重复执行。"""
import re, json, os, sys, hashlib
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(D, '..', '..'))
sys.path.insert(0, D)
import content_v307 as content
content.ITEMS_NORM = content.ROWS
HTML = os.path.join(ROOT, 'web', 'index.html')
s = open(HTML, encoding='utf-8').read()
assert '__V307_CONTENT_NEW__' not in s, 'v307 内容已注入'
anchor = 'window.__V306_CONTENT_ADDED__ = __V306_CONTENT_NEW__.length;'
assert s.count(anchor) == 1, s.count(anchor)
OLD = set(json.load(open('/home/user/Doubao/chats/38460879645333506/work/v307/existing_names.json'))) | set(re.findall(r'"name":"([^"]+)"', s))
m0 = re.search(r'(<script id="workInfo" type="application/json">)(.*?)(</script>)', s, re.S); assert m0
wi = json.loads(m0.group(2))
OLDW = set(wi.keys()) | set(json.load(open('/home/user/Doubao/chats/38460879645333506/work/v307/existing_works.json')))
seen = set(); rows = []; renamed = []; skipped = []
for r in content.ITEMS_NORM:
    r = list(r); cat = r[0]; work = r[1]; name = r[2]
    if name in OLD or name in seen:
        if cat != 'celebrity':
            skipped.append((cat, work, name)); continue
        suf = ['Ⅱ', 'Ⅲ', 'Ⅳ', 'Ⅴ', 'Ⅵ', 'Ⅶ', 'Ⅷ', 'Ⅸ', 'Ⅹ']
        base = name
        cand = '%s · %s' % (name, work); k = 0
        while cand in OLD or cand in seen:
            cand = '%s · %s%s' % (base, work, suf[k] if k < len(suf) else '(%d)' % (k + 2)); k += 1
        name = cand
        renamed.append((base, name))
    seen.add(name)
    rows.append((cat, work, name, r[3], r[4], r[5], r[6], r[7], r[8], r[9]))
print('skipped non-celeb dups', len(skipped))
assert len(rows) >= 300, len(rows)
assert len(set(x[2] for x in rows)) == len(rows), '重名'
assert len(set(x[7] for x in rows)) == len(rows), '简介重复'
bad = [(x[2], len(x[7])) for x in rows if not 60 <= len(x[7]) <= 120]
assert not bad, bad[:10]
for x in rows: assert x[1] in content.WORKS or x[1] in OLDW, x[1]
cc = Counter(x[0] for x in rows)
assert cc['manga'] > 0 and cc['anime'] > 0 and cc['film'] > 0 and cc['tv'] > 0 and cc['game'] >= 60 and cc['celebrity'] >= 80, cc
def _grp(r):
    if r in ('中国香港', '中国澳门', '中国台湾', '中国港澳台', '中国港台'): return '港澳台'
    if r in ('中国大陆', '日本', '韩国'): return r
    return '欧美及其他'
grc = Counter(_grp(x[8]) for x in rows)
assert all(grc[k] > 0 for k in ('中国大陆', '港澳台', '日本', '韩国', '欧美及其他')), grc
assert sum(1 for k, v in grc.items() if v >= len(rows)/4.0) >= 3, grc
grcat = Counter((x[0], _grp(x[8])) for x in rows)
new_work_keys = [k for k in content.WORKS if k not in wi]
assert len(new_work_keys) >= 20, len(new_work_keys)
print('total', len(rows), 'renamed', len(renamed), 'new_work_total', len(new_work_keys), 'cat', dict(cc), 'region', dict(grc))
print('cat x region', {k: {g: v for (a, g), v in grcat.items() if a == k} for k in ('manga','anime','film','tv','game','celebrity')})
print('renamed', [r[1] for r in renamed][:40])
STYLE = {'manga': ('#c8553d', '◈', '漫画'), 'anime': ('#7a5ac9', '◆', '动画'), 'film': ('#2f6fb0', '❖', '电影'),
    'tv': ('#3f8f7a', '✦', '电视剧'), 'game': ('#d08a2c', '⚔', '游戏'), 'celebrity': ('#b8860b', '☆', '名人')}
STARS = {'mythic': 5, 'legendary': 4, 'epic': 3}
ids = [int(x) for x in re.findall(r'"id":"c(\d+)"', s)]
start = max(ids) + 1; max_id_num = max(ids)
print('start id', start, 'existing max', max_id_num)
items = []
for k, (cat, work, name, title, role, rarity, tagline, bio, region, orig) in enumerate(rows):
    color, icon, cls_name = STYLE[cat]; n = start + k
    st = [72, 72, 72, 72, 72, 72]
    if rarity == 'legendary': st = [78, 78, 78, 78, 78, 78]
    if rarity == 'mythic': st = [84, 84, 84, 84, 84, 84]
    if role in ('主角', '主要角色', '主要人物', '核心角色', '代表'): st = [82, 80, 82, 80, 82, 82]
    items.append({'id': 'c%d' % n, 'name': name, 'zh': name, 'from': work, 'fromZh': work,
        'rarity': rarity, 'stars': STARS.get(rarity, 3), 'title': title, 'role': role,
        'tagline': tagline, 'bio': re.sub(r'。{2,}', '。', bio), 'cls': cat, 'clsName': cls_name,
        'channel': cls_name, 'color': color, 'icon': icon, 'img': '', 'al': '',
        'src': '暂无立绘 · 程序化档案卡（待补官方公开立绘）；文字资料由本项目按公开资料整理',
        'faction': work, 'stats': st, 'cat': cat, 'orig': orig, 'region': region})
proto_id = 'c%d' % max_id_num
block = '''
/* v307-content：v307 六品类扩充（%d 条原创条目，%d 个新增作品/名人合集档案，六品类与多地域覆盖，零重复、零生成） */
const __V307_ITEMS__ = %s;
const __V307_CONTENT_NEW__ = [];
(function () {
  const t = CONFIG.items.find((x) => x && x.id === '%s') || CONFIG.items.find((x) => x && x.source);
  if (!t) return;
  const proto = Object.getPrototypeOf(t);
  const set = (o, k, v) => Object.defineProperty(o, k, { value: v, writable: true, configurable: true, enumerable: true });
  for (const o of __V307_ITEMS__) {
    const it = Object.create(proto);
    Object.assign(it, t);
    set(it, 'id', o.id); set(it, 'cardKey', o.id); set(it, 'name', o.name); set(it, 'zh', o.zh);
    set(it, 'from', o.from); set(it, 'work', o.fromZh); set(it, 'zhFrom', o.fromZh);
    set(it, 'fav', 0); set(it, 'al', o.al); set(it, 'artUrl', ''); set(it, 'portrait', ''); set(it, 'img', ''); set(it, 'portraitFile', '');
    set(it, 'rarity', o.rarity); set(it, 'stars', o.stars); set(it, 'base', ''); set(it, 'form', ''); set(it, 'kind', ''); set(it, 'grade', ''); set(it, '__formAlias', 1);
    set(it, 'cls', o.cls); set(it, 'clsName', o.clsName); set(it, 'curated', true); set(it, 'cat', 'curated');
    set(it, 'title', o.title); set(it, 'role', o.role); set(it, 'bio', o.bio); set(it, 'description', o.bio); set(it, 'quote', ''); set(it, 'tagline', o.tagline);
    set(it, 'orig', o.orig); set(it, 'jp', o.orig); set(it, 'region', o.region); set(it, 'cv', ''); set(it, 'stand', '—'); set(it, 'page', '');
    set(it, 'meme', ''); set(it, 'weight', 1); set(it, 'color', o.color); set(it, 'icon', o.icon);
    set(it, 'nameSub', ''); set(it, 'zhSub', ''); set(it, 'faction', o.faction); set(it, 'stats', o.stats); set(it, 'skills', []);
    set(it, 'source', Object.assign({}, t.source, { channel: o.channel, art: o.src, image: o.src,
      rights: '角色与作品版权归原作者及版权方所有；本条目暂无立绘，使用程序化星轨档案卡展示。',
      text: '条目介绍为本项目按公开资料整理演绎，非官方设定。' }));
    set(it.source, 'form', ''); set(it.source, 'kind', ''); set(it.source, 'work', o.fromZh);
    __V307_CONTENT_NEW__.push(it);
  }
})();
CONFIG.items = CONFIG.items.concat(__V307_CONTENT_NEW__).filter((it) => !__PRUNE_IDS__.has(it.id));
window.__V307_CONTENT_ADDED__ = __V307_CONTENT_NEW__.length;
''' % (len(items), len(new_work_keys), json.dumps(items, ensure_ascii=False, separators=(',', ':')), proto_id)
s = s.replace(anchor, anchor + block, 1)
added_works = []
for k, v in content.WORKS.items():
    if k in wi: continue
    wi[k] = v; added_works.append(k)
s = s[:m0.start(2)] + json.dumps(wi, ensure_ascii=False, separators=(',', ':')) + s[m0.end(2):]
open(HTML, 'w', encoding='utf-8').write(s)
print('injected', len(items), 'items; works added', len(added_works), '; workInfo total', len(wi))
print('added works', added_works)
print('ids', items[0]['id'], '->', items[-1]['id'])
print('sha16', hashlib.sha256(s.encode()).hexdigest()[:16], len(s.encode()))
open(os.path.join(D, 'renamed.json'), 'w', encoding='utf-8').write(json.dumps(renamed, ensure_ascii=False, indent=1))
open(os.path.join(D, 'skipped.json'), 'w', encoding='utf-8').write(json.dumps(skipped, ensure_ascii=False, indent=1))
