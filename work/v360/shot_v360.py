import os, time
from playwright.sync_api import sync_playwright
URL = "http://127.0.0.1:8099/index.html"; OUT = os.path.dirname(os.path.abspath(__file__))

def run(pg, tag, box, names):
    pg.goto(URL, wait_until="domcontentloaded", timeout=120000)
    pg.wait_for_function("!!(window.__gacha&&window.__gacha.UI&&window.__gacha.UI.bootReady)", timeout=300000)
    pg.wait_for_function("getComputedStyle(document.getElementById('btnStart')).opacity==='1'", timeout=60000)
    pg.click("#btnStart"); time.sleep(3)
    pg.mouse.click(box[0], box[1]); time.sleep(3)
    pg.screenshot(path=os.path.join(OUT, "shot_%s_list.jpg" % tag), quality=82, type="jpeg")
    for i, nm in enumerate(names):
        ok = pg.evaluate("""(nm)=>{const els=[...document.querySelectorAll('*')].filter(e=>e.children.length===0&&e.textContent.trim().startsWith(nm)&&e.offsetParent);if(!els.length)return 0;els[0].click();return els.length;}""", nm)
        time.sleep(3)
        pg.screenshot(path=os.path.join(OUT, "shot_%s_d%d.jpg" % (tag, i)), quality=82, type="jpeg")
        st = pg.evaluate("""()=>{const im=[...document.querySelectorAll('img')].filter(e=>e.offsetParent&&e.naturalWidth>200);return im.slice(0,3).map(e=>({src:e.getAttribute('src'),w:e.naturalWidth,h:e.naturalHeight}))}""")
        print(tag, nm, "hits", ok, st, flush=True)
        pg.evaluate("()=>{document.body.click();}"); time.sleep(1)
        pg.keyboard.press("Escape"); time.sleep(1)

with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/local/bin/chromium", args=["--use-gl=swiftshader", "--enable-unsafe-swiftshader", "--disable-dev-shm-usage"])
    run(b.new_page(viewport={"width": 1440, "height": 900}), "desk", (1260, 36), ["手鞠", "猿飞阿斯玛", "江户川柯南", "诸伏景光"])
    run(b.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True, has_touch=True), "mob", (330, 30), ["手鞠", "铃木次郎吉"])
    b.close()
