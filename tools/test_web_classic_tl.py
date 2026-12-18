# -*- coding: utf-8 -*-
import time, json
from playwright.sync_api import sync_playwright
URL = "http://127.0.0.1:8099/index.html"
SHOTS = "/home/user/Doubao/chats/38460879645333506/work/shots/"
logs = []; failed = []
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/local/bin/chromium", headless=True,
        args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist", "--autoplay-policy=no-user-gesture-required"])
    ctx = b.new_context(viewport={"width": 1440, "height": 900}, device_scale_factor=1, locale="zh-CN")
    pg = ctx.new_page()
    pg.on("console", lambda m: logs.append(m.type + ": " + m.text[:300]) if m.type == "error" else None)
    pg.on("pageerror", lambda e: logs.append("PAGEERR: " + str(e)[:400]))
    pg.on("requestfailed", lambda r: failed.append(r.url[:200]))
    pg.goto(URL, timeout=320000)
    pg.wait_for_function("!!(window.__gacha&&window.__gacha.UI&&window.__gacha.UI.bootReady)", timeout=320000)
    pg.wait_for_function("document.getElementById('fallback').hidden || document.getElementById('fallback').dataset.guard===''", timeout=15000)
    time.sleep(0.4); pg.click("#btnStart"); pg.wait_for_function("window.__gacha.Store.state==='idle'", timeout=30000)

    # 经典扭蛋十连
    pg.evaluate("window.__gacha.setGachaMode('classic')")
    time.sleep(0.5)
    print("mode", pg.evaluate("window.__gacha.gachaMode ? window.__gacha.gachaMode() : 'n/a'"), flush=True)
    has_ten = pg.evaluate("!!document.getElementById('btnTen')")
    print("btnTen", has_ten, flush=True)
    if has_ten:
        pg.click("#btnTen")
        time.sleep(9)
        pg.screenshot(path=SHOTS + "v210_classic10.png")
        print("classic", pg.evaluate("() => ({collected: window.__gacha.Store.count(), txt: (document.getElementById('reveal')||{}).innerText ? document.getElementById('reveal').innerText.slice(0,120) : ''})"), flush=True)

    # 形态时间线：等图片真正解码
    pg.evaluate("document.getElementById('btnFormTimeline') && document.getElementById('btnFormTimeline').click()")
    time.sleep(1.5)
    for wk, tg in [('进击的巨人', 'aot'), ('死神', 'bleach'), ('咒术回战', 'jjk'), ('鬼灭之刃', 'kimetsu')]:
        pg.evaluate("(w)=>{const t=[...document.querySelectorAll('#v177Timeline .tl-tab')].find(x=>x.getAttribute('data-tl-work')===w); if(t) t.click();}", wk)
        time.sleep(1.0)
        for _ in range(20):
            r = pg.evaluate("()=>{const b=document.getElementById('tlBody'); const im=[...b.querySelectorAll('img')]; return {n:im.length, ok:im.filter(i=>i.complete&&i.naturalWidth>100).length};}")
            if r['ok'] >= r['n'] * 0.95:
                break
            time.sleep(0.5)
        print('timeline', wk, json.dumps(r, ensure_ascii=False), flush=True)
        pg.screenshot(path=SHOTS + 'v210_timeline_' + tg + '.png')
    print("LOGS", json.dumps(logs[:8], ensure_ascii=False), flush=True)
    print("FAILED", json.dumps(failed[:8], ensure_ascii=False), flush=True)
    b.close()
print("EXIT=0")