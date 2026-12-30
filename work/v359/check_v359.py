#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""check_v359.py — 核对 v359 纠错绑定：__V359_ART_BOUND__/SEEN__、抽样条目的 img、图片实际加载尺寸"""
import json, os, sys, time
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
URL = "http://127.0.0.1:8099/web/index.html"
SAMPLE = ["c141377", "c141409", "c141436", "c141187", "c141205", "c141178", "c141367", "c141180", "c141453", "c141637"]

def main():
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/local/bin/chromium", args=["--use-gl=swiftshader", "--enable-unsafe-swiftshader", "--disable-dev-shm-usage"])
        pg = b.new_page(viewport={"width": 1440, "height": 900})
        errs = []
        pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
        pg.goto(URL, wait_until="domcontentloaded", timeout=120000)
        pg.wait_for_function("!!(window.__gacha&&window.__gacha.UI&&window.__gacha.UI.bootReady)", timeout=300000)
        time.sleep(2)
        out = pg.evaluate("""(ids)=>{
          const r={bound:window.__V359_ART_BOUND__||0,seen:window.__V359_ART_SEEN__||0,items:[]};
          const map={}; for(const it of window.__gacha.CONFIG.items){ if(it&&ids.includes(it.id)) map[it.id]=it; }
          for(const id of ids){ const it=map[id]; r.items.push(it?{id,zh:it.zh,img:it.img,fixed:!!it.artFixed,src:(it.source&&it.source.art)||''}:{id,missing:true}); }
          return r;
        }""", SAMPLE)
        # 实测图片可加载性
        chk = pg.evaluate("""(urls)=>Promise.all(urls.map(u=>new Promise(res=>{const im=new Image();im.onload=()=>res([u,im.naturalWidth,im.naturalHeight]);im.onerror=()=>res([u,0,0]);im.src=u;})))""",
                          [x["img"] for x in out["items"] if x.get("img")])
        print("BOUND", out["bound"], "SEEN", out["seen"])
        for it in out["items"]:
            print(it.get("id"), it.get("zh"), it.get("img"), "fixed=" + str(it.get("fixed")))
        for u, w, h in chk:
            print("LOAD", u, "%dx%d" % (w, h), "OK" if w else "FAIL")
        print("CONSOLE_ERRORS", len(errs))
        for e in errs[:10]:
            print("  ", e[:160])
        b.close()

if __name__ == "__main__":
    sys.exit(main())
