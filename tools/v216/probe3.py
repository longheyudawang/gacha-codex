# -*- coding: utf-8 -*-
import time, json, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from verify_web import serve, PORT
from playwright.sync_api import sync_playwright
srv = serve()
try:
  with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/local/bin/chromium", headless=True,
        args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
    ctx = b.new_context(viewport={"width": 1440, "height": 900}, device_scale_factor=1, locale="zh-CN")
    pg = ctx.new_page()
    pg.goto("http://127.0.0.1:%d/index.html" % PORT, timeout=300000)
    pg.wait_for_function("!!(window.__gacha&&window.__gacha.UI&&window.__gacha.UI.bootReady)", timeout=300000)
    pg.wait_for_function("getComputedStyle(document.getElementById('btnStart')).opacity==='1'", timeout=60000)
    time.sleep(0.3); pg.click("#btnStart"); pg.wait_for_function("window.__gacha.Store.state==='idle'", timeout=30000); time.sleep(0.6)
    r = pg.evaluate("""() => {
      const C = window.__gacha.CONFIG.items;
      const pick = ['王选','钱学森','黄前久美子'];
      const out = {};
      for (const nm of pick) {
        const it = C.find(x => x.name === nm && /^c14/.test(String(x.id)));
        if (!it) { out[nm] = null; continue; }
        const hits = [];
        const walk = (o, path, d) => {
          if (!o || typeof o !== 'object' || d > 2) return;
          for (const k of Object.keys(o)) {
            const v = o[k];
            if (typeof v === 'string' && /卍解|BLEACH|黑崎/.test(v)) hits.push(path + '.' + k + '=' + v.slice(0,40));
            else if (v && typeof v === 'object' && d < 2) walk(v, path + '.' + k, d + 1);
          }
        };
        walk(it, 'it', 0);
        out[nm] = {id: it.id, hits, title: it.title, form: it.form, kind: it.kind, srcForm: it.source && it.source.form, srcWork: it.source && it.source.work, srcKind: it.source && it.source.kind};
      }
      return out;
    }""")
    print("FIELDS", json.dumps(r, ensure_ascii=False), flush=True)
    r2 = pg.evaluate("""async () => {
      const out = {};
      window.__gacha.UI.openCodex && window.__gacha.UI.openCodex();
      await new Promise(r => setTimeout(r, 900));
      out.codexBoxes = [...document.querySelectorAll('body *')].filter(e => e.offsetParent !== null && /^codex/i.test(e.id||'') ).map(e => e.tagName+'#'+e.id+'.'+e.className);
      out.btnsBefore = [...document.querySelectorAll('button, [role=button], .btn')].filter(e => e.offsetParent !== null).map(e => (e.id?'#'+e.id:'')+'.'+(e.className||'')+':'+(e.textContent||'').trim().slice(0,6)).slice(0,40);
      const inp = document.getElementById('codexSearch'); inp.value = '科学殿堂'; inp.dispatchEvent(new Event('input', {bubbles:true}));
      await new Promise(r => setTimeout(r, 900));
      const card = [...document.querySelectorAll('#codexGrid .codex-card, #codexGrid .cc')].find(e => /王选/.test(e.textContent||''));
      card && card.click(); await new Promise(r => setTimeout(r, 1000));
      const det = document.querySelector('.codex-detail');
      out.detHTML = det ? det.innerHTML.replace(/<svg[\\s\\S]*?<\\/svg>/g,'').replace(/<[^>]+>/g,' ').replace(/\\s+/g,' ').slice(0,420) : null;
      return out;
    }""")
    print("DOM", json.dumps(r2, ensure_ascii=False)[:2500], flush=True)
    ctx.close(); b.close()
finally:
    srv.terminate() if hasattr(srv, 'terminate') else srv.kill()
