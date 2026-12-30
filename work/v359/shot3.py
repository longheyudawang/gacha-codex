import os,time,sys
from playwright.sync_api import sync_playwright
URL="http://127.0.0.1:8099/web/index.html"; OUT=os.path.dirname(os.path.abspath(__file__))
def run(pg,tag,box):
    pg.goto(URL,wait_until="domcontentloaded",timeout=120000)
    pg.wait_for_function("!!(window.__gacha&&window.__gacha.UI&&window.__gacha.UI.bootReady)",timeout=300000)
    pg.wait_for_function("getComputedStyle(document.getElementById('btnStart')).opacity==='1'",timeout=60000)
    pg.click("#btnStart"); time.sleep(3)
    pg.mouse.click(box[0],box[1]); time.sleep(3)
    pg.screenshot(path=os.path.join(OUT,"shot_%s_g.jpg"%tag),quality=82,type="jpeg")
    ok=pg.evaluate("""()=>{const els=[...document.querySelectorAll('*')].filter(e=>e.children.length===0&&/春野樱/.test(e.textContent)&&e.offsetParent);if(!els.length)return 0;els[0].click();return els.length;}""")
    time.sleep(3)
    pg.screenshot(path=os.path.join(OUT,"shot_%s_h.jpg"%tag),quality=82,type="jpeg")
    print(tag,"hits",ok)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/local/bin/chromium",args=["--use-gl=swiftshader","--enable-unsafe-swiftshader","--disable-dev-shm-usage"])
    run(b.new_page(viewport={"width":1440,"height":900}),"desk",(1260,36))
    run(b.new_page(viewport={"width":390,"height":844},device_scale_factor=2,is_mobile=True,has_touch=True),"mob",(330,30))
    b.close()
