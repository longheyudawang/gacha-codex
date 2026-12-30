import os,time,sys
from playwright.sync_api import sync_playwright
URL="http://127.0.0.1:8099/web/index.html"; OUT=os.path.dirname(os.path.abspath(__file__))
def run(pg,tag):
    pg.goto(URL,wait_until="domcontentloaded",timeout=120000)
    pg.wait_for_function("!!(window.__gacha&&window.__gacha.UI&&window.__gacha.UI.bootReady)",timeout=300000)
    pg.wait_for_function("getComputedStyle(document.getElementById('btnStart')).opacity==='1'",timeout=60000)
    pg.click("#btnStart"); time.sleep(3)
    for t in ["图鉴","档案","角色"]:
        el=pg.query_selector("text=%s"%t)
        if el:
            try: el.click(timeout=3000); time.sleep(3); break
            except Exception: pass
    pg.screenshot(path=os.path.join(OUT,"shot_%s_a.jpg"%tag),quality=80,type="jpeg")
    # 找含「春野樱」的卡片并点开
    ok=pg.evaluate("""()=>{const els=[...document.querySelectorAll('*')].filter(e=>e.children.length===0&&/春野樱/.test(e.textContent)&&e.offsetParent);if(!els.length)return false;els[0].click();return true;}""")
    time.sleep(3)
    pg.screenshot(path=os.path.join(OUT,"shot_%s_b.jpg"%tag),quality=80,type="jpeg")
    print(tag,"clicked",ok)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/local/bin/chromium",args=["--use-gl=swiftshader","--enable-unsafe-swiftshader","--disable-dev-shm-usage"])
    run(b.new_page(viewport={"width":1440,"height":900}),"desk")
    run(b.new_page(viewport={"width":390,"height":844},device_scale_factor=2,is_mobile=True,has_touch=True),"mob")
    b.close()
