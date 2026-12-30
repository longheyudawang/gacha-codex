#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""shot_v359.py — 真浏览器截图：进入图鉴 → 搜索「春野樱」→ 桌面/手机各一张卡片与详情截图"""
import os, sys, time
from playwright.sync_api import sync_playwright
URL = "http://127.0.0.1:8099/web/index.html"
OUT = os.path.dirname(os.path.abspath(__file__))

def run(pg, tag, kw):
    pg.goto(URL, wait_until="domcontentloaded", timeout=120000)
    pg.wait_for_function("!!(window.__gacha&&window.__gacha.UI&&window.__gacha.UI.bootReady)", timeout=300000)
    time.sleep(1.5)
    # 点「图鉴」入口
    for sel in ["text=图鉴", "#btnCodex", "[data-act=codex]"]:
        try:
            if pg.query_selector(sel):
                pg.click(sel, timeout=3000); break
        except Exception:
            pass
    time.sleep(2.5)
    try:
        inp = pg.query_selector("input[type=search]:visible,input[placeholder]:visible")
        if inp:
            inp.fill(kw); time.sleep(2.5)
    except Exception:
        pass
    pg.screenshot(path=os.path.join(OUT, "shot_%s_list.jpg" % tag), quality=80, type="jpeg")
    # 点第一张卡进详情
    card = pg.query_selector(".card,.item,.gcard")
    if card:
        card.click(); time.sleep(2.5)
        pg.screenshot(path=os.path.join(OUT, "shot_%s_detail.jpg" % tag), quality=80, type="jpeg")
    print(tag, "ok")

def main():
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/local/bin/chromium",
                              args=["--use-gl=swiftshader", "--enable-unsafe-swiftshader", "--disable-dev-shm-usage"])
        pg = b.new_page(viewport={"width": 1440, "height": 900})
        run(pg, "desk", "春野樱")
        pg2 = b.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True, has_touch=True)
        run(pg2, "mob", "春野樱")
        b.close()

if __name__ == "__main__":
    sys.exit(main())
