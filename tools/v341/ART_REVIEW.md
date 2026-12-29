# v341 立绘采集逐条目检记录

- 采集：`work/v341/inventory_v341.json` 315 条新条目，`tools/artfill/collect_moe.py --inv ../work/v341/inventory_v341.json --limit 315 --pool all --threads 10 --tag v341 --id-from 187009`；**候选 19 / 自动拒绝 296**（无词条或无主图等）；`work/v341/collect.log`。
- 接触表：`work/artfill/v341/sheets/cmp_01.jpg` … `cmp_04.jpg` 逐张目检；入库 8 张另拼 `work/v341/review_accept.jpg` 复检，单图 `staging/c187216.webp` 放大复检；**入库 9 / 剔除 10**。入库立绘均为原尺寸 WebP（collect_moe 输出，未降画质）。

## 入库 9 条（均为萌娘百科公开词条主图，非 AI、非二创、非玩家截图）

| id | 角色 | 作品 | 成品 | 来源（词条页 + 原图文件名） | 尺寸 / 体积 | 目检 |
|---|---|---|---|---|---|---|
| c187015 | 利姆鲁·特恩佩斯特 | 转生史莱姆 | `art/13142.webp` | 萌娘百科《利姆鲁·特恩佩斯特》<https://zh.moegirl.org.cn/%E5%88%A9%E5%A7%86%E9%B2%81%C2%B7%E7%89%B9%E6%81%A9%E4%BD%A9%E6%96%AF%E7%89%B9>，原图 `Ch1-body.png`（<https://storage.moegirl.org.cn/moegirl/commons/5/54/Ch1-body.png>） | 540×834 / 34,468 B | 官方公开角色插画/立绘，单人、无文字/水印/logo |
| c187016 | 红丸 | 转生史莱姆 | `art/13143.webp` | 萌娘百科《红丸》<https://zh.moegirl.org.cn/%E7%BA%A2%E4%B8%B8>，原图 `Slime_Benimaru.png`（<https://storage.moegirl.org.cn/moegirl/commons/1/12/Slime_Benimaru.png>） | 665×853 / 38,558 B | 官方公开角色插画/立绘，单人、无文字/水印/logo |
| c187019 | 米莉姆·纳瓦 | 转生史莱姆 | `art/13144.webp` | 萌娘百科《米莉姆·纳瓦》<https://zh.moegirl.org.cn/%E7%B1%B3%E8%8E%89%E5%A7%86%C2%B7%E7%BA%B3%E7%93%A6>，原图 `47650379.jpg`（<https://storage.moegirl.org.cn/moegirl/commons/d/dc/47650379.jpg>） | 1000×1420 / 214,908 B | 官方公开角色插画/立绘，单人、无文字/水印/logo |
| c187028 | 拉芙塔莉雅 | 盾之勇者 | `art/13145.webp` | 萌娘百科《拉芙塔莉雅》<https://zh.moegirl.org.cn/%E6%8B%89%E8%8A%99%E5%A1%94%E8%8E%89%E9%9B%85>，原图 `Raphtalia_Miko.png`（<https://storage.moegirl.org.cn/moegirl/commons/0/05/Raphtalia_Miko.png>） | 1621×2433 / 97,632 B | 官方公开角色插画/立绘，单人、无文字/水印/logo |
| c187082 | 最高速度 | 魔法少女育成计划 | `art/13146.webp` | 萌娘百科《最高速度》<https://zh.moegirl.org.cn/%E6%9C%80%E9%AB%98%E9%80%9F>，原图 `Mahoiku_Topspeed_full.png`（<https://storage.moegirl.org.cn/moegirl/commons/2/22/Mahoiku_Topspeed_full.png>） | 626×800 / 20,428 B | 官方公开角色插画/立绘，单人、无文字/水印/logo |
| c187083 | 泳泳 | 魔法少女育成计划 | `art/13147.webp` | 萌娘百科《泳泳》<https://zh.moegirl.org.cn/%E6%B3%B3%E6%B3%B3>，原图 `Mahoiku_Swimswim_full.png`（<https://storage.moegirl.org.cn/moegirl/commons/0/08/Mahoiku_Swimswim_full.png>） | 629×800 / 19,064 B | 官方公开角色插画/立绘，单人、无文字/水印/logo |
| c187084 | 眠眠 | 魔法少女育成计划 | `art/13148.webp` | 萌娘百科《眠眠》<https://zh.moegirl.org.cn/%E7%9C%A0%E7%9C%A0>，原图 `Mahoiku_Nemurin_full.png`（<https://storage.moegirl.org.cn/moegirl/commons/5/5a/Mahoiku_Nemurin_full.png>） | 650×800 / 19,900 B | 官方公开角色插画/立绘，单人、无文字/水印/logo |
| c187186 | 夏洛特（侍魂晓） | 侍魂晓 | `art/13149.webp` | 萌娘百科《夏洛特（侍魂晓）》<https://zh.moegirl.org.cn/%E5%A4%8F%E6%B4%9B%E7%89%B9%28%E4%BE%8D%E9%AD%82%29>，原图 `Charlotte-samuraishodown-online-artwork.png`（<https://storage.moegirl.org.cn/moegirl/commons/a/a0/Charlotte-samuraishodown-online-artwork.png>） | 535×600 / 35,582 B | 官方公开角色插画/立绘，单人、无文字/水印/logo |
| c187216 | 苍牙 | 忍者必须死3 | `art/13150.webp` | 萌娘百科《苍牙》<https://zh.moegirl.org.cn/%E8%8B%8D%E7%89%99>，原图 `%E9%AC%BC%E7%8B%A9%E8%8B%8D%E7%89%99.png`（<https://storage.moegirl.org.cn/moegirl/commons/8/87/%E9%AC%BC%E7%8B%A9%E8%8B%8D%E7%89%99.png>） | 620×780 / 40,112 B | 官方公开角色插画/立绘，单人、无文字/水印/logo |

## 剔除 10 条

| id | 角色 | 作品 | 命中词条 | 剔除原因 |
|---|---|---|---|---|
| c187220 | 北落师门（镇魂街） | 镇魂街天生为王 | 北落师门(镇魂街) | 黑白漫画分镜页，带对白气泡文字，非独立立绘 |
| c187154 | 鸽子 | 告密者 | 鸽子(秦彻P) | 错配：画面为蓝发天使插画（天空与白鸽），非《告密者》角色 |
| c187142 | 翰林 | 我的兄弟叫顺溜 | 翰林体育馆 | 错配：命中韩国网漫《翰林体育馆》海报，带大字标题与群像 |
| c187128 | 东华 | 三生三世十里桃花 | 东华 | 错配：画面为绿发日系动漫少女，《三生三世》东华帝君为男性；378×535 偏小 |
| c187110 | 拉莫娜 | 绝美之城 | 拉莫娜·沃尔芙 | 错配：命中手机游戏角色立绘，非《绝美之城》角色 |
| c187100 | 维纳 | 独行杀手 | 维纳里达 | 错配：画面为黑色小兽吉祥物，《独行杀手》无此角色 |
| c187085 | 法布 | 魔法少女育成计划 | 法布 | 图中带版权文字「© 2016 遠藤浅蜊・宝島社／まほいく」，按带字规则剔除 |
| c187067 | 克洛维 | NOIR | 克洛 | 错配：命中毛绒猫形吉祥物写真「克洛KeLoo」，非《NOIR》克洛维 |
| c187044 | 朵莉欧 | 赛博朋克边缘行者 | 朵莉欧 | 官方角色图但画面带「Cyberpunk Edgerunners」logo 与标题文字，按带 logo 规则剔除 |
| c187038 | 月岛花 | 极恶王 | 月岛花子 | 错配：画面为紫发动漫少女，非《极恶王》月岛花 |

## 说明

- 315 条新条目中 9 条入库立绘（`art/13142.webp` … `art/13150.webp`），其余 306 条保持「暂无立绘 · 程序化档案卡」并标注待补官方公开立绘。
- 名人/真人条目本轮未采用任何照片素材，避免肖像与版权风险，全部保留程序化档案卡。
