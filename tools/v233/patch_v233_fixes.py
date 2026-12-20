# -*- coding: utf-8 -*-
"""v233 修复：旧 curated 条目 al 字段把「名,作品,定位,地区」当别名展示（6584 条）→ 详情副标题过滤掉此类检索关键词串。"""
import os, hashlib
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
p=os.path.join(ROOT,'web','index.html')
s=open(p,encoding='utf-8').read()
old="""function nameSub(it) {
  const z = displayName(it);
  const bits = [];
  if (it.name && it.name !== z) bits.push('原名 ' + it.name);
  if (it.al) bits.push((it.__formAlias ? '别名 ' : '罗马字 ') + it.al);
  return bits.join(' · ');
}"""
new="""function _cleanAl(it) {
  /* v233 修复：旧 curated 数据的检索关键词串（名,作品,定位,地区）曾被当成别名展示 */
  const a = it && it.al;
  if (!a) return '';
  const ps = String(a).split(',').map((v) => v.trim());
  const nm = (it.zh || it.name || '').trim();
  if (ps.length >= 3 && (ps[0] === nm || ps[0] === (it.name || '').trim())) return '';
  return a;
}
function nameSub(it) {
  const z = displayName(it);
  const bits = [];
  if (it.name && it.name !== z) bits.push('原名 ' + it.name);
  const al = _cleanAl(it);
  if (al) bits.push((it.__formAlias ? '别名 ' : '罗马字 ') + al);
  return bits.join(' · ');
}"""
if '_cleanAl(it)' in s:
    print('[skip] already patched')
else:
    assert old in s, 'nameSub anchor missing'
    s=s.replace(old,new,1)
    open(p,'w',encoding='utf-8').write(s)
    print('patched nameSub; sha16',hashlib.sha256(s.encode()).hexdigest()[:16])
