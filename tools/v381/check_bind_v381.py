# -*- coding: utf-8 -*-
"""check_bind_v381.py — 真实 Chromium 核对 v381 的 40 条绑定：img 指向、图 HTTP 200、详情页放大。
桌面 1440x900 + 手机 390x844 dpr2 各跑一次，并截图自检。"""
import os, sys, time, json, subprocess, socket
from playwright.sync_api import sync_playwright

WEB = "/home/user/Doubao/chats/38460879645333506/gacha-site/web"
SHOTS = "/home/user/Doubao/chats/38460879645333506/work/shots/v381/"
MAP = "/home/user/Doubao/chats/38460879645333506/gacha-site/tools/v381/art_map_v381.json"
PORT = 8098
os.makedirs(SHOTS, exist_ok=True)
M = json.load(open(MAP))
BIND = M["bind"]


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
    print("=" * 60, "\n[%s] %dx%d dpr%d" % (tag, vp[0], vp[1], dsf), flush=True)
    logs = []
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/local/bin/chromium", headless=True,
            args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader",
                  "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
        ctx = b.new_context(viewport={"width": vp[0], "height": vp[1]}, device_scale_factor=dsf,
                            locale="zh-CN", is_mobile=mobile, has_touch=mobile)
        pg = ctx.new_page()
        pg.on("console", lambda m: logs.append(m.type + ": " + m.text[:200]) if m.type == "error" else None)
        pg.on("pageerror", lambda e: logs.append("PAGEERR: " + str(e)[:200]))
        pg.goto("http://127.0.0.1:%d/index.html" % PORT, timeout=300000)
        pg.wait_for_function("!!(window.__gacha&&window.__gacha.UI&&window.__gacha.UI.bootReady)", timeout=300000)

        bind = [[x["id"], x["name"], x["file"]] for x in BIND]
        res = pg.evaluate("""async (bind) => {
          const G = window.__gacha, C = G.CONFIG.items, by = {};
          C.forEach(x => { by[x.id] = x; });
          const out = {ok: 0, bad: [], miss: [], loaded: []};
          for (const [id, name, file] of bind) {
            const it = by[id];
            if (!it) { out.miss.push([id, name]); continue; }
            const u = (it.portrait || it.img || '');
            if (u.indexOf(file) >= 0) out.ok += 1; else out.bad.push([id, name, u]);
          }
          // 抽样 3 条真正加载一遍
          const sample = bind.slice(0, 3).concat([bind[20], bind[35]]).filter(Boolean);
          for (const [id, name, file] of sample) {
            const src = 'art/' + file;
            const r = await new Promise(res => { const im = new Image();
              im.onload = () => res({src, w: im.naturalWidth, h: im.naturalHeight});
              im.onerror = () => res({src, w: 0, h: 0}); im.src = src; });
            out.loaded.push(r);
          }
          return out;
        }""", bind)
        print("BIND ok=%d bad=%s miss=%s" % (res["ok"], json.dumps(res["bad"], ensure_ascii=False),
                                              json.dumps(res["miss"], ensure_ascii=False)), flush=True)
        print("LOAD", json.dumps(res["loaded"], ensure_ascii=False), flush=True)

        # 详情页：搜索 3 个名字并逐一点开截图
        for name in [BIND[0]["name"], BIND[18]["name"], BIND[33]["name"]]:
            r = pg.evaluate("""async (name) => {
              const G = window.__gacha, out = {};
              G.UI.openCodex && G.UI.openCodex();
              await new Promise(r => setTimeout(r, 600));
              const es = document.getElementById('codexSearch');
              es.value = name; es.dispatchEvent(new Event('input', {bubbles:true}));
              await new Promise(r => setTimeout(r, 900));
              const cards = [...document.querySelectorAll('#codexGrid .codex-card, #codexGrid .cc')];
              out.n = cards.length;
              const card = cards.find(c => (c.textContent||'').indexOf(name) >= 0) || cards[0];
              if (card) card.click();
              await new Promise(r => setTimeout(r, 1200));
              const det = document.querySelector('.codex-detail');
              out.open = !!det && det.offsetParent !== null;
              const di = document.querySelector('.codex-detail img.cc-portrait, .codex-detail img');
              if (di) { out.w = di.naturalWidth; out.h = di.naturalHeight;
                        out.src = (di.currentSrc || di.src || '').slice(-26);
                        out.ok = di.complete && di.naturalWidth > 0; }
              out.title = ((document.querySelector('.codex-detail h3, .codex-detail .cc-name')) || {}).textContent || '';
              return out;
            }""", name)
            print("DETAIL", name, json.dumps(r, ensure_ascii=False), flush=True)
            pg.screenshot(path=SHOTS + "v381_%s_%s.png" % (tag, name[:4]))
        print("LOGS", json.dumps(logs[:8], ensure_ascii=False), flush=True)
        b.close()


if __name__ == "__main__":
    s = serve()
    try:
        run("desk", (1440, 900), 1)
        run("mob", (390, 844), 2, mobile=True)
    finally:
        s.terminate()
