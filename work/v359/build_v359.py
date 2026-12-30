#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""build_v359.py — 从 fix1/fix3 候选里挑出的纠错清单 → 复制新图到 web/art（从 13777 编号）、
归档旧图到 work/artfill/retired/v359/、生成 tools/v359/art_map_v359.json 与 MANIFEST.md"""
import json, os, shutil, hashlib

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ART = os.path.join(ROOT, "web", "art")
INV = os.path.join(ROOT, "work", "v359", "inventory.json")
RET = os.path.join(ROOT, "work", "artfill", "retired", "v359")
OUT = os.path.join(ROOT, "tools", "v359")
NUM0 = 13777

SEL = """
c141377 c141378 c141393 c141396 c141399 c141404 c141407 c141408 c141409 c141416
c141418 c141423 c141431 c141434 c141435 c141436 c141438 c141449 c141450 c141552
c141570 c141580 c141584 c141589 c141603 c141610 c141614 c141620 c141624 c141642
c141294 c141312 c141313 c141453 c141626 c141630 c141637 c141639 c141641 c141311
c141422 c141442 c141362
c141187 c141205 c141178 c141172 c141165 c151980 c141199 c141367 c141336 c141338
c141174 c141180
""".split()

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()

def main():
    inv = {x["id"]: x for x in json.load(open(INV))["all"]}
    cands = {}
    for tag in ("fix1", "fix3"):
        for line in open(os.path.join(ROOT, "work", "v359", "collect_%s" % tag, "cands.jsonl")):
            r = json.loads(line)
            cands[r["id"]] = (r, tag)
    os.makedirs(RET, exist_ok=True); os.makedirs(OUT, exist_ok=True)
    byhash = {}; num = NUM0; rebind = []; man = []
    for cid in SEL:
        r, tag = cands[cid]
        assert r["verified"], cid
        src = os.path.join(ROOT, "work", "v359", "collect_%s" % tag, r["file"])
        assert os.path.isfile(src), src
        h = sha(src)
        if h not in byhash:
            byhash[h] = num
            dst = os.path.join(ART, "%04d.webp" % num)
            shutil.copyfile(src, dst)
            num += 1
        else:
            dst = os.path.join(ART, "%04d.webp" % byhash[h])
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
                            int(dst[-9:-5]), "%d×%d" % (r["w"], r["h"]), r["page"], r["imgurl"]))
        rebind.append({"id": cid, "file": "art/%s" % os.path.basename(dst),
                       "src": r["page"], "channel": "萌娘百科词条主图（官方公开素材）",
                       "name": r["name"], "work": r["work"]})
    data = {"num0": NUM0, "count": num - NUM0, "rebind": rebind}
    json.dump(data, open(os.path.join(OUT, "art_map_v359.json"), "w"), ensure_ascii=False, indent=1)
    with open(os.path.join(RET, "MANIFEST.md"), "w") as f:
        f.write("# v359 立绘纠错归档\n\n| 条目 id | 名称 | 作品 | 旧 art | 旧尺寸 | 新 art | 新尺寸 | 新图来源页 | 原图文件 |\n|---|---|---|---|---|---|---|---|---|\n")
        for row in man:
            f.write("| %s | %s | %s | art/%04d.webp | %s | art/%04d.webp | %s | %s | %s |\n" % row)
    print("rebind", len(rebind), "new files", num - NUM0, "archived", len(man))

if __name__ == "__main__":
    main()
