# 项目状态 · STATE（唯一事实源 / Single Source of Truth）

> **规矩：任何 AI 或人，开工第一件事是读这个文件，收工最后一件事是改这个文件。**
> 下面那段 `STATE:JSON` 是机器校验用的，`tools/check_state.py` 会拿它和磁盘上的实际情况对账。

<!-- STATE:JSON
{
  "version": 301,
  "codename": "expand-round-v301",
  "index_sha256_16": "7207bb3c009a48ea",
  "art_count": 12828,
  "entries": 234117,
  "curated": 31318,
  "works": 26013,
  "lock": {"owner": null, "at": "2026-12-26T08:00:00+08:00"},
  "updated": "2026-12-26T17:10:00+08:00"
}
STATE:JSON -->

---

## 一、现在是什么状态

| 项 | 值 |
|---|---|
| 当前版本 | **v300**（六品类扩充 + 立绘补齐 + 双端体验轮：337 条新条目（id `c172046–c172382`，漫画 18 / 动画 23 / 电影 36 / 电视剧 36 / 游戏 94 / 名人 130）+ 53 个新 workInfo 键 + 32 条绑定立绘（12796–12827，2,433,376 B）+ 双端 20 分钟并行体验；0 重名 / 0 重复 bio / bio 60–87 字）× 旧 v299（330 条新条目 + 69 个新 workInfo 键 + 24 条绑定立绘（12772–12795）） |
| 源码主体 | `web/index.html`（38,326,803 B，sha16 `7207bb3c009a48ea`；v299 38,019,223 B → v300 +307,580 B / +0.29 MB，337 条原型继承注入 + 53 个新 workInfo 键 + 32 条立绘绑定；架构与 v210 首屏优化链未改动） |
| 立绘 | `web/art/0000.webp` … `web/art/12827.webp`，共 **12,828** 张，编号连续（v300 新增 32 张 / 2,433,376 B：偶像大师灰姑娘 11 张（樱井桃华、高垣枫、绪方智绘里、安部菜菜、佐久间麻由、一之濑志希、前川未来、神崎兰子、双叶杏、涩谷凛、岛村卯月）＋ 扭曲仙境 3 张（Riddle Rosehearts、Ace Trappola、Kalim Al-Asim）＋ 催眠麦克风 7 张（观音坂独步、有栖川帝统、梦野幻太郎、饴村乱数、毒岛梅森理莺、入间铳兔、碧棺左马刻）＋ 偶像星愿 IDOLiSH7 5 张（八乙女乐、四叶环、二阶堂大和、和泉一织、七濑陆）＋ 转生公主 3 张（伊莉雅·克拉尔、尤菲莉亚·玛赞塔、艾妮丝菲亚·温·帕雷提亚）＋ 马小桃、水晶室女、阿德瓦莱；全部萌娘百科公开词条主图，来源页 + 原图 URL + 文件名逐条写入 `tools/v300/art_map.json` 与 `__V300_ART__`；v299 新增 24 张见 `tools/v299/art_map.json`） |
| 档案数据 | `web/data/gachaData.gz`（14,059,578 B / sha16 `56e0653eb2ae2645`，首屏用）+ `gachaData.b64.txt` 回退；`scrapeData.gz`（1,869,910 B / sha16 `18d17b93c9e3b2fe`）/ `.b64.txt` 进厅后加载（本轮未改） |
| 立绘缓存 | `web/sw.js`（Service Worker，只缓存 `art/*.webp`，上限 **13400** 条，覆盖 12,828 张立绘；v300；1,838 B / sha16 `a04eee543bc9b32a`） |
| 数据规模 | 条目 **234,117**（+337）/ 星穹珍藏 **31,318**（+337）/ 运行时作品 **26,013**（+52）/ workInfo **4,710**（+53） |
| 暂无立绘 | 全站 curated 暂无立绘 **20,280 条**（配图前 20,312 − 32）；v300 新增 337 条中 32 条已配立绘、305 条暂缺（统一显示「暂无立绘 · 程序化档案卡」）；本轮 76 候选逐条目检 32 条通过终审 |
| 线上状态 | **本次改动未推送**（无可用 GitHub 凭据；本地已提交 v296–v300，线上仍为 v295；按用户要求不再创建临时 Actions workflow；需用户提供 token 或手动同步） |

---

## 待办（v300 收工）

- [x] 立绘（第一优先）：注入后真浏览器盘点（配图前）total 234,117 / curated 31,318 / missing 20,312 / workInfo 4,710；`collect_moe.py --pool new --id-from c172046 --limit 400 --threads 16 --tag v300 --inv work/v300/inventory.json` → 76 候选 / 13 张接触表（`work/artfill/v300/sheets/cmp_01..13.jpg`），逐条目检后终审 **32 张**写入 `web/art/12796.webp … 12827.webp`（2,433,376 B）：偶像大师灰姑娘 11、扭曲仙境 3、催眠麦克风 7、偶像星愿 IDOLiSH7 5、转生公主 3、马小桃、水晶室女、阿德瓦莱；全部萌娘百科公开词条主图，逐条来源写入 `tools/v300/art_map.json` 与 `__V300_ART__`。剔除 44 条（错配/他作/带字/UI/海报/群像/漫画对白）。其余 305 条保持「暂无立绘 · 程序化档案卡」；全站 curated 缺图复核 **20,280 条**。
- [x] bug/一致性问题：初稿 356 条经撞名排查 → 38 个非名人撞名删除/替换、129 条名人重名加「· <群像名>」后缀；`fix_lengths.py` 补齐 bio → 最终 **337 条** 0 重名 / 0 重复 bio / bio 60–87 字；新增 53 个 workInfo 键（4,657→4,710）；`web/sw.js` 升 v300 / 12,828 张 / KEEP_MAX 13400（1,838 B / sha16 `a04eee543bc9b32a`）。`check_state.py` fails=0 warns=0；`verify_web.py` LOG_COUNT 0 / FAIL_COUNT 0；32 张新立绘详情双端全部 ok、0 miss、`artLocalFail 0`。
- [x] 20 分钟双端并行体验（00:29–00:49）：桌面 1215.7 s / 28 轮 / 89 图 + 手机 1211.1 s / 26 轮 / 87 图；`work/v300/exp/` 176 图已抽检 `work/v300/exp_check.jpg` 与关键原图。console error 桌面 13 / 手机 18、fail 37 / 40（均历史外链图床 400/429/404）；RELOAD 后 total 234,117 / curated 31,318 保持、抽卡记录 12 条保持；六品类筛选、has/none、空态、详情折叠、滚动恢复、回到顶部、12 个新作品档案均正常；未发现新增卡顿/误触/空白占位。
- [x] 测试与性能：`verify_web.py`（sha `7207bb3c009a48ea`）桌面 BOOT **35.15 s** `{"start":6670,"dl":6670,"b64":6670,"unzip":9165,"jsonLen":31797822,"parse":9707,"archive":13103,"loop":22713,"map":22893,"ready":35051}` / 手机 BOOT **32.45 s** `{"start":6622,"dl":6623,"b64":6623,"unzip":8980,"jsonLen":31797822,"parse":9479,"archive":12544,"loop":21576,"map":21814,"ready":32333}`（v299 34.82 / 32.81 s，持平）；双端 LOG_COUNT 0 / FAIL_COUNT 0；DATA total 234,117 / curated 31,318 / works 26,013 / artTok 12,919；ART_RESOLVED 4,446 / MISS 0。
- [x] 文档、提交与 tag：STATE.md / CHANGELOG.md 回填，lock 置 null，本地 commit + tag v300；**无凭据未推送**，线上仍 v295。
- [ ] 待用户提供 token 或手动同步后：push 并处理远端分叉（远端 `30d23f5`），再等 Pages 构建完成跑 `verify_live.py` 复核。
- [ ] 待补资源：v300 新增 337 条中 305 条暂无合规立绘（「暂无立绘 · 程序化档案卡」）；全站 curated 缺图 20,280 条；`tools/pack_single.py` 仍待跟随 v210。
