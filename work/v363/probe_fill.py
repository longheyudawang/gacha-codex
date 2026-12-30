import json, time
from playwright.sync_api import sync_playwright
URL="http://127.0.0.1:8099/index.html"
d=json.load(open('tools/v363/art_map_v363.json',encoding='utf-8'))
ids=[x['id'] for x in d['fill']]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/local/bin/chromium",args=["--use-gl=swiftshader","--enable-unsafe-swiftshader","--disable-dev-shm-usage"])
    for tag,vp,dpr in (("desk",{"width":1440,"height":900},1),("mob",{"width":390,"height":844},2)):
        pg=b.new_page(viewport=vp,device_scale_factor=dpr,is_mobile=(tag=="mob"))
        errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)[:120]))
        pg.goto(URL,wait_until="domcontentloaded",timeout=120000)
        pg.wait_for_function("!!(window.__gacha&&window.__gacha.UI&&window.__gacha.UI.bootReady)",timeout=300000)
        r=pg.evaluate("""(ids)=>{const m=new Map();for(const it of window.__gacha.CONFIG.items){if(ids.includes(it.id))m.set(it.id,{n:it.name,img:it.img||null,src:(it.source&&it.source.channel)||null});}return {found:m.size,missing:ids.filter(i=>!m.has(i)).slice(0,5),sample:[...m.entries()].slice(0,3),bound:window.__V363_ART_BOUND__,seen:window.__V363_ART_SEEN__};}""",ids)
        print(tag,json.dumps(r,ensure_ascii=False),flush=True)
        # 打开一个补缺条目看图鉴卡片
        pg.evaluate("""(id)=>{const it=window.__gacha.CONFIG.items.find(x=>x.id===id);if(it&&window.__gacha.UI.openCodexForItem)window.__gacha.UI.openCodexForItem(it);}""",ids[0])
        time.sleep(6)
        pg.screenshot(path='work/v363/v_%s_fill.jpg'%tag,quality=82,type='jpeg')
        print(tag,'errs',errs[:3],flush=True)
        pg.close()
    b.close()
