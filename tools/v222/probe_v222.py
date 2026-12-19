# -*- coding: utf-8 -*-
"""v222 探针：双视口验证（709 条立绘绑定 / 585 张新图真实加载 / 详情卡 / 经典十连）并截图。"""
import os, sys, time, json, subprocess, socket
from playwright.sync_api import sync_playwright
ROOT = "/home/user/Doubao/chats/38460879645333506/gacha-site"
WEB = ROOT + "/web"
SHOTS = "/home/user/Doubao/chats/38460879645333506/work/shots/"
SHOTS_LOCAL = ROOT + "/work/shots/"
os.makedirs(SHOTS, exist_ok=True); os.makedirs(SHOTS_LOCAL, exist_ok=True)
PORT = 8170
AM = json.load(open(ROOT + "/tools/v222/art_map.json", encoding="utf-8"))
AM_JS = json.dumps(AM, ensure_ascii=False)
NEWFILES = sorted(set(m["file"] for m in AM if m.get("new")))


def serve():
    p = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--directory", WEB], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for _ in range(60):
        try:
            s = socket.create_connection(("127.0.0.1", PORT), 0.2); s.close(); return p
        except OSError: time.sleep(0.2)
    raise RuntimeError("http server 未启动")


def detail(pg, term, shotname):
    out = pg.evaluate("""async (term) => {
      const G = window.__gacha, o = {};
      try { const bc = document.getElementById('btnCodexClose'); if (bc) bc.click(); await new Promise(r => setTimeout(r, 400)); } catch (e) {}
      G.UI.openCodex(); await new Promise(r => setTimeout(r, 700));
      const inp = document.getElementById('codexSearch');
      inp.value = term; inp.dispatchEvent(new Event('input', {bubbles: true}));
      await new Promise(r => setTimeout(r, 1500));
      const cards = [...document.querySelectorAll('#codexGrid .codex-card, #codexGrid .cc')];
      o.cards = cards.map(c => (c.textContent || '').replace(/\\s+/g, ' ').slice(0, 40)).slice(0, 4);
      if (cards[0]) cards[0].click();
      await new Promise(r => setTimeout(r, 1800));
      const dt = document.querySelector('.codex-detail');
      o.detTxt = dt ? dt.innerText.replace(/\\s+/g, ' ').slice(0, 260) : '';
      o.hasPlaceholder = dt ? /暂无立绘|程序化档案卡/.test(dt.innerText) : false;
      const im = dt ? dt.querySelector('img') : null;
      o.img = im ? {src: im.getAttribute('src'), w: im.naturalWidth, h: im.naturalHeight, ok: im.complete && im.naturalWidth > 0} : null;
      return o;
    }""", term)
    pg.screenshot(path=SHOTS + shotname)
    return out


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
          const byId={}; for(const it of C) byId[it.id]=it;
          let present=0, bound=0, miss=[], bad=[];
          for(const m of AM){ const it=byId[m.id]; if(!it){ miss.push(m.id); continue; } present++;
            if(it.img===m.file && it.portrait===m.file && it.artUrl===m.file) bound++;
            if(!it.source || !/公开人物资料页/.test(it.source.art||'')) bad.push(m.id); }
          return {lvl: window.__T__||null, total:C.length, boundVar: window.__V222_ART_BOUND__, seenVar: window.__V222_ART_SEEN__,
            mapped:AM.length, present, bound, miss:miss.slice(0,5), badSrc:bad.slice(0,5)};
        }""", AM_JS)
        print("[" + tag + "] BASE", json.dumps(base, ensure_ascii=False), flush=True)
        chk = pg.evaluate("""async (files)=>{ files=JSON.parse(files);
          const res={ok:0, fail:[], dims:[]}; const arr=files.slice();
          async function one(f){ return new Promise(r=>{ let d=false; const fin=(ok)=>{ if(d) return; d=true; if(ok) res.ok++; else res.fail.push(f); r(); };
            const im=new Image(); im.onload=()=>{ if(res.dims.length<6) res.dims.push(f+' '+im.naturalWidth+'x'+im.naturalHeight); fin(true); };
            im.onerror=()=>fin(false); setTimeout(()=>fin(false), 20000); im.src=f; }); }
          async function wk(){ while(arr.length){ await one(arr.shift()); } }
          await Promise.all([0,1,2,3,4,5,6,7].map(wk)); return res;
        }""", json.dumps(NEWFILES))
        print("[" + tag + "] ART", json.dumps(chk, ensure_ascii=False), flush=True)
        pg.wait_for_function("getComputedStyle(document.getElementById('btnStart')).opacity==='1'", timeout=90000)
        time.sleep(0.3); pg.click("#btnStart"); pg.wait_for_function("window.__gacha.Store.state==='idle'", timeout=30000); time.sleep(0.6)
        for term, shot in (("李连杰", "v222_%s_detail_cele.png" % tag), ("星乃一歌", "v222_%s_detail_pjsk.png" % tag), ("琼恩·雪诺", "v222_%s_detail_tv.png" % tag)):
            out = detail(pg, term, shot)
            print("[" + tag + "] DETAIL " + term, json.dumps(out, ensure_ascii=False), flush=True)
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
        pg.screenshot(path=SHOTS + "v222_%s_classic10.png" % tag)
        print("[" + tag + "] LOGS", json.dumps(logs[:8], ensure_ascii=False), flush=True)
        b.close()


if __name__ == "__main__":
    srv = serve()
    try:
        run("desk", (1440, 900), 1, False)
        run("mob", (390, 844), 2, True)
    finally:
        srv.terminate()