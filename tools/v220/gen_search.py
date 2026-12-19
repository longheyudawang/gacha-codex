# -*- coding: utf-8 -*-
"""v220 立绘补齐第二轮·生成器检索：对剩余缺图条目用 generator=search 一次拿到标题+首图。逐条落盘 gen_hits.jsonl。"""
import json, os, re, time, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
ROOT = "/home/user/Doubao/chats/38460879645333506/gacha-site"
OUT = ROOT + "/tools/v220"
API = "https://zh.moegirl.org.cn/api.php"
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"
def api(params, tries=2, timeout=12):
    url = API + "?" + urllib.parse.urlencode(params)
    for k in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=timeout) as f:
                return json.loads(f.read().decode("utf-8"))
        except Exception as e:
            last = str(e)[:80]; time.sleep(1.0 + k)
    return {"__err": last}
def norm(s):
    return re.sub(r"[·・\s\.\-—_()（）\[\]【】「」『』:：]", "", s or "").lower()
noart = json.load(open(OUT + "/noart.json", encoding="utf-8"))
todo = [x for x in noart if x["cat"] not in ("gpjsk", "gap")]
exact = json.load(open(OUT + "/_exact_hits.json", encoding="utf-8"))
done = set()
osf = OUT + "/_os_done.jsonl"
if os.path.exists(osf):
    for ln in open(osf, encoding="utf-8"):
        try: done.add(json.loads(ln)["id"])
        except Exception: pass
gf = OUT + "/gen_hits.jsonl"
if os.path.exists(gf):
    for ln in open(gf, encoding="utf-8"):
        try: done.add(json.loads(ln)["id"])
        except Exception: pass
left = [x for x in todo if x["id"] not in exact and x["id"] not in done]
print("left", len(left), flush=True)
def one(it):
    nm = it["name"].strip(); wn = norm(it["from"])
    q = nm if len(nm) <= 16 else nm[:16]
    d = api({"action": "query", "generator": "search", "gsrsearch": q, "gsrlimit": "6", "prop": "pageimages", "piprop": "original", "format": "json"})
    picks = []
    if isinstance(d, dict) and "__err" not in d:
        pages = sorted((d.get("query", {}).get("pages", {}) or {}).values(), key=lambda p: p.get("index", 99))
        for p in pages:
            t = p.get("title", "") or ""
            orig = p.get("original") or {}
            src = orig.get("source") or ""
            if not src: continue
            if t == nm: picks.append({"kind": "exact", "rel": True, "title": t})
            else:
                m = re.match(r"^" + re.escape(nm) + r"\s*[（(](.+)[)）]\s*$", t)
                if m:
                    suf = norm(m.group(1))
                    rel = bool(suf) and ((suf in wn) or (wn in suf) or any(suf[a:a+2] in wn for a in range(max(0, len(suf)-1))))
                    picks.append({"kind": "paren:" + m.group(1), "rel": rel, "title": t})
            if picks and picks[-1].get("rel"): picks[-1].update({"src": src, "w": orig.get("width") or 0, "h": orig.get("height") or 0})
    best = None
    for p in picks:
        if p.get("rel") and p.get("src"):
            if best is None or p["kind"] == "exact": best = p
    return {"id": it["id"], "name": it["name"], "from": it["from"], "cat": it["cat"], "hit": best}
f = open(gf, "a", encoding="utf-8"); t0 = time.time()
with ThreadPoolExecutor(max_workers=3) as ex:
    for j, r in enumerate(ex.map(one, left)):
        f.write(json.dumps(r, ensure_ascii=False) + "\n"); f.flush()
        if j and j % 150 == 0: print("gen", j, round(time.time()-t0, 1), flush=True)
f.close(); print("gen done", len(left), round(time.time()-t0, 1), flush=True)
