import json, os, re
ROOT='/home/user/Doubao/chats/38460879645333506/gacha-site'
os.chdir(ROOT)
INDEX='web/index.html'; SW='web/sw.js'; MAP='tools/v390/art_map_v390.json'
MARK='/* v390-art-fill：'
ANCHOR='\nboot().catch((err) => {'
BLOCK=r"""
/* v390-art-fill：v390 立绘专项第三十四轮（冻结内容新增，纯立绘补缺）——
   逐张目检后落定 3 张新增文件（art/14890-14892：艾达·王 / 艾迪 / 托尔芬）+
   67 张经像素级比对确认与库内已有立绘同图（不重复落盘、不涨体积，改为改绑已入库编号）；
   合计绑定 74 条缺图条目。来源均为 zh.moegirl.org.cn 精确标题 pageimages 官方/公开主图，
   逐条记录件名与直链。旧图一律保留不删，编号不复用不改名。 */
const __V390_ART__ = %s;
(function () {
  try {
    var bound = 0, seen = 0, reuse = 0;
    for (var i = 0; i < CONFIG.items.length; i += 1) {
      var it = CONFIG.items[i];
      if (!it) continue;
      var v = __V390_ART__[it.id];
      if (v) {
        seen += 1;
        var u = v[0];
        if (u.indexOf('/') < 0) { u = 'art/' + u; }
        it.img = u; it.portrait = u; it.artUrl = u;
        it.src = v[1];
        if (!it.source) it.source = {};
        it.source.art = v[1]; it.source.image = v[1]; it.source.channel = v[2];
        it.source.rights = '角色与图片版权归原作者及版权方所有；图片为官方/公开站点主图，本地存档仅作个人本地展示，不二次分发。';
        it.artFixed = true;
        if (v[3] === 'reuse') reuse += 1;
        bound += 1;
      }
    }
    window.__V390_ART_BOUND__ = bound; window.__V390_ART_SEEN__ = seen; window.__V390_ART_REUSE__ = reuse;
  } catch (e) {}
})();
"""
html=open(INDEX,encoding='utf-8').read()
data=json.load(open(MAP,encoding='utf-8'))
if MARK in html: print('[skip] already'); raise SystemExit(0)
assert html.count(ANCHOR)==1
table={}
for m in data['bind']:
    p=os.path.join(ROOT,'web',m['art']); assert os.path.isfile(p), m['art']
    table[m['id']]=[m['art'], m.get('src') or 'moegirl pageimages','zh.moegirl.org.cn', m.get('kind','fill')]
assert len(table)==len(data['bind'])
js=json.dumps(table,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
html=html.replace(ANCHOR,'\n'+(BLOCK%js)+ANCHOR,1)
m=re.search(r'(<script id="artIdx" type="application/json">)(\[.*?\])(</script>)',html,re.S)
assert m
arr=json.loads(m.group(2)); assert len(arr)==data['num0'],(len(arr),data['num0'])
off=arr[-1][0]+arr[-1][1]
for k in range(data['count']):
    num=data['num0']+k; p='web/art/%d.webp'%num
    assert os.path.isfile(p),p
    ln=((os.path.getsize(p)+2)//3)*4; arr.append([off,ln]); off+=ln
html=html[:m.start(2)]+json.dumps(arr,separators=(',',':'))+html[m.end(2):]
open(INDEX,'w',encoding='utf-8').write(html)
total=len(arr)
sw=open(SW,encoding='utf-8').read()
sw=re.sub(r'v\d+ · Service Worker','v390 · Service Worker',sw)
sw=re.sub(r'把 \d+ 张立绘','把 %d 张立绘'%total,sw)
sw=re.sub(r'const KEEP_MAX = \d+;','const KEEP_MAX = %d;'%16000,sw)
open(SW,'w',encoding='utf-8').write(sw)
print('artIdx',total,'bind',len(table))
