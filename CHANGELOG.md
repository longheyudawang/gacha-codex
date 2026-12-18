# CHANGELOG

一行一条，最新在上。格式：`版本 · 一句话` + 必要的破折号说明。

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
