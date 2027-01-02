#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""patch_v392_art.py — v392 立绘专项第三十六轮：纠错 285 张（公主连结剩余 720px 缩略图升到官方原尺寸）"""
import json,os,re
ROOT='/home/user/Doubao/chats/38460879645333506/gacha-site'
INDEX=os.path.join(ROOT,'web','index.html'); ART=os.path.join(ROOT,'web','art')
MAP=os.path.join(ROOT,'tools','v392','art_map_v392.json')
MARK="/* v392-art-fix："; ANCHOR="\nboot().catch((err) => {"

BLOCK = r"""
/* v392-art-fix：v392 立绘专项第三十六轮（冻结内容新增，纯立绘纠错）——
   纠错 285 张：公主连结 Re:Dive 剩余 288 条 720px 缩略图里 285 条换成官方原尺寸
   （1408x792 / 2816x1584 / 5632x3168 / 8192x4608 等原生图，同名同图，分辨率提升 1.4–11 倍）。
   3 条未升清并记入待办：原图上带日文活动标题大字 / 同图双身位，属内容问题，需换图而非升清。
   旧图一律保留不删（仍在数据里作回退），art 编号不复用不改名。art/14969-15253 */
const __V392_BYOLD__ = %s;
(function () {
  try {
    var fixed = 0, seen = 0;
    var keys = Object.keys(__V392_BYOLD__);
    var norm = function (u) { return (u || '').split('?')[0]; };
    var table = {};
    for (var k = 0; k < keys.length; k += 1) { table[norm(keys[k])] = __V392_BYOLD__[keys[k]]; }
    for (var i = 0; i < CONFIG.items.length; i += 1) {
      var it = CONFIG.items[i];
      if (!it) continue;
      var cur = norm(it.img) || norm(it.portrait) || norm(it.artUrl);
      if (!cur) continue;
      var nv = table[cur];
      if (!nv) continue;
      seen += 1;
      it.img = nv[0]; it.portrait = nv[0]; it.artUrl = nv[0];
      if (!it.source) it.source = {};
      it.source.art = nv[1]; it.source.image = nv[1];
      it.source.channel = 'wiki.biligame.com/pcr';
      it.source.rights = '角色与图片版权归原作者及版权方所有；图片为游戏官方公开图，本地存档仅作个人本地展示，不二次分发。';
      it.artFixed = 'v392'; fixed += 1;
    }
    window.__V392_OLD_FIXED__ = fixed; window.__V392_OLD_SEEN__ = seen;
  } catch (e) {}
})();
"""

def main():
    html=open(INDEX,encoding='utf-8').read()
    data=json.load(open(MAP,encoding='utf-8'))
    if MARK in html:
        print('[skip] already v392'); return 0
    assert html.count(ANCHOR)==1, html.count(ANCHOR)
    byold={}
    for r in data['byold']:
        assert os.path.isfile(os.path.join(ROOT,'web',r['art'])), r['art']
        byold[r['old']]=[r['art'], r['src'], r['name']]
    m=re.search(r'<script id="artIdx" type="application/json">(\[.*?\])</script>',html,re.S)
    arr=json.loads(m.group(1)); old=len(arr)
    first=data['num0']; last=first+len(data['byold'])-1
    off=arr[-1][0]+arr[-1][1]
    for num in range(first,last+1):
        s=os.path.getsize(os.path.join(ART,f'{num}.webp'))
        arr.append([off,s]); off+=s
    assert len(arr)==last+1, (len(arr),last)
    newjson=json.dumps(arr,separators=(',',':'))
    html=html[:m.start(1)]+newjson+html[m.end(1):]
    block=(BLOCK % json.dumps(byold,ensure_ascii=False))
    html=html.replace(ANCHOR, block+ANCHOR, 1)
    open(INDEX,'w',encoding='utf-8').write(html)
    print('artIdx',old,'->',len(arr),' byold',len(byold),' index bytes',os.path.getsize(INDEX))
    return 0
if __name__=='__main__': raise SystemExit(main())
