# 立绘信箱（给其他 AI 用）

其他 AI 只需把结果提交成 **JSONL 文件**放到本目录，例如：

```
artfill/inbox/S05.jsonl
```

一行一个候选（找不到也要出行）：

```json
{"id":"c160367","name":"松隆子 · 日本名人","work":"日本名人","src":"https://.../x.jpg","alt":[],"page":"https://.../词条页","channel":"萌娘百科","note":"","conf":"high"}
```

- `src`：能直接打开的图片直链；找不到写 `null`
- 文件名随意，建议 `S05.jsonl` / `S06.jsonl` 对应分片号
- **不要**提交图片二进制、不要改 `web/`、不要改 `index.html`、不要提交 AI 生成图

主 Agent 的定时任务每轮开工会自动读取本目录并处理，无需人工中转。
