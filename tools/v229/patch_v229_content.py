# -*- coding: utf-8 -*-
"""v229 内容注入：69 部/组作品档案 + 241 条六品类原创条目。可重复执行检测。"""
import re, json, os, sys
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(D, '..', '..'))
sys.path.insert(0, D)
import content_r3 as content

HTML = os.path.join(ROOT, 'web', 'index.html')
s = open(HTML, encoding='utf-8').read()
assert '__V229_CONTENT_NEW__' not in s, 'v229 内容已注入，勿重复执行'
assert '/* v229-art-fill' in s

STYLE = {
    'manga': ('#c8553d', '◈', '漫画'), 'anime': ('#7a5ac9', '◆', '动画'), 'film': ('#2f6fb0', '❖', '电影'),
    'tv': ('#3f8f7a', '✦', '电视剧'), 'game': ('#d08a2c', '⚔', '游戏'), 'celebrity': ('#b8860b', '☆', '名人'),
}
STARS = {'mythic': 5, 'legendary': 4, 'epic': 3}

ids = [int(x) for x in re.findall(r'"id":"c(\d+)"', s)]
start = max(ids) + 1
items = []
for k, (cat, work, name, title, role, tagline, bio, rarity) in enumerate(content.ITEMS):
    color, icon, cls_name = STYLE[cat]
    n = start + k
    st = [72, 72, 72, 72, 72, 72]
    if rarity == 'legendary':
        st = [78, 78, 78, 78, 78, 78]
    if role == '主角':
        st = [82, 80, 82, 80, 82, 82]
    items.append({
        'id': 'c%d' % n, 'name': name, 'zh': name, 'from': work, 'fromZh': work,
        'rarity': rarity, 'stars': STARS.get(rarity, 3), 'title': title, 'role': role,
        'tagline': tagline, 'bio': bio, 'cls': 'anime', 'clsName': cls_name,
        'channel': cls_name, 'color': color, 'icon': icon, 'img': '',
        'al': '%s,%s,%s,%s' % (name, work, title, role),
        'src': '暂无立绘 · 程序化档案卡（待补官方公开立绘）；文字资料由本项目按公开资料整理',
        'faction': work, 'stats': st, 'cat': cat,
    })

block = '''
/* v229-content：六品类扩充（69 部/组作品 + 241 条原创条目，六品类与多地域覆盖，零重复、零生成） */
const __V229_ITEMS__ = %s;
const __V229_CONTENT_NEW__ = [];
(function () {
  const pool = CURATED.concat(ARCHIVE, EXTRA_CHARS, __V182_FORMS__, __V183_FORMS__, __V184_NEW__, __V185_NEW__, __V186_NEW__, __V187_NEW__, __V188_NEW__, __V189_NEW__, __V190_NEW__, __V191_NEW__, __V192_NEW__, __V193_NEW__, __V194_NEW__, __V195_NEW__, __V196_NEW__, __V197_NEW__, __V199_NEW__, __V200_NEW__, __V201_NEW__, __V202_NEW__, __V203_NEW__, __V204_NEW__, __V205_NEW__, __V206_NEW__, __V207_NEW__, __V208_NEW__, __V211_NEW__, __V212_NEW__, __V213_NEW__, __V215_NEW__, __V216_NEW__, __V217_NEW__, __V219_NEW__, __V220_NEW__, __V221_NEW__, __V225_NEW__, __V228_CONTENT_NEW__);
  const t = pool.find((x) => x && x.id === 'c141135') || pool.find((x) => x && x.id === 'm07');
  if (!t) return;
  const proto = Object.getPrototypeOf(t);
  const set = (o, k, v) => Object.defineProperty(o, k, { value: v, writable: true, configurable: true, enumerable: true });
  for (const o of __V229_ITEMS__) {
    const it = Object.create(proto);
    Object.assign(it, t);
    set(it, 'id', o.id); set(it, 'cardKey', o.id); set(it, 'name', o.name); set(it, 'zh', o.zh);
    set(it, 'from', o.from); set(it, 'work', o.fromZh); set(it, 'zhFrom', o.fromZh);
    set(it, 'fav', 0); set(it, 'al', o.al); set(it, 'artUrl', ''); set(it, 'portrait', ''); set(it, 'img', ''); set(it, 'portraitFile', '');
    set(it, 'rarity', o.rarity); set(it, 'stars', o.stars); set(it, 'base', ''); set(it, 'form', ''); set(it, 'kind', ''); set(it, 'grade', ''); set(it, '__formAlias', 1);
    set(it, 'cls', o.cls); set(it, 'clsName', o.clsName); set(it, 'curated', true); set(it, 'cat', 'curated');
    set(it, 'title', o.title); set(it, 'role', o.role); set(it, 'bio', o.bio); set(it, 'description', o.bio); set(it, 'quote', ''); set(it, 'tagline', o.tagline);
    set(it, 'jp', ''); set(it, 'cv', ''); set(it, 'stand', '\\u2014'); set(it, 'page', '');
    set(it, 'meme', ''); set(it, 'weight', 1); set(it, 'color', o.color); set(it, 'icon', o.icon);
    set(it, 'nameSub', ''); set(it, 'zhSub', ''); set(it, 'faction', o.faction); set(it, 'stats', o.stats); set(it, 'skills', []);
    set(it, 'source', Object.assign({}, t.source, { channel: o.channel, art: o.src, image: o.src,
      rights: '\\u89d2\\u8272\\u4e0e\\u4f5c\\u54c1\\u7248\\u6743\\u5f52\\u539f\\u4f5c\\u8005\\u53ca\\u7248\\u6743\\u65b9\\u6240\\u6709\\uff1b\\u672c\\u6761\\u6682\\u65e0\\u7acb\\u7ed8\\uff0c\\u4f7f\\u7528\\u7a0b\\u5e8f\\u5316\\u661f\\u8f68\\u6863\\u6848\\u5361\\u5c55\\u793a\\u3002',
      text: '\\u6761\\u76ee\\u4ecb\\u7ecd\\u4e3a\\u672c\\u9879\\u76ee\\u6309\\u516c\\u5f00\\u8d44\\u6599\\u6574\\u7406\\u6f14\\u7ece\\uff0c\\u975e\\u5b98\\u65b9\\u8bbe\\u5b9a\\u3002' }));
    __V229_CONTENT_NEW__.push(it);
  }
})();
CONFIG.items = CONFIG.items.concat(__V229_CONTENT_NEW__).filter((it) => !__PRUNE_IDS__.has(it.id));
window.__V229_CONTENT_ADDED__ = __V229_CONTENT_NEW__.length;
''' % json.dumps(items, ensure_ascii=False, separators=(',', ':'))

marker = '/* v229-art-fill'
assert s.count(marker) == 1
s = s.replace(marker, block + '\n' + marker)

m = re.search(r'(<script id="workInfo" type="application/json">)(.*?)(</script>)', s, re.S)
assert m
wi = json.loads(m.group(2))
added_works, skipped = [], []
for k, v in content.WORKS.items():
    if k in wi:
        skipped.append(k); continue
    wi[k] = v; added_works.append(k)
new_json = json.dumps(wi, ensure_ascii=False, separators=(',', ':'))
s = s[:m.start(2)] + new_json + s[m.end(2):]
old_cls = "function className(it) { const c = CLASS_MAP.get(it.cls); return c ? c.name : '动画 · 漫画'; }"
new_cls = "function className(it) { if (it && it.cat === 'curated' && it.clsName) return it.clsName; const c = CLASS_MAP.get(it.cls); return c ? c.name : '动画 · 漫画'; }"
assert s.count(old_cls) == 1, s.count(old_cls)
s = s.replace(old_cls, new_cls, 1)
open(HTML, 'w', encoding='utf-8').write(s)
print('injected', len(items), 'items; works added', len(added_works), 'skipped existing', skipped)
print('ids', items[0]['id'], '->', items[-1]['id'], 'workInfo total', len(wi))
print('cats', dict(Counter(x['cat'] for x in items)))
print('regions', dict(Counter(content.WORKS[x['from']]['r'] for x in items)))
