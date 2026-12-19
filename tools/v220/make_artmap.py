# -*- coding: utf-8 -*-
"""v220 立绘补齐第二轮：阶段3 — 根据目检结果把选中的候选 webp 落盘为 web/art/NNNN.webp 并生成 tools/v220/art_map.json
输入: tools/v220/dl_index.json, /tmp/v220/webp/<key>.webp, 选中的序号列表(文件 /tmp/v220/selected.json)
"""
import json, os, shutil, urllib.parse

ROOT = "/home/user/Doubao/chats/38460879645333506/gacha-site"
V = ROOT + "/tools/v220"
ART = ROOT + "/web/art"
idx = json.load(open(V + "/dl_index.json", encoding="utf-8"))
sel = json.load(open("/tmp/v220/selected.json", encoding="utf-8"))
if isinstance(sel, dict):
    sel = sel.get("keep", [])
sel = sorted(set(sel))
existing = sorted(int(f.split('.')[0]) for f in os.listdir(ART) if f.endswith('.webp'))
nxt = max(existing) + 1
print("start num", nxt, "selected", len(sel))

out = []
seen_ids = set()
for i in sel:
    c = idx[i]
    if c["id"] in seen_ids:
        continue
    seen_ids.add(c["id"])
    src_wp = "/tmp/v220/webp/%s.webp" % c["key"]
    assert os.path.isfile(src_wp), src_wp
    num = nxt; nxt += 1
    dst = os.path.join(ART, "%04d.webp" % num)
    shutil.copyfile(src_wp, dst)
    title = c["title"]
    imgname = urllib.parse.unquote(c["src"].rsplit("/", 1)[-1])
    out.append({
        "id": c["id"], "name": c["name"], "cat": c["cat"], "num": num,
        "file": "art/%04d.webp" % num,
        "page": "https://zh.moegirl.org.cn/" + urllib.parse.quote(title),
        "pagetitle": title, "imgname": imgname, "srcimg": c["src"], "by": "moegirl",
    })
json.dump(out, open(V + "/art_map.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("wrote", len(out), "art_map entries; nums", out[0]["num"], "→", out[-1]["num"])