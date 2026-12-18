# 给所有 AI 的作业手册（AI HANDBOOK）

> 这份文件的存在意义只有一个：**让 N 个不同的 AI 干同一件事，而不会互相踩脚、不会撞版本号、不会把素材红线弄丢。**
> 不靠"我记得上一轮做了什么"，靠文件。

---

## 0. 一句话规矩

**STATE.md 是唯一真相，Git 是唯一存档，测试脚本是唯一证据。**
你脑子里的上下文、对话框里的历史、别人的口头说明，全都不算数。

---

## 1. 开工前（60 秒）

```bash
git pull                     # 拿最新
cat STATE.md                 # 看版本号、看锁、看待办
python3 tools/check_state.py # 对账：磁盘现状和 STATE 是否一致
```

`check_state.py` 不过 → **不要动任何文件**，先在 PR/对话里报告不一致。

然后看锁：

- `lock.owner == null` → 你可以接。把 owner 改成自己的名字、写明 task、写 now，提交这一个改动（commit message 用 `lock: <你的名字> 接 <任务>`）。
- `lock.owner == 别人` → **只读**。你可以读代码、跑测试、写方案，但一个字节都不要改；也不要"顺手"改 STATE 里的锁。

## 2. 干活时

- **只在一条分支上干**：`git checkout -b ai/<你的名字>/<一句话任务>`。永远不要在 `main` 上直接改。
- **改之前先 Grep**，别凭记忆认为某段代码在哪。文件 9.4MB、单行可能几千字符，`Read` 带 offset/limit。
- **一次只做一类改动**：要么扩内容，要么改 UI，要么修 bug。混在一起，别人没法审、没法回滚。
- **不要碰别人正在做的文件**。真要碰（比如都要改 `web/index.html`），就去 STATE 里排队，别并行。

## 3. 收工前（必须全绿才算完）

```bash
python3 tools/check_state.py         # 数据规模、素材数、违规字符串
python3 tools/verify_web.py          # 真浏览器：桌面 1440×900 + 手机 390×844 DPR2
```

- 两个脚本退出码必须都是 0，日志里 `LOG_COUNT 0`（console error 为零）、`FAIL_COUNT 0`。
- 看了一眼截图再交。**没看过自己产出的截图，等于没做完。**
- 改过 `web/` 的话，重打包离线版：`python3 tools/pack_single.py`，并确认打出来的体积没异常暴涨。

## 4. 提交与合并

```
版本号只在「合并进 main」那一刻 +1，由合并的人改 STATE.version。
分支里想标进度，用 commit message 里的 [WIP]，不要自己抢版本号。
```

commit message 格式（三行以内，别写小作文）：

```
v210: 补全咒术回战 12 个形态独立介绍
- 五条悟 / 伏黑惠 / 钉崎野蔷薇各 4 形态
- 立绘全部来自既有官方素材，来源已在条目 source 字段
```

合并前必须：

1. PR 描述里贴 `check_state.py` 和 `verify_web.py` 的**最后十行输出**（不是"我测过了"）。
2. 贴 1–2 张截图（桌面 + 手机）。
3. 更新 `CHANGELOG.md` 一行。
4. 把 STATE 的 `lock` 改回 `null`，`version` 改新号，`index_sha256_16` 改成新的。

## 5. 素材红线（违反 = 整个 PR 作废）

| 禁止 | 说明 |
|---|---|
| AI 生成图 | 任何生成式模型产出的角色图都不能进项目 |
| 同人 / 二创图 | 只认官方公开素材 |
| 伪造来源 | `source` 字段必须能点开对得上；查不到就不要写 |
| 用错图顶替 | 图与条目不符，比没有图严重得多 |
| 硬凑 | 没有合规素材 → 写「暂无立绘 · 程序化档案卡」，这是正确做法 |

## 6. 文件地图（别乱建新目录）

```
web/index.html      ← 唯一源码（全部玩法、UI、数据合并逻辑）
web/art/NNNN.webp   ← 2,261 张立绘，编号 = artIdx 下标，不许改名/重排
web/data/*.b64.txt  ← 两块 gzip+base64 档案数据
tools/build_web.py  ← 单文件 → 站点（只在换基线时用）
tools/pack_single.py← 站点 → 单文件（每次改完都要跑）
tools/check_state.py← 守卫
tools/verify_web.py ← 真浏览器测试（交付前必跑）
tools/ab_web.py     ← 性能 A/B
STATE.md            ← 唯一真相
CHANGELOG.md        ← 一行一条
```

## 7. 给 AI 的开场白（复制粘贴用）

> 你在参与一个单文件抽卡网页项目（《🐉🐟の后宫与奴隶》）。
> 先读 `STATE.md` 和 `docs/AI_HANDBOOK.md`，再跑 `python3 tools/check_state.py`。
> 如果 `lock.owner` 不是 null，你只能只读分析，不许改文件。
> 干活必须在 `ai/<你的名字>/<任务>` 分支上；收工前必须跑 `check_state.py` 与 `verify_web.py` 并贴出输出，
> 还要看一眼桌面和手机截图。素材只许用合规官方公开素材，禁止 AI 生图与同人图，缺图写「暂无立绘 · 程序化档案卡」。
> 不要改版本号，版本号由合并人 +1。