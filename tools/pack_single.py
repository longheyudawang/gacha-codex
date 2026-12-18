#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
pack_single.py — 把 web/ 打回「双击即开」的单文件离线版。

协作规则：仓库里 web/ 是唯一源码，单文件版只是它的一次打包产物。
任何 AI 改完 web/index.html 或 art/ 之后，跑一次本脚本得到新单文件，
再跑 tools/verify_web.py 验证，才算完成一次提交。

用法：python3 tools/pack_single.py [输出文件名]
"""
import os
import re
import sys
import json
import base64
import hashlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WEB = os.path.join(ROOT, "web")
ART = os.path.join(WEB, "art")
DATA = os.path.join(WEB, "data")
OUTDIR = "/home/user/Doubao/chats/38460879645333506"

ART_BLOCK = open(os.path.join(ROOT, "tools", "_art_block_pack.txt"), "rb").read()

# build_web.py 做过的 4 处数据补丁 → 这里反向还原
PAIRS = [
    (b'if (typeof DecompressionStream !== \'undefined\') {\n    /* v122',
     b'if (__el && typeof DecompressionStream !== \'undefined\') {\n    /* v122'),
    (b"const __b64 = __el ? __el.textContent.trim() : (await (await fetch('data/gachaData.b64.txt')).text()).trim();",
     b'const __b64 = __el.textContent.trim();'),
    (b'if (typeof DecompressionStream !== \'undefined\') {\n        const __sb64',
     b'if (__se && typeof DecompressionStream !== \'undefined\') {\n        const __sb64'),
    (b"const __sb64 = __se ? __se.textContent.trim() : (await (await fetch('data/scrapeData.b64.txt')).text()).trim();",
     b'const __sb64 = __se.textContent.trim();'),
    (b"const local = u.indexOf('data:') === 0 || u.indexOf('blob:') === 0 || u.indexOf('art/') === 0;",
     b"const local = u.indexOf('data:') === 0 || u.indexOf('blob:') === 0;"),
]


def main():
    buf = open(os.path.join(WEB, "index.html"), "rb").read()
    orig_len = len(buf)

    # 1. 反向还原数据读取
    for new, old in PAIRS:
        c = buf.count(new)
        if c != 1:
            print("[WARN] 反向补丁命中 %d 次: %s" % (c, new[:60]))
            continue
        buf = buf.replace(new, old)

    # 2. __ART__ 换回包体切片版
    a = buf.find(b'var __ART__ = (function () {')
    z = buf.find(b'/* token -> data URI')
    if a < 0 or z <= a:
        raise SystemExit("[FATAL] 找不到 web 版 __ART__ 区块")
    web_art = buf[a:z]
    open(os.path.join(ROOT, "tools", "_art_block_web.txt"), "wb").write(web_art)
    buf = buf[:a] + ART_BLOCK + buf[z:]

    # 3. 打包 art/ → artPack + 重建 artIdx
    files = sorted(f for f in os.listdir(ART) if f.endswith(".webp"))
    parts, idx, off = [], [], 0
    for f in files:
        b = base64.b64encode(open(os.path.join(ART, f), "rb").read())
        s = b.decode("ascii")
        parts.append(s)
        idx.append([off, len(s)])
        off += len(s)
    pack = "".join(parts).encode("ascii")
    idx_json = json.dumps(idx, separators=(",", ":")).encode("ascii")
    print("artPack %.2f MB / %d 张；artIdx %.1f KB" % (len(pack) / 1048576, len(files), len(idx_json) / 1024))

    anchor = b'<script id="artIdx" type="application/json">'
    if buf.count(anchor) != 1:
        raise SystemExit("[FATAL] index.html 里找不到唯一 artIdx 锚点")
    ins = (b'<script id="artPack" type="text/plain">' + pack + b'</script>\n' + anchor)
    buf = buf.replace(anchor, ins)
    # 重建索引内容（保持与 art/ 完全一致）
    m = re.search(rb'<script id="artIdx" type="application/json">(.*?)</script>', buf, re.S)
    buf = buf[:m.start(1)] + idx_json + buf[m.end(1):]

    # 4. 数据回嵌：两块 data 一起插到 module 之前（module 是 deferred，元素必先就位）
    blocks = b""
    for sid, fn in (("gachaData", "gachaData.b64.txt"), ("scrapeData", "scrapeData.b64.txt")):
        body = open(os.path.join(DATA, fn), "rb").read().strip()
        blocks += b'<script id="' + sid.encode() + b'" type="text/plain">' + body + b'</script>\n'
    anchor = b'<script type="module">'
    if buf.count(anchor) != 1:
        raise SystemExit("[FATAL] 找不到唯一 module 锚点（%d 处）" % buf.count(anchor))
    buf = buf.replace(anchor, blocks + anchor)

    name = sys.argv[1] if len(sys.argv) > 1 else "🐉🐟の后宫与奴隶_v210.html"
    path = os.path.join(OUTDIR, name)
    open(path, "wb").write(buf)
    print("输出:", path, len(buf), "bytes (%.2f MB)" % (len(buf) / 1048576))
    print("sha256:", hashlib.sha256(buf).hexdigest())
    print("对比 v209 大小:", os.path.getsize(os.path.join(OUTDIR, "🐉🐟の后宫与奴隶_v209.html")))


if __name__ == "__main__":
    main()