# -*- coding: utf-8 -*-
"""v220 立绘补齐第二轮：阶段1 — 对全部缺图条目做萌娘 opensearch + pageimages，产出候选表 candidates2.json。"""
import json, os, re, sys, time, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor

ROOT = "/home/user/Doubao/chats/38460879645333506/gacha-site"
OUT = ROOT + "/tools/v220"
API = "https://zh.moegirl.org.cn/api.php"
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"

def api(params, tries=2):
    url = API + "?" + urllib.parse.urlencode(params)
    for k in range(tries):
        try:
            r = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(r, timeout=15) as f:
                return json.load(f)
        except Exception as e:
            if k == tries - 1:
                return {"__err": str(e)[:120]}
            time.sleep(1.2 * (k + 1))

def norm(s):
    return re.sub(r"[·・\s\.\-—_()（）\[\]【】「」『』:：]", "", s or "").lower()

noart = json.load(open(OUT + "/noart.json", encoding="utf-8"))
# 跳过 g 区压缩数据（gpjsk 186）与 gap 15：它们不是独立角色名，另行处理
todo = [x for x in noart if x["cat"] not in ("gpjsk", "gap")]
todo = todo[1600:]
print("todo2", len(todo), flush=True)

# ---------- 1. opensearch ----------
def os_search(it):
    nm = it["name"].strip()
    if not nm or len(nm) > 24:
        return (it["id"], [])
    d = api({"action": "opensearch", "search": nm, "limit": 15, "format": "json"})
    if isinstance(d, list) and len(d) > 1:
        return (it["id"], list(d[1]))
    return (it["id"], [])

t0 = time.time()
titles_by_id = {}
with ThreadPoolExecutor(max_workers=6) as ex:
    for i, (iid, tls) in enumerate(ex.map(os_search, todo)):
        titles_by_id[iid] = tls
        if i and i % 300 == 0:
            print("os", i, round(time.time() - t0, 1), flush=True)
print("opensearch done", round(time.time() - t0, 1), flush=True)

# ---------- 2. 选候选标题 ----------
def cand_titles(it):
    nm = it["name"].strip(); w = it["from"].strip()
    tls = titles_by_id.get(it["id"], [])
    out = []
    for t in tls:
        if t == nm:
            out.append((t, "exact")); continue
        m = re.match(r"^" + re.escape(nm) + r"\s*[（(](.+)[)）]\s*$", t)
        if m:
            suf = m.group(1).strip()
            out.append((t, "paren:" + suf))
            continue
        # 去掉空格/标点的变体同名
        if norm(t) == norm(nm):
            out.append((t, "normeq"))
    return out

cand_map = {}
all_titles = set()
for it in todo:
    cs = cand_titles(it)
    # 评价括号后缀与作品的相关性
    picked = []
    wn = norm(it["from"])
    for t, kind in cs:
        if kind.startswith("paren:"):
            suf = norm(kind[6:])
            if not suf:
                continue
            rel = (suf in wn) or (wn in suf) or (len(suf) >= 2 and any(suf[:2] in wn for _ in [0])) or (len(wn) >= 2 and any(suf[j:j+2] in wn for j in range(max(0, len(suf) - 1))))
            picked.append({"title": t, "kind": kind, "rel": bool(rel)})
        else:
            picked.append({"title": t, "kind": kind, "rel": True})
    cand_map[it["id"]] = picked
    for p in picked:
        all_titles.add(p["title"])
print("candidate titles", len(all_titles), flush=True)

# ---------- 3. 批量 pageimages ----------
tl = sorted(all_titles)
info = {}
B = 40
for i in range(0, len(tl), B):
    chunk = tl[i:i + B]
    d = api({"action": "query", "prop": "pageimages", "piprop": "original", "redirects": "1", "format": "json",
             "titles": "|".join(chunk)})
    if not isinstance(d, dict) or "__err" in d:
        print("pageimages err at", i, d, flush=True); continue
    q = d.get("query", {})
    # redirects 映射
    red = {}
    for r in q.get("redirects", []) or []:
        red[r.get("to")] = r.get("from")
    normmap = {}
    for n in q.get("normalized", []) or []:
        normmap[n.get("to")] = n.get("from")
    for p in q.get("pages", {}).values():
        t = p.get("title", "")
        orig = p.get("original") or {}
        src = orig.get("source") or ""
        keys = {t}
        if t in normmap: keys.add(normmap[t])
        if t in red: keys.add(red[t])
        for k in keys:
            info[k] = {"title": t, "src": src, "w": orig.get("width") or 0, "h": orig.get("height") or 0,
                       "pageid": p.get("pageid"), "missing": ("missing" in p)}
    if i and i % 400 == 0:
        print("pageimages", i, round(time.time() - t0, 1), flush=True)

# ---------- 4. 组装候选 ----------
cands = []
for it in todo:
    for p in cand_map.get(it["id"], []):
        inf = info.get(p["title"])
        if not inf or not inf.get("src"):
            continue
        if inf.get("missing"):
            continue
        cands.append({"id": it["id"], "name": it["name"], "from": it["from"], "cat": it["cat"],
                      "title": inf["title"], "kind": p["kind"], "rel": p["rel"],
                      "src": inf["src"], "w": inf["w"], "h": inf["h"]})
json.dump(cands, open(OUT + "/candidates2.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("candidates with image", len(cands), "distinct ids", len(set(c["id"] for c in cands)), round(time.time() - t0, 1), flush=True)