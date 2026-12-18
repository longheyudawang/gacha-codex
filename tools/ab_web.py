# -*- coding: utf-8 -*-
"""ab_web.py — 单文件 v209 vs 拆分 web 版 的同机 A/B：启动各阶段、传输量、堆。"""
import time, json, subprocess, socket, sys, statistics
from playwright.sync_api import sync_playwright

SHOTS = "/home/user/Doubao/chats/38460879645333506/work/shots/"
FILE_URL = "file:///home/user/Doubao/chats/38460879645333506/%F0%9F%90%89%F0%9F%90%9F%E3%81%AE%E5%90%8E%E5%AE%AB%E4%B8%8E%E5%A5%B4%E9%9A%B6_v209.html"
WEB = "/home/user/Doubao/chats/38460879645333506/gacha-site/web"
PORT = 8099


def serve():
    p = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--directory", WEB],
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for _ in range(60):
        try:
            s = socket.create_connection(("127.0.0.1", PORT), 0.2); s.close(); return p
        except OSError:
            time.sleep(0.2)
    raise RuntimeError("no server")


def one(b, url, tag, n):
    ctx = b.new_context(viewport={"width": 1440, "height": 900}, device_scale_factor=1, locale="zh-CN")
    pg = ctx.new_page()
    logs = []
    pg.on("console", lambda m: logs.append(m.text[:200]) if m.type == "error" else None)
    pg.on("pageerror", lambda e: logs.append("ERR " + str(e)[:200]))
    xfer = {"n": 0, "b": 0}

    def on_resp(r):
        if r.request.resource_type in ("image", "script", "document", "xhr", "fetch"):
            xfer["n"] += 1
            try:
                xfer["b"] += int(r.headers.get("content-length") or 0) or len(r.body() or b"")
            except Exception:
                pass
    pg.on("response", on_resp)
    t0 = time.time()
    pg.goto(url, timeout=300000)
    pg.wait_for_function("!!(window.__gacha&&window.__gacha.UI&&window.__gacha.UI.bootReady)", timeout=300000)
    boot = time.time() - t0
    nav = pg.evaluate("""() => { const n = performance.getEntriesByType('navigation')[0]||{};
        return {dcl: Math.round(n.domContentLoadedEventEnd||0), load: Math.round(n.loadEventEnd||0),
                resp: Math.round(n.responseEnd||0)};
      }""")
    T = json.loads(pg.evaluate("JSON.stringify(window.__T__||{})") or "{}")
    heap = pg.evaluate("performance.memory? Math.round(performance.memory.usedJSHeapSize/1048576):null")
    r = {"tag": tag, "run": n, "boot": round(boot, 2), "nav": nav,
         "T": {k: T.get(k) for k in ("start", "b64", "unzip", "parse", "archive", "loop", "map", "ready")},
         "heapMB": heap, "reqs": xfer["n"], "MB": round(xfer["b"] / 1048576, 1), "errs": len(logs)}
    ctx.close()
    return r


if __name__ == "__main__":
    srv = serve()
    rows = []
    try:
        with sync_playwright() as p:
            b = p.chromium.launch(executable_path="/usr/local/bin/chromium", headless=True,
                args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader",
                      "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
            for n in (1, 2):
                rows.append(one(b, WEB and "http://127.0.0.1:%d/index.html" % PORT, "web", n))
                rows.append(one(b, FILE_URL, "single", n))
            b.close()
    finally:
        srv.terminate()
    print(json.dumps(rows, ensure_ascii=False, indent=1))
    for tag in ("single", "web"):
        s = [r for r in rows if r["tag"] == tag]
        print(tag, "boot min %.2fs" % min(r["boot"] for r in s),
              "| ready", min(r["T"]["ready"] for r in s),
              "| start", min(r["T"]["start"] for r in s),
              "| heap", min(r["heapMB"] for r in s),
              "| MB", min(r["MB"] for r in s), "| errs", sum(r["errs"] for r in s))