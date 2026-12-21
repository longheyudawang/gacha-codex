# -*- coding: utf-8 -*-
"""v253 审计：全量条目对账（六品类 372 条 + 45 新作品）+ 57 张新立绘绑定与加载实测。"""
import json, os, sys, time
from playwright.sync_api import sync_playwright
ROOT = "/home/user/Doubao/chats/38460879645333506"
D = os.path.join(ROOT, "work", "v253")
AMAP = json.load(open(os.path.join(ROOT, "gacha-site/tools/v253/art_map.json"), encoding="utf-8"))
OUT = os.path.join(D, "audit_v253.json")
SHOTS = os.path.join(D, "shots"); os.makedirs(SHOTS, exist_ok=True)
JS = r"""
([ART_N, AMAP]) => {
  const G = window.__gacha, C = G.CONFIG.items;
  const wiNode = document.getElementById('workInfo');
  const wi = wiNode ? JSON.parse(wiNode.textContent) : {};
  const RAR = new Set(['mythic','legendary','epic','rare','uncommon','common']);
  const out = {total:C.length, curated:0, works:new Set(), wi:Object.keys(wi).length, artIdx:ART_N,
    bad:{rarity:[], artIdxOOB:[], artMissingSrc:[], emptyBio:[], shortCurated:[], dupBio:[], tmplBio:[], workMissing:[], badSource:[]},
    newItems:{count:0, badBio:[], dupBio:[], badWork:[], badSrc:[], missingOrig:0, cats:{}, regions:{}},
    artBound:0, artNotInItems:[], artSourceMissing:[], artMismatch:[], artMapKeys:0,
    added253: window.__V253_CONTENT_ADDED__, artBound253: window.__V253_ART_BOUND__};
  const bioMap = new Map(); const byId = new Map();
  for (const it of C) {
    if (!it) continue; byId.set(it.id, it);
    if (it.curated) out.curated++;
    if (it.work) out.works.add(it.work);
    if (!RAR.has(it.rarity)) out.bad.rarity.push(it.id + ':' + it.rarity);
    const img = it.portrait || it.img || '';
    if (img.startsWith('art/')) {
      const m = img.match(/^art\/(\d+)\.webp/);
      if (!m || +m[1] >= ART_N) out.bad.artIdxOOB.push(it.id + ':' + img);
      const src = (it.source && (it.source.art || it.source.image)) || '';
      if (!src) out.bad.artMissingSrc.push(it.id + ':' + img);
    }
    const bio = String(it.bio || it.description || '');
    if (!bio.trim()) out.bad.emptyBio.push(it.id);
    if (it.curated && bio && bio.length < 60) out.bad.shortCurated.push(it.id + ':' + bio.length);
    if (/该角色收录于|收录于.*图鉴|暂无简介/.test(bio)) { if (out.bad.tmplBio.length < 20) out.bad.tmplBio.push(it.id); }
    if (bio) { if (bioMap.has(bio)) { if (out.bad.dupBio.length < 30) out.bad.dupBio.push(it.id + '=' + bioMap.get(bio)); } else bioMap.set(bio, it.id); }
    if (it.work && !(it.work in wi) && it.curated && it.cat === 'curated') { if (out.bad.workMissing.length < 30) out.bad.workMissing.push(it.id + ':' + it.work); }
    if (it.source && (it.source.form || it.source.kind === '同角色形态·时期变体')) { if (out.bad.badSource.length < 20) out.bad.badSource.push(it.id); }
  }
  const isNew = it => it && it.id && /^c\d+$/.test(it.id) && +it.id.slice(1) >= 156475 && +it.id.slice(1) <= 156846;
  const newBios = new Map();
  for (const it of C) {
    if (!isNew(it)) continue;
    out.newItems.count++;
    const bio = String(it.bio || '');
    if (bio.length < 60 || bio.length > 120) out.newItems.badBio.push(it.id + ':' + bio.length);
    if (newBios.has(bio)) out.newItems.dupBio.push(it.id); else newBios.set(bio, it.id);
    if (!(it.work in wi)) out.newItems.badWork.push(it.id + ':' + it.work);
    if (!it.orig && !it.jp) out.newItems.missingOrig++;
    if (it.source && (it.source.form || it.source.kind)) out.newItems.badSrc.push(it.id);
    out.newItems.cats[it.clsName || it.cat] = (out.newItems.cats[it.clsName || it.cat] || 0) + 1;
  }
  for (const x of AMAP) {
    const it = byId.get(x.id);
    if (!it) { out.artNotInItems.push(x.id); continue; }
    const img = it.portrait || it.img || it.artUrl || '';
    if (img === x.file) out.artBound++; else out.artNotInItems.push(x.id + ':' + img + '!=' + x.file);
    if (it.name !== x.name || (it.work || '') !== (x.work || '')) out.artMismatch.push(x.id + ':' + it.name + '/' + it.work + ' vs ' + x.name + '/' + x.work);
    const s = (it.source && (it.source.art || it.source.image)) || it.src || '';
    if (!s || (s.indexOf('baike.baidu.com') < 0 && s.indexOf('mzh.moegirl.org.cn') < 0 && s.indexOf('萌娘百科') < 0 && s.indexOf('百度百科') < 0)) out.artSourceMissing.push(x.id + ':' + String(s).slice(0,40));
  }
  out.artMapKeys = AMAP.length; out.works = out.works.size;
  const sample = C.find(x => x && x.id === 'c156475');
  out.sampleNew = sample ? {id:sample.id,name:sample.name,work:sample.work,rarity:sample.rarity,orig:sample.orig,form:sample.source && sample.source.form,kind:sample.source && sample.source.kind,sw:sample.source && sample.source.work} : null;
  out.hasPointCloud = (document.documentElement.outerHTML.match(/低多边形线框点云/g) || []).length;
  return out;
}
"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/local/bin/chromium", headless=True,
        args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
    ctx = b.new_context(viewport={"width": 1440, "height": 900}, locale="zh-CN")
    pg = ctx.new_page(); errs = []
    pg.on("pageerror", lambda e: errs.append("PAGEERR " + str(e)[:200]))
    t0 = time.time()
    pg.goto("http://127.0.0.1:8100/index.html", timeout=300000)
    pg.wait_for_function("!!(window.__gacha&&window.__gacha.UI&&window.__gacha.UI.bootReady)", timeout=300000)
    print("BOOT", round(time.time() - t0, 2), flush=True)
    res = pg.evaluate(JS, [11295, AMAP])
    urls = ["art/%d.webp" % x["num"] for x in AMAP]
    load = pg.evaluate("""(urls) => Promise.all(urls.map(u => new Promise(res => {
        const im = new Image(); const t = setTimeout(() => res({u, ok:false, e:'timeout'}), 20000);
        im.onload = () => { clearTimeout(t); res({u, ok:true, w:im.naturalWidth, h:im.naturalHeight}); };
        im.onerror = () => { clearTimeout(t); res({u, ok:false, e:'error'}); };
        im.src = u + '?audit=1';
    })))""", urls)
    okn = sum(1 for x in load if x["ok"])
    res["artLoad"] = {"ok": okn, "bad": [x for x in load if not x["ok"]], "minW": min([x["w"] for x in load if x["ok"]] or [0]), "minH": min([x["h"] for x in load if x["ok"]] or [0])}
    res["details"] = {}
    for tag, key in [("art253", AMAP[0]["id"]), ("noart253", "c156475")]:
        try:
            pg.evaluate("(id) => { const it = window.__gacha.CONFIG.items.find(x=>x&&x.id===id); if(it && window.__gacha.UI && window.__gacha.UI.openDetail) window.__gacha.UI.openDetail(it); else if(it && window.__gacha.UI && window.__gacha.UI.showDetail) window.__gacha.UI.showDetail(it); }", key)
            pg.wait_for_timeout(2500)
            d = pg.evaluate("""(id) => { const it = window.__gacha.CONFIG.items.find(x=>x&&x.id===id); const im = document.querySelector('.codex-detail img.cc-portrait, .codex-detail img'); return {found:!!it, name:it&&it.name, img:it&&(it.portrait||it.img), src:(it&&it.source&&it.source.art)||'', shown: im ? {src:im.getAttribute('src'), nw:im.naturalWidth, nh:im.naturalHeight} : null, bodyText: (document.body.innerText.match(/暂无立绘 · 程序化档案卡/)||[]).length}; }""", key)
            res["details"][tag] = d
            pg.screenshot(path=os.path.join(SHOTS, "audit_detail_%s.png" % tag))
            pg.keyboard.press("Escape"); pg.wait_for_timeout(600)
        except Exception as e:
            res["details"][tag] = {"error": str(e)[:200]}
    res["pageErrors"] = errs
    json.dump(res, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps({k: v for k, v in res.items() if k not in ("newItems", "bad")}, ensure_ascii=False)[:1800])
    print("BAD", json.dumps({k: (len(v), v[:6]) for k, v in res["bad"].items()}, ensure_ascii=False))
    print("NEW", json.dumps({k: v for k, v in res["newItems"].items() if k != "regions"}, ensure_ascii=False))
    print("NEWREG", json.dumps(res["newItems"]["regions"], ensure_ascii=False))
    b.close()
