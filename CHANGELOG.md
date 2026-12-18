# CHANGELOG

一行一条，最新在上。格式：`版本 · 一句话` + 必要的破折号说明。

## v210 · fast-boot（2026-12-18）

- **档案数据换裸 gzip**：`data/gachaData.gz` 14.06 MB 取代 18.9 MB 的 base64 文本，`fetch → DecompressionStream` 流式解压，省掉 atob 与 data: URL 中转；老浏览器（无 DecompressionStream）自动回退 b64。
- **数据预取**：`<head>` 第一行 `window.__GZPRE__` 先把 14 MB 拉起来，与 9.9 MB HTML 解析并行（原先是模块跑到解压那行才发请求）。
- **scrapeData 延后**：1.87 MB 角色资料补全改成进厅后 `__loadScrape__()` 拉，首屏不再等。
- **建对象热路径记忆化**：`hostNote` 不再对每条 `new URL()`；`classOfCat` / `seriesName` 按 cat 记忆化。
- **着色器编译异步**：优先 `renderer.compileAsync()`，不长时间堵死主线程。
- **软件渲染自动降档**：检测到 SwiftShader / llvmpipe / WARP 时降到流畅档（DPR 1、阴影 512、无体积光、辉光减半）。
- **Service Worker**：`web/sw.js` 只缓存 `art/*.webp`（上限 2600），滚动图鉴与反复开详情不再重复下载。
- **弱网兜底**：预取请求最多等 25 秒、直连 45 秒，超时自动换路，避免一条挂死的 fetch 把启动卡在原地（线上代理偶发 503 时实测必要）。

实测（本机 Chromium + swiftshader，同一口径，各跑 2 次取最优）：

| 指标 | v209-web.2 | v210 | 变化 |
|---|---|---|---|
| 首屏传输 | 29.9 MB | 24.6 MB | −5.3 MB（−18%） |
| 数据链路 start→map | 12.5 s | 10.5 s | −2.0 s（−16%） |
| 其中 数据下载+解压 | 5.0 s | 3.0 s | −2.0 s |
| 其中 scrape | 0.7 s | 0 | 已延后 |
| 其中 20.5 万条建对象 | 4.0 s | 3.2 s | −0.8 s |
| BOOT（软渲染首帧） | 24.9 s | 24.7 s | 基本持平（首帧 9–13 s 是 SwiftShader 一次性 GPU 初始化，独显设备没有这笔开销） |
| 手机视口 BOOT | — | 21.9 s | 同上 |

> 口径说明：本机没有 GPU，`composer.render()` 首帧要 9.3 s（第二次 render 仅 16 ms），属于软渲染一次性开销；真实独显/手机 GPU 上这段通常 0.3–1.5 s，因此**真实设备收益主要集中在传输 5.3 MB、数据链路 2 s 与立绘缓存**。

## v209-web.2（2026-12-18）
- 右下角角标「AI生成」→「立绘均为作品官方公开素材」：全部立绘是官方公开素材，原文字与事实相反
- 本地双端回归 0 error；线上复测桌面/手机均正常

## v209-web.1（2026-12-18）
- 上线 GitHub Pages：https://longheyudawang.github.io/gacha-codex/
- 立绘加载加一次失败重试（`?r=1`，900ms 后），CDN 偶发 5xx 不再一次判死
- 根目录加跳转页 → `./web/`；Actions workflow 改为 docs 内示例（token 无 workflow 权限时不被拦）

## v209-web（2026-12-18）
- 项目从「147 MB 单文件」拆成 `web/index.html` + `art/` + `data/`，源码可版本化、可部署
  - index.html 9.44 MB（原 147.04 MB）；立绘 2,261 张独立 webp；档案数据外置为两个 .b64.txt
  - A/B 实测（同机 Chromium）：模块开始 24.2s → **2.1s**，JS 堆 368 MB → **147 MB**，首屏传输 147 MB → **29.9 MB**
  - 回打包验证：`pack_single.py` 打回单文件后 artPack / artIdx 与 v209 **逐字节一致**
  - 新增 `tools/check_state.py` 守卫、`docs/AI_HANDBOOK.md` 多 AI 协作协议、Pages 自动发布
  - 数据规模未变：205,058 条目 / 2,259 珍藏 / 22,117 作品 / 2,261 立绘

## v209（2026-12-18）
- 立绘重编码 + base64 包体切片 + 取消启动全量预解码：240.30 MB → 147.04 MB，启动 61.21s → 22.39s
