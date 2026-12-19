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
        f = pg.evaluate("""() => {
          const C = window.__gacha.CONFIG.items;
          const pick = ['王勃','管虎','三眼神童','神崎兰子'];
          return pick.map(nm => { const it = C.find(x => x.name === nm && /^c14/.test(String(x.id)));
            return it ? [nm, it.id, it.source && it.source.form, it.source && it.source.work, it.source && it.source.kind] : [nm, null]; });
        }""")
        print("[%s] SRC_FIX" % tag, json.dumps(f, ensure_ascii=False), flush=True)
        r = pg.evaluate("""async () => {
          const out = {};
          window.__gacha.UI.openCodex && window.__gacha.UI.openCodex();
          await new Promise(r => setTimeout(r, 900));
          const inp = document.getElementById('codexSearch'); inp.value = '王勃'; inp.dispatchEvent(new Event('input', {bubbles:true}));
          await new Promise(r => setTimeout(r, 1000));
          const card = [...document.querySelectorAll('#codexGrid .codex-card, #codexGrid .cc')].find(e => /^王勃/.test((e.querySelector('.cc-name,.name,.cn')?.textContent||e.textContent||'').trim()) || /王勃/.test(e.textContent||''));
          card && card.click(); await new Promise(r => setTimeout(r, 1200));
          const det = document.querySelector('.codex-detail');
          out.detailOpen = !!det && det.offsetParent !== null;
          out.text = det ? (det.textContent||'').replace(/\\s+/g,' ').slice(0,260) : null;
          out.badForm = /卍解|BLEACH|黑崎/.test(out.text||'');
          return out;
        }""")
        print("[%s] DETAIL" % tag, json.dumps(r, ensure_ascii=False), flush=True)
        pg.screenshot(path=SHOTS + "v217_%s_celebrity.png" % tag)
        c = pg.evaluate("""async () => {
          const out = {};
          document.querySelector('.codex-detail .dn-close')?.click(); await new Promise(r => setTimeout(r, 500));
          const cb = document.getElementById('btnCodexClose'); if (cb) { cb.click(); await new Promise(r => setTimeout(r, 600)); }
          out.codexHidden = !document.getElementById('codexTitle') || document.getElementById('codexTitle').offsetParent === null;
          const mb = document.getElementById('btnGachaMode');
          out.modeBefore = mb ? mb.textContent.trim() : null;
          let sw = document.querySelector('[data-mode="classic"], #modeClassic, .mode-btn[data-m="classic"]');
          if (sw) sw.click(); else if (mb) { mb.click(); await new Promise(r => setTimeout(r, 500));
            const opts = [...document.querySelectorAll('button, .mode-chip, [data-mode], [data-m]')].filter(e => e.offsetParent !== null);
            out.modeOpts = opts.map(e => (e.id?'#'+e.id:'')+'.'+(e.className||'')+':'+(e.textContent||'').trim().slice(0,10)).slice(0,25);
            const c2 = opts.find(e => /经典|扭蛋/.test(e.textContent||''));
            if (c2) { c2.click(); sw = c2; } }
          await new Promise(r => setTimeout(r, 900));
          out.modeAfter = mb ? mb.textContent.trim() : null;
          const b = document.getElementById('btnTen');
          out.hasBtnTen = !!b;
          if (b) { b.click(); await new Promise(r => setTimeout(r, 4200)); }
          out.collected = document.querySelectorAll('.card-collect, .cc-item, .result-card, .gacha-card, .draw-card').length;
          out.btnPrimary = (document.getElementById('btnPrimary')||{}).textContent || '';
          return out;
        }""")
        print("[%s] CLASSIC" % tag, json.dumps(c, ensure_ascii=False), flush=True)
        pg.screenshot(path=SHOTS + "v217_%s_classic.png" % tag)
        print("[%s] LOGS" % tag, logs[:6], "FAIL", [f for f in failed if f[0] != 200][:6], flush=True)
        ctx.close(); b.close()

if __name__ == "__main__":
    srv = serve()
    try:
        run("desk", (1440, 900), 1)
        run("mob", (390, 844), 2, mobile=True)
    finally:
        srv.terminate() if hasattr(srv, 'terminate') else srv.kill()
