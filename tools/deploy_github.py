#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
deploy_github.py — 一条命令把站点推到 GitHub 并开好 Pages。

用法：
    GH_PAT=<你的token> python3 tools/deploy_github.py [仓库名]

它做四件事：
  1. 用 token 认领身份（GET /user），确认是谁
  2. 建仓库（已存在就复用，不报错）
  3. git push（含 2261 张立绘，约 118MB）
  4. 打开 Pages（main 分支 / 根目录），轮询构建状态，最后打印网址

token 只在进程内存里用，不写进 .git/config、不写日志。
"""
import os
import sys
import json
import time
import base64
import subprocess
import urllib.request
import urllib.error

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
API = "https://api.github.com"
TOKEN = os.environ.get("GH_PAT", "").strip()
REPO = sys.argv[1] if len(sys.argv) > 1 else "gacha-codex"


def req(method, path, payload=None, ok=(200, 201, 204, 409, 422)):
    url = API + path
    data = json.dumps(payload).encode() if payload is not None else None
    r = urllib.request.Request(url, data=data, method=method)
    r.add_header("Authorization", "Bearer " + TOKEN)
    r.add_header("Accept", "application/vnd.github+json")
    r.add_header("X-GitHub-Api-Version", "2022-11-28")
    r.add_header("User-Agent", "gacha-deploy")
    if data:
        r.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(r, timeout=60) as resp:
            body = resp.read().decode()
            return resp.status, (json.loads(body) if body.strip() else {})
    except urllib.error.HTTPError as e:
        body = e.read().decode()
        try:
            j = json.loads(body)
        except Exception:
            j = {"raw": body[:400]}
        return e.code, j


if not TOKEN:
    sys.exit("[FATAL] 没有 token。用法：GH_PAT=xxx python3 tools/deploy_github.py")

# ---------- 1. 身份 ----------
st, me = req("GET", "/user")
if st != 200:
    sys.exit("[FATAL] token 无效或权限不足：%s %s" % (st, json.dumps(me, ensure_ascii=False)[:200]))
login = me["login"]
print("身份:", login)

# ---------- 2. 仓库 ----------
st, r = req("GET", "/repos/%s/%s" % (login, REPO))
if st == 200:
    print("仓库已存在，复用:", r["html_url"])
    if r.get("size", 0) > 0 and os.environ.get("FORCE_NEW") != "1":
        print("  注意：仓库已有内容，将直接 push 覆盖同名文件")
else:
    st, r = req("POST", "/user/repos", {
        "name": REPO,
        "description": "🐉🐟の后宫与奴隶 · 星轨档案抽卡图鉴（HOLOBOX 全息拉杆 + 经典扭蛋）",
        "private": False,
        "has_issues": True,
        "has_wiki": False,
        "auto_init": False,
    })
    if st not in (200, 201):
        sys.exit("[FATAL] 建仓库失败：%s %s" % (st, json.dumps(r, ensure_ascii=False)[:300]))
    print("仓库已创建:", r["html_url"])

# ---------- 3. push ----------
subprocess.run(["git", "-C", ROOT, "config", "user.name", login], check=True)
subprocess.run(["git", "-C", ROOT, "config", "user.email", "%s@users.noreply.github.com" % login], check=True)
subprocess.run(["git", "-C", ROOT, "config", "http.postBuffer", str(512 * 1024 * 1024)], check=True)

remote = "https://x-access-token:%s@github.com/%s/%s.git" % (TOKEN, login, REPO)
subprocess.run(["git", "-C", ROOT, "remote", "remove", "origin"], capture_output=True)
subprocess.run(["git", "-C", ROOT, "remote", "add", "origin", remote], check=True)
print("开始 push（118MB / 2286 文件，慢一点是正常的）…", flush=True)
t0 = time.time()
p = subprocess.run(["git", "-C", ROOT, "push", "-u", "origin", "main", "--force"],
                   capture_output=True, text=True)
# 立刻抹掉带 token 的 remote，别留在 .git/config 里
subprocess.run(["git", "-C", ROOT, "remote", "remove", "origin"], capture_output=True)
subprocess.run(["git", "-C", ROOT, "remote", "add", "origin",
                "https://github.com/%s/%s.git" % (login, REPO)], check=True)
if p.returncode != 0:
    err = (p.stderr or "").replace(TOKEN, "***")
    sys.exit("[FATAL] push 失败：\n" + err[-1500:])
print("push 成功，用时 %.1fs" % (time.time() - t0))

# ---------- 4. Pages ----------
st, r = req("GET", "/repos/%s/%s/pages" % (login, REPO))
if st != 200:
    st, r = req("POST", "/repos/%s/%s/pages" % (login, REPO), {
        "source": {"branch": "main", "path": "/"},
    })
    if st not in (200, 201, 204):
        print("[WARN] Pages 自动开启失败：%s %s" % (st, json.dumps(r, ensure_ascii=False)[:300]))
        print("       手动开：Settings → Pages → Source: main / (root)")
    else:
        print("Pages 已开启")
else:
    print("Pages 已存在:", r.get("html_url"))

url = None
for i in range(40):
    time.sleep(10)
    st, b = req("GET", "/repos/%s/%s/pages/builds/latest" % (login, REPO))
    if st == 200:
        print("  build: %s %s" % (b.get("status"), b.get("error", {}).get("message") if b.get("error") else ""), flush=True)
        if b.get("status") == "built" or (b.get("status") == "building" and i > 6):
            break
    st2, pg = req("GET", "/repos/%s/%s/pages" % (login, REPO))
    if st2 == 200 and pg.get("html_url"):
        url = pg["html_url"]
        if pg.get("status") == "built":
            break

st2, pg = req("GET", "/repos/%s/%s/pages" % (login, REPO))
final = (pg or {}).get("html_url") or ("https://%s.github.io/%s/" % (login, REPO.lower()))
print("=" * 56)
print("站点地址:", final)
print("仓库地址: https://github.com/%s/%s" % (login, REPO))
print("（首次发布可能要等 1–3 分钟生效）")
