# -*- coding: utf-8 -*-
"""v221 探针：双视口验证（323 条新增 / 32 部新作品 / 20 条同名继承立绘绑定 / 详情卡 / 经典十连）并截图。"""
import os, sys, time, json, subprocess, socket
from playwright.sync_api import sync_playwright
WEB = "/home/user/Doubao/chats/38460879645333506/gacha-site/web"
SHOTS = "/home/user/Doubao/chats/38460879645333506/work/shots/"
PORT = 8169
AM = json.load(open("/home/user/Doubao/chats/38460879645333506/gacha-site/tools/v221/inherit_ok.json", encoding="utf-8"))
AM_JS = json.dumps(AM, ensure_ascii=False)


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
        base = pg.evaluate("""(AM)=>{
          AM=JSON.parse(AM); const G=window.__gacha, C=G.CONFIG.items;
          const newIds=[]; for(let i=147284;i<=147606;i++) newIds.push('c'+i);
          const byId={}; for(const it of C) byId[it.id]=it;
          const present=newIds.filter(id=>byId[id]);
          const cats={}, rars={}; let bioShort=0, bioLenSum=0;
          for(const id of present){ const it=byId[id]; cats[it.cat||it.kind||'?']=(cats[it.cat||it.kind||'?']||0)+1; rars[it.rarity]=(rars[it.rarity]||0)+1;
            const bl=(it.bio||'').length; bioLenSum+=bl; if(bl<60||bl>120) bioShort++; }
          const wi=G.CONFIG.workInfo||window.__workInfo||{};
          let wiKeys=0; for(const k in wi) wiKeys++;
          // art binding
          let bound=0, fileOk=0, itemOk=0, miss=[]; 
          for(const m of AM){ const it=byId[m.id]; if(it && (it.img===m.art || it.portrait===m.art)) itemOk++; }
          return {lvl:window.__T__||null, total:C.length, works:wiKeys, newPresent:present.length, cats, rars, bioShort, bioAvg:Math.round(bioLenSum/Math.max(1,present.length)),
            bound:window.__V220_ART_BOUND__, seen:window.__V220_ART_SEEN__, itemOk,
            newWork1: wi['V字仇杀队']||null, newWork2: wi['摩尔庄园']||null, newWork3: (()=>{const w=wi['那年那兔那些事儿'];return w?{t:w.t,d:(w.d||'').slice(0,40),k:(w.k||[]).slice(0,3)}:null})(),
            sample:present.slice(0,3).map(id=>({id,name:byId[id].name,work:byId[id].work,rar:byId[id].rarity,zh:byId[id].zh,bio:(byId[id].bio||'').length}))};
        }""", AM_JS)
        # 逐张在浏览器里真实加载 227 张新立绘
        chk = pg.evaluate("""async (AM)=>{ AM=JSON.parse(AM);
          const res = {ok:0, fail:[], dims:[]};
          let i=0;
          async function one(m){ return new Promise(r=>{ let done=false; const fin=(ok)=>{ if(done) return; done=true; if(ok) res.ok++; else res.fail.push(m.art+' '+m.name); r(); }; const im=new Image(); im.onload=()=>{ if(res.dims.length<6) res.dims.push(m.name+' '+im.naturalWidth+'x'+im.naturalHeight); fin(true); }; im.onerror=()=>fin(false); setTimeout(()=>fin(false), 15000); im.src=m.art; }); }
          const N=6, arr=AM.slice(); async function worker(){ while(arr.length){ const m=arr.shift(); await one(m); } }
          await Promise.all(Array.from({length:N}, worker));
          return res;
        }""", AM_JS)
        print("[" + tag + "] BASE", json.dumps(base, ensure_ascii=False), flush=True)
        print("[" + tag + "] ART227", json.dumps(chk, ensure_ascii=False), flush=True)
        pg.wait_for_function("getComputedStyle(document.getElementById('btnStart')).opacity==='1'", timeout=90000)
        time.sleep(0.3); pg.click("#btnStart"); pg.wait_for_function("window.__gacha.Store.state==='idle'", timeout=30000); time.sleep(0.6)
        out = pg.evaluate("""async () => {
          const G = window.__gacha, o = {};
          G.UI.openCodex(); await new Promise(r => setTimeout(r, 800));
          const inp = document.getElementById('codexSearch');
          inp.value = '聊天棒'; inp.dispatchEvent(new Event('input', {bubbles:true}));
          await new Promise(r => setTimeout(r, 1500));
          const cards = [...document.querySelectorAll('#codexGrid .codex-card, #codexGrid .cc')];
          o.cards = cards.map(c => (c.textContent || '').replace(/\\s+/g, ' ').slice(0, 50)).slice(0, 6);
          if (cards[0]) cards[0].click();
          await new Promise(r => setTimeout(r, 1800));
          const dt = document.querySelector('.codex-detail');
          o.detTxt = dt ? dt.innerText.replace(/\\s+/g, ' ').slice(0, 300) : '';
          o.hasPlaceholder = dt ? /暂无立绘|程序化档案卡/.test(dt.innerText) : false;
          const im = dt ? dt.querySelector('img') : null;
          o.img = im ? {src: im.getAttribute('src'), w: im.naturalWidth, h: im.naturalHeight, ok: im.complete && im.naturalWidth > 0} : null;
          return o;
        }""")
        print("[" + tag + "] DETAIL_NEW1", json.dumps(out, ensure_ascii=False), flush=True)
        pg.screenshot(path=SHOTS + "v221_%s_detail_new1.png" % tag)
        time.sleep(0.4)
        out2 = pg.evaluate("""async () => {
          const G = window.__gacha, o = {};
          try {
            const bc = document.getElementById('btnCodexClose'); if (bc) bc.click();
            await new Promise(r => setTimeout(r, 500));
            G.setGachaMode('classic'); await new Promise(r => setTimeout(r, 700));
            const b = document.getElementById('btnTen'); o.hasTen = !!b;
            if (b) { b.click(); await new Promise(r => setTimeout(r, 4200)); }
            o.cards = document.querySelectorAll('.card-collect, .cc-item, .result-card, .draw-card').length;
          } catch (e) { o.err = String(e); }
          return o;
        }""")
        print("[" + tag + "] CLASSIC10", json.dumps(out2, ensure_ascii=False), flush=True)
        pg.screenshot(path=SHOTS + "v221_%s_classic10.png" % tag)
        print("[" + tag + "] LOGS", json.dumps(logs[:8], ensure_ascii=False), flush=True)
        b.close()


if __name__ == "__main__":
    srv = serve()
    try:
        run("desk", (1440, 900), 1, False)
        run("mob", (390, 844), 2, True)
    finally:
        srv.terminate()