# -*- coding: utf-8 -*-
"""v232 内容注入：44 部/组作品档案 + 300 条六品类条目（去重后）+ showTen 摘要修复。防重复执行。"""
import re, json, os, sys
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(D, '..', '..'))
sys.path.insert(0, D)
import content_all as content

HTML = os.path.join(ROOT, 'web', 'index.html')
s = open(HTML, encoding='utf-8').read()
assert '__V232_CONTENT_NEW__' not in s, 'v232 内容已注入，勿重复执行'
assert s.count('/* v232-art-fill') == 1, '缺少 v232 art 标记'

# ---------- 注入前硬校验 ----------
names = [x[2] for x in content.ITEMS]
assert len(content.ITEMS) == 300, len(content.ITEMS)
assert len(content.WORKS) == 44, len(content.WORKS)
assert len(set(names)) == len(names), '新增内部重名'
assert len(set(x[6] for x in content.ITEMS)) == len(content.ITEMS), '简介重复'
assert all(60 <= len(x[6]) <= 120 for x in content.ITEMS), '简介长度越界'
ex = json.load(open('/tmp/v232/existing.json', encoding='utf-8'))
old_names = set(ex['names'])
assert not [n for n in names if n in old_names], '与既有条目撞名: %s' % [n for n in names if n in old_names]
m = re.search(r'(<script id="workInfo" type="application/json">)(.*?)(</script>)', s, re.S)
assert m
wi = json.loads(m.group(2))
assert not [w for w in content.WORKS if w in wi], '与既有作品撞名: %s' % [w for w in content.WORKS if w in wi]
rc = Counter(x[8] for x in content.ITEMS)
assert rc['中国大陆'] >= 75 and rc['日本'] >= 75 and rc['欧美'] >= 75, rc
cc = Counter(x[0] for x in content.ITEMS)
assert all(cc[k] > 0 for k in ('manga','anime','film','tv','game','celebrity')), cc
assert cc['game'] >= 60 and cc['celebrity'] >= 80, cc

STYLE = {
    'manga': ('#c8553d', '◈', '漫画'), 'anime': ('#7a5ac9', '◆', '动画'), 'film': ('#2f6fb0', '❖', '电影'),
    'tv': ('#3f8f7a', '✦', '电视剧'), 'game': ('#d08a2c', '⚔', '游戏'), 'celebrity': ('#b8860b', '☆', '名人'),
}
STARS = {'mythic': 5, 'legendary': 4, 'epic': 3}

ids = [int(x) for x in re.findall(r'"id":"c(\d+)"', s)]
start = max(ids) + 1
assert start == 149908, start
items = []
for k, (cat, work, name, title, role, tagline, bio, rarity, region) in enumerate(content.ITEMS):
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
        'al': '',
        'src': '暂无立绘 · 程序化档案卡（待补官方公开立绘）；文字资料由本项目按公开资料整理',
        'faction': work, 'stats': st, 'cat': cat,
    })

block = '''
/* v232-content：六品类扩充（44 部/组作品 + 300 条原创条目，六品类与多地域覆盖，零重复、零生成） */
const __V232_ITEMS__ = %s;
const __V232_CONTENT_NEW__ = [];
(function () {
  const pool = CURATED.concat(ARCHIVE, EXTRA_CHARS, __V182_FORMS__, __V183_FORMS__, __V184_NEW__, __V185_NEW__, __V186_NEW__, __V187_NEW__, __V188_NEW__, __V189_NEW__, __V190_NEW__, __V191_NEW__, __V192_NEW__, __V193_NEW__, __V194_NEW__, __V195_NEW__, __V196_NEW__, __V197_NEW__, __V199_NEW__, __V200_NEW__, __V201_NEW__, __V202_NEW__, __V203_NEW__, __V204_NEW__, __V205_NEW__, __V206_NEW__, __V207_NEW__, __V208_NEW__, __V211_NEW__, __V212_NEW__, __V213_NEW__, __V215_NEW__, __V216_NEW__, __V217_NEW__, __V219_NEW__, __V220_NEW__, __V221_NEW__, __V225_NEW__, __V228_CONTENT_NEW__, __V231_CONTENT_NEW__);
  const t = pool.find((x) => x && x.id === 'c141135') || pool.find((x) => x && x.id === 'm07');
  if (!t) return;
  const proto = Object.getPrototypeOf(t);
  const set = (o, k, v) => Object.defineProperty(o, k, { value: v, writable: true, configurable: true, enumerable: true });
  for (const o of __V232_ITEMS__) {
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
    __V232_CONTENT_NEW__.push(it);
  }
})();
CONFIG.items = CONFIG.items.concat(__V232_CONTENT_NEW__).filter((it) => !__PRUNE_IDS__.has(it.id));
window.__V232_CONTENT_ADDED__ = __V232_CONTENT_NEW__.length;
''' % json.dumps(items, ensure_ascii=False, separators=(',', ':'))

marker = '/* v232-art-fill'
s = s.replace(marker, block + '\n' + marker)

added_works = []
for k, v in content.WORKS.items():
    assert k not in wi
    wi[k] = v; added_works.append(k)
new_json = json.dumps(wi, ensure_ascii=False, separators=(',', ':'))
s = s[:m.start(2)] + new_json + s[m.end(2):]
# v232 修复：经典十连摘要「最高稀有度」同步计算，避免摘要永远显示初始 common（素卡）
old_ten = """  window._tenResults = results;
  const sumEl = $('#tenSum');"""
new_ten = """  window._tenResults = results;
  /* v232 修复：最高稀有度同步算好再渲染摘要（原先在异步 shown 回调里才更新 best，摘要永远显示初始 common/素卡） */
  const bestTen = results.reduce((a, r) => (RARITY_ORDER.indexOf(r.rarity) > RARITY_ORDER.indexOf(a) ? r.rarity : a), 'common');
  const sumEl = $('#tenSum');"""
assert old_ten in s, 'showTen 锚点缺失'
s = s.replace(old_ten, new_ten, 1)
old_best = "const bestR = CONFIG.rarities[best] || {};"
assert old_best in s, 'bestR 锚点缺失'
s = s.replace(old_best, "const bestR = CONFIG.rarities[bestTen] || {};", 1)
# v232 修复：手机端抽卡记录统计 4 列/2 列 1fr 被长数字撑爆导致弹层横向溢出、关闭按钮被裁掉
old_css = '.hist-stats{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin:0 0 10px}'
new_css = '.hist-stats{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px;margin:0 0 10px}\n.hist-stats>div{min-width:0}\n.hist-stats b{overflow-wrap:anywhere}'
assert old_css in s, 'hist-stats CSS 锚点缺失'
s = s.replace(old_css, new_css, 1)
old_css2 = '.hist-stats{grid-template-columns:repeat(2,1fr)}'
new_css2 = '.hist-stats{grid-template-columns:repeat(2,minmax(0,1fr))}'
assert old_css2 in s, 'hist-stats mobile 锚点缺失'
s = s.replace(old_css2, new_css2, 1)
# v232 修复2：历史记录条目 nowrap 内容仍会把 grid 轨道撑宽（有记录时 box 427>390），强制轨道/条目收缩
old_hb = '.history-box{width:min(620px,100%)}'
new_hb = '#historyOverlay{grid-template-columns:minmax(0,1fr)}\n.history-box{width:min(620px,calc(100vw - 24px));min-width:0;max-width:100%}\n.hist-list{overflow-x:hidden}\n.hist-item{min-width:0;max-width:100%}'
assert old_hb in s, 'history-box CSS 锚点缺失'
s = s.replace(old_hb, new_hb, 1)
assert 'function className(it) { if (it && it.cat === \'curated\' && it.clsName) return it.clsName;' in s
open(HTML, 'w', encoding='utf-8').write(s)
print('injected', len(items), 'items; works added', len(added_works), '; workInfo total', len(wi))
print('ids', items[0]['id'], '->', items[-1]['id'])
print('cats', dict(cc))
print('regions', dict(rc))
print('rarity', dict(Counter(x[7] for x in content.ITEMS)))
