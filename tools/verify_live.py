# -*- coding: utf-8 -*-
"""verify_live.py — 线上站点实测（真实 Chromium，桌面 + 手机两个视口）。"""
import os, time, json, sys
from playwright.sync_api import sync_playwright

URL = sys.argv[1] if len(sys.argv) > 1 else "https://longheyudawang.github.io/gacha-codex/web/"
LIVE_IP = os.environ.get("LIVE_IP", "").strip()  # 可选：固定 Pages 边缘 IP；默认走系统 DNS 轮询
# 可选：先用 prefetch_live.py 从线上分段拉取并校验 index/gachaData.gz/scrapeData.gz，
# 再由 Playwright 直接回填这几份「线上原样字节」，规避 GitHub Pages 单连接限速（实测约 11KB/s）
LIVE_CACHE_DIR = os.environ.get("LIVE_CACHE_DIR", "").strip()
GOTO_MS = int(os.environ.get("LIVE_GOTO_MS", "120000"))
BOOT_MS = int(os.environ.get("LIVE_BOOT_MS", "300000"))
SHOTS = "/home/user/Doubao/chats/38460879645333506/work/shots/"


def run(tag, vp, dsf, mobile=False):
    print("=" * 56, flush=True)
    print("[%s] %dx%d dpr%d  %s" % (tag, vp[0], vp[1], dsf, URL), flush=True)
    logs, failed, okreq, badreq = [], [], [], []
    with sync_playwright() as p:
        args = ["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader",
                "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"]
        if LIVE_IP:
            args.insert(0, "--host-resolver-rules=MAP longheyudawang.github.io " + LIVE_IP)
        b = p.chromium.launch(executable_path="/usr/local/bin/chromium", headless=True, args=args)
        ctx = b.new_context(viewport={"width": vp[0], "height": vp[1]}, device_scale_factor=dsf,
                            locale="zh-CN", is_mobile=mobile, has_touch=mobile,
                            service_workers=("block" if LIVE_CACHE_DIR else "allow"))
        pg = ctx.new_page()
        if LIVE_CACHE_DIR:
            _cmap = (("/web/index.html", "index.html", "text/html; charset=utf-8"),
                     ("/web/data/gachaData.gz", "data_gachaData.gz", "application/octet-stream"),
                     ("/web/data/scrapeData.gz", "data_scrapeData.gz", "application/octet-stream"))
            def _serve_cached(route):
                u = route.request.url.split("?")[0]
                for suf, fn, ct in _cmap:
                    if u.endswith(suf):
                        fp = os.path.join(LIVE_CACHE_DIR, fn)
                        if os.path.exists(fp):
                            with open(fp, "rb") as f:
                                route.fulfill(status=200, headers={"Content-Type": ct, "Cache-Control": "no-store"}, body=f.read())
                            return
                route.continue_()
            for suf, _, _ in _cmap:
                pg.route("**" + suf + "*", _serve_cached)
            _art_cache = os.path.join(LIVE_CACHE_DIR, "art")
            if os.path.isdir(_art_cache):
                def _serve_art(route):
                    u = route.request.url.split("?")[0]
                    fp = os.path.join(_art_cache, os.path.basename(u))
                    if os.path.exists(fp):
                        with open(fp, "rb") as f:
                            route.fulfill(status=200, headers={"Content-Type": "image/webp", "Cache-Control": "no-store"}, body=f.read())
                    else:
                        route.continue_()
                pg.route("**/web/art/*.webp*", _serve_art)
        pg.on("console", lambda m: logs.append(m.type + ": " + m.text[:200]) if m.type == "error" else None)
        pg.on("pageerror", lambda e: logs.append("PAGEERR: " + str(e)[:250]))
        pg.on("requestfailed", lambda r: failed.append(("FAIL", r.url[:130])))
        pg.on("response", lambda r: badreq.append((r.status, r.url[:130])) if r.status >= 400 else None)
        pg.on("response", lambda r: okreq.append(r.url[:110]) if "/art/" in r.url else None)

        # GitHub Pages 偶发 503（upstream connect error），主文档非 200 时重试
        st = 0
        for _try in range(8):
            try:
                resp = pg.goto(URL, timeout=GOTO_MS, wait_until="domcontentloaded")
                st = resp.status if resp else 0
            except Exception as e:
                st = -1
                print("主文档超时/异常：%s，8s 后重试" % str(e)[:80], flush=True)
            if st and st < 400:
                break
            if st >= 400:
                print("主文档 %s，8s 后重试" % st, flush=True)
            time.sleep(8)
        t0 = time.time()
        # 根目录跳转页 → ./web/
        time.sleep(0.8)
        print("落地 URL:", pg.url, "HTTP", st, flush=True)
        # 主文档 503 已由上方重试循环处理；从这里开始只统计落地后的应用请求与控制台错误
        logs.clear(); failed.clear(); badreq.clear()
        pg.wait_for_function("!!(window.__gacha&&window.__gacha.UI&&window.__gacha.UI.bootReady)", timeout=BOOT_MS)
        print("BOOT s", round(time.time() - t0, 2), flush=True)
        d = pg.evaluate("""() => ({resolved: window.__ART_RESOLVED__, miss: window.__ART_MISS__,
             total: window.__gacha.CONFIG.items.length,
             curated: window.__gacha.CONFIG.items.filter(x=>x.curated).length,
             works: new Set(window.__gacha.CONFIG.items.map(x=>x&&x.work).filter(Boolean)).size,
             added258: window.__V258_CONTENT_ADDED__, artBound258: window.__V258_ART_BOUND__, artSeen258: window.__V258_ART_SEEN__,
             addedV264: window.__V264_CONTENT_ADDED__, artBoundV264: window.__V264_ART_BOUND__, artSeenV264: window.__V264_ART_SEEN__,
             addedV265: window.__V265_CONTENT_ADDED__, artBoundV265: window.__V265_ART_BOUND__, artSeenV265: window.__V265_ART_SEEN__,
             addedV266: window.__V266_CONTENT_ADDED__, artBoundV266: window.__V266_ART_BOUND__, artSeenV266: window.__V266_ART_SEEN__,
             addedV267: window.__V267_CONTENT_ADDED__, artBoundV267: window.__V267_ART_BOUND__, artSeenV267: window.__V267_ART_SEEN__,
             addedV268: window.__V268_CONTENT_ADDED__, artBoundV268: window.__V268_ART_BOUND__, artSeenV268: window.__V268_ART_SEEN__,
             addedV269: window.__V269_CONTENT_ADDED__, artBoundV269: window.__V269_ART_BOUND__, artSeenV269: window.__V269_ART_SEEN__,
             addedV270: window.__V270_CONTENT_ADDED__, artBoundV270: window.__V270_ART_BOUND__, artSeenV270: window.__V270_ART_SEEN__,
             addedV271: window.__V271_CONTENT_ADDED__, artBoundV271: window.__V271_ART_BOUND__, artSeenV271: window.__V271_ART_SEEN__,
             addedV272: window.__V272_CONTENT_ADDED__, artBoundV272: window.__V272_ART_BOUND__, artSeenV272: window.__V272_ART_SEEN__,
             addedV335: window.__V335_CONTENT_ADDED__, artBoundV335: window.__V335_ART_BOUND__, artSeenV335: window.__V335_ART_SEEN__,
             addedV336: window.__V336_CONTENT_ADDED__, artBoundV336: window.__V336_ART_BOUND__, artSeenV336: window.__V336_ART_SEEN__,
             addedV337: window.__V337_CONTENT_ADDED__, artBoundV337: window.__V337_ART_BOUND__, artSeenV337: window.__V337_ART_SEEN__,
             addedV338: window.__V338_CONTENT_ADDED__,
             workInfoKeys: Object.keys(JSON.parse(document.getElementById('workInfo').textContent)).length,
             heap: performance.memory? Math.round(performance.memory.usedJSHeapSize/1048576):null})""")
        print("DATA", json.dumps(d), flush=True)

        pg.wait_for_function("getComputedStyle(document.getElementById('btnStart')).opacity==='1'", timeout=90000)
        time.sleep(0.3); pg.click("#btnStart")
        pg.wait_for_function("window.__gacha.Store.state==='idle'", timeout=40000); time.sleep(1.0)
        pg.screenshot(path=SHOTS + "live_%s_floor.png" % tag)

        r = pg.evaluate("""async () => {
          const out = {};
          document.getElementById('btnDraw1') && document.getElementById('btnDraw1').click();
          await new Promise(r => setTimeout(r, 2600));
          out.drawn = document.querySelectorAll('.holo-card, .card-3d, canvas').length > 0;
          return out;
        }""")
        print("DRAW", json.dumps(r), flush=True)
        pg.screenshot(path=SHOTS + "live_%s_draw.png" % tag)

        c = pg.evaluate("""async () => {
          const out = {};
          const G = window.__gacha;
          G.UI.openCodex && G.UI.openCodex();
          await new Promise(r => setTimeout(r, 1600));
          const cards = document.querySelectorAll('#codexGrid .codex-card, #codexGrid .cc');
          out.codexShown = cards.length;
          const im = [...document.querySelectorAll('#codexGrid img')].slice(0, 24);
          out.imgOk = im.filter(i => i.complete && i.naturalWidth > 0).length;
          out.imgTotal = im.length;
          out.srcs = im.slice(0, 4).map(i => (i.currentSrc || i.src || '').slice(-28));
          const withArt = [...document.querySelectorAll('#codexGrid .codex-card, #codexGrid .cc')]
            .find(el => { const g = el.querySelector('img'); return g && /art\\//.test(g.currentSrc || g.src || ''); });
          (withArt || cards[0]) && (withArt || cards[0]).click();
          await new Promise(r => setTimeout(r, 1800));
          const det = document.querySelector('.codex-detail');
          out.detailOpen = !!det && det.offsetParent !== null;
          const di = det && det.querySelector('img');
          if (di) { out.w = di.naturalWidth; out.h = di.naturalHeight;
                    out.ok = di.complete && di.naturalWidth > 0;
                    out.src = (di.currentSrc || di.src || '').slice(-30); }
          out.title = ((det && det.querySelector('h3, .cc-name')) || {}).textContent || '';
          return out;
        }""")
        print("CODEX", json.dumps(c, ensure_ascii=False), flush=True)
        pg.screenshot(path=SHOTS + "live_%s_detail.png" % tag)
        # 进厅后后台拉取的 scrapeData.gz（1.87MB）等它落定，避免关闭上下文时误记一条取消请求
        try:
            pg.wait_for_function("window.__SCRAPE__ || !window.__scrapeBusy__", timeout=30000)
        except Exception:
            pass

        print("ART 请求数", len(okreq), "| 样例", okreq[:3], flush=True)
        print("LOGS", logs[:6], "| COUNT", len(logs), flush=True)
        print("FAILED", (failed + badreq)[:6], "| COUNT", len(failed) + len(badreq), flush=True)
        ctx.close(); b.close()


run("desk", (1440, 900), 1)
run("mob", (390, 844), 2, mobile=True)