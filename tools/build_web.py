#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_web.py — 把单文件版（🐉🐟の后宫与奴隶_vNNN.html）拆成可部署的静态站点。

拆出来的东西：
  web/index.html              骨架 + 全部玩法代码（约 10MB）
  web/art/NNNN.webp           2,261 张立绘，一张一个文件，浏览器按需取
  web/data/gachaData.b64.txt  20.5 万条角色档案（gzip+base64，运行时解压）
  web/data/scrapeData.b64.txt 角色资料补全（同上）

为什么必须拆：
  · GitHub / GitHub Pages 单个文件硬上限 100MB，147MB 的成品传不上去；
  · Cloudflare Pages 单文件上限 25MB，连拆完的 31MB 都过不了；
  · 拆开后首屏只下载 ~10MB 的 HTML（gzip 后约 2-3MB）+ 真正要看的立绘，
    而不是先啃 147MB。

用法：python3 tools/build_web.py [单文件路径]
"""
import os
import re
import sys
import shutil
import hashlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WEB = os.path.join(ROOT, "web")
ART = os.path.join(WEB, "art")
DATA = os.path.join(WEB, "data")
# 立绘源目录：work/v209_img/0000.webp …（与 artIdx 索引严格同序）
IMGSRC = os.environ.get("IMGSRC", "/home/user/Doubao/chats/38460879645333506/work/v209_img")


def die(msg):
    print("[FATAL] " + msg)
    sys.exit(1)


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else None
    if not src:
        cands = [f for f in os.listdir("/home/user/Doubao/chats/38460879645333506")
                 if re.match(r"^🐉🐟の后宫与奴隶_v\d+\.html$", f)]
        cands.sort(key=lambda f: int(re.search(r"_v(\d+)", f).group(1)))
        if not cands:
            die("找不到单文件成品")
        src = os.path.join("/home/user/Doubao/chats/38460879645333506", cands[-1])
    print("源文件:", src, os.path.getsize(src), "bytes")
    buf = open(src, "rb").read()
    orig_len = len(buf)

    os.makedirs(ART, exist_ok=True)
    os.makedirs(DATA, exist_ok=True)

    # ---------- 1. 取出 artPack / artIdx ----------
    m = re.search(rb'<script id="artPack" type="text/plain">(.*?)</script>', buf, re.S)
    if not m:
        die("找不到 artPack")
    pack = m.group(1)
    buf = buf[:m.start()] + buf[m.end():]
    print("artPack 摘除: %.2f MB" % (len(pack) / 1048576))

    m = re.search(rb'<script id="artIdx" type="application/json">(.*?)</script>', buf, re.S)
    if not m:
        die("找不到 artIdx")
    idx_raw = m.group(1)
    import json
    idx = json.loads(idx_raw)
    n = len(idx)
    print("artIdx 条目:", n)

    # ---------- 2. 按索引把 base64 还原成一张张 webp ----------
    files = sorted(f for f in os.listdir(IMGSRC) if f.endswith(".webp"))
    if len(files) != n:
        die("立绘文件数 %d ≠ 索引数 %d" % (len(files), n))
    total_img = 0
    for i, f in enumerate(files):
        srcp = os.path.join(IMGSRC, f)
        dstp = os.path.join(ART, "%04d.webp" % i)
        if not (os.path.exists(dstp) and os.path.getsize(dstp) == os.path.getsize(srcp)):
            shutil.copyfile(srcp, dstp)
        total_img += os.path.getsize(dstp)
    # 校验包体切片与文件一一对应（抽 3 个点验长度）
    for i in (0, n // 2, n - 1):
        off, ln = idx[i]
        disk = os.path.getsize(os.path.join(ART, "%04d.webp" % i))
        if ln * 3 // 4 - 4 > disk + 8 or ln * 3 // 4 < disk:
            die("索引 %d 长度 %d 与文件 %d 不符" % (i, ln, disk))
    print("立绘落地: %d 张, %.2f MB" % (len(files), total_img / 1048576))

    # ---------- 3. 两大档案数据外置 ----------
    for sid, fn in (("gachaData", "gachaData.b64.txt"), ("scrapeData", "scrapeData.b64.txt")):
        pat = rb'<script id="' + sid.encode() + rb'" type="text/plain">(.*?)</script>'
        mm = re.search(pat, buf, re.S)
        if not mm:
            die("找不到 " + sid)
        body = mm.group(1).strip()
        with open(os.path.join(DATA, fn), "wb") as fh:
            fh.write(body)
        print("%s 外置: %.2f MB" % (sid, len(body) / 1048576))
        buf = buf[:mm.start()] + buf[mm.end():]

    # ---------- 4. 补丁：读法改为 fetch 外部数据 ----------
    def sub(old, new, label):
        nonlocal buf
        c = buf.count(old)
        if c != 1:
            die("补丁锚点 %s 命中 %d 次（应为 1）" % (label, c))
        buf = buf.replace(old, new)
        print("  patched:", label)

    sub(b'if (__el && typeof DecompressionStream !== \'undefined\') {',
        b'if (typeof DecompressionStream !== \'undefined\') {', "gachaData 守卫")
    sub(b'const __b64 = __el.textContent.trim();',
        b"const __b64 = __el ? __el.textContent.trim() : (await (await fetch('data/gachaData.b64.txt')).text()).trim();",
        "gachaData 取数")
    sub(b'if (__se && typeof DecompressionStream !== \'undefined\') {',
        b'if (typeof DecompressionStream !== \'undefined\') {', "scrapeData 守卫")
    sub(b'const __sb64 = __se.textContent.trim();',
        b"const __sb64 = __se ? __se.textContent.trim() : (await (await fetch('data/scrapeData.b64.txt')).text()).trim();",
        "scrapeData 取数")

    # ---------- 5. 补丁：__ART__ 由 base64 切片改为相对路径 ----------
    start = buf.find(b'var __ART__ = (function () {')
    stop = buf.find(b'/* token -> data URI')
    if start < 0 or stop < 0 or stop <= start:
        die("找不到 __ART__ 区块")
    # 把「包体切片版」原样存起来，pack_single.py 打包单文件时要原封不动装回去
    open(os.path.join(ROOT, "tools", "_art_block_pack.txt"), "wb").write(buf[start:stop])
    newart = (
        b"var __ART__ = (function () {\n"
        b"  /* v210 web \xe7\x89\x88\xef\xbc\x9a\xe7\xab\x8b\xe7\xbb\x98\xe5\xb7\xb2\xe6\x8b\x86\xe6\x88\x90 art/NNNN.webp\xef\xbc\x8c"
        b"\xe8\xbf\x99\xe9\x87\x8c\xe5\x8f\xaa\xe8\xbf\x94\xe5\x9b\x9e\xe7\x9b\xb8\xe5\xaf\xb9\xe8\xb7\xaf\xe5\xbe\x84\xef\xbc\x8c"
        b"\xe4\xb8\x8d\xe5\x86\x8d\xe6\x8b\xbf 115MB base64 \xe5\x8c\x85\xe4\xbd\x93\xe3\x80\x82 */\n"
        b"  var ix = document.getElementById('artIdx');\n"
        b"  var N = 0;\n"
        b"  try { N = (JSON.parse((ix && ix.textContent) || '[]') || []).length; } catch (e) { N = 0; }\n"
        b"  try { if (ix) ix.remove(); } catch (e) {}\n"
        b"  return {\n"
        b"    n: N,\n"
        b"    url: function (i) { return i >= 0 ? 'art/' + ('0000' + i).slice(-4) + '.webp' : ''; },\n"
        b"    free: function () {}\n"
        b"  };\n"
        b"})();\n"
    )
    buf = buf[:start] + newart + buf[stop:]
    print("  patched: __ART__ → 相对路径")

    # ---------- 6. 补丁：同源 art/ 也要 anonymous，3D 贴图才不会被判脏 ----------
    sub(b"const local = u.indexOf('data:') === 0 || u.indexOf('blob:') === 0;",
        b"const local = u.indexOf('data:') === 0 || u.indexOf('blob:') === 0 || u.indexOf('art/') === 0;",
        "ensureCharImage art/")

    out = os.path.join(WEB, "index.html")
    open(out, "wb").write(buf)
    open(os.path.join(WEB, ".nojekyll"), "w").close()

    print("-" * 56)
    print("index.html  %.2f MB  (%d → %d bytes)" % (len(buf) / 1048576, orig_len, len(buf)))
    print("art/        %.2f MB  (%d 张)" % (total_img / 1048576, len(files)))
    print("data/       %.2f MB" % (sum(os.path.getsize(os.path.join(DATA, f))
                                      for f in os.listdir(DATA)) / 1048576))
    h = hashlib.sha256(buf).hexdigest()[:16]
    print("index.html sha256[:16] =", h)
    print("部署根目录:", WEB)


if __name__ == "__main__":
    main()