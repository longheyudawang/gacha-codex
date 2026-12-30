import time
from playwright.sync_api import sync_playwright
URL="http://127.0.0.1:8099/index.html"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/local/bin/chromium",args=["--use-gl=swiftshader","--enable-unsafe-swiftshader","--disable-dev-shm-usage"])
    pg=b.new_page(viewport={"width":1440,"height":900},device_scale_factor=1)
    pg.goto(URL,wait_until="domcontentloaded",timeout=120000)
    pg.wait_for_function("!!(window.__gacha&&window.__gacha.UI&&window.__gacha.UI.bootReady)",timeout=300000)
    try:
        pg.click("#btnStart",timeout=20000)
    except Exception as e: print('start click',e)
    time.sleep(6)
    for tag,iid in (("jack","c143619"),("cishen","c176492"),("llcy","c143616")):
        pg.evaluate("""(id)=>{const it=window.__gacha.CONFIG.items.find(x=>x.id===id);if(it&&window.__gacha.UI.openCodexForItem)window.__gacha.UI.openCodexForItem(it);}""",iid)
        time.sleep(4)
        info=pg.evaluate("""()=>{const im=[...document.querySelectorAll('img')].filter(e=>e.offsetParent&&e.naturalWidth>200).map(e=>({s:(e.getAttribute('src')||'').slice(-14),w:e.naturalWidth,h:e.naturalHeight}));return im.slice(0,4);}""")
        print(tag,info,flush=True)
        pg.screenshot(path='work/v363/v_desk_%s.jpg'%tag,quality=82,type='jpeg')
    b.close()
