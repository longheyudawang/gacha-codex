# -*- coding: utf-8 -*-
"""v229 内容注入：12 部全新作品档案 + 60 条六品类条目（零重复、零占位图替换）。可重复执行。"""
import re, json, os, sys
D = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(D, '..', '..'))
sys.path.insert(0, D)
import content

HTML = os.path.join(ROOT, 'web', 'index.html')
s = open(HTML, encoding='utf-8').read()
assert '__V228_CONTENT_NEW__' not in s, 'v228 内容已注入，勿重复执行'

# 分类规则
def cat_of(work):
    if work in ('地。—关于地球的运动—', '【我推的孩子】'): return 'manga'
    if work in ('时光代理人', '天元突破 红莲螺岩'): return 'anime'
    if work in ('瞬息全宇宙', '疯狂的麦克斯：狂暴之路'): return 'film'
    if work in ('后翼弃兵', '我的天才女友'): return 'tv'
    if work in content.WORKS: return 'game'
    if work == '华语导演': return 'celebrity'
    if work == '中国大陆音乐名人': return 'celebrity'
    if work == '中国大陆文学科学商业名人': return 'celebrity'
    raise ValueError(work)

STYLE = {
    'manga': ('#c8553d', '◈'), 'anime': ('#7a5ac9', '◆'), 'film': ('#2f6fb0', '❖'),
    'tv': ('#3f8f7a', '✦'), 'game': ('#d08a2c', '⚔'), 'celebrity': ('#b8860b', '☆'),
}
STARS = {'mythic': 5, 'legendary': 4, 'epic': 3}

# 生成新 id：接在现有最大 c 编号之后
ids = [int(x) for x in re.findall(r'"id":"c(\d+)"', s)]
start = max(ids) + 1
items = []
for k, (work, name, title, role, tagline, bio, rarity) in enumerate(content.ITEMS):
    cat = cat_of(work)
    color, icon = STYLE[cat]
    n = start + k
    st = [72, 72, 72, 72, 72, 72]
    if rarity == 'legendary': st = [78, 78, 78, 78, 78, 78]
    if name in ('拉法尔', '星野爱', '程小时', '梓川咲太', '伊芙琳·王', '麦克斯·洛克坦斯基', '贝丝·哈蒙', '埃莱娜·格雷科', '维尔汀', '匹诺曹', '伊芙'):
        st = [82, 80, 82, 80, 82, 82]
    if name in ('郭帆', '刘擎', '丘成桐', '张桂梅'):
        st = [80, 80, 82, 82, 80, 85]
    items.append({
        'id': 'c%d' % n, 'name': name, 'zh': name, 'from': work, 'fromZh': work,
        'rarity': rarity, 'stars': STARS[rarity], 'title': title, 'role': role, 'tagline': tagline,
        'bio': bio, 'cls': 'anime', 'clsName': '动画 · 漫画', 'channel': '动画 · 漫画',
        'color': color, 'icon': icon, 'img': '', 'al': '%s,%s,%s,%s' % (name, work, title, role),
        'src': '暂无立绘 · 程序化档案卡（待补官方公开立绘）；文字资料由本项目按公开资料整理',
        'faction': work, 'stats': st, 'cat': cat,
    })

block = '''
/* v228-content：六品类扩充（12 部全新作品 + 60 条原创条目，六品类与多地域覆盖） */
const __V228_ITEMS__ = %s;
const __V228_CONTENT_NEW__ = [];
(function () {
  const pool = CURATED.concat(ARCHIVE, EXTRA_CHARS, __V182_FORMS__, __V183_FORMS__, __V184_NEW__, __V185_NEW__, __V186_NEW__, __V187_NEW__, __V188_NEW__, __V189_NEW__, __V190_NEW__, __V191_NEW__, __V192_NEW__, __V193_NEW__, __V194_NEW__, __V195_NEW__, __V196_NEW__, __V197_NEW__, __V199_NEW__, __V200_NEW__, __V201_NEW__, __V202_NEW__, __V203_NEW__, __V204_NEW__, __V205_NEW__, __V206_NEW__, __V207_NEW__, __V208_NEW__, __V211_NEW__, __V212_NEW__, __V213_NEW__, __V215_NEW__, __V216_NEW__, __V217_NEW__, __V219_NEW__, __V220_NEW__, __V221_NEW__, __V225_NEW__);
  const t = pool.find((x) => x && x.id === 'c141135') || pool.find((x) => x && x.id === 'm07');
  if (!t) return;
  const proto = Object.getPrototypeOf(t);
  const set = (o, k, v) => Object.defineProperty(o, k, { value: v, writable: true, configurable: true, enumerable: true });
  for (const o of __V228_ITEMS__) {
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
    __V228_CONTENT_NEW__.push(it);
  }
})();
CONFIG.items = CONFIG.items.concat(__V228_CONTENT_NEW__).filter((it) => !__PRUNE_IDS__.has(it.id));
window.__V228_CONTENT_ADDED__ = __V228_CONTENT_NEW__.length;
''' % json.dumps(items, ensure_ascii=False, separators=(',', ':'))

marker = '/* v228-art-fill'
assert s.count(marker) == 1
s = s.replace(marker, block + '\n' + marker)

# 写入 WORK_INFO：新作品档案（12 部）
m = re.search(r'(<script id="workInfo" type="application/json">)(.*?)(</script>)', s, re.S)
assert m
wi = json.loads(m.group(2))
for k, v in content.WORKS.items():
    assert k not in wi, k
    wi[k] = v
new_json = json.dumps(wi, ensure_ascii=False, separators=(',', ':'))
s = s[:m.start(2)] + new_json + s[m.end(2):]
open(HTML, 'w', encoding='utf-8').write(s)
from collections import Counter
print('injected', len(items), 'items; works', len(content.WORKS), '; ids', items[0]['id'], '->', items[-1]['id'])
print('cats', dict(Counter(x['cat'] for x in items)))
print('works total in workInfo', len(wi))
