import time
from playwright.sync_api import sync_playwright
URL="http://127.0.0.1:8099/index.html"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/local/bin/chromium",args=["--use-gl=swiftshader","--enable-unsafe-swiftshader","--disable-dev-shm-usage"])
    pg=b.new_page(viewport={"width":1440,"height":900},device_scale_factor=1)
    pg.goto(URL,wait_until="domcontentloaded",timeout=120000)
    pg.wait_for_function("!!(window.__gacha&&window.__gacha.UI&&window.__gacha.UI.bootReady)",timeout=300000)
    try: pg.click("#btnStart",timeout=20000)
    except Exception as e: print('start',e)
    time.sleep(5)
    # 打开图鉴
    opened=pg.evaluate("""()=>{const U=window.__gacha.UI;for(const k of ['openCodex','showCodex','toggleCodex','openCodexAll']){if(typeof U[k]==='function'){try{U[k]();return k}catch(e){}}}return null;}""")
    print('opened',opened,flush=True)
    time.sleep(3)
    res=pg.evaluate("""()=>{const s=[...document.querySelectorAll('input')].filter(e=>e.offsetParent);return s.map(e=>e.placeholder||e.id||e.className).slice(0,5);}""")
    print('inputs',res,flush=True)
    pg.screenshot(path='work/v363/v_desk_codex.jpg',quality=82,type='jpeg')
    b.close()
