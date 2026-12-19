# -*- coding: utf-8 -*-
"""v220 立绘补齐第二轮·稳健版：
  A. 先用 action=query&titles=名字…&prop=pageimages 批量直查同名页面（40/批，最快路径）
  B. 剩下的条目用 action=opensearch 逐个找带消歧义后缀的标题（2 线程，失败重试，逐条落盘）
  C. 批量 pageimages 取图 → candidates.json
"""
import json, os, re, sys, time, urllib.parse, urllib.request, ssl
from concurrent.futures import ThreadPoolExecutor

ROOT = "/home/user/Doubao/chats/38460879645333506/gacha-site"
OUT = ROOT + "/tools/v220"
API = "https://zh.moegirl.org.cn/api.php"
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"
CTX = ssl.create_default_context()


def api(params, tries=3, timeout=15):
    url = API + "?" + urllib.parse.urlencode(params)
    for k in range(tries):
        try:
            r = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
            with urllib.request.urlopen(r, timeout=timeout, context=CTX) as f:
                return json.loads(f.read().decode("utf-8"))
        except Exception as e:
            last = str(e)[:100]
            time.sleep(1.5 + k * 1.5)
    return {"__err": last}


def norm(s):
    return re.sub(r"[·・\s\.\-—_()（）\[\]【】「」『』:：]", "", s or "").lower()


noart = json.load(open(OUT + "/noart.json", encoding="utf-8"))
todo = [x for x in noart if x["cat"] not in ("gpjsk", "gap")]
print("todo", len(todo), flush=True)

# ---------- A. 同名页面批量直查 ----------
info = {}   # key(title or normalized name) -> {title, src, w, h, missing}
exact_hit = {}  # id -> title
names_titles = [x["name"].strip() for x in todo if 0 < len(x["name"].strip()) <= 40]
uniq = list(dict.fromkeys(names_titles))
B = 40
t0 = time.time()
for i in range(0, len(uniq), B):
    chunk = uniq[i:i + B]
    d = api({"action": "query", "prop": "pageimages", "piprop": "original", "redirects": "1",
             "format": "json", "titles": "|".join(chunk), "redirects": "1"})
    if "__err" in d:
        print("A err", i, d["__err"], flush=True); continue
    q = d.get("query", {})
    normmap = {n.get("to"): n.get("from") for n in q.get("normalized", []) or []}
    red = {r.get("to"): r.get("from") for r in q.get("redirects", []) or []}
    for p in q.get("pages", {}).values():
        t = p.get("title", "")
        orig = p.get("original") or {}
        src = orig.get("source") or ""
        if not src:
            continue
        rec = {"title": t, "src": src, "w": orig.get("width") or 0, "h": orig.get("height") or 0}
        for k in {t, normmap.get(t), red.get(t)}:
            if k:
                info[k] = rec
    if i and i % 400 == 0:
        print("A", i, round(time.time() - t0, 1), flush=True)
for x in todo:
    nm = x["name"].strip()
    rec = info.get(nm) or info.get(nm.replace("_", " "))
    if rec and norm(rec["title"]) == norm(nm):
        exact_hit[x["id"]] = rec
print("A exact hits", len(exact_hit), "took", round(time.time() - t0, 1), flush=True)
json.dump({k: v for k, v in exact_hit.items()}, open(OUT + "/_exact_hits.json", "w", encoding="utf-8"), ensure_ascii=False)

# ---------- B. opensearch 补漏（带消歧义后缀） ----------
rest = [x for x in todo if x["id"] not in exact_hit]
LOG = OUT + "/_os_done.jsonl"
done = {}
if os.path.exists(LOG):
    for ln in open(LOG, encoding="utf-8"):
        try:
            o = json.loads(ln); done[o["id"]] = o["titles"]
        except Exception:
            pass
print("B rest", len(rest), "done already", len(done), flush=True)


def os_one(it):
    nm = it["name"].strip()
    if not nm or len(nm) > 24:
        return (it["id"], [])
    d = api({"action": "opensearch", "search": nm, "limit": 12, "format": "json"}, tries=2, timeout=10)
    if isinstance(d, list) and len(d) > 1:
        return (it["id"], list(d[1]))
    return (it["id"], [])


f = open(LOG, "a", encoding="utf-8")
left = [x for x in rest if x["id"] not in done]
b0 = time.time()
with ThreadPoolExecutor(max_workers=2) as ex:
    for j, (iid, tls) in enumerate(ex.map(os_one, left)):
        done[iid] = tls
        f.write(json.dumps({"id": iid, "titles": tls}, ensure_ascii=False) + "\n"); f.flush()
        if j and j % 200 == 0:
            print("B", j, round(time.time() - b0, 1), flush=True)
f.close()
print("B done", round(time.time() - b0, 1), flush=True)

# ---------- C. 组装候选 ----------
cands = []
for it in todo:
    if it["id"] in exact_hit:
        r = exact_hit[it["id"]]
        cands.append({"id": it["id"], "name": it["name"], "from": it["from"], "cat": it["cat"],
                      "title": r["title"], "kind": "exact", "rel": True, "src": r["src"], "w": r["w"], "h": r["h"]})
seen_t = set()
want = []
for it in rest:
    nm = it["name"].strip(); wn = norm(it["from"])
    for t in done.get(it["id"], []):
        m = re.match(r"^" + re.escape(nm) + r"\s*[（(](.+)[)）]\s*$", t)
        if not m:
            continue
        suf = norm(m.group(1))
        if not suf:
            continue
        rel = (suf in wn) or (wn in suf) or any(suf[a:a + 2] in wn for a in range(max(0, len(suf) - 1)))
        cands.append({"id": it["id"], "name": it["name"], "from": it["from"], "cat": it["cat"],
                      "title": t, "kind": "paren:" + m.group(1), "rel": bool(rel)})
        if t not in seen_t:
            seen_t.add(t); want.append(t)
print("C paren titles", len(want), flush=True)
info2 = {}
for i in range(0, len(want), 40):
    chunk = want[i:i + 40]
    d = api({"action": "query", "prop": "pageimages", "piprop": "original", "redirects": "1",
             "format": "json", "titles": "|".join(chunk)})
    if "__err" in d:
        print("C err", i, d["__err"], flush=True); continue
    q = d.get("query", {})
    normmap = {n.get("to"): n.get("from") for n in q.get("normalized", []) or []}
    red = {r.get("to"): r.get("from") for r in q.get("redirects", []) or []}
    for p in q.get("pages", {}).values():
        t = p.get("title", "")
        orig = p.get("original") or {}
        src = orig.get("source") or ""
        if not src:
            continue
        rec = {"title": t, "src": src, "w": orig.get("width") or 0, "h": orig.get("height") or 0}
        for k in {t, normmap.get(t), red.get(t)}:
            if k:
                info2[k] = rec
final = []
for c in cands:
    if c["kind"] == "exact":
        final.append(c); continue
    r = info2.get(c["title"])
    if not r:
        continue
    c2 = dict(c); c2["src"] = r["src"]; c2["w"] = r["w"]; c2["h"] = r["h"]; c2["title"] = r["title"]
    final.append(c2)
old = []
if os.path.exists(OUT + "/candidates.json"):
    try:
        old = json.load(open(OUT + "/candidates.json", encoding="utf-8"))
    except Exception:
        old = []
old_ids = set(c["id"] for c in old)
for c in final:
    if c["id"] not in old_ids:
        old.append(c)
json.dump(old, open(OUT + "/candidates.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("candidates", len(final), "merged", len(old), "distinct ids", len(set(c["id"] for c in old)), round(time.time() - t0, 1), flush=True)