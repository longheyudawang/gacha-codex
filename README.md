# 🐉🐟の后宫与奴隶 · 抽卡图鉴

古风 + 星轨档案卡风格的抽卡网页。两套玩法：**HOLOBOX 全息拉杆**（默认）与 **经典扭蛋**。
收录 205,058 条角色档案、2,259 位星穹珍藏、22,117 部作品，2,261 张内嵌立绘。

---

## 一、这个仓库是什么

**`web/` 是唯一源码，单文件版只是它的一次打包产物。**

```
web/index.html        9.44 MB   全部玩法 / UI / 数据合并逻辑
web/art/0000..2260.webp 82.75 MB  2,261 张立绘（编号 = artIdx 下标，不许改名）
web/data/*.b64.txt    20.45 MB  两块 gzip+base64 档案数据（20.5 万条 / 资料补全）
```

为什么不把那个 147 MB 的成品 html 直接塞进仓库：
GitHub 单文件硬上限 **100 MB**，Cloudflare Pages **25 MB**，都过不去。
拆成 9.44 MB + 单张 37 KB 的图之后，所有托管平台都能收，而且首屏不用先啃 147 MB。

## 二、常用命令

```bash
python3 tools/check_state.py      # 守卫：结构 / 规模 / 素材红线 / 哈希对账
python3 tools/verify_web.py       # 真浏览器测：桌面 1440×900 + 手机 390×844 DPR2
python3 tools/pack_single.py      # 打包成单文件离线版（双击即开，给自己用）
python3 tools/build_web.py        # 只在「换基线」时用：单文件 → 站点
python3 tools/ab_web.py           # 性能 A/B：单文件版 vs 站点版
```

## 三、本地跑起来

```bash
cd web && python3 -m http.server 8099
# 打开 http://127.0.0.1:8099/
```

> 必须走 http，不能直接双击 `web/index.html`：档案数据是 `fetch` 取的，`file://` 下会被浏览器拦。
> 想双击即开就用 `tools/pack_single.py` 打出来的单文件版。

## 四、部署给朋友玩

| 平台 | 免费额度 | 单文件上限 | 私有仓库 | 适合 |
|---|---|---|---|---|
| **Cloudflare Pages** ⭐ | 无限带宽 / 500 次构建/月 | 25 MB | ✅ 支持 | 首选：朋友随便玩不吃流量费 |
| GitHub Pages | 100 GB 带宽/月 | 100 MB | ❌ 免费版要公开仓库 | 最省事，一条 workflow |
| Vercel | 100 GB 带宽/月 | 100 MB | ✅ | 备选 |
| Netlify | 100 GB 带宽/月 | 25 MB | ✅ | 备选 |

三个平台的构建参数都一样：

- 构建命令：**留空**（纯静态，不需要编译）
- 输出目录：**`web`**
- 之后每次 `git push` 自动重新发布

GitHub Pages 已经写好 workflow（`.github/workflows/pages.yml`），推上去后在
仓库 `Settings → Pages → Source` 选 **GitHub Actions** 即可。

⚠️ **公开仓库 = 2,261 张官方立绘对全网可见**。这批素材是作品官方/公开素材，用于自娱没问题，
但公开分发属于灰色地带——介意就用 Cloudflare Pages + 私有仓库。

## 五、协作

这份代码是给「多个 AI 轮流改」设计的。**开工前必读 `STATE.md` 与 `docs/AI_HANDBOOK.md`。**
一句话版本：STATE.md 是唯一真相，Git 是唯一存档，测试脚本是唯一证据。

## 六、素材声明

立绘全部为**既有官方 / 公开素材**，仅为个人欣赏与非商业同人用途收录；
不含任何 AI 生成图、不含二次创作图。确实没有合规素材的 558 条，显示「暂无立绘 · 程序化档案卡」。
如需下架某张图，提 Issue 说明条目 id 即可移除。