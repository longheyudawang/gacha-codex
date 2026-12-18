# -*- coding: utf-8 -*-
"""verify_web.py — web 版实测：本地 http 服务 + 真实 Chromium，桌面与手机双视口。"""
import os, sys, time, json, subprocess, socket
from playwright.sync_api import sync_playwright

WEB = "/home/user/Doubao/chats/38460879645333506/gacha-site/web"
SHOTS = "/home/user/Doubao/chats/38460879645333506/work/shots/"
PORT = 8099


def serve():
    p = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--directory", WEB],
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for _ in range(60):
        try:
            s = socket.create_connection(("127.0.0.1", PORT), 0.2); s.close(); return p
        except OSError:
            time.sleep(0.2)
    raise RuntimeError("http server 未启动")


def run(tag, vp, dsf, mobile=False):
    print("=" * 60); print("[%s] viewport %dx%d dpr%d" % (tag, vp[0], vp[1], dsf), flush=True)
    logs, failed, artreq = [], [], {"n": 0, "bytes": 0}
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/local/bin/chromium", headless=True,
            args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader",
                  "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
        ctx = b.new_context(viewport={"width": vp[0], "height": vp[1]}, device_scale_factor=dsf,
                            locale="zh-CN", is_mobile=mobile, has_touch=mobile)
        pg = ctx.new_page()
        pg.on("console", lambda m: logs.append(m.type + ": " + m.text[:300]) if m.type == "error" else None)
        pg.on("pageerror", lambda e: logs.append("PAGEERR: " + str(e)[:300]))
        pg.on("requestfailed", lambda r: failed.append(("FAIL", r.url[:150])))
        pg.on("response", lambda r: failed.append((r.status, r.url[:150])) if r.status >= 400 else None)

        def on_resp(r):
            if "/art/" in r.url:
                artreq["n"] += 1
                try: artreq["bytes"] += int(r.headers.get("content-length") or 0)
                except Exception: pass
        pg.on("response", on_resp)

        t0 = time.time()
        pg.goto("http://127.0.0.1:%d/index.html" % PORT, timeout=300000)
        pg.wait_for_function("!!(window.__gacha&&window.__gacha.UI&&window.__gacha.UI.bootReady)", timeout=300000)
        boot = round(time.time() - t0, 2)
        print("BOOT s", boot, "| T", pg.evaluate("JSON.stringify(window.__T__||{})"), flush=True)
        print("ART_RESOLVED", pg.evaluate("window.__ART_RESOLVED__"),
              "MISS", pg.evaluate("window.__ART_MISS__"),
              "ART.N", pg.evaluate("window.__ART__ && window.__ART__.n"), flush=True)

        info = pg.evaluate("""() => {
          const G = window.__gacha, C = G.CONFIG.items;
          const withArt = C.filter(x => (x.portrait||x.img||'').startsWith('art/')).length;
          return {total: C.length, curated: C.filter(x=>x.curated).length,
                  works: new Set(C.map(x=>x.work).filter(Boolean)).size,
                  artTok: withArt,
                  heapMB: performance.memory ? Math.round(performance.memory.usedJSHeapSize/1048576) : null,
                  archive: (window.ARCHIVE||[]).length,
                  scrape: window.__SCRAPE__ ? Object.keys(window.__SCRAPE__).length : 0};
        }""")
        print("DATA", json.dumps(info, ensure_ascii=False), flush=True)

        pg.wait_for_function("getComputedStyle(document.getElementById('btnStart')).opacity==='1'", timeout=60000)
        time.sleep(0.3); pg.click("#btnStart")
        pg.wait_for_function("window.__gacha.Store.state==='idle'", timeout=30000); time.sleep(0.8)
        pg.screenshot(path=SHOTS + "v210_%s_floor.png" % tag)

        # 抽卡：全息拉杆单抽
        pg.evaluate("document.getElementById('btnDraw1') && document.getElementById('btnDraw1').click()")
        time.sleep(2.2)
        pg.screenshot(path=SHOTS + "v210_%s_draw.png" % tag)

        # 图鉴 + 详情
        res = pg.evaluate("""async () => {
          const G = window.__gacha;
          const out = {};
          try { G.UI.openCodex && G.UI.openCodex(); } catch(e) { out.codexErr = String(e); }
          await new Promise(r => setTimeout(r, 1200));
          out.codexShown = document.querySelectorAll('#codexGrid .codex-card, #codexGrid .cc').length;
          const imgs = [...document.querySelectorAll('#codexGrid img')].slice(0, 24);
          out.imgOk = imgs.filter(i => i.complete && i.naturalWidth > 0).length;
          out.imgTotal = imgs.length;
          out.imgW = imgs.slice(0,6).map(i => i.naturalWidth + 'x' + i.naturalHeight);
          const card = document.querySelector('#codexGrid .codex-card, #codexGrid .cc');
          if (card) card.click();
          await new Promise(r => setTimeout(r, 1500));
          const det = document.querySelector('.codex-detail');
          out.detailOpen = !!det && det.offsetParent !== null;
          const di = document.querySelector('.codex-detail img.cc-portrait, .codex-detail img');
          if (di) { out.detW = di.naturalWidth; out.detH = di.naturalHeight;
                    out.detSrc = (di.currentSrc||di.src||'').slice(-24);
                    out.detOk = di.complete && di.naturalWidth > 0; }
          out.detTitle = (document.querySelector('.codex-detail h3, .codex-detail .cc-name')||{}).textContent || '';
          return out;
        }""")
        print("CODEX/DETAIL", json.dumps(res, ensure_ascii=False), flush=True)
        pg.screenshot(path=SHOTS + "v210_%s_detail.png" % tag)

        # 经典扭蛋十连
        cls = pg.evaluate("""async () => {
          const out = {};
          try {
            document.querySelector('[data-mode="classic"], #modeClassic, .mode-btn[data-m="classic"]')?.click();
            await new Promise(r => setTimeout(r, 800));
            const b = document.getElementById('btnTen');
            out.hasBtnTen = !!b;
            if (b) { b.click(); await new Promise(r => setTimeout(r, 3500)); }
            out.collected = document.querySelectorAll('.card-collect, .cc-item, .result-card').length;
          } catch (e) { out.err = String(e); }
          return out;
        }""")
        print("CLASSIC", json.dumps(cls, ensure_ascii=False), flush=True)
        pg.screenshot(path=SHOTS + "v210_%s_classic.png" % tag)

        print("ART_REQ", artreq["n"], "req /", round(artreq["bytes"]/1048576, 2), "MB", flush=True)
        bad = [f for f in failed if f[0] != 200]
        print("LOGS", logs[:8], flush=True)
        print("FAILED", bad[:8], flush=True)
        print("FAIL_COUNT", len(bad), "LOG_COUNT", len(logs), flush=True)
        ctx.close(); b.close()
    print("[%s] done" % tag, flush=True)


if __name__ == "__main__":
    srv = serve()
    try:
        run("desk", (1440, 900), 1)
        run("mob", (390, 844), 2, mobile=True)
    finally:
        srv.terminate()