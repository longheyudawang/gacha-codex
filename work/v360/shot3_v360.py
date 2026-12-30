import os, time, traceback
from playwright.sync_api import sync_playwright
URL="http://127.0.0.1:8099/index.html"; OUT=os.path.dirname(os.path.abspath(__file__))

def run(pg, tag, queries):
    pg.goto(URL, wait_until="domcontentloaded", timeout=120000)
    pg.wait_for_function("!!(window.__gacha&&window.__gacha.UI&&window.__gacha.UI.bootReady)", timeout=300000)
    time.sleep(2)
    pg.evaluate("()=>window.__gacha.UI.openCodexForItem(window.__gacha.CONFIG.items.find(x=>x&&x.id==='c141177'))")
    time.sleep(2)
    inp = pg.locator("input[placeholder*='搜中文名']").first
    inp.click(); inp.fill(""); 
    for k,q in enumerate(queries):
        inp.fill(q); time.sleep(2)
        card = pg.locator("[data-id], .cx-card, .codex-card, .card").first
        n = pg.evaluate("""()=>{const c=[...document.querySelectorAll('[data-id]')].filter(e=>e.offsetParent);return c.length}""")
        if n:
            pg.evaluate("()=>{const c=[...document.querySelectorAll('[data-id]')].filter(e=>e.offsetParent)[0];c.click();}")
        time.sleep(3)
        pg.screenshot(path=os.path.join(OUT,"x_%s_%d.jpg"%(tag,k)), quality=80, type="jpeg")
        info = pg.evaluate("""()=>{const a=[...document.querySelectorAll('img')].filter(e=>e.offsetParent&&e.naturalWidth>300).map(e=>({s:e.getAttribute('src'),w:e.naturalWidth,h:e.naturalHeight}));return {cards:document.querySelectorAll('[data-id]').length, imgs:a.slice(0,3)};}""")
        print(tag,q,n,info,flush=True)

with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/local/bin/chromium",args=["--use-gl=swiftshader","--enable-unsafe-swiftshader","--disable-dev-shm-usage"])
    try:
        run(b.new_page(viewport={"width":1440,"height":900}),"desk",["手鞠","江户川柯南","托斯"])
    except Exception: traceback.print_exc()
    try:
        run(b.new_page(viewport={"width":390,"height":844},device_scale_factor=2,is_mobile=True,has_touch=True),"mob",["手鞠","诸伏景光"])
    except Exception: traceback.print_exc()
    b.close()
