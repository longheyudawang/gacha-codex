# -*- coding: utf-8 -*-
"""从当前页面导出清单：已有名字/作品、缺图条目（真实浏览器口径）。"""
import os, sys, json, time, subprocess, socket
from playwright.sync_api import sync_playwright
ROOT='/home/user/Doubao/chats/38460879645333506/gacha-site'
WEB=ROOT+'/web'; OUT='/home/user/Doubao/chats/38460879645333506/work/v331'
PORT=8101
def serve():
    p=subprocess.Popen([sys.executable,'-m','http.server',str(PORT),'--directory',WEB],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    for _ in range(60):
        try:
            s=socket.create_connection(('127.0.0.1',PORT),0.2); s.close(); return p
        except OSError: time.sleep(0.2)
    raise RuntimeError('server')
srv=serve()
try:
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/local/bin/chromium',headless=True,args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        ctx=b.new_context(viewport={'width':1440,'height':900},locale='zh-CN')
        pg=ctx.new_page(); t0=time.time()
        pg.goto(f'http://127.0.0.1:{PORT}/index.html',timeout=300000)
        pg.wait_for_function('!!(window.__gacha&&window.__gacha.UI&&window.__gacha.UI.bootReady)',timeout=300000)
        print('boot',round(time.time()-t0,2),flush=True)
        d=pg.evaluate('''() => {
          const G=window.__gacha, C=G.CONFIG.items, wi=JSON.parse(document.getElementById('workInfo').textContent);
          const missing=[];
          for (const it of C) {
            if (!it || !it.curated) continue;
            const u=(it.portrait||it.img||it.artUrl||'');
            const has = /^art\\//.test(u) || /^https?:/.test(u) || (it.source && (it.source.image||it.source.art||'').length && !/暂无/.test(it.source.image||it.source.art||''));
            if (!has) missing.push({id:it.id,zh:it.zh||it.name,name:it.name,from:it.from||it.work,fromZh:it.work||it.fromZh||it.from,fromRaw:it.from,role:it.role||'',title:it.title||'',rarity:it.rarity||'',cls:it.cls||'',clsName:it.clsName||'',cat:it.cat||'',bio:it.bio||it.description||'',chi:0,src:false});
          }
          return {total:C.length,curated:C.filter(x=>x.curated).length,allNames:C.map(x=>x&&x.name).filter(Boolean),
            allWorks:[...new Set(C.map(x=>x&&x.work).filter(Boolean))],workInfoKeys:Object.keys(wi),
            names:missing.length,works:new Set(missing.map(x=>x.fromZh)).size,missing};
        }''')
        json.dump(d,open(OUT+'/existing_now.json','w',encoding='utf-8'),ensure_ascii=False)
        print('total',d['total'],'curated',d['curated'],'missing',len(d['missing']),'allWorks',len(d['allWorks']),'wi',len(d['workInfoKeys']),flush=True)
        ctx.close(); b.close()
finally:
    srv.terminate()
