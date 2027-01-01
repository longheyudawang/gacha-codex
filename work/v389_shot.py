import json,threading,http.server,socketserver,os,functools,time
from playwright.sync_api import sync_playwright
ROOT='/home/user/Doubao/chats/38460879645333506/gacha-site'
PORT=8163
h=functools.partial(http.server.SimpleHTTPRequestHandler,directory=os.path.join(ROOT,'web'))
socketserver.TCPServer.allow_reuse_address=True
srv=socketserver.ThreadingTCPServer(('127.0.0.1',PORT),h)
threading.Thread(target=srv.serve_forever,daemon=True).start()
os.makedirs(f'{ROOT}/work/shots/v389',exist_ok=True)
CASES=[('desk','c164130','碧昂丝'),('desk','c162237','布鲁斯韦恩_复用'),('mob','c163343','蕾雅FE'),('mob','c155125','玛莉安奴'),('desk','c159499','萨菲罗斯'),('mob','c159855','桐生一马')]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/local/bin/chromium',headless=True,args=["--no-sandbox","--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    for mode,iid,label in CASES:
        vw={'width':1440,'height':900} if mode=='desk' else {'width':390,'height':844}
        ctx=b.new_context(viewport=vw,device_scale_factor=2 if mode=='mob' else 1)
        pg=ctx.new_page(); errs=[]
        pg.on('console',lambda m: errs.append(m.text[:120]) if m.type=='error' else None)
        pg.goto(f'http://127.0.0.1:{PORT}/',timeout=300000)
        pg.wait_for_function("!!(window.__gacha&&window.__gacha.UI&&window.__gacha.UI.bootReady)",timeout=300000)
        bound=pg.evaluate("window.__V389_ART_BOUND__"); seen=pg.evaluate("window.__V389_ART_SEEN__")
        pg.click('#btnStart'); pg.wait_for_function("window.__gacha.Store.state==='idle'",timeout=60000)
        info=pg.evaluate("""(id)=>{const C=window.__gacha.CONFIG.items;const it=C.find(x=>x&&x.id===id);return it?{n:it.name,u:it.img||it.artUrl}:null;}""",iid)
        pg.evaluate("()=>{window.__gacha.Store.codexOpen=false;window.__gacha.UI.openCodex();}")
        pg.wait_for_timeout(1200)
        pg.evaluate("""(a)=>{window.__gacha.UI.openCodexForItem(a[0],a[1]);}""",[iid,info['n'] if info else ''])
        pg.wait_for_timeout(2500)
        dim=pg.evaluate("""()=>{const im=document.querySelector('#codexDetail .cc-portrait img');return im?{src:im.getAttribute('src'),w:im.naturalWidth,h:im.naturalHeight,ok:im.complete&&im.naturalWidth>0}:null;}""")
        out=f'{ROOT}/work/shots/v389/v389_{mode}_{label}.png'
        pg.screenshot(path=out)
        print(mode,label,iid,'BOUND',bound,'SEEN',seen,info,dim,'errs',len(errs))
        ctx.close()
    b.close()
