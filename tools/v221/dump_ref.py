# -*- coding: utf-8 -*-
"""导出 v220 撞名校验快照：names / froms / workInfo keys → /tmp/v221/{names2.json,froms.json,wi_keys.json}"""
import json, os, sys, time, subprocess, socket
from playwright.sync_api import sync_playwright
ROOT = "/home/user/Doubao/chats/38460879645333506/gacha-site"
WEB = ROOT + "/web"
PORT = 8181
OUT = "/tmp/v221"
os.makedirs(OUT, exist_ok=True)

def serve():
    p = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--directory", WEB], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for _ in range(60):
        try:
            s = socket.create_connection(("127.0.0.1", PORT), 0.2); s.close(); return p
        except OSError: time.sleep(0.2)
    raise RuntimeError("http server 未启动")

srv = serve()
try:
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/local/bin/chromium", headless=True,
            args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
        ctx = b.new_context(viewport={"width": 1440, "height": 900}, device_scale_factor=1, locale="zh-CN")
        pg = ctx.new_page()
        pg.goto("http://127.0.0.1:%d/index.html" % PORT, timeout=300000)
        ok = False
        for _ in range(150):
            if pg.evaluate("!!(window.__gacha&&window.__gacha.UI&&window.__gacha.UI.bootReady)"):
                ok = True; break
            time.sleep(2)
        print("boot", ok, flush=True)
        res = pg.evaluate("""()=>{
          const C = window.__gacha.CONFIG.items;
          const names = new Set(), froms = new Set();
          for (const it of C) {
            if (it.name) names.add(it.name);
            if (it.zh) names.add(it.zh);
            if (it.from) froms.add(it.from);
            if (it.work) froms.add(it.work);
          }
          const wiEl = document.getElementById('workInfo');
          let wiKeys = [];
          try { wiKeys = Object.keys(JSON.parse(wiEl.textContent)); } catch(e) {}
          let maxId = 0;
          for (const it of C) { const m = /^c(\\d+)$/.exec(it.id||''); if (m) maxId = Math.max(maxId, +m[1]); }
          return {names: [...names], froms: [...froms], wiKeys, maxId, total: C.length};
        }""")
        json.dump(res["names"], open(OUT + "/names.json", "w", encoding="utf-8"), ensure_ascii=False)
        json.dump(res["froms"], open(OUT + "/froms.json", "w", encoding="utf-8"), ensure_ascii=False)
        json.dump(res["wiKeys"], open(OUT + "/wi_keys.json", "w", encoding="utf-8"), ensure_ascii=False)
        print("names", len(res["names"]), "froms", len(res["froms"]), "wiKeys", len(res["wiKeys"]), "maxId", res["maxId"], "total", res["total"], flush=True)
        b.close()
finally:
    srv.terminate()