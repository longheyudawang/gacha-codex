# -*- coding: utf-8 -*-
"""v310b TV 补缺：为 v310 增加 3 部新电视剧作品 + 13 条角色（六品类新作品均非零）。"""
import re, json, os, sys, hashlib
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(D, '..', '..'))
HTML = os.path.join(ROOT, 'web', 'index.html')
s = open(HTML, encoding='utf-8').read()
assert '__V310B_CONTENT_NEW__' not in s, 'v310b 已注入'
raw = json.load(open(os.path.join(D, 'data_tv.json'), encoding='utf-8'))
works = json.load(open(os.path.join(D, 'works_tv.json'), encoding='utf-8'))
OLD = set(re.findall(r'"name":"([^"]+)"', s))
for x in raw:
    assert x['name'] not in OLD, x['name']
    assert 60 <= len(x['bio']) <= 120, (x['name'], len(x['bio']))
assert len({x['bio'] for x in raw}) == len(raw)
m0 = re.search(r'(<script id="workInfo" type="application/json">)(.*?)(</script>)', s, re.S); assert m0
wi = json.loads(m0.group(2))
for k, v in works.items():
    assert k not in wi, k
    wi[k] = v
ids = [int(x) for x in re.findall(r'"id":"c(\d+)"', s)]
start = max(ids) + 1
STYLE = {'tv': ('#3f8f7a', '✦', '电视剧')}
STARS = {'mythic': 5, 'legendary': 4, 'epic': 3}
items = []
for k, x in enumerate(raw):
    color, icon, cls_name = STYLE[x['cat']]
    st = [72, 72, 72, 72, 72, 72]
    if x['rarity'] == 'legendary': st = [78, 78, 78, 78, 78, 78]
    if x['rarity'] == 'mythic': st = [84, 84, 84, 84, 84, 84]
    if x['role'] in ('主角', '主要角色', '主要人物', '核心角色', '代表'): st = [82, 80, 82, 80, 82, 82]
    items.append({'id': 'c%d' % (start + k), 'name': x['name'], 'zh': x['name'], 'from': x['work'], 'fromZh': x['work'],
        'rarity': x['rarity'], 'stars': STARS[x['rarity']], 'title': x['title'], 'role': x['role'],
        'tagline': x['tagline'], 'bio': x['bio'], 'cls': 'tv', 'clsName': cls_name,
        'channel': cls_name, 'color': color, 'icon': icon, 'img': '', 'al': '',
        'src': '暂无立绘 · 程序化档案卡（待补官方公开立绘）；文字资料由本项目按公开资料整理',
        'faction': x['work'], 'stats': st, 'cat': 'tv', 'orig': works[x['work']]['o'], 'region': works[x['work']]['r']})
anchor = 'window.__V310_CONTENT_ADDED__ = __V310_CONTENT_NEW__.length;\n'
assert s.count(anchor) == 1
block = '''
/* v310b-tv：补 3 部新增电视剧作品（神盾局特工、女子监狱、指环王：力量之戒）与 13 条角色，补齐六品类新作品覆盖 */
const __V310B_ITEMS__ = %s;
const __V310B_CONTENT_NEW__ = [];
(function () {
  const t = CONFIG.items.find((x) => x && x.id === 'c175954') || CONFIG.items.find((x) => x && x.source);
  if (!t) return;
  const proto = Object.getPrototypeOf(t);
  const set = (o, k, v) => Object.defineProperty(o, k, { value: v, writable: true, configurable: true, enumerable: true });
  for (const o of __V310B_ITEMS__) {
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
    __V310B_CONTENT_NEW__.push(it);
  }
})();
CONFIG.items = CONFIG.items.concat(__V310B_CONTENT_NEW__).filter((it) => !__PRUNE_IDS__.has(it.id));
window.__V310_CONTENT_ADDED__ = __V310_CONTENT_NEW__.length + __V310B_CONTENT_NEW__.length;
''' % json.dumps(items, ensure_ascii=False, separators=(',', ':'))
s = s.replace(anchor, anchor + block, 1)
s = s[:m0.start(2)] + json.dumps(wi, ensure_ascii=False, separators=(',', ':')) + s[m0.end(2):]
open(HTML, 'w', encoding='utf-8').write(s)
print('filled', len(items), 'items', items[0]['id'], '->', items[-1]['id'], '; new workInfo', len(works), 'total', len(wi))
print('sha16', hashlib.sha256(s.encode()).hexdigest()[:16], len(s.encode()))
