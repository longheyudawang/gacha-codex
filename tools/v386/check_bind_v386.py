#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v386：核对 53 条绑定条目的 art 路径与 45 张新图真实加载（真浏览器，本地 http）。
用法：python3 tools/v386/check_bind_v386.py [base_url]
注意：直接读条目自身的 it.img / it.artUrl，不用 artIdx 自行拼路径，才能暴露裸文件名 bug。
"""
import json, sys, threading, http.server, socketserver, os, functools, time
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MAP = os.path.join(ROOT, "tools", "v386", "art_map_v386.json")
PORT = 8116

def serve():
    h = functools.partial(http.server.SimpleHTTPRequestHandler, directory=os.path.join(ROOT, "web"))
    socketserver.TCPServer.allow_reuse_address = True
    srv = socketserver.ThreadingTCPServer(("127.0.0.1", PORT), h)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv

def main():
    base = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:%d/" % PORT
    if base.endswith("/web/") is False and base.endswith("/") is False: base += "/"
    data = json.load(open(MAP, encoding="utf-8"))
    bind = [[b["id"], b["name"], b["file"]] for b in data["bind"]]
    files = ["art/%d.webp" % i["num"] for i in data["items"]]
    srv = serve() if base.startswith("http://127.0.0.1") else None
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/local/bin/chromium", headless=True,
                              args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader",
                                    "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
        pg = b.new_page(viewport={"width": 1440, "height": 900})
        errs = []
        pg.on("console", lambda m: errs.append(m.type + ":" + m.text[:160]) if m.type == "error" else None)
        t = time.time()
        pg.goto(base, timeout=300000)
        pg.wait_for_function("!!(window.__gacha&&window.__gacha.UI&&window.__gacha.UI.bootReady)", timeout=300000)
        boot = round(time.time() - t, 2)
        res = pg.evaluate("""async ([bind, files]) => {
          const C = window.__gacha.CONFIG.items, by = {};
          C.forEach(x => { if (x) by[x.id] = x; });
          const out = {ok: 0, bad: [], bound: window.__V386_ART_BOUND__, seen: window.__V386_ART_SEEN__, fix: window.__ART_PATH_FIX_V385__, fixedTotal: window.__ART_PATH_FIX__};
          for (const [id, name, file] of bind) {
            const it = by[id];
            if (!it) { out.bad.push([id, name, 'missing']); continue; }
            const u = it.img || it.artUrl || '';
            if (u === file) out.ok++; else out.bad.push([id, name, u]);
          }
          const load = [];
          for (const f of files) {
            const r = await new Promise(s => { const im = new Image();
              im.onload = () => s({ f, w: im.naturalWidth, h: im.naturalHeight });
              im.onerror = () => s({ f, w: 0, h: 0 }); im.src = f; });
            load.push(r);
          }
          out.loadFail = load.filter(x => x.w === 0);
          out.dims = load.slice(0, 6);
          return out;
        }""", [bind, files])
        print("BOOT", boot)
        print("BOUND", res["bound"], "SEEN", res["seen"], "FIX", res["fix"], "of", res["fixedTotal"])
        print("PATH_OK", res["ok"], "/", len(bind), "BAD", res["bad"][:5])
        print("LOAD_FAIL", len(res["loadFail"]), res["loadFail"][:3])
        print("DIMS", res["dims"])
        print("LOG_COUNT", len(errs), errs[:3])
        b.close()
    if srv: srv.shutdown()

if __name__ == "__main__":
    main()
