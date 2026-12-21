# -*- coding: utf-8 -*-
"""v248 内容注入：六品类 300 条 + 45 部实际使用新作品（workInfo 合计 48 新键）。防重复执行。"""
import re, json, os, sys, hashlib
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(D, '..', '..'))
sys.path.insert(0, D)
import content_v248 as content
HTML = os.path.join(ROOT, 'web', 'index.html')
s = open(HTML, encoding='utf-8').read()
assert '__V248_CONTENT_NEW__' not in s, 'v248 内容已注入，勿重复执行'
assert '__V247_CONTENT_ADDED__ = __V247_CONTENT_NEW__.length;' in s
import re as _re
_OLD = set(_re.findall(r'"name":"([^"]{1,30})"', s))
names = [x[2] for x in content.ITEMS_NORM]
assert len(content.ITEMS_NORM) == 300, len(content.ITEMS_NORM)
assert len(set(names)) == len(names) and not (set(names) & _OLD), '重名'
assert len(set(x[6] for x in content.ITEMS_NORM)) == len(content.ITEMS_NORM), '简介重复'
assert all(150 <= len(x[6]) <= 260 for x in content.ITEMS_NORM), '简介长度越界'
m = re.search(r'(<script id="workInfo" type="application/json">)(.*?)(</script>)', s, re.S); assert m
wi = json.loads(m.group(2))
for x in content.ITEMS_NORM:
    assert x[1] in content.WORKS or x[1] in wi, x[1]
cc = Counter(x[0] for x in content.ITEMS_NORM)
assert all(cc[k] > 0 for k in ('manga','anime','film','tv','game','celebrity')), cc
assert cc['game'] >= 60 and cc['celebrity'] >= 80, cc
def _grp(r):
    if r in ('中国香港', '中国澳门', '中国台湾'): return '港澳台'
    if r in ('中国大陆', '日本', '韩国'): return r
    return '欧美'
grc = Counter(_grp(x[8]) for x in content.ITEMS_NORM)
assert all(grc[k] > 0 for k in ('中国大陆', '港澳台', '日本', '韩国', '欧美')), grc
assert sum(1 for k, v in grc.items() if v >= len(content.ITEMS_NORM) / 4) >= 3, grc
new_work_keys = [k for k in content.WORKS if k not in wi]
assert len(new_work_keys) >= 20, len(new_work_keys)
print('new_work_media', len([k for k in new_work_keys if content.WORKS[k].get('k','').split(' / ')[0] in ('漫画','动画','电影','电视剧','游戏')]))
print('region_groups', dict(grc), 'cat', dict(cc), 'new_works', len(new_work_keys))

STYLE = {'manga': ('#c8553d', '◈', '漫画'), 'anime': ('#7a5ac9', '◆', '动画'), 'film': ('#2f6fb0', '❖', '电影'),
    'tv': ('#3f8f7a', '✦', '电视剧'), 'game': ('#d08a2c', '⚔', '游戏'), 'celebrity': ('#b8860b', '☆', '名人')}
STARS = {'mythic': 5, 'legendary': 4, 'epic': 3}
ids = [int(x) for x in re.findall(r'"id":"c(\d+)"', s)]
start = max(ids) + 1
max_id_num = max(ids)
print('start id', start, 'existing max', max_id_num)
items = []
for k, (cat, work, name, title, role, tagline, bio, rarity, region) in enumerate(content.ITEMS_NORM):
    color, icon, cls_name = STYLE[cat]
    n = start + k
    st = [72, 72, 72, 72, 72, 72]
    if rarity == 'legendary': st = [78, 78, 78, 78, 78, 78]
    if role in ('主角', '主要角色'): st = [82, 80, 82, 80, 82, 82]
    items.append({'id': 'c%d' % n, 'name': name, 'zh': name, 'from': work, 'fromZh': work,
        'rarity': rarity, 'stars': STARS.get(rarity, 3), 'title': title, 'role': role,
        'tagline': tagline, 'bio': bio, 'cls': 'anime', 'clsName': cls_name,
        'channel': cls_name, 'color': color, 'icon': icon, 'img': '', 'al': '',
        'src': '暂无立绘 · 程序化档案卡（待补官方公开立绘）；文字资料由本项目按公开资料整理',
        'faction': work, 'stats': st, 'cat': cat})
proto_id = 'c%d' % max_id_num
block = '''
/* v248-content：六品类扩充（300 条原创条目，新增 45 部实际使用作品档案，六品类与多地域覆盖，零重复、零生成） */
const __V248_ITEMS__ = %s;
const __V248_CONTENT_NEW__ = [];
(function () {
  const t = CONFIG.items.find((x) => x && x.id === '%s') || CONFIG.items.find((x) => x && x.source);
  if (!t) return;
  const proto = Object.getPrototypeOf(t);
  const set = (o, k, v) => Object.defineProperty(o, k, { value: v, writable: true, configurable: true, enumerable: true });
  for (const o of __V248_ITEMS__) {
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
    set(it.source, 'form', ''); set(it.source, 'kind', ''); set(it.source, 'work', o.fromZh);
    __V248_CONTENT_NEW__.push(it);
  }
})();
CONFIG.items = CONFIG.items.concat(__V248_CONTENT_NEW__).filter((it) => !__PRUNE_IDS__.has(it.id));
window.__V248_CONTENT_ADDED__ = __V248_CONTENT_NEW__.length;
''' % (json.dumps(items, ensure_ascii=False, separators=(',', ':')), proto_id)
anchor = 'window.__V247_CONTENT_ADDED__ = __V247_CONTENT_NEW__.length;'
assert s.count(anchor) == 1, s.count(anchor)
s = s.replace(anchor, anchor + '\n' + block, 1)
added_works = []
for k, v in content.WORKS.items():
    if k in wi: continue
    wi[k] = v; added_works.append(k)
new_json = json.dumps(wi, ensure_ascii=False, separators=(',', ':'))
s = s[:m.start(2)] + new_json + s[m.end(2):]
open(HTML, 'w', encoding='utf-8').write(s)
print('injected', len(items), 'items; works added', len(added_works), '; workInfo total', len(wi))
print('added_works', added_works)
print('ids', items[0]['id'], '->', items[-1]['id'])
print('cats', dict(cc)); print('regions', dict(grc)); print('rarity', dict(Counter(x[7] for x in content.ITEMS_NORM)))
print('sha16', hashlib.sha256(s.encode()).hexdigest()[:16], len(s.encode()))
