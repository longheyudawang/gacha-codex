# -*- coding: utf-8 -*-
import os,sys,time,json,subprocess,socket
from playwright.sync_api import sync_playwright
WEB="/home/user/Doubao/chats/38460879645333506/gacha-site/web"; PORT=8103
p=subprocess.Popen([sys.executable,"-m","http.server",str(PORT),"--directory",WEB],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
for _ in range(80):
    try:
        s=socket.create_connection(("127.0.0.1",PORT),0.2); s.close(); break
    except OSError: time.sleep(0.2)
try:
    with sync_playwright() as pw:
        b=pw.chromium.launch(executable_path="/usr/local/bin/chromium",headless=True,
            args=["--no-sandbox","--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
        ctx=b.new_context(viewport={"width":1440,"height":900},locale="zh-CN")
        pg=ctx.new_page()
        t0=time.time()
        pg.goto("http://127.0.0.1:%d/index.html"%PORT,timeout=300000)
        pg.wait_for_function("!!(window.__gacha&&window.__gacha.UI&&window.__gacha.UI.bootReady)",timeout=300000)
        print("BOOT",round(time.time()-t0,2),flush=True)
        data=pg.evaluate("""() => {
          const C=window.__gacha.CONFIG.items; const out=[];
          for (const it of C){
            const u=(it.portrait||it.img||it.artUrl||'');
            out.push([it.id,it.zh||it.name||'',it.work||'',u,it.curated?1:0,it.rarity||'',it.cat||'']);
          }
          return out;
        }""")
        json.dump(data,open("/home/user/Doubao/chats/38460879645333506/gacha-site/work/v359/cur_map_v359.json","w"),ensure_ascii=False)
        print("items",len(data),flush=True)
        b.close()
finally:
    p.terminate()
