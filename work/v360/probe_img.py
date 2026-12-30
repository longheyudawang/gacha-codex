import os, time, json
from playwright.sync_api import sync_playwright
URL = "http://127.0.0.1:8099/index.html"
d = json.load(open('tools/v360/art_map_v360.json'))
files = sorted({m['file'] for m in d['rebind']})
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/local/bin/chromium",
                          args=["--use-gl=swiftshader", "--enable-unsafe-swiftshader", "--disable-dev-shm-usage"])
    for tag, vp, dpr in (("desk", {"width": 1440, "height": 900}, 1), ("mob", {"width": 390, "height": 844}, 2)):
        pg = b.new_page(viewport=vp, device_scale_factor=dpr, is_mobile=(tag == "mob"))
        errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)[:120]))
        pg.goto(URL, wait_until="domcontentloaded", timeout=120000)
        pg.wait_for_function("!!(window.__gacha&&window.__gacha.UI&&window.__gacha.UI.bootReady)", timeout=300000)
        res = pg.evaluate("""async (fs)=>{
          const out=[];
          for (const f of fs){
            out.push(await new Promise(r=>{const im=new Image();im.onload=()=>r({f,w:im.naturalWidth,h:im.naturalHeight});im.onerror=()=>r({f,err:1});im.src=f+'?probe=1';}));
          }
          return out;
        }""", files)
        bad = [r for r in res if r.get('err') or r.get('w', 0) < 300]
        print(tag, "files", len(files), "loaded", len(res) - len(bad), "bad", bad[:5], "errs", errs[:3], flush=True)
        pg.evaluate("()=>window.__gacha.UI.openCodexForItem(window.__gacha.CONFIG.items.find(x=>x&&x.id==='c141177'))")
        time.sleep(3)
        n = pg.evaluate("()=>{const c=[...document.querySelectorAll('[data-id]')].filter(e=>e.offsetParent);if(c.length){c[0].click();return c.length}return 0}")
        time.sleep(3)
        pg.screenshot(path='work/v360/v_%s_detail.jpg' % tag, quality=80, type='jpeg')
        info = pg.evaluate("""()=>{const a=[...document.querySelectorAll('img')].filter(e=>e.offsetParent&&e.naturalWidth>300).map(e=>({s:e.getAttribute('src'),w:e.naturalWidth,h:e.naturalHeight}));return a.slice(0,3);}""")
        print(tag, "cards", n, "detail_imgs", info, flush=True)
        pg.close()
    b.close()
