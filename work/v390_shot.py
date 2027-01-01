import asyncio, os, sys, http.server, socketserver, threading, functools
from playwright.async_api import async_playwright
ROOT='/home/user/Doubao/chats/38460879645333506/gacha-site/web'
PORT=8199
CASES=[('c161053','艾达·王'),('c159737','托尔芬'),('c148156','艾迪'),('c166866','宇多田光复用')]
def srv():
    h=functools.partial(http.server.SimpleHTTPRequestHandler,directory=ROOT)
    socketserver.TCPServer.allow_reuse_address=True
    s=socketserver.TCPServer(('127.0.0.1',PORT),h); s.serve_forever()
threading.Thread(target=srv,daemon=True).start()
async def main():
    os.makedirs('work/shots/v390',exist_ok=True)
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/local/bin/chromium',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        for tag,vp in [('desk',{'width':1440,'height':900}),('mob',{'width':390,'height':844})]:
            ctx=await b.new_context(viewport=vp,device_scale_factor=2 if tag=='mob' else 1)
            pg=await ctx.new_page()
            errs=[]; pg.on('console',lambda m: errs.append(m.text) if m.type=='error' else None)
            await pg.goto(f'http://127.0.0.1:{PORT}/index.html',wait_until='domcontentloaded')
            await pg.wait_for_function('window.__gacha && window.__gacha.UI && window.__gacha.UI.bootReady',timeout=180000)
            await pg.click('#btnStart')
            await pg.wait_for_function('window.__gacha.Store.state==="idle"',timeout=180000)
            for cid,nm in CASES:
                try:
                    await pg.evaluate("(id)=>{window.__gacha.UI.openCodexForItem(id)}",cid)
                    await asyncio.sleep(3)
                    info=await pg.evaluate("""()=>{var i=document.querySelector('#codexDetail .cc-portrait img');return i?{src:i.src,w:i.naturalWidth,h:i.naturalHeight,ok:i.complete}:null}""")
                    t=await pg.evaluate("""()=>{var e=document.querySelector('#codexDetail .cc-name, #codexDetail h3');return e?e.textContent.trim():''}""")
                    print(tag,cid,nm,info,t,flush=True)
                except Exception as e:
                    print(tag,cid,'ERR',e,flush=True)
                await pg.screenshot(path=f'work/shots/v390/v390_{tag}_{nm}.png')
            print(tag,'errs',errs[:3],flush=True)
            await ctx.close()
        await b.close()
asyncio.run(main())
