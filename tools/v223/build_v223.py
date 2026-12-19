# -*- coding: utf-8 -*-
"""v223 六品类扩充：汇总 _*.py -> items_*.json / works.json 并做质量自检"""
import json, os, importlib.util, sys
from collections import Counter, defaultdict
D = os.path.dirname(os.path.abspath(__file__))
CATS = ["manga", "anime", "film", "tv", "game", "celebrity"]
names = set(json.load(open("/tmp/v223/names.json")))
froms = set(json.load(open("/tmp/v223/froms.json")))
wi = set(json.load(open("/tmp/v223/wi_keys.json")))
def load(cat):
    p = os.path.join(D, "_%s.py" % cat)
    spec = importlib.util.spec_from_file_location("m_%s" % cat, p)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m.WORKS, m.ITEMS
allworks, allitems, problems = {}, {}, []
seen_names, seen_bios = {}, {}
RAR = {"mythic", "legendary", "epic"}
for cat in CATS:
    W, I = load(cat)
    for k, v in W.items():
        if k in allworks: problems.append("作品重复 %s" % k)
        for f in ("t", "r", "y", "d", "w", "k"):
            if not str(v.get(f, "")).strip(): problems.append("作品字段空 %s.%s" % (k, f))
        allworks[k] = v
    allitems[cat] = I
    for row in I:
        work, name, title, role, tagline, bio, rarity = row
        if rarity not in RAR: problems.append("稀有度非法 %s %s" % (name, rarity))
        if not (60 <= len(bio) <= 120): problems.append("bio字数 %d %s：%s" % (len(bio), name, bio[:20]))
        if name in names or name in froms: problems.append("撞名 %s" % name)
        if name in seen_names: problems.append("内部重名 %s (%s / %s)" % (name, seen_names[name], cat))
        seen_names[name] = cat
        if bio in seen_bios: problems.append("bio重复 %s / %s" % (name, seen_bios[bio]))
        seen_bios[bio] = name
        if work not in W and work not in wi:
            problems.append("作品无档案 %s (%s)" % (work, name))
    print("%-9s %3d 条  作品 %2d" % (cat, len(I), len(W)))
print("总条目", sum(len(v) for v in allitems.values()), "作品表", len(allworks))
new_works = [k for k in allworks if k not in wi and k not in froms]
new_wi = [k for k in allworks if k not in wi]
print("全新作品(不在wi也不在froms)", len(new_works), " / 写入workInfo", len(new_wi))
for cat in CATS:
    ws = set(r[0] for r in allitems[cat])
    print("  ", cat, "作品", len(ws), "其中全新", len([w for w in ws if w in new_works]))
if problems:
    print("PROBLEMS", len(problems))
    for p in problems[:60]: print("  -", p)
    sys.exit(1)
for cat in CATS:
    json.dump(allitems[cat], open(os.path.join(D, "items_%s.json" % cat), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(allworks, open(os.path.join(D, "works.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("OK -> items_*.json / works.json")
