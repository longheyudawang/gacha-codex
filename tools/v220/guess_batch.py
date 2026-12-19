# -*- coding: utf-8 -*-
"""v220 立绘补齐第二轮·猜标题批量直查：对剩余缺图条目，按「名字」「名字(作品)」等变体拼 titles 批量查 pageimages。"""
import json, os, re, time, urllib.request, urllib.parse
ROOT = "/home/user/Doubao/chats/38460879645333506/gacha-site"; OUT = ROOT + "/tools/v220"
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"
def api(params, tries=3, timeout=20):
    url = "https://zh.moegirl.org.cn/api.php?" + urllib.parse.urlencode(params)
    for k in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=timeout) as f:
                return json.loads(f.read().decode("utf-8"))
        except Exception as e:
            last = str(e)[:80]; time.sleep(1.2 + k)
    return {"__err": last}
noart = json.load(open(OUT + "/noart.json", encoding="utf-8"))
todo = [x for x in noart if x["cat"] not in ("gpjsk", "gap")]
done = set(json.load(open(OUT + "/_exact_hits.json", encoding="utf-8")).keys())
for fn in ("_os_done.jsonl", "gen_hits.jsonl"):
    p = OUT + "/" + fn
    if os.path.exists(p):
        for ln in open(p, encoding="utf-8"):
            try: done.add(json.loads(ln)["id"])
            except Exception: pass
gf = OUT + "/guess_hits.jsonl"
if os.path.exists(gf):
    for ln in open(gf, encoding="utf-8"):
        try: done.add(json.loads(ln)["id"])
        except Exception: pass
left = [x for x in todo if x["id"] not in done]
print("guess left", len(left), flush=True)
def variants(name, work):
    yield (name, "exact")
    ws = [work, re.sub(r"[：:·].*$", "", work)]
    for part in re.split(r"[：:]", work):
        if part and len(part) <= 12: ws.append(part)
    for w in dict.fromkeys(w.strip() for w in ws if w and w.strip() and w.strip() != name):
        yield ("%s(%s)" % (name, w), "paren:" + w)
        yield ("%s(%s)" % (name, re.sub(r"[：:·\s]", "", w)), "paren:" + w)
titles = []; owner = {}
for x in left:
    for t, kd in variants(x["name"].strip(), x["from"].strip()):
        if len(t) > 60: continue
        if t not in owner: owner[t] = (x["id"], kd); titles.append(t)
print("titles", len(titles), flush=True)
f = open(gf, "a", encoding="utf-8"); got = 0; t0 = time.time()
for i in range(0, len(titles), 40):
    ch = titles[i:i + 40]
    d = api({"action": "query", "prop": "pageimages", "piprop": "original", "redirects": "1", "format": "json", "titles": "|".join(ch)})
    if "__err" in d:
        print("err", i, d["__err"], flush=True); continue
    q = d.get("query", {})
    nm = {n.get("to"): n.get("from") for n in q.get("normalized", []) or []}
    rd = {r.get("to"): r.get("from") for r in q.get("redirects", []) or []}
    for p in q.get("pages", {}).values():
        if "missing" in p: continue
        o = p.get("original") or {}; src = o.get("source") or ""
        if not src: continue
        t = p.get("title", "")
        for k in {t, nm.get(t), rd.get(t)}:
            if k in owner:
                iid, kd = owner[k]
                f.write(json.dumps({"id": iid, "title": t, "kind": kd, "src": src, "w": o.get("width") or 0, "h": o.get("height") or 0}, ensure_ascii=False) + "\n"); f.flush(); got += 1
                break
    if i and i % 400 == 0: print("g", i, "got", got, round(time.time() - t0, 1), flush=True)
f.close(); print("guess done", got, round(time.time() - t0, 1), flush=True)
