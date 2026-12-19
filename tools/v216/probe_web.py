# -*- coding: utf-8 -*-
"""v216 新条目浏览器实测：搜索新作品/新条目、打开档案详情、看截图。"""
import time, json, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from verify_web import serve, PORT, SHOTS
from playwright.sync_api import sync_playwright

def run(tag, vp, dsf, mobile=False):
    logs, failed = [], []
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/local/bin/chromium", headless=True,
            args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader",
                  "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
        ctx = b.new_context(viewport={"width": vp[0], "height": vp[1]}, device_scale_factor=dsf,
                            locale="zh-CN", is_mobile=mobile, has_touch=mobile)
        pg = ctx.new_page()
        pg.on("console", lambda m: logs.append(m.type + ": " + m.text[:300]) if m.type == "error" else None)
        pg.on("pageerror", lambda e: logs.append("PAGEERR: " + str(e)[:300]))
        pg.on("response", lambda r: failed.append((r.status, r.url[:150])) if r.status >= 400 else None)
        t0 = time.time()
        pg.goto("http://127.0.0.1:%d/index.html" % PORT, timeout=300000)
        pg.wait_for_function("!!(window.__gacha&&window.__gacha.UI&&window.__gacha.UI.bootReady)", timeout=300000)
        print("[%s] BOOT" % tag, round(time.time()-t0, 2), "T", pg.evaluate("JSON.stringify(window.__T__||{})"), flush=True)
        pg.wait_for_function("getComputedStyle(document.getElementById('btnStart')).opacity==='1'", timeout=60000)
        time.sleep(0.3); pg.click("#btnStart")
        pg.wait_for_function("window.__gacha.Store.state==='idle'", timeout=30000); time.sleep(0.8)
        inf = pg.evaluate("""() => {
          const C = window.__gacha.CONFIG.items;
          const n = C.filter(x => +String(x.id).slice(1) >= 145385);
          const byCat = {}; n.forEach(x => byCat[x.cat||x.category||'?'] = (byCat[x.cat||x.category||'?']||0)+1);
          const pick = ['山本耀司','王选','黄前久美子','帕奎奥','墨兰','猫田亚美'];
          return {n: n.length, sample: n.slice(0,2).map(x=>({id:x.id,name:x.name,work:x.work,rar:x.rarity||x.rar||x.rank,bio:(x.bio||'').length,portrait:x.portrait||x.img||null})),
                  has: pick.map(k => [k, C.some(x => x.name===k || x.work===k)]),
                  works: ['吹响吧上低音号','京剧猫','元气少女缘结神','名侦探柯南','进击的巨人'].map(k=>[k, typeof workInfo!=='undefined' && (!!workInfo[k] || Object.keys(workInfo).includes(k))])};
        }""")
        print("[%s] INFO" % tag, json.dumps(inf, ensure_ascii=False), flush=True)
        # 图鉴搜索新条目
        r = pg.evaluate("""async () => {
          const out = {};
          try { window.__gacha.UI.openCodex && window.__gacha.UI.openCodex(); } catch(e) {}
          await new Promise(r => setTimeout(r, 900));
          out.codexShownAll = document.querySelectorAll('#codexGrid .codex-card, #codexGrid .cc').length;
          const inp = document.getElementById('codexSearch');
          if (inp) { inp.value = '王选'; inp.dispatchEvent(new Event('input', {bubbles:true})); }
          await new Promise(r => setTimeout(r, 1200));
          out.codexShownQ = document.querySelectorAll('#codexGrid .codex-card, #codexGrid .cc').length;
          out.titles = [...document.querySelectorAll('#codexGrid .codex-card, #codexGrid .cc')].slice(0,6).map(e => (e.textContent||'').replace(/\\s+/g,' ').slice(0,40));
          const first = document.querySelector('#codexGrid .codex-card, #codexGrid .cc');
          if (first) { first.click(); await new Promise(r => setTimeout(r, 1500)); }
          const det = document.querySelector('.codex-detail');
          out.detailOpen = !!det && det.offsetParent !== null;
          out.detText = det ? (det.textContent||'').replace(/\\s+/g,' ').slice(0,180) : null;
          return out;
        }""")
        print("[%s] CODEX_Q" % tag, json.dumps(r, ensure_ascii=False), flush=True)
        pg.screenshot(path=SHOTS + "v216_%s_codexq.png" % tag)
        # 关详情，搜另一条（游戏 泰拉瑞亚）并截图
        r2 = pg.evaluate("""async () => {
          const out = {};
          const c = document.querySelector('.codex-detail .cc-close, .codex-detail .close, .codex-detail [data-close]');
          out.closeBtns = [...document.querySelectorAll('.codex-detail button, .codex-detail a, .codex-detail [class*=close]')].map(e=>e.className+':'+(e.textContent||'').trim().slice(0,6)); if (c) c.click(); else { const alt=[...document.querySelectorAll('.codex-detail button, .codex-detail [class*=close]')].find(e=>/×|收起|关闭|✕/.test(e.textContent||'')||/close/i.test(e.className)); if(alt) alt.click(); else out.noClose=true; }
          await new Promise(r => setTimeout(r, 500));
          const inp = document.getElementById('codexSearch');
          if (inp) { inp.value = '黄前久美子'; inp.dispatchEvent(new Event('input', {bubbles:true})); }
          await new Promise(r => setTimeout(r, 1200));
          out.n = document.querySelectorAll('#codexGrid .codex-card, #codexGrid .cc').length;
          out.titles = [...document.querySelectorAll('#codexGrid .codex-card, #codexGrid .cc')].slice(0,6).map(e => (e.textContent||'').replace(/\\s+/g,' ').slice(0,40));
          const first = document.querySelector('#codexGrid .codex-card, #codexGrid .cc');
          if (first) { first.click(); await new Promise(r => setTimeout(r, 1500)); }
          const det = document.querySelector('.codex-detail');
          out.detailOpen = !!det && det.offsetParent !== null;
          out.detText = det ? (det.textContent||'').replace(/\\s+/g,' ').slice(0,200) : null;
          return out;
        }""")
        print("[%s] CODEX_Q2" % tag, json.dumps(r2, ensure_ascii=False), flush=True)
        pg.screenshot(path=SHOTS + "v216_%s_codexq2.png" % tag)
        print("[%s] LOGS" % tag, logs[:6], "FAIL", [f for f in failed if f[0] != 200][:6], flush=True)
        ctx.close(); b.close()

if __name__ == "__main__":
    srv = serve()
    try:
        run("desk", (1440, 900), 1)
        run("mob", (390, 844), 2, mobile=True)
    finally:
        srv.terminate()
