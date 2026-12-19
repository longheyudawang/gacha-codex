# -*- coding: utf-8 -*-
import time, json, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from verify_web import serve, PORT, SHOTS
from playwright.sync_api import sync_playwright
def run(tag, vp, dsf, mobile=False):
    logs, failed = [], []
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/local/bin/chromium", headless=True,
            args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
        ctx = b.new_context(viewport={"width": vp[0], "height": vp[1]}, device_scale_factor=dsf, locale="zh-CN", is_mobile=mobile, has_touch=mobile)
        pg = ctx.new_page()
        pg.on("console", lambda m: logs.append(m.type + ": " + m.text[:300]) if m.type == "error" else None)
        pg.on("pageerror", lambda e: logs.append("PAGEERR: " + str(e)[:300]))
        pg.on("response", lambda r: failed.append((r.status, r.url[:150])) if r.status >= 400 else None)
        pg.goto("http://127.0.0.1:%d/index.html" % PORT, timeout=300000)
        pg.wait_for_function("!!(window.__gacha&&window.__gacha.UI&&window.__gacha.UI.bootReady)", timeout=300000)
        pg.wait_for_function("getComputedStyle(document.getElementById('btnStart')).opacity==='1'", timeout=60000)
        time.sleep(0.3); pg.click("#btnStart"); pg.wait_for_function("window.__gacha.Store.state==='idle'", timeout=30000); time.sleep(0.8)
        info = pg.evaluate("""() => {
          const W = window.workInfo || {};
          const keys = ['吹响吧！上低音号','吹响吧!上低音号','京剧猫','元气少女缘结神','银仙','地海战记','来自新世界','在这世界的角落','内裤超人','鼠族','歪小子斯科特','极乐街','月刊少女野崎君','地狱客栈','穿越时空的少女','夏日大作战','猫的报恩','魁拔','星游记','海螺小姐','怪医黑杰克'];
          const C = window.__gacha.CONFIG.items;
          const mine = C.filter(x => /^c145\\d{3}$/.test(String(x.id)));
          return {wiKeys: Object.keys(W).length, has: keys.map(k => [k, !!W[k], W[k] ? (W[k].d||'').length : 0]),
                  mine: mine.length, mineRar: mine.reduce((a,x)=>{a[x.rarity]=(a[x.rarity]||0)+1;return a;},{}),
                  noImg: mine.filter(x=>!x.img&&!x.portrait&&!x.artUrl).length};
        }""")
        print("[%s] INFO2" % tag, json.dumps(info, ensure_ascii=False), flush=True)
        r = pg.evaluate("""async () => {
          const out = {};
          window.__gacha.UI.openCodex && window.__gacha.UI.openCodex();
          await new Promise(r => setTimeout(r, 900));
          const inp = document.getElementById('codexSearch');
          inp.value = '科学殿堂'; inp.dispatchEvent(new Event('input', {bubbles:true}));
          await new Promise(r => setTimeout(r, 1200));
          const cards = [...document.querySelectorAll('#codexGrid .codex-card, #codexGrid .cc')];
          out.n = cards.length;
          const tgt = cards.find(e => /王选/.test(e.textContent||''));
          out.titles = cards.slice(0,10).map(e => (e.textContent||'').replace(/\\s+/g,' ').slice(0,30));
          if (tgt) { tgt.click(); await new Promise(r => setTimeout(r, 1500)); }
          const det = document.querySelector('.codex-detail');
          out.detailOpen = !!det && det.offsetParent !== null;
          out.detText = det ? (det.textContent||'').replace(/\\s+/g,' ').slice(0,220) : null;
          return out;
        }""")
        print("[%s] CODEX" % tag, json.dumps(r, ensure_ascii=False), flush=True)
        pg.screenshot(path=SHOTS + "v216_%s_celebrity.png" % tag)
        # 关详情，切经典扭蛋十连
        c = pg.evaluate("""async () => {
          const out = {};
          document.querySelector('.codex-detail .dn-close')?.click();
          await new Promise(r => setTimeout(r, 500));
          out.detAfterClose = !!document.querySelector('.codex-detail') && document.querySelector('.codex-detail').offsetParent !== null;
          const x = document.querySelector('#codexClose, .codex-close, #codexModal .close, #codex .modal-close');
          if (x) { x.click(); await new Promise(r => setTimeout(r, 500)); }
          document.querySelector('[data-mode="classic"], #modeClassic, .mode-btn[data-m="classic"]')?.click();
          await new Promise(r => setTimeout(r, 1000));
          const b = document.getElementById('btnTen');
          out.hasBtnTen = !!b;
          if (b) { b.click(); await new Promise(r => setTimeout(r, 3800)); }
          out.collected = document.querySelectorAll('.card-collect, .cc-item, .result-card').length;
          return out;
        }""")
        print("[%s] CLASSIC" % tag, json.dumps(c, ensure_ascii=False), flush=True)
        pg.screenshot(path=SHOTS + "v216_%s_classic.png" % tag)
        print("[%s] LOGS" % tag, logs[:6], "FAIL", [f for f in failed if f[0] != 200][:6], flush=True)
        ctx.close(); b.close()
if __name__ == "__main__":
    srv = serve()
    try:
        run("desk", (1440, 900), 1)
        run("mob", (390, 844), 2, mobile=True)
    finally:
        srv.kill() if hasattr(srv, 'kill') else srv.terminate()
