# -*- coding: utf-8 -*-
"""v219 探针：双视口验证注入结果（条目/作品/详情卡/经典十连）并截图。"""
import os, sys, time, json, subprocess, socket
from playwright.sync_api import sync_playwright
WEB = "/home/user/Doubao/chats/38460879645333506/gacha-site/web"
SHOTS = "/home/user/Doubao/chats/38460879645333506/work/shots/"
PORT = 8161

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
          const G=window.__gacha, C=G.CONFIG.items;
          const newIds=[]; for(let i=146372;i<=146747;i++) newIds.push('c'+i);
          const present=newIds.filter(id=>C.some(x=>x.id===id));
          const bad=[]; for(const it of C){ if(!newIds.includes(it.id)) continue; const s=it.source||{}; if(s.form||s.kind||/卍解|BLEACH/.test(JSON.stringify(s))) bad.push(it.id); }
          const wi=G.CONFIG.workInfo||window.__workInfo||{};
          let wiKeys=0,wiNon=0; for(const k in wi){ wiKeys++; if(wi[k]&&String(wi[k].d||'').trim()) wiNon++; }
          const noart=C.filter(it=>!(it.portrait||it.artUrl||it.img)).length;
          let cur=0; for(const it of C) if(it.curated) cur++;
          return {lvl:window.__T__||null, total:C.length, curated:cur, works:Object.keys(wi).length, wiKeys, wiNon,
            newPresent:present.length, badSource:bad.slice(0,5), noart,
            newWork:wi['勇者传']||null, newWork2:wi['底特律：变人']||null,
            sample:C.filter(x=>['c146372','c146418','c146472','c146527','c146577','c146658'].includes(x.id)).map(x=>({id:x.id,name:x.name,work:x.work,rar:x.rarity,bioLen:(x.bio||'').length,img:x.img||x.portrait||x.artUrl||''}))};
        }""")
        print("[" + tag + "] BASE", json.dumps(base, ensure_ascii=False), flush=True)
        pg.wait_for_function("getComputedStyle(document.getElementById('btnStart')).opacity==='1'", timeout=90000)
        time.sleep(0.3); pg.click("#btnStart"); pg.wait_for_function("window.__gacha.Store.state==='idle'", timeout=30000); time.sleep(0.6)
        # 图鉴搜「许七安」→ 详情
        out = pg.evaluate("""async () => {
          const G = window.__gacha, o = {};
          G.UI.openCodex(); await new Promise(r => setTimeout(r, 800));
          const inp = document.getElementById('codexSearch');
          inp.value = '许七安'; inp.dispatchEvent(new Event('input', {bubbles:true}));
          await new Promise(r => setTimeout(r, 1200));
          const cards = [...document.querySelectorAll('#codexGrid .codex-card, #codexGrid .cc')];
          o.cards = cards.map(c => (c.textContent || '').replace(/\\s+/g, ' ').slice(0, 50));
          if (cards[0]) cards[0].click();
          await new Promise(r => setTimeout(r, 1500));
          const dt = document.querySelector('.codex-detail');
          o.detTxt = dt ? dt.innerText.replace(/\\s+/g, ' ').slice(0, 420) : '';
          o.hasPlaceholder = dt ? /暂无立绘|程序化档案卡/.test(dt.innerText) : false;
          const cl = document.querySelector('.codex-detail .dn-close'); if (cl) cl.click();
          await new Promise(r => setTimeout(r, 400));
          o.workArchive = null; try { const f = G.CONFIG.workInfo['勇者传']; o.workArchive = f ? {t:f.t, d:(f.d||'').slice(0,60)} : null; } catch(e){}
          const bc = document.getElementById('btnCodexClose'); if (bc) bc.click();
          return o;
        }""")
        print("[" + tag + "] DETAIL", json.dumps(out, ensure_ascii=False), flush=True)
        pg.screenshot(path=SHOTS + "v219_%s_detail.png" % tag)
        time.sleep(0.4)
        out2 = pg.evaluate("""async () => {
          const G = window.__gacha, o = {};
          try {
            G.setGachaMode('classic'); await new Promise(r => setTimeout(r, 700));
            const b = document.getElementById('btnTen'); o.hasTen = !!b;
            if (b) { b.click(); await new Promise(r => setTimeout(r, 4200)); }
            o.cards = document.querySelectorAll('.card-collect, .cc-item, .result-card, .draw-card').length;
            o.txt = [...document.querySelectorAll('.card-collect, .result-card, .draw-card')].map(c=>c.innerText.replace(/\\s+/g,' ').slice(0,20)).slice(0,10);
          } catch (e) { o.err = String(e); }
          return o;
        }""")
        print("[" + tag + "] CLASSIC10", json.dumps(out2, ensure_ascii=False), flush=True)
        pg.screenshot(path=SHOTS + "v219_%s_classic10.png" % tag)
        print("[" + tag + "] LOGS", logs[:8], flush=True)
        b.close()

if __name__ == "__main__":
    srv = serve()
    try:
        run("desk", (1440, 900), 1, False)
        run("mob", (390, 844), 2, True)
    finally:
        srv.terminate()