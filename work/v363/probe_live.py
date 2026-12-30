import json,time
from playwright.sync_api import sync_playwright
URL="https://longheyudawang.github.io/gacha-codex/web/index.html"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/local/bin/chromium",args=["--use-gl=swiftshader","--enable-unsafe-swiftshader","--disable-dev-shm-usage"])
    pg=b.new_page(viewport={"width":1440,"height":900})
    pg.goto(URL,wait_until="domcontentloaded",timeout=180000)
    pg.wait_for_function("!!(window.__gacha&&window.__gacha.UI&&window.__gacha.UI.bootReady)",timeout=400000)
    r=pg.evaluate("""()=>{const ids=['c143619','c176492','c143616','c176510'];const o={};for(const id of ids){const it=window.__gacha.CONFIG.items.find(x=>x.id===id);o[id]=it?{n:it.name,img:it.img}:null;}return {bound:window.__V363_ART_BOUND__,seen:window.__V363_ART_SEEN__,items:o};}""")
    print(json.dumps(r,ensure_ascii=False))
    b.close()
