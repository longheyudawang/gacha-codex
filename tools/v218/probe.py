# -*- coding: utf-8 -*-
"""v218 立绘补齐探针：双视口检查新补立绘的图鉴卡/详情/来源/经典十连。"""
import os, sys, time, json, subprocess, socket, urllib.parse
from playwright.sync_api import sync_playwright
WEB = "/home/user/Doubao/chats/38460879645333506/gacha-site/web"
SHOTS = "/home/user/Doubao/chats/38460879645333506/work/shots/"
PORT = 8155

def serve():
    p = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--directory", WEB], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for _ in range(60):
        try:
            s = socket.create_connection(("127.0.0.1", PORT), 0.2); s.close(); return p
        except OSError: time.sleep(0.2)
    raise RuntimeError("http server 未启动")

def run(tag, vp, dsf, mobile):
    logs = []
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/local/bin/chromium", headless=True,
            args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
        ctx = b.new_context(viewport={"width": vp[0], "height": vp[1]}, device_scale_factor=dsf, locale="zh-CN", is_mobile=mobile, has_touch=mobile)
        pg = ctx.new_page()
        pg.on("console", lambda m: logs.append(m.type + ": " + m.text[:200]) if m.type == "error" else None)
        pg.on("pageerror", lambda e: logs.append("PAGEERR: " + str(e)[:200]))
        pg.goto("http://127.0.0.1:%d/index.html" % PORT, timeout=300000)
        pg.wait_for_function("!!(window.__gacha&&window.__gacha.UI&&window.__gacha.UI.bootReady)", timeout=300000)
        base = pg.evaluate("""()=>{
          const C=window.__gacha.CONFIG.items; let noart=0, local=0;
          for(const it of C){ const a=it.portrait||it.artUrl||it.img||''; if(!a) noart++; else if(a.startsWith('art/')) local++; }
          const names=['芙莉莲','钟离','纣王','成龙','张楚岚','樱木花道','唐三藏','驱魔少年'];
          const map={}; for(const it of C){ if(names.includes(it.name)||names.includes(it.from)){} }
          const probe=['c143349','c143541','x00014','c143621','c143329','c143334','x00001','x00452'].map(id=>{const it=C.find(x=>x.id===id); return it?{id,name:it.name,art:it.portrait||it.artUrl||'',src:(it.source&&it.source.art||'').slice(0,90),chan:it.source&&it.source.channel}:null;});
          return {bound:window.__V218_ART_BOUND__,seen:window.__V218_ART_SEEN__,noart,local,probe};
        }""")
        print("[" + tag + "] BASE", json.dumps(base, ensure_ascii=False), flush=True)
        pg.wait_for_function("getComputedStyle(document.getElementById('btnStart')).opacity==='1'", timeout=60000)
        time.sleep(0.3); pg.click("#btnStart"); pg.wait_for_function("window.__gacha.Store.state==='idle'", timeout=30000); time.sleep(0.6)
        # 图鉴搜索 → 详情
        out = pg.evaluate("""async () => {
          const G = window.__gacha, o = {};
          G.UI.openCodex(); await new Promise(r => setTimeout(r, 800));
          const inp = document.getElementById('codexSearch');
          inp.value = '芙莉莲'; inp.dispatchEvent(new Event('input', {bubbles:true}));
          await new Promise(r => setTimeout(r, 1200));
          const cards = [...document.querySelectorAll('#codexGrid .codex-card, #codexGrid .cc')];
          o.cards = cards.map(c => (c.textContent || '').replace(/\\s+/g, ' ').slice(0, 40));
          if (cards[0]) cards[0].click();
          await new Promise(r => setTimeout(r, 1500));
          const di = document.querySelector('.codex-detail img.cc-portrait, .codex-detail img');
          if (di) { o.detOk = di.complete && di.naturalWidth > 0; o.detSrc = (di.currentSrc || di.src || '').slice(-18); o.detW = di.naturalWidth; o.detH = di.naturalHeight; }
          o.detTitle = (document.querySelector('.codex-detail h3, .codex-detail .cc-name') || {}).textContent || '';
          o.detTxt = (document.querySelector('.codex-detail') || {}).innerText ? document.querySelector('.codex-detail').innerText.replace(/\\s+/g, ' ').slice(0, 400) : '';
          const cl = document.querySelector('.codex-detail .dn-close'); if (cl) cl.click();
          await new Promise(r => setTimeout(r, 400));
          const bc = document.getElementById('btnCodexClose'); if (bc) bc.click();
          return o;
        }""")
        print("[" + tag + "] DETAIL", json.dumps(out, ensure_ascii=False), flush=True)
        pg.screenshot(path=SHOTS + "v218_%s_detail.png" % tag)
        time.sleep(0.5)
        out2 = pg.evaluate("""async () => {
          const G = window.__gacha, o = {};
          try {
            G.setGachaMode('classic'); await new Promise(r => setTimeout(r, 700));
            const b = document.getElementById('btnTen'); o.hasTen = !!b;
            if (b) { b.click(); await new Promise(r => setTimeout(r, 3800)); }
            o.cards = document.querySelectorAll('.card-collect, .cc-item, .result-card, .draw-card').length;
            o.imgs = [...document.querySelectorAll('img')].filter(i => i.complete && i.naturalWidth > 0 && /art\\//.test(i.src)).length;
          } catch (e) { o.err = String(e); }
          return o;
        }""")
        print("[" + tag + "] CLASSIC10", json.dumps(out2, ensure_ascii=False), flush=True)
        pg.screenshot(path=SHOTS + "v218_%s_classic10.png" % tag)
        print("[" + tag + "] LOGS", logs[:6], flush=True)
        b.close()

if __name__ == "__main__":
    srv = serve()
    try:
        run("desk", (1440, 900), 1, False)
        run("mob", (390, 844), 2, True)
    finally:
        srv.terminate()
