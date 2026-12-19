# -*- coding: utf-8 -*-
"""v225 六品类扩充：汇总 _*.py -> items_*.json / works.json，过滤撞名并自检"""
import json, os, importlib.util, sys
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
CATS = ["manga", "anime", "film", "tv", "game", "celebrity"]
names = set(json.load(open("/tmp/v225_names.json")))
froms = set(json.load(open("/tmp/v225_froms.json")))
wi = set(json.load(open("/tmp/v225_wi.json")))

spec = importlib.util.spec_from_file_location("v225_ext", os.path.join(D, "_ext.py"))
_ext = importlib.util.module_from_spec(spec); spec.loader.exec_module(_ext)
EXT = _ext.EXT

def load(cat):
    p = os.path.join(D, "_%s.py" % cat)
    spec = importlib.util.spec_from_file_location("m_%s" % cat, p)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m.WORKS, m.ITEMS

allworks, allitems, problems = {}, {}, []
skipped = Counter(); short = []; dupnames = []; dupbios = []
seen_names, seen_bios = {}, {}
RAR = {"mythic", "legendary", "epic"}
used_works = set()
for cat in CATS:
    W, I = load(cat)
    kept = []
    for row in I:
        row = list(row)
        work, name, title, role, tagline, bio, rarity = row
        if name in names or name in froms:
            skipped[cat] += 1; continue
        if work not in W:
            problems.append("作品无定义 %s (%s)" % (work, name)); continue
        if rarity not in RAR:
            problems.append("稀有度非法 %s %s" % (name, rarity)); continue
        bio = bio + EXT.get(name, "")
        row[5] = bio
        if not (60 <= len(bio) <= 120):
            short.append((cat, name, len(bio))); continue
        if name in seen_names:
            dupnames.append((name, seen_names[name], cat)); continue
        if bio in seen_bios:
            dupbios.append((name, seen_bios[bio])); continue
        seen_names[name] = cat; seen_bios[bio] = name
        kept.append(tuple(row)); used_works.add((cat, work))
    allitems[cat] = kept

for cat in CATS:
    W, I = load(cat)
    for k, v in W.items():
        if (cat, k) not in used_works: continue
        if k in allworks: problems.append("作品重复 %s" % k)
        for f in ("t", "r", "y", "d", "w", "k"):
            if not str(v.get(f, "")).strip(): problems.append("作品字段空 %s.%s" % (k, f))
        allworks[k] = v
    wk = len([1 for (c, w) in used_works if c == cat])
    print("%-9s 候选 %3d 条 -> 采用 %3d 条（撞名跳过 %d） 作品 %2d" % (cat, len(I), len(allitems[cat]), skipped[cat], wk))

if short: print("SHORT", len(short), short[:40])
if dupnames: print("DUPNAME", dupnames[:20])
if dupbios: print("DUPBIO", dupbios[:10])
total = sum(len(v) for v in allitems.values())
new_works = [k for k in allworks if k not in wi and k not in froms]
new_wi = [k for k in allworks if k not in wi]
print("总采用", total, "作品表", len(allworks), "全新作品(不在wi也不在froms)", len(new_works), "写入workInfo", len(new_wi))
print("全新作品:", " / ".join(new_works))
reg = Counter(); regcat = {}
for cat, rows in allitems.items():
    W, _ = load(cat)
    for r in rows:
        reg[W[r[0]]["r"]] += 1
        regcat.setdefault(cat, Counter())[W[r[0]]["r"]] += 1
print("地域:", dict(reg))
for cat in CATS: print("  %s:" % cat, dict(regcat.get(cat, {})))
rc = Counter()
for cat, rows in allitems.items():
    for r in rows: rc[r[6]] += 1
print("稀有度:", dict(rc))
if problems or short or dupnames or dupbios:
    print("PROBLEMS", len(problems), problems[:20]); sys.exit(1)
for cat in CATS:
    json.dump(allitems[cat], open(os.path.join(D, "items_%s.json" % cat), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(allworks, open(os.path.join(D, "works.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("OK -> items_*.json / works.json")