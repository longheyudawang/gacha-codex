#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""build_v362.py — 纠错清单（fix4 火影 38 + fix5 柯南 10）→ 复制新图到 web/art（从 13803 编号）、
归档旧图到 work/artfill/retired/v361/、生成 tools/v361/art_map_v362.json 与 MANIFEST.md"""
import json, os, shutil, hashlib

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ART = os.path.join(ROOT, "web", "art")
INV = os.path.join(ROOT, "work", "v359", "inventory.json")
RET = os.path.join(ROOT, "work", "artfill", "retired", "v362")
OUT = os.path.join(ROOT, "tools", "v362")
NUM0 = 13868

SEL = [l.strip() for l in open(os.path.join(ROOT, "work", "v359", "sel_v362.txt")) if l.strip()]


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def main():
    inv = {x["id"]: x for x in json.load(open(INV))["all"]}
    cands = {}
    for tag in ("fix9","fix7","fix12"):
        for line in open(os.path.join(ROOT, "work", "v359", "collect_%s" % tag, "cands.jsonl")):
            r = json.loads(line)
            cands[r["id"]] = (r, tag)
    os.makedirs(RET, exist_ok=True)
    os.makedirs(OUT, exist_ok=True)
    byhash = {}
    num = NUM0
    rebind = []
    man = []
    for cid in SEL:
        r, tag = cands[cid]
        assert r["verified"], cid
        src = os.path.join(ROOT, "work", "v359", "collect_%s" % tag, r["file"])
        assert os.path.isfile(src), src
        h = sha(src)
        if h in byhash:
            newnum, newdst = byhash[h]
        else:
            newnum = num
            newdst = os.path.join(ART, "%04d.webp" % num)
            shutil.copyfile(src, newdst)
            byhash[h] = (newnum, newdst)
            num += 1
        old = inv[cid].get("art") or ""
        oldnum = -1
        if old.startswith("art/"):
            oldnum = int(old[4:-5])
            op = os.path.join(ART, "%04d.webp" % oldnum)
            if os.path.isfile(op):
                arc = os.path.join(RET, "old_%04d_%s.webp" % (oldnum, cid))
                if not os.path.isfile(arc):
                    shutil.copyfile(op, arc)
                man.append((cid, r["name"], r["work"], oldnum, "%d×%d" % (r["old_w"], r["old_h"]),
                            newnum, "%d×%d" % (r["w"], r["h"]), r["page"], r["imgurl"]))
        rebind.append({"id": cid, "file": "art/%04d.webp" % newnum,
                       "src": r["page"], "channel": "萌娘百科词条主图（官方公开素材）",
                       "name": r["name"], "work": r["work"]})
    data = {"num0": NUM0, "count": num - NUM0, "rebind": rebind}
    json.dump(data, open(os.path.join(OUT, "art_map_v362.json"), "w"), ensure_ascii=False, indent=1)
    with open(os.path.join(RET, "MANIFEST.md"), "w") as f:
        f.write("# v362 立绘纠错归档\n\n| 条目 id | 名称 | 作品 | 旧 art | 旧尺寸 | 新 art | 新尺寸 | 新图来源页 | 原图文件 |\n|---|---|---|---|---|---|---|---|---|\n")
        for row in man:
            f.write("| %s | %s | %s | art/%04d.webp | %s | art/%04d.webp | %s | %s | %s |\n" % row)
    print("rebind", len(rebind), "new files", num - NUM0, "archived", len(man))


if __name__ == "__main__":
    main()
