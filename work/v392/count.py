import asyncio,http.server,socketserver,threading,functools
from playwright.async_api import async_playwright
ROOT='/home/user/Doubao/chats/38460879645333506/gacha-site/web'
def srv():
    h=functools.partial(http.server.SimpleHTTPRequestHandler,directory=ROOT)
    socketserver.TCPServer.allow_reuse_address=True
    s=socketserver.TCPServer(('127.0.0.1',8203),h); s.serve_forever()
threading.Thread(target=srv,daemon=True).start()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/local/bin/chromium',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
        pg=await b.new_page(viewport={'width':1280,'height':800})
        await pg.goto('http://127.0.0.1:8203/index.html',wait_until='domcontentloaded')
        await pg.wait_for_function('window.__gacha && window.__gacha.UI && window.__gacha.UI.bootReady',timeout=300000)
        v=await pg.evaluate("()=>({old:window.__V392_OLD_FIXED__,seen:window.__V392_OLD_SEEN__,res:window.__ART_RESOLVED__,miss:window.__ART_MISS__})")
        print(v,flush=True)
        # 通过 UI 接口取回一条 pcr 条目看图片
        one=await pg.evaluate("""async ()=>{const S=window.__gacha.Store; return {col:S.collected?S.collected.length:null, codex:(S.codexOpen===undefined?null:S.codexOpen)};}""")
        print('state',one,flush=True)
        await b.close()
asyncio.run(main())
