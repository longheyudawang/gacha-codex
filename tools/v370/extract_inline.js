/* v370：把 index.html 里 323 段内嵌档案数组（__V*_NEW__ / __V*_ITEMS__ / ...）
   原样搬到 data/curated.gz（JSON），页面改用 __INL[name] 读取。
   —— 只搬不改：值逐字保持不变，排序与引用顺序不变。 */
const fs = require('fs');
const path = require('path');
const ROOT = process.argv[2] || '.';
const HTML = path.join(ROOT, 'web/index.html');
const OUT = path.join(ROOT, 'web/data/curated_raw.json');
const html = fs.readFileSync(HTML, 'utf8');
const start = html.indexOf('<script type="module">');
const sOff = start + '<script type="module">'.length;
const eOff = html.indexOf('</script>', sOff);
let mod = html.slice(sOff, eOff);

function arrEnd(s, i) { let d = 0, q = null, esc = false; while (i < s.length) { const c = s[i]; if (q) { if (esc) esc = false; else if (c === '\\') esc = true; else if (c === q) q = null; } else { if (c === '"' || c === "'") q = c; else if (c === '[') d++; else if (c === ']') { d--; if (d === 0) return i + 1; } } i++; } return -1; }

const re = /(?:const|let|var)\s+(__V\w+?)\s*=\s*(?=\[)/g;
const dict = {}; const spans = []; let mm;
while ((mm = re.exec(mod))) {
  const name = mm[1]; const st = mm.index + mm[0].length; const en = arrEnd(mod, st);
  if (en < 0) throw new Error('array end not found: ' + name);
  const lit = mod.slice(st, en);
  dict[name] = (0, eval)('(' + lit + ')');
  spans.push({ name, st, en });
}
// 从后往前替换，保持位置偏移有效
for (let i = spans.length - 1; i >= 0; i -= 1) {
  const sp = spans[i];
  mod = mod.slice(0, sp.st) + '__INL["' + sp.name + '"]' + mod.slice(sp.en);
}
const loader = `
/* v370：323 段内嵌档案数组已外置到 data/curated.gz（首屏 HTML 从 56MB 降到 10MB 级），
   这里只做一件事：把它们原样取回来，后面的引用顺序与内容一字未变。 */
const __INL = await (async () => {
  const __race = (p, ms) => Promise.race([p, new Promise((_, rej) => setTimeout(() => rej(new Error('timeout')), ms))]);
  let __last = null;
  for (let __try = 0; __try < 3; __try += 1) {
    try {
      const __r = await __race(fetch('data/curated.gz', { cache: 'force-cache' }), 60000);
      if (__r && __r.ok) {
        const __txt = await new Response(__r.body.pipeThrough(new DecompressionStream('gzip'))).text();
        return JSON.parse(__txt);
      }
      __last = new Error('HTTP ' + (__r && __r.status));
    } catch (e) { __last = e; }
    await new Promise((r) => setTimeout(r, 800));
  }
  const __ov = document.querySelector('[id*=boot]');
  if (__ov) __ov.insertAdjacentHTML('beforeend', '<p style="color:#ffb3b3;margin-top:10px">档案分片下载失败：' + String(__last && __last.message) + '，请刷新重试</p>');
  throw __last || new Error('curated load failed');
})();
`;
mod = loader + mod;
const out = html.slice(0, sOff) + mod + html.slice(eOff);
fs.writeFileSync(HTML, out);
fs.writeFileSync(OUT, JSON.stringify(dict));
console.log('arrays', spans.length, 'html bytes', Buffer.byteLength(out), 'raw json MB', (fs.statSync(OUT).size / 1048576).toFixed(2));
