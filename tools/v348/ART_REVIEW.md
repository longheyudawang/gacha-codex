# v348 立绘补齐审核记录（非 AI、非二创，逐条目检 + 1:1 接触表目检）

- 输入：`work/v348/inventory_v348.json`（v348 新增 360 条，id c189432–c189791）。
- 采集：`python3 tools/artfill/collect_moe.py --inv ../work/v348/inventory_v348.json --limit 360 --pool all --threads 10 --tag v348 --id-from 189432`，140 s。
- 结果：32 候选（`work/artfill/v348/cands.jsonl`）/ 328 自动拒收（`reject.jsonl`，多数为萌娘百科无词条、无主图、短边不足、pHash 重复等）。
- 人工终审：6 张 1:1 接触表 `work/artfill/v348/sheets/cmp_01..06.jpg` + 疑似项单张放大逐条目检 → **入库 14 / 剔除 18**。

## 入库 14 张（art/13264–13277，共 1,567,798 B，原图未降质、未改名未重排）

| art | 条目 id | 角色 | 作品 | 词条页面 | 原图文件名 | 尺寸 |
|---|---|---|---|---|---|---|
| 13264 | c189731 | RADWIMPS | 日本歌手与乐队群像 | https://zh.moegirl.org.cn/RADWIMPS | RADWIMPS.jpg | 1280×775 |
| 13265 | c189730 | Mrs. GREEN APPLE | 日本歌手与乐队群像 | https://zh.moegirl.org.cn/Mrs.%20GREEN%20APPLE | Mrs._GREEN_APPLE.jpg | 1568×1046 |
| 13266 | c189661 | 光之高扬斯卡娅 | Fate/Grand Order | https://zh.moegirl.org.cn/光之高扬斯卡娅 | 光之高扬斯卡娅.png | 512×724 |
| 13267 | c189639 | 薇薇安 | 绝区零 | https://zh.moegirl.org.cn/薇薇安·班希 | 绝区零_薇薇安.png | 1468×2680 |
| 13268 | c189637 | 耀嘉音 | 绝区零 | https://zh.moegirl.org.cn/耀嘉音 | ZZZ_Chara_耀嘉音.png | 1276×2204 |
| 13269 | c189636 | 弗洛洛 | 鸣潮 | https://zh.moegirl.org.cn/弗洛洛 | 弗洛洛_立绘.png | 1249×1715 |
| 13270 | c189634 | 夏空 | 鸣潮 | https://zh.moegirl.org.cn/夏空·托卡塔 | 夏空_立绘.png | 1179×1826 |
| 13271 | c189632 | 洛可可 | 鸣潮 | https://zh.moegirl.org.cn/洛可可(鸣潮) | 洛可可_鸣潮.png | 1200×1500 |
| 13272 | c189614 | 红（Arcaea） | Arcaea | https://zh.moegirl.org.cn/红(Arcaea) | Kou_Initial.png | 1200×1200 |
| 13273 | c189613 | 对立 | Arcaea | https://zh.moegirl.org.cn/对立 | Tairitsu_2025.png | 1800×1800 |
| 13274 | c189612 | 光（Arcaea） | Arcaea | https://zh.moegirl.org.cn/光(Arcaea) | Hikari_2025.png | 1800×1800 |
| 13275 | c189558 | 慕容紫英 | 仙剑四 | https://zh.moegirl.org.cn/慕容紫英 | 慕容紫英.jpg | 1021×899 |
| 13276 | c189472 | 花冈真琴 | 前辈是男孩子 | https://zh.moegirl.org.cn/花冈真琴 | Senpaiha_Otokonoko_Teaser4.jpg | 1500×2121 |
| 13277 | c189471 | 胡桃（莉可） | 莉可丽丝 | https://zh.moegirl.org.cn/胡桃(莉可丽丝) | 胡桃.png | 800×1500 |

> 全部为萌娘百科公开词条主图（词条标题与角色名一致的精确匹配或经人工确认的同作角色），原图地址 / 尺寸逐条记录在 `tools/v348/art_map.json`。

## 剔除 18 张及原因

| 条目 | 命中词条 | 原因 |
|---|---|---|
| c189643 妮芙 | 妮芙 | 带大段花体签名文字（My Heart...） |
| c189635 露帕 | 露帕 | 抽卡 banner 带「鸣潮」logo、名字与五颗星文字 |
| c189617 米勒 | 米勒 | 错配（真人照片，非《地铁 离乡》角色） |
| c189603 Fuze | Fuze | 黑白同人手绘并带画师签名 |
| c189592 新岛冴 | 新岛冴 | 疑似错配（戴帽黄眼形象与 P5S 新岛冴不符） |
| c189593 长谷川善吉 | 长谷川善吉 | 形象存疑（青年礼帽双枪，与本作刑警设定不符），宁缺毋滥 |
| c189504 MOSS | MOSS | 错配（二次元拟人同人，带作者水印） |
| c189474 大我龙二 | 大我龙二 | 漫画封面带日文书名与卷号 |
| c189473 苍井咲 | 苍井咲 | 漫画封面带日文书名文字 |
| c189464 Vivy | Vivy | 画面带作品 logo 与标题文字 |
| c189461 芙拉蒂蕾娜·米利杰 | 芙拉蒂蕾娜·米利杰 | 400×400 小圆头像，带水印字、清晰度不足 |
| c189459 泉优铃 | 泉优铃 | 疑似动画截图裁切，非官方立绘 |
| c189458 菊池风香 | 菊池风香 | 带竖排日文台词与名字标签 |
| c189457 七海深奈实 | 七海深奈实 | 带竖排日文台词文字 |
| c189446 段星炼 | 段星炼 | 501×767 疑似条漫截图，清晰度不足 |
| c189445 高皓光 | 高皓光 | 417×531 低清插画 |
| c189434 吉田宽文 | 吉田宽文 | 345×597 黑白漫画分镜截图，清晰度不足 |
| c189653 芸阿娜 | 芸阿娜 | 疑似同人手绘草图，非官方原画 |
