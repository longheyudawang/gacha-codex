# -*- coding: utf-8 -*-
"""v219 详情截图探针：打开 c146400 许七安 详情，截图并统计 workInfo 条数。"""
import os, sys, time, json, subprocess, socket
from playwright.sync_api import sync_playwright
WEB = "/home/user/Doubao/chats/38460879645333506/gacha-site/web"
SHOTS = "/home/user/Doubao/chats/38460879645333506/work/shots/"
PORT = 8162
def serve():
    p = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--directory", WEB], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for _ in range(60):
        try:
            s = socket.create_connection(("127.0.0.1", PORT), 0.2); s.close(); return p
        except OSError: time.sleep(0.2)
    raise RuntimeError("no server")
def run(tag, vp, dsf, mobile):
    logs = []
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/local/bin/chromium", headless=True,
            args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
        ctx = b.new_context(viewport={"width": vp[0], "height": vp[1]}, device_scale_factor=dsf, locale="zh-CN", is_mobile=mobile, has_touch=mobile)
        pg = ctx.new_page()
        pg.on("console", lambda m: logs.append(m.type + ": " + m.text[:200]) if m.type == "error" else None)
        pg.on("pageerror", lambda e: logs.append("PAGEERR: " + str(e)[:200]))
        pg.goto("http://127.0.0.1:%d/index.html" % PORT, timeout=300000)
        pg.wait_for_function("!!(window.__gacha&&window.__gacha.UI&&window.__gacha.UI.bootReady)", timeout=300000)
        wi = pg.evaluate("""()=>{ const el=document.getElementById('workInfo'); const j=JSON.parse(el.textContent); let non=0; for(const k in j) if(j[k]&&String(j[k].d||'').trim()) non++; return {keys:Object.keys(j).length, non, yong:j['勇者传']||null, dt:j['底特律：变人']?1:0, bl:j['碧蓝幻想']?1:0}; }""")
        print("[" + tag + "] WI", json.dumps(wi, ensure_ascii=False), flush=True)
        pg.wait_for_function("getComputedStyle(document.getElementById('btnStart')).opacity==='1'", timeout=90000)
        time.sleep(0.3); pg.click("#btnStart"); pg.wait_for_function("window.__gacha.Store.state==='idle'", timeout=30000); time.sleep(0.5)
        pg.evaluate("()=>{ window.__gacha.UI.openCodexForItem('c146400',''); }")
        time.sleep(2.0)
        pg.screenshot(path=SHOTS + "v219_%s_codexdetail.png" % tag)
        print("[" + tag + "] LOGS", logs[:5], flush=True)
        b.close()
if __name__ == "__main__":
    srv = serve()
    try:
        run("desk", (1440, 900), 1, False)
        run("mob", (390, 844), 2, True)
    finally:
        srv.terminate()
