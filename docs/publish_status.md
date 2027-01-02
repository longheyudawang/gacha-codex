# 发布状态（由定时任务维护）

- 线上版本：v394（web/index.html，sha16 d5ca9055239264da；sw v394 / 15,373 张）
- 本地已提交未推送：v395、v396、v397、v398、v399（截至 2027-01-03）
- 其中 v399：art 16,031 张（新增 art/15988–16030 共 43 张）、index 57,807,889 B（sha16 6a7f554cb3cf97f4）、sw.js v399
- 阻塞原因：构建机无 GitHub token（GH_PAT / ~/.gacha_gh_token 均不存在），`git push` 无法认证；MCP 文件接口单文件写入上限远小于 57.8 MB 的 index.html，且 art/*.webp 为二进制，无法直接经文本接口提交。
- 解除方式（任一即可）：
  1. 在构建机写入 `~/.gacha_gh_token`（fine-grained PAT，contents:write 权限），下轮自动 `git push origin HEAD:main` + 等 Pages built + verify_live；
  2. 或在本机手工 `git push`（仓库 /home/user/Doubao/chats/38460879645333506/gacha-site）。
