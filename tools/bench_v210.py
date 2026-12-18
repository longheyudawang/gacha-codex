# -*- coding: utf-8 -*-
"""bench_v210.py — 首屏启动 A/B：旧版(base64) vs 新版(裸gzip+预取+scrape延后)。
本地 http + 真实 Chromium（swiftshader 软渲染），桌面视口，各跑 N 次取最优。"""
import os, sys, time, subprocess, socket
from playwright.sync_api import sync_playwright

WEB = "/home/user/Doubao/chats/38460879645333506/gacha-site/web"
PORT = 8097
RUNS = int(sys.argv[1]) if len(sys.argv) > 1 else 2

def serve():
    p = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--directory", WEB],
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for _ in range(60):
        try:
            s = socket.create_connection(("127.0.0.1", PORT), 0.2); s.close(); return p
        except OSError:
            time.sleep(0.2)
    raise RuntimeError("http server 未启动")

def once(page_name):
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/local/bin/chromium", headless=True,
            args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader",
                  "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
        ctx = b.new_context(viewport={"width": 1440, "height": 900}, device_scale_factor=1,
                            locale="zh-CN")
        pg = ctx.new_page()
        errs, bytes_total = [], {"sum": 0, "n": 0}
        pg.on("pageerror", lambda e: errs.append(str(e)[:200]))
        pg.on("console", lambda m: errs.append("console:" + m.text[:200]) if m.type == "error" else None)
        def on_resp(r):
            try:
                bytes_total["sum"] += int(r.headers.get("content-length") or 0); bytes_total["n"] += 1
            except Exception: pass
        pg.on("response", on_resp)
        t0 = time.time()
        pg.goto("http://127.0.0.1:%d/%s" % (PORT, page_name), timeout=300000)
        pg.wait_for_function("!!(window.__gacha&&window.__gacha.UI&&window.__gacha.UI.bootReady)", timeout=300000)
        boot = time.time() - t0
        T = pg.evaluate("JSON.stringify(window.__T__||{})")
        heap = pg.evaluate("performance.memory?Math.round(performance.memory.usedJSHeapSize/1048576):null")
        total = pg.evaluate("window.__gacha.CONFIG.items.length")
        b.close()
        return {"boot": round(boot, 2), "T": T, "heap": heap, "items": total,
                "mb": round(bytes_total["sum"] / 1048576, 1), "req": bytes_total["n"], "errs": errs}

def main():
    srv = serve()
    try:
        for name in ("index_before.html", "index.html"):
            if not os.path.exists(os.path.join(WEB, name)):
                print("skip", name); continue
            best = None
            for i in range(RUNS):
                r = once(name)
                print("[%s #%d] BOOT %ss  heap %sMB  首屏传输 %sMB/%s 请求  T=%s" %
                      (name, i + 1, r["boot"], r["heap"], r["mb"], r["req"], r["T"]), flush=True)
                if r["errs"]:
                    print("   ERR:", r["errs"][:3])
                print("   items", r["items"])
                if best is None or r["boot"] < best["boot"]:
                    best = r
            print(">>> %s 最优 BOOT %ss" % (name, best["boot"]), flush=True)
    finally:
        srv.terminate()

if __name__ == "__main__":
    main()
