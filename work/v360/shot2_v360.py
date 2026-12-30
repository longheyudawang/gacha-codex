import os, time, json, traceback
from playwright.sync_api import sync_playwright
URL = "http://127.0.0.1:8099/index.html"; OUT = os.path.dirname(os.path.abspath(__file__))
IDS = ["c141177", "c141309", "c141229", "c141477", "c141511", "c141553"]

def run(pg, tag):
    pg.goto(URL, wait_until="domcontentloaded", timeout=120000)
    pg.wait_for_function("!!(window.__gacha&&window.__gacha.UI&&window.__gacha.UI.bootReady)", timeout=300000)
    time.sleep(2)
    pg.evaluate("()=>{const b=document.getElementById('btnStart'); if(b) b.click();}")
    time.sleep(4)
    for k, cid in enumerate(IDS):
        st = pg.evaluate("""(cid)=>{
          const it=(window.__gacha.CONFIG.items||[]).find(x=>x&&x.id===cid);
          if(!it) return {err:'no item'};
          try{ window.__gacha.UI.openCodexForItem(it);}catch(e){return {err:String(e).slice(0,120)};}
          return {id:it.id, zh:it.zh, img:it.img, artFixed:!!it.artFixed};
        }""", cid)
        time.sleep(3)
        pg.screenshot(path=os.path.join(OUT, "d_%s_%d.jpg" % (tag, k)), quality=80, type="jpeg")
        im = pg.evaluate("""()=>{const a=[...document.querySelectorAll('img')].filter(e=>e.offsetParent&&e.naturalWidth>150).map(e=>({s:e.getAttribute('src'),w:e.naturalWidth,h:e.naturalHeight}));return a.slice(0,2);}""")
        print(tag, cid, st, im, flush=True)
        pg.evaluate("()=>{document.dispatchEvent(new KeyboardEvent('keydown',{key:'Escape'}));}"); time.sleep(1)

with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/local/bin/chromium", args=["--use-gl=swiftshader", "--enable-unsafe-swiftshader", "--disable-dev-shm-usage"])
    try:
        run(b.new_page(viewport={"width": 1440, "height": 900}), "desk")
    except Exception:
        traceback.print_exc()
    try:
        run(b.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True, has_touch=True), "mob")
    except Exception:
        traceback.print_exc()
    b.close()
