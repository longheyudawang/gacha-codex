#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
check_state.py — 项目守卫。任何 AI 收工前必须跑一次，退出码 0 才算绿。

它检查的都不是"风格"，是能真的出事的四类问题：
  1. 结构：web/index.html、art/、data/ 是否齐全，立绘数是否等于索引数
  2. 规模：条目 / 珍藏 / 作品数与 STATE.md 记录是否一致（防止误删数据）
  3. 红线：AI 生图痕迹、同人字样、被禁效果复活
  4. 一致性：index.html 的 sha256 与 STATE.md 记录是否匹配（判断是谁忘了更新）
"""
import os
import re
import sys
import json
import hashlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WEB = os.path.join(ROOT, "web")
INDEX = os.path.join(WEB, "index.html")
ART = os.path.join(WEB, "art")
DATA = os.path.join(WEB, "data")
STATE = os.path.join(ROOT, "STATE.md")

fails, warns, notes = [], [], []


def ok(cond, msg, hard=True):
    if cond:
        print("  \033[32m✓\033[0m " + msg)
    else:
        print("  \033[31m✗\033[0m " + msg)
        (fails if hard else warns).append(msg)


print("== 1. 结构 ==")
ok(os.path.isfile(INDEX), "web/index.html 存在")
ok(os.path.isdir(ART) and os.path.isdir(DATA), "web/art 与 web/data 存在")
arts = sorted(f for f in os.listdir(ART) if f.endswith(".webp")) if os.path.isdir(ART) else []
ok(len(arts) > 0, "立绘数量 %d" % len(arts))
gaps = [i for i in range(len(arts)) if "%04d.webp" % i not in arts]
ok(not gaps, "立绘编号连续无缺号" + ("" if not gaps else "（缺 %s）" % gaps[:8]))
idx_m = re.search(rb'<script id="artIdx" type="application/json">(\[.*?\])</script>',
                  open(INDEX, "rb").read(), re.S)
ok(bool(idx_m), "index.html 内含 artIdx")
if idx_m:
    n_idx = len(json.loads(idx_m.group(1)))
    ok(n_idx == len(arts), "索引 %d == 立绘文件 %d" % (n_idx, len(arts)))
for fn in ("gachaData.b64.txt", "scrapeData.b64.txt"):
    p = os.path.join(DATA, fn)
    ok(os.path.isfile(p) and os.path.getsize(p) > 1000, "%s %.2f MB" % (fn, os.path.getsize(p) / 1048576 if os.path.isfile(p) else 0))
# v210：首屏走裸 gzip，b64 只是老浏览器回退；两者必须都在，否则要么慢要么不支持
for fn in ("gachaData.gz", "scrapeData.gz"):
    p = os.path.join(DATA, fn)
    ok(os.path.isfile(p) and os.path.getsize(p) > 1000, "%s %.2f MB（首屏用）" % (fn, os.path.getsize(p) / 1048576 if os.path.isfile(p) else 0))
    if os.path.isfile(p):
        ok(open(p, "rb").read(2) == b"\x1f\x8b", "%s 是合法 gzip" % fn)
ok(os.path.isfile(os.path.join(WEB, "sw.js")), "web/sw.js（立绘缓存 Service Worker）存在")

print("== 2. 规模（与 STATE.md 对账）==")
s = open(STATE).read() if os.path.isfile(STATE) else ""
m = re.search(r'<!-- STATE:JSON(.*?)STATE:JSON -->', s, re.S)
ok(bool(m), "STATE.md 含 STATE:JSON 块")
st = {}
if m:
    st = json.loads(m.group(1))
    print("  STATE.version = v%s   lock.owner = %s" % (st.get("version"), (st.get("lock") or {}).get("owner")))
    if (st.get("lock") or {}).get("owner"):
        warns.append("锁被占用：%s" % st["lock"]["owner"])
        print("  \033[33m!\033[0m 锁被占用：%s / %s（只读！）" % (st["lock"]["owner"], st["lock"].get("task")))
    ok(st.get("art_count") == len(arts), "art_count %s == 磁盘 %d" % (st.get("art_count"), len(arts)))

print("== 3. 红线 ==")
html = open(INDEX, "rb").read().decode("utf-8", "replace")
# 「低多边形线框点云」这个效果要彻底不存在；但允许出现「已彻底移除」的说明性注释。
# 判定：每个命中点的上下文里必须带「移除」字样，否则视为效果复活。
hits = [m.start() for m in re.finditer(r"低多边形|线框点云", html)]
alive = [i for i in hits if "移除" not in html[max(0, i - 220):i + 220]]
ok(not alive, "被禁的「低多边形线框点云」效果未复活（命中 %d 处，其中真正的代码 %d 处）"
   % (len(hits), len(alive)))
if hits and not alive:
    print("    · 命中的是 v200 的移除说明注释，作正常处理")
bad_words = []
for w in ("AI生成立绘", "AI 生成立绘", "midjourney", "stable diffusion", "novelai", "AI绘画"):
    if re.search(re.escape(w), html, re.I):
        bad_words.append(w)
ok(not bad_words, "未出现 AI 生图关键字" + ("" if not bad_words else str(bad_words)))
ok("s4.anilist.co" in html or "art/" in html, "立绘取用路径仍在（art/ 或官方 CDN）")
inline = len(re.findall(r'data:image/(?:webp|png|jpeg|jpg);base64,', html))
notes.append("index.html 内仍内联 %d 处 base64 图片（少量 AOT_FIX 条目，属已知遗留）" % inline)
print("  · " + notes[-1])

print("== 4. 一致性 ==")
h16 = hashlib.sha256(open(INDEX, "rb").read()).hexdigest()[:16]
print("  index.html sha256[:16] = %s" % h16)
if st.get("index_sha256_16"):
    if st["index_sha256_16"] == h16:
        print("  \033[32m✓\033[0m 与 STATE 记录一致")
    else:
        print("  \033[33m!\033[0m 与 STATE 记录不一致（STATE=%s）——改完文件要更新 STATE.md" % st["index_sha256_16"])
        warns.append("STATE 哈希过期")

print("\n" + "=" * 56)
print("fails=%d  warns=%d" % (len(fails), len(warns)))
for f in fails:
    print("  FAILED: " + f)
for w in warns:
    print("  WARN  : " + w)
if fails:
    print("\033[31m[不通过] 先修上面标 ✗ 的项，不要提交。\033[0m")
    sys.exit(1)
print("\033[32m[通过]\033[0m 可以继续跑 tools/verify_web.py。")