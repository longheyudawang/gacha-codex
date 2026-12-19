# -*- coding: utf-8 -*-
"""导出全部「暂无立绘」条目 + 主库同名继承候选（浏览器内算好，只回传小结果）。"""
import json, os, sys, time, subprocess, socket
from playwright.sync_api import sync_playwright
ROOT = "/home/user/Doubao/chats/38460879645333506/gacha-site"
WEB = ROOT + "/web"
PORT = 8171
OUT = ROOT + "/tools/v220"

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
          const noart = [];
          const byName = new Map();
          const byNorm = new Map();
          const norm = s => (s||'').replace(/[·・\\s\\.\\-—_()（）\\[\\]【】]/g,'');
          for (const it of C) {
            const a = it.portrait || it.artUrl || it.img || '';
            if (a) {
              const nm = it.name || '';
              if (nm && !byName.has(nm)) byName.set(nm, {art: a, from: it.from || it.work || '', id: it.id, name: nm, src: (it.source && it.source.art) || ''});
              const nk = norm(nm);
              if (nk && !byNorm.has(nk)) byNorm.set(nk, {art: a, from: it.from || it.work || '', id: it.id, name: nm, src: (it.source && it.source.art) || ''});
            }
          }
          const inheritExact = [], inheritNorm = [];
          for (const it of C) {
            const a = it.portrait || it.artUrl || it.img || '';
            if (a) continue;
            const nm = it.name || '', w = it.from || it.work || '';
            noart.push({id: it.id, name: nm, zh: it.zh || nm, from: w, cat: it.cat || '', rarity: it.rarity || ''});
            const srcRec = byName.get(nm);
            if (srcRec) inheritExact.push({id: it.id, name: nm, from: w, src: srcRec});
            else { const n = byNorm.get(norm(nm)); if (n) inheritNorm.push({id: it.id, name: nm, from: w, src: n}); }
          }
          return {total: C.length, noart, inheritExact, inheritNorm};
        }""")
        json.dump(res["noart"], open(OUT + "/noart.json", "w", encoding="utf-8"), ensure_ascii=False)
        json.dump({"exact": res["inheritExact"], "norm": res["inheritNorm"]}, open(OUT + "/inherit.json", "w", encoding="utf-8"), ensure_ascii=False)
        print("total", res["total"], "noart", len(res["noart"]), "inheritExact", len(res["inheritExact"]), "inheritNorm", len(res["inheritNorm"]), flush=True)
        b.close()
finally:
    srv.terminate()