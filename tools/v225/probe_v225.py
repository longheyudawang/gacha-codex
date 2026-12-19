# -*- coding: utf-8 -*-
"""v225 探针：双视口验证（359 条新增 / 新作品档案 / v222 立绘 709 绑定修复 / 详情 / 经典十连）并截图。"""
import os, sys, time, json, subprocess, socket
from playwright.sync_api import sync_playwright
WEB = "/home/user/Doubao/chats/38460879645333506/gacha-site/web"
SHOTS = "/home/user/Doubao/chats/38460879645333506/work/shots/"
PORT = 8174
os.makedirs(SHOTS, exist_ok=True)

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
          const G=window.__gacha, C=G.CONFIG.items, byId={}; for(const it of C) byId[it.id]=it;
          const newIds=[]; for(let i=148515;i<=148964;i++) newIds.push('c'+i);
          const present=newIds.filter(id=>byId[id]);
          const cats={}, rars={}; let bioBad=0, bioSum=0, badSource=0;
          for(const id of present){ const it=byId[id]; cats[it.cat]=(cats[it.cat]||0)+1; rars[it.rarity]=(rars[it.rarity]||0)+1;
            const bl=(it.bio||'').length; bioSum+=bl; if(bl<60||bl>120) bioBad++;
            const s=it.source||{}; if(s.form==='卍解形态'||/BLEACH|卍解/.test((s.art||'')+(s.work||''))) badSource++; }
          // v222 art binding check
          const A=window.__V222_ART__||{}; let seen=0, bound=0;
          for(const k in A){ const it=byId[k]; if(!it) continue; seen++; const f=A[k][0]; if(it.img===f && it.portrait===f && it.artUrl===f && (it.source&&(it.source.art||'').indexOf('百度百科')>=0)) bound++; }
          let wi={}; try{ wi=JSON.parse(document.getElementById('workInfo').textContent)||{}; }catch(e){} let wiKeys=Object.keys(wi).length;
          return {lvl:window.__T__||null, total:C.length, works:wiKeys, newPresent:present.length, cats, rars, bioBad, bioAvg:Math.round(bioSum/Math.max(1,present.length)), badSource,
            v222BoundVar:window.__V222_ART_BOUND__, v222SeenVar:window.__V222_ART_SEEN__, v222Map:seen, v222Bound:bound,
            newWork1: wi['花牌情缘']?{t:wi['花牌情缘'].t,d:(wi['花牌情缘'].d||'').slice(0,40)}:null,
            newWork2: wi['窃听风暴']?{t:wi['窃听风暴'].t,d:(wi['窃听风暴'].d||'').slice(0,40)}:null,
            sample:present.slice(0,3).map(id=>({id,name:byId[id].name,work:byId[id].work,rar:byId[id].rarity,len:(byId[id].bio||'').length}))};
        }""")
        print("[" + tag + "] BASE", json.dumps(base, ensure_ascii=False), flush=True)
        pg.wait_for_function("getComputedStyle(document.getElementById('btnStart')).opacity==='1'", timeout=90000)
        time.sleep(0.3); pg.click("#btnStart"); pg.wait_for_function("window.__gacha.Store.state==='idle'", timeout=30000); time.sleep(0.6)
        # 详情：新条目《十日终焉》齐夏
        out = pg.evaluate("""async () => {
          const G = window.__gacha, o = {};
          G.UI.openCodex(); await new Promise(r => setTimeout(r, 800));
          const inp = document.getElementById('codexSearch');
          inp.value = '绫濑千早'; inp.dispatchEvent(new Event('input', {bubbles:true}));
          await new Promise(r => setTimeout(r, 1500));
          const cards = [...document.querySelectorAll('#codexGrid .codex-card, #codexGrid .cc')];
          o.cards = cards.map(c => (c.textContent || '').replace(/\\s+/g, ' ').slice(0, 46)).slice(0, 5);
          if (cards[0]) cards[0].click();
          await new Promise(r => setTimeout(r, 1800));
          const dt = document.querySelector('.codex-detail');
          o.detTxt = dt ? dt.innerText.replace(/\\s+/g, ' ').slice(0, 260) : '';
          o.hasPlaceholder = dt ? /暂无立绘|程序化档案卡/.test(dt.innerText) : false;
          o.hasWork = dt ? /花牌情缘/.test(dt.innerText) : false;
          return o;
        }""")
        print("[" + tag + "] DETAIL_NEW", json.dumps(out, ensure_ascii=False), flush=True)
        pg.screenshot(path=SHOTS + "v225_%s_detail_new.png" % tag)
        time.sleep(0.4)
        # 详情：v222 修复条目 g70784（星乃一歌）
        out3 = pg.evaluate("""async () => {
          const G = window.__gacha, o = {};
          try {
            const bc = document.getElementById('btnCodexClose'); if (bc) bc.click();
            await new Promise(r => setTimeout(r, 500));
            G.UI.openCodex(); await new Promise(r => setTimeout(r, 600));
            const inp = document.getElementById('codexSearch');
            inp.value = 'Brand New Style'; inp.dispatchEvent(new Event('input', {bubbles:true}));
            await new Promise(r => setTimeout(r, 1200));
            const cards = [...document.querySelectorAll('#codexGrid .codex-card, #codexGrid .cc')];
            o.n = cards.length; o.first = cards[0] ? (cards[0].textContent||'').replace(/\\s+/g,' ').slice(0,30) : '';
            const target = document.querySelector('#codexGrid .codex-card[data-id="g70784"]') || cards.find(c => /Brand New Style/.test(c.textContent||'')) || cards[0];
            if (target) target.click();
            await new Promise(r => setTimeout(r, 1500));
            const im = document.querySelector('.codex-detail img');
            o.img = im ? {src: im.getAttribute('src'), ok: im.complete && im.naturalWidth > 0, w: im.naturalWidth, h: im.naturalHeight} : null;
          } catch (e) { o.err = String(e); }
          return o;
        }""")
        print("[" + tag + "] DETAIL_V222FIX", json.dumps(out3, ensure_ascii=False), flush=True)
        time.sleep(0.3)
        out2 = pg.evaluate("""async () => {
          const G = window.__gacha, o = {};
          try {
            const bc = document.getElementById('btnCodexClose'); if (bc) bc.click();
            await new Promise(r => setTimeout(r, 500));
            G.setGachaMode('classic'); await new Promise(r => setTimeout(r, 700));
            const b = document.getElementById('btnTen'); o.hasTen = !!b;
            if (b) { b.click(); await new Promise(r => setTimeout(r, 4200)); }
            o.cards = document.querySelectorAll('#tenGrid .ten-card').length; o.overlayOpen = !document.getElementById('tenOverlay').hidden;
          } catch (e) { o.err = String(e); }
          return o;
        }""")
        print("[" + tag + "] CLASSIC10", json.dumps(out2, ensure_ascii=False), flush=True)
        pg.screenshot(path=SHOTS + "v225_%s_classic10.png" % tag)
        print("[" + tag + "] LOGS", json.dumps(logs[:8], ensure_ascii=False), flush=True)
        b.close()

if __name__ == "__main__":
    srv = serve()
    try:
        run("desk", (1440, 900), 1, False)
        run("mob", (390, 844), 2, True)
    finally:
        srv.terminate()
