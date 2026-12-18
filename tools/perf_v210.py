#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v210 · 首屏加载优化补丁（在 web/index.html 上就地打补丁，可重复执行）

做四件事：
1. 档案数据从 base64 文本换成裸 gzip 二进制（14.2MB vs 18.9MB，省 25% 传输、免掉 3 秒多的 atob 解码）
2. <head> 里先发一个 fetch，让 14.2MB 数据在 9.9MB HTML 解析期间就并行下载
3. scrapeData（1.87MB 角色资料补全）改成进厅后再拉，不阻塞首屏
4. 着色器编译改用 compileAsync（支持 KHR_parallel_shader_compile 时真并行）

用法：python3 tools/perf_v210.py [web/index.html]
"""
import base64
import gzip
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WEB = os.path.join(ROOT, 'web')
IDX = sys.argv[1] if len(sys.argv) > 1 else os.path.join(WEB, 'index.html')


def ensure_gz(name):
    """data/<name>.b64.txt -> data/<name>.gz （原始 gzip 二进制）"""
    b64p = os.path.join(WEB, 'data', name + '.b64.txt')
    gzp = os.path.join(WEB, 'data', name + '.gz')
    raw = base64.b64decode(open(b64p, 'rb').read())
    assert raw[:2] == b'\x1f\x8b', name + ' 不是 gzip'
    if os.path.exists(gzp) and os.path.getsize(gzp) == len(raw):
        return len(raw)
    cur = raw
    # 先按 level 9 重压，收不到 0.5% 以上就保留原包（避免白折腾）
    try:
        rec = gzip.compress(gzip.decompress(cur), 9)
        if len(rec) < len(cur) * 0.995:
            cur = rec
    except Exception:
        pass
    with open(gzp, 'wb') as f:
        f.write(cur)
    print('  [gz] %s.gz  %d -> %d B' % (name, len(raw), len(cur)))
    return len(cur)


P1_ANCHOR = '<link rel="dns-prefetch" href="https://images.weserv.nl"/>'
P1_NEW = P1_ANCHOR + """
<!-- v210：页面刚开始解析就把 14.2MB 档案拉起来，与 index.html 的解析/编译并行 -->
<script>window.__GZPRE__=fetch('data/gachaData.gz',{cache:'force-cache'}).catch(function(){return null;});</script>"""

P2_OLD = """    const __b64 = __el ? __el.textContent.trim() : (await (await fetch('data/gachaData.b64.txt')).text()).trim();
    let __buf = null;
    try {
      __buf = await (await fetch('data:application/octet-stream;base64,' + __b64)).arrayBuffer();
    } catch (e) {
      const __bin = atob(__b64);
      const __bytes = new Uint8Array(__bin.length);
      for (let i = 0; i < __bin.length; i += 1) __bytes[i] = __bin.charCodeAt(i);
      __buf = __bytes.buffer;
    }
    __T.b64 = Math.round(performance.now());
    const __json = await new Response(new Blob([__buf]).stream().pipeThrough(new DecompressionStream('gzip'))).text();
    __T.unzip = Math.round(performance.now()); __T.jsonLen = __json.length;"""

P2_NEW = """    /* v210：优先取裸 gzip 二进制（14.2MB，比 base64 18.9MB 少 25%，还省掉 3 秒多的 atob 解码）；
       无 DecompressionStream 的老浏览器自动回退到 base64 老路径 */
    let __json = '';
    let __gzOk = false;
    try {
      const __pre = window.__GZPRE__;
      const __res = __pre ? await __pre : await fetch('data/gachaData.gz', { cache: 'force-cache' });
      if (__res && __res.ok) {
        __T.dl = Math.round(performance.now());
        __json = await new Response(__res.body.pipeThrough(new DecompressionStream('gzip'))).text();
        __gzOk = true;
      }
    } catch (e) { console.warn('[boot] gz 取数失败，回退 base64', e); }
    if (!__gzOk) {
      const __b64 = __el ? __el.textContent.trim() : (await (await fetch('data/gachaData.b64.txt')).text()).trim();
      let __buf = null;
      try {
        __buf = await (await fetch('data:application/octet-stream;base64,' + __b64)).arrayBuffer();
      } catch (e) {
        const __bin = atob(__b64);
        const __bytes = new Uint8Array(__bin.length);
        for (let i = 0; i < __bin.length; i += 1) __bytes[i] = __bin.charCodeAt(i);
        __buf = __bytes.buffer;
      }
      __json = await new Response(new Blob([__buf]).stream().pipeThrough(new DecompressionStream('gzip'))).text();
    }
    __T.b64 = __T.dl || Math.round(performance.now());
    __T.unzip = Math.round(performance.now()); __T.jsonLen = __json.length;"""

P3_OLD_START = "    /* v172 · 载入 charfetch 角色资料补全（gzip+base64，独立于主档案，失败不影响游戏） */\n    try {\n      const __se = document.getElementById('scrapeData');"
P3_OLD_END = "      console.warn('[scrape] 角色资料补全载入失败，已跳过', e);\n    }"

P3_NEW = """    /* v210：charfetch 角色资料补全（1.87MB）从首屏挪走 —— 改成进厅后才拉，失败不影响游戏 */
    window.__loadScrape__ = async function __loadScrape__() {
      if (window.__SCRAPE__ || window.__scrapeBusy__) return;
      if (typeof DecompressionStream === 'undefined') return;
      window.__scrapeBusy__ = true;
      try {
        const __se = document.getElementById('scrapeData');
        let __stxt = '';
        try {
          const __sres = await fetch('data/scrapeData.gz', { cache: 'force-cache' });
          if (__sres && __sres.ok) __stxt = await new Response(__sres.body.pipeThrough(new DecompressionStream('gzip'))).text();
        } catch (e) { console.warn('[scrape] gz 取数失败，回退 base64', e); }
        if (!__stxt) {
          const __sb64 = __se ? __se.textContent.trim() : (await (await fetch('data/scrapeData.b64.txt')).text()).trim();
          let __sbuf = null;
          try {
            __sbuf = await (await fetch('data:application/octet-stream;base64,' + __sb64)).arrayBuffer();
          } catch (e) {
            const __sbin = atob(__sb64);
            const __sbytes = new Uint8Array(__sbin.length);
            for (let i = 0; i < __sbin.length; i += 1) __sbytes[i] = __sbin.charCodeAt(i);
            __sbuf = __sbytes.buffer;
          }
          __stxt = await new Response(new Blob([__sbuf]).stream().pipeThrough(new DecompressionStream('gzip'))).text();
        }
        window.__SCRAPE__ = JSON.parse(__stxt);
        __T.scrape = Math.round(performance.now());
      } catch (e) {
        console.warn('[scrape] 角色资料补全载入失败，已跳过', e);
      } finally {
        window.__scrapeBusy__ = false;
      }
    };"""

P4_OLD = """  UI.boot(100, '准备就绪 · 点击进入');
  animate();"""
P4_NEW = """  UI.boot(100, '准备就绪 · 点击进入');
  animate();
  /* v210：进厅之后再补 1.87MB 角色资料，不占首屏时间 */
  try { window.__loadScrape__ && window.__loadScrape__(); } catch (e) {}"""

P5_OLD = """  UI.boot(64, '正在编译着色器');
  try {
    renderer.compile(scene, camera);
  } catch (e) { console.warn('[boot] 着色器预编译跳过', e); }"""
P5_NEW = """  UI.boot(64, '正在编译着色器');
  try {
    /* v210：能用并行编译扩展就走 compileAsync（不长时间堵死主线程，进度条还在动），否则退回同步 */
    if (typeof renderer.compileAsync === 'function') await renderer.compileAsync(scene, camera);
    else renderer.compile(scene, camera);
  } catch (e) { console.warn('[boot] 着色器预编译跳过', e); }"""


def patch(src):
    if 'window.__GZPRE__' not in src:
        assert src.count(P1_ANCHOR) == 1, 'P1 锚点不唯一'
        src = src.replace(P1_ANCHOR, P1_NEW)
    if '__gzOk' not in src:
        assert src.count(P2_OLD) == 1, 'P2 锚点不唯一'
        src = src.replace(P2_OLD, P2_NEW)
    if 'window.__loadScrape__ = async function' not in src:
        i = src.find(P3_OLD_START)
        assert i > 0, 'P3 起点没找到'
        j = src.find(P3_OLD_END, i)
        assert j > 0 and (j - i) < 2500, 'P3 终点异常'
        src = src[:i] + P3_NEW + src[j + len(P3_OLD_END):]
    if 'window.__loadScrape__ && window.__loadScrape__()' not in src:
        assert src.count(P4_OLD) == 1, 'P4 锚点不唯一'
        src = src.replace(P4_OLD, P4_NEW)
    if 'renderer.compileAsync' not in src:
        assert src.count(P5_OLD) == 1, 'P5 锚点不唯一'
        src = src.replace(P5_OLD, P5_NEW)
    return src


def main():
    print('[1/3] 生成裸 gzip 数据')
    for n in ('gachaData', 'scrapeData'):
        ensure_gz(n)
    print('[2/3] 打补丁')
    src = open(IDX, encoding='utf-8').read()
    out = patch(src)
    open(IDX, 'w', encoding='utf-8').write(out)
    print('  index.html %d -> %d 字符' % (len(src), len(out)))
    print('[3/3] 完成')


if __name__ == '__main__':
    main()
