# v339 立绘采集逐条目检记录

- 采集：`work/v339/inventory_v339.json` 307 条新条目，`collect_moe.py --inv ../work/v339/inventory_v339.json --limit 307 --pool all --threads 10 --tag v339 --id-from 186393`；**候选 23 / 自动拒绝 284**（无词条或无主图 282、短边 252<300 1、pHash 与已入库重复 1）。
- 接触表：`work/artfill/v339/sheets/cmp_01.jpg` … `cmp_04.jpg` 逐张目检；1:1 单图 `work/artfill/v339/compare/{id}_1to1.jpg`；**入库 7 / 剔除 16**。

## 入库 7 条（均为萌娘百科公开词条主图，非 AI、非二创、非玩家截图）

| id | 角色 | 作品 | 成品 | 来源（词条页 + 原图文件名） | 尺寸 / 体积 | 目检 |
|---|---|---|---|---|---|---|
| c186662 | 野岛伸司 | 日本文学与影艺名家群像 | `art/13131.webp` | 萌娘百科《野岛伸司》<https://zh.moegirl.org.cn/%E9%87%8E%E5%B2%9B%E4%BC%B8%E5%8F%B8>，原图 `Nojima_Shinji.jpg`（<https://storage.moegirl.org.cn/moegirl/commons/c/c1/Nojima_Shinji.jpg>） | 788×1030 / 25,344 B | 公开人物正面肖像，深色西装、无文字/水印/logo，身份与词条一致 |
| c186568 | 横艾 | 轩辕剑外传汉之云 | `art/13132.webp` | 萌娘百科《横艾》<https://zh.moegirl.org.cn/%E6%A8%AA%E8%89%BE>，原图 `Heng_Ai.jpg`（<https://storage.moegirl.org.cn/moegirl/commons/1/13/Heng_Ai.jpg>） | 960×1146 / 65,594 B | 官方游戏角色立绘，淡紫长发、白色背景、单人无文字 |
| c186566 | 皇甫朝云 | 轩辕剑外传汉之云 | `art/13133.webp` | 萌娘百科《焉逢》<https://zh.moegirl.org.cn/%E7%84%89%E9%80%A2>（皇甫朝云即焉逢），原图 `焉逢.jpg`（<https://storage.moegirl.org.cn/moegirl/commons/3/37/%E7%84%89%E9%80%A2.jpg>） | 1600×1147 / 89,792 B | 官方游戏立绘，红黑劲装持剑、纯白底、单人无文字 |
| c186565 | 赤焰松 | 宝可梦绿宝石 | `art/13134.webp` | 萌娘百科《赤焰松》<https://zh.moegirl.org.cn/%E8%B5%A4%E7%84%B0%E6%9D%BE>，原图 `赤焰松_RS.png`（<https://storage.moegirl.org.cn/moegirl/commons/9/98/%E8%B5%A4%E7%84%B0%E6%9D%BE_RS.png>） | 753×1600 / 45,728 B | 宝石版官方角色设定图，红黑制服、纯白底、单人无文字 |
| c186403 | 优奈 | 熊熊勇闯异世界 | `art/13135.webp` | 萌娘百科《优奈》<https://zh.moegirl.org.cn/%E4%BC%98%E5%A5%88>，原图 `Yuna_anime02.png`（<https://storage.moegirl.org.cn/moegirl/commons/0/04/Yuna_anime02.png>） | 500×1000 / 32,272 B | 动画公开角色设定图，熊玩偶装、纯白底、单人无文字 |
| c186399 | 白峰理沙 | 怕痛的我点满防御力 | `art/13136.webp` | 萌娘百科《白峰理沙》<https://zh.moegirl.org.cn/%E7%99%BD%E5%B3%B0%E7%90%86%E6%B2%99>，原图 `Bofuri_s.png`（<https://storage.moegirl.org.cn/moegirl/commons/3/3c/Bofuri_s.png>） | 565×1320 / 47,312 B | 官方角色设定图，蓝白装束、纯白底、单人无文字 |
| c186398 | 本条枫 | 怕痛的我点满防御力 | `art/13137.webp` | 萌娘百科《本条枫》<https://zh.moegirl.org.cn/%E6%9C%AC%E6%9D%A1%E6%9E%AB>，原图 `梅普露C1b.png`（<https://storage.moegirl.org.cn/moegirl/commons/e/e4/%E6%A2%85%E6%99%AE%E9%9C%B2C1b.png>） | 954×1378 / 77,566 B | 官方角色设定图，黑红盾装、纯白底、单人无文字 |

## 剔除 16 条

| id | 角色 | 命中词条 | 剔除原因 |
|---|---|---|---|
| c186682 | 马基雅维利 | 马基雅维利主义 | 词条为《马基雅维利主义》歌曲插图，带日文标题字，非人物像 |
| c186636 | 张山 | 张山萱 | 词条为《张山萱》人物设定页，带大量文字与表格，错配 |
| c186614 | 小医仙 | 小医仙 | 动画版形象且带光效字幕痕迹，与《斗破苍穹手游》条目无对应官方立绘 |
| c186586 | 拉兹 | 拉兹 | 粉发兔女郎形象，与《脑航员2》拉兹不符 |
| c186580 | 黑山老妖 | 黑山老妖 | 尺寸 363×363 偏小，画面为动画电影《小倩》海报带片名文字 |
| c186495 | 长生 | 长生 | 蛇形契约画面且带字幕，与《王的男人》长生无关 |
| c186478 | 雷军长 | 雷军 | 雷军漫画像且带签名文字，与《高山下的花环》雷军长无关 |
| c186457 | 沐雪离 | 沐雪 | 《擅长捉弄的高木同学》漫画截图带对白，角色不符 |
| c186456 | 林水瑶 | 林水瑶 | 3D 角色宣传图右上角带红色印章 logo，按"带 logo"规则剔除 |
| c186455 | 寒千落 | 寒千落 | 3D 宣传图右侧带《墓王之王》竖排片名文字与 logo |
| c186441 | 珍珠（史蒂芬） | 珍珠(史蒂芬宇宙) | 305×500 偏小且白底线稿简图，画质不符合入库标准 |
| c186415 | 萨塔妮亚 | 胡桃泽·萨塔妮基亚·麦克道威尔 | TV 动画宣传图带《Gabriel DropOut》logo 与文字 |
| c186414 | 薇奈特 | 月乃濑·葳奈特·艾普利尔 | TV 动画宣传图带 logo 与文字 |
| c186413 | 珈百璃 | 天真·珈百璃·怀特 | TV 动画宣传图带 logo 与文字 |
| c186412 | 神崎日照 | 神崎日照 | 立绘带日文手写字与拟声文字 |
| c186397 | 哈尔卡拉 | 哈尔卡拉 | 轻小说封面图，带标题 logo 与台词文字 |