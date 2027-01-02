#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""patch_v391_art.py — v391 立绘专项第三十五轮：补缺 12 张(16 条) + 纠错 64 张(公主连结缩略图升到原尺寸)"""
import json,os,re
ROOT='/home/user/Doubao/chats/38460879645333506/gacha-site'
INDEX=os.path.join(ROOT,'web','index.html'); ART=os.path.join(ROOT,'web','art')
MAP=os.path.join(ROOT,'tools','v391','art_map_v391.json'); SW=os.path.join(ROOT,'web','sw.js')
MARK="/* v391-art-fill："; ANCHOR="\nboot().catch((err) => {"

BLOCK = r"""
/* v391-art-fill：v391 立绘专项第三十五轮（冻结内容新增，纯立绘补缺+纠错）——
   补缺 12 张（第五人格官方立绘 5 张、阴阳师觉醒前官方立绘 7 张），绑定 16 条缺图条目；
   纠错 64 张（公主连结 Re:Dive 官方角色图，原库内为 720px 缩略图，换为官方原尺寸 1408–5632px 同名同图）。
   旧图一律保留不删，art 编号不复用不改名。art/14893-14968 */
const __V391_FILL__ = %s;
const __V391_BYOLD__ = %s;
(function () {
  try {
    var bound = 0, fixedByOld = 0, seen = 0;
    var keys = Object.keys(__V391_BYOLD__);
    var norm = function (u) { return (u || '').split('?')[0]; };
    var table = {};
    for (var k = 0; k < keys.length; k += 1) { table[norm(keys[k])] = __V391_BYOLD__[keys[k]]; }
    for (var i = 0; i < CONFIG.items.length; i += 1) {
      var it = CONFIG.items[i];
      if (!it) continue;
      var v = __V391_FILL__[it.id];
      if (v) {
        seen += 1;
        var u = v[0];
        if (u.indexOf('/') < 0) { u = 'art/' + u; }
        it.img = u; it.portrait = u; it.artUrl = u;
        it.src = v[1];
        if (!it.source) it.source = {};
        it.source.art = v[1]; it.source.image = v[1]; it.source.channel = v[2];
        it.source.rights = '角色与图片版权归原作者及版权方所有；图片为游戏官方公开立绘/官网图，本地存档仅作个人本地展示，不二次分发。';
        it.artFixed = true; bound += 1;
        continue;
      }
      var cur = norm(it.img) || norm(it.portrait) || norm(it.artUrl);
      if (cur && table[cur]) {
        var nv = table[cur];
        it.img = nv[0]; it.portrait = nv[0]; it.artUrl = nv[0];
        if (!it.source) it.source = {};
        it.source.art = nv[1]; it.source.image = nv[1]; it.source.channel = 'wiki.biligame.com/pcr';
        it.source.rights = '角色与图片版权归原作者及版权方所有；图片为游戏官方公开图，本地存档仅作个人本地展示，不二次分发。';
        it.artFixed = true; fixedByOld += 1;
      }
    }
    window.__V391_FILL_BOUND__ = bound; window.__V391_OLD_FIXED__ = fixedByOld; window.__V391_FILL_SEEN__ = seen;
  } catch (e) {}
})();
"""

def main():
    html=open(INDEX,encoding='utf-8').read()
    data=json.load(open(MAP,encoding='utf-8'))
    if MARK in html:
        print('[skip] already v391'); return 0
    assert html.count(ANCHOR)==1
    fill={}
    for m in data['bind']:
        assert os.path.isfile(os.path.join(ROOT,'web',m['art'])), m['art']
        fill[m['id']]=[m['art'],m['from'],m['src'] if 'wiki.biligame' in m['src'] else m['src']]
    byold={}
    for r in data['byold']:
        assert os.path.isfile(os.path.join(ROOT,'web',r['art'])), r['art']
        byold[r['old']]=[r['art'], r['src'], r['name']]
    # artIdx 追加
    m=re.search(r'<script id="artIdx" type="application/json">(\[.*?\])</script>',html,re.S)
    arr=json.loads(m.group(1)); old=len(arr)
    sizes=[]
    for num in range(14893,14969):
        sizes.append(os.path.getsize(os.path.join(ART,f'{num}.webp')))
    off=arr[-1][0]+arr[-1][1]
    for s in sizes:
        arr.append([off,s]); off+=s
    newjson=json.dumps(arr,separators=(',',':'))
    html=html[:m.start(1)]+newjson+html[m.end(1):]
    block=(BLOCK % (json.dumps(fill,ensure_ascii=False), json.dumps(byold,ensure_ascii=False)))
    html=html.replace(ANCHOR, block+ANCHOR, 1)
    open(INDEX,'w',encoding='utf-8').write(html)
    print('artIdx',old,'->',len(arr),' fill',len(fill),' byold',len(byold))
    return 0
if __name__=='__main__': raise SystemExit(main())
