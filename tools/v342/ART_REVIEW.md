# v342 立绘采集逐条目检记录

- 采集：`work/v342/inventory_v342.json` 322 条新条目，`tools/artfill/collect_moe.py --inv ../work/v342/inventory_v342.json --limit 322 --pool all --threads 10 --tag v342 --id-from 187324`；**候选 22 / 自动拒绝 300**（无词条、无主图或标题不匹配）；`work/v342/collect.log`。
- 接触表：`work/artfill/v342/sheets/cmp_01.jpg` … `cmp_04.jpg` 逐张目检；入库 10 张另拼 `work/v342/review_accept.jpg` 复检。**入库 10 / 剔除 12**。入库立绘均为原尺寸 WebP（collect_moe 输出，未降画质）。
- 说明：本轮新条目多为作品冷门形态/游戏配角/海外名人，萌娘百科无公开词条或词条存在歧义（如「凯拉」「金月」「艾露」均命中同名其他作品/人物），按红线逐条剔除；被剔除或未命中的条目保持「暂无立绘 · 程序化档案卡」，不硬凑。

## 入库 10 条（均为萌娘百科公开词条主图，非 AI、非二创、非玩家截图）

| id | 角色 | 作品 | 成品 | 来源（词条页 + 原图文件名） | 尺寸 / 体积 | 目检 |
|---|---|---|---|---|---|---|
| c187631 | 吉森信 | 日本动画配乐作曲家群像 | `art/13151.webp` | 萌娘百科《吉森信》<https://zh.moegirl.org.cn/%E5%90%89%E6%A3%AE%E4%BF%A1>，原图 `%E5%90%89%E6%A3%AE%E4%BF%A1.jpg`（<https://storage.moegirl.org.cn/moegirl/commons/3/31/%E5%90%89%E6%A3%AE%E4%BF%A1.jpg>） | 1112x1292 / 45,908 B | 日本作曲家本人公开照片（萌娘百科词条主图），单人、无文字水印 |
| c187627 | 横山克 | 日本动画配乐作曲家群像 | `art/13152.webp` | 萌娘百科《横山克》<https://zh.moegirl.org.cn/%E6%A8%AA%E5%B1%B1%E5%85%8B>，原图 `Yokoyama_Masaru.jpg`（<https://storage.moegirl.org.cn/moegirl/commons/e/e0/Yokoyama_Masaru.jpg>） | 728x484 / 40,150 B | 日本作曲家本人公开照片（萌娘百科词条主图），单人、无文字水印 |
| c187624 | 牛尾宪辅 | 日本动画配乐作曲家群像 | `art/13153.webp` | 萌娘百科《牛尾宪辅》<https://zh.moegirl.org.cn/%E7%89%9B%E5%B0%BE%E5%AE%AA%E8%BE%85>，原图 `Agraph.jpg`（<https://storage.moegirl.org.cn/moegirl/commons/a/ad/Agraph.jpg>） | 500x327 / 11,182 B | 日本作曲家本人公开照片（萌娘百科词条主图），单人、无文字水印 |
| c187548 | MTJJ | 中国动画导演新锐群像 | `art/13154.webp` | 萌娘百科《MTJJ》<https://zh.moegirl.org.cn/MTJJ>，原图 `MTJJ%E7%9A%84%E5%8D%A1%E9%80%9A%E5%BD%A2%E8%B1%A1.jpg`（<https://storage.moegirl.org.cn/moegirl/commons/d/d7/MTJJ%E7%9A%84%E5%8D%A1%E9%80%9A%E5%BD%A2%E8%B1%A1.jpg>） | 1024x1024 / 44,080 B | MTJJ 公开形象头像（萌娘百科 MTJJ 词条主图），单人、无文字水印 |
| c187547 | 饺子（动画导演） | 中国动画导演新锐群像 | `art/13155.webp` | 萌娘百科《饺子(动画导演)》<https://zh.moegirl.org.cn/%E9%A5%BA%E5%AD%90%28%E5%8A%A8%E7%94%BB%E5%AF%BC%E6%BC%94%29>，原图 `%E5%8A%A8%E7%94%BB%E5%AF%BC%E6%BC%94_%E9%A5%BA%E5%AD%90_%E6%9D%A8%E5%AE%87.jpg`（<https://storage.moegirl.org.cn/moegirl/commons/6/61/%E5%8A%A8%E7%94%BB%E5%AF%BC%E6%BC%94_%E9%A5%BA%E5%AD%90_%E6%9D%A8%E5%AE%87.jpg>） | 1080x1800 / 60,454 B | 动画导演本人公开活动照（萌娘百科词条主图），单人、无文字水印 |
| c187522 | 阿朱 | 天龙八部手游 | `art/13156.webp` | 萌娘百科《阿朱》<https://zh.moegirl.org.cn/%E9%98%BF%E6%9C%B1>，原图 `%E8%A3%9F%E6%A4%A4%E5%8F%8C%E6%A0%91%E6%B5%AE%E7%94%9F%E7%89%A9%E8%AF%AD%E9%98%BF%E6%9C%B1.jpg`（<https://storage.moegirl.org.cn/moegirl/commons/d/d4/%E8%A3%9F%E6%A4%A4%E5%8F%8C%E6%A0%91%E6%B5%AE%E7%94%9F%E7%89%A9%E8%AF%AD%E9%98%BF%E6%9C%B1.jpg>） | 800x558 / 89,950 B | 《天龙八部手游》阿朱官方角色插画（萌娘百科词条主图），单人、无文字水印 |
| c187506 | 纲手（天外） | 天外魔境 | `art/13157.webp` | 萌娘百科《纲手(天外魔境)》<https://zh.moegirl.org.cn/%E7%BA%B2%E6%89%8B%28%E5%A4%A9%E5%A4%96%E9%AD%94%E5%A2%83%29>，原图 `Tsunade_%E5%A4%A9%E5%A4%96%E9%AD%94%E5%A2%83.jpeg`（<https://storage.moegirl.org.cn/moegirl/commons/8/82/Tsunade_%E5%A4%A9%E5%A4%96%E9%AD%94%E5%A2%83.jpeg>） | 1084x900 / 49,454 B | 《天外魔境》纲手官方角色插画（萌娘百科词条主图），单人、无文字水印 |
| c187485 | 休伯特 | 圣恩传说F | `art/13158.webp` | 萌娘百科《修伯特·冯·贝斯特拉》<https://zh.moegirl.org.cn/%E4%BF%AE%E4%BC%AF%E7%89%B9%C2%B7%E5%86%AF%C2%B7%E8%B4%9D%E6%96%AF%E7%89%B9%E6%8B%89>，原图 `%E4%BF%AE%E4%BC%AF%E7%89%B9-%E4%BA%94%E5%B9%B4%E5%89%8D.png`（<https://storage.moegirl.org.cn/moegirl/commons/3/3c/%E4%BF%AE%E4%BC%AF%E7%89%B9-%E4%BA%94%E5%B9%B4%E5%89%8D.png>） | 947x1143 / 65,926 B | 《圣恩传说F》休伯特官方角色立绘（萌娘百科词条主图），单人、无文字水印 |
| c187371 | 黑江真由 | 吹响吧上低音号 第三季 | `art/13159.webp` | 萌娘百科《黑江真由》<https://zh.moegirl.org.cn/%E9%BB%91%E6%B1%9F%E7%9C%9F%E7%94%B1>，原图 `%E9%BB%91%E6%B1%9F%E7%9C%9F%E7%94%B1-%40Fuyuhino_mr10.jpg`（<https://storage.moegirl.org.cn/moegirl/commons/d/d1/%E9%BB%91%E6%B1%9F%E7%9C%9F%E7%94%B1-%40Fuyuhino_mr10.jpg>） | 600x800 / 46,032 B | 《吹响吧上低音号 第三季》黑江真由官方角色立绘（萌娘百科词条主图），单人、无文字水印 |
| c187356 | 百合音（鸦） | 鸦-KARAS- | `art/13160.webp` | 萌娘百科《百合音》<https://zh.moegirl.org.cn/%E7%99%BE%E5%90%88%E9%9F%B3>，原图 `Yurine.%28karas%29.full.660513.jpg`（<https://storage.moegirl.org.cn/moegirl/commons/6/60/Yurine.%28karas%29.full.660513.jpg>） | 700x382 / 21,408 B | 《鸦-KARAS-》百合音官方角色插画（萌娘百科词条主图），单人、无文字水印 |

## 剔除 12 条（自动通过标题校验但目检不合格）

| id | 角色 | 作品 | 命中词条 | 剔除原因 |
|---|---|---|---|---|
| c187550 | 何小疯 | 中国动画导演新锐群像 | 何小疯 | 图中右下角带水印文字 |
| c187525 | 小连杀 | 中国青年配音演员群像 | 小连杀 | Q版同人风头像带手写签名，非官方立绘 |
| c187492 | 舒 | 妖精战士2 | 舒鲁玛 | 游戏卡牌UI截图，带公司/作品/CV等文字 |
| c187487 | 艾露 | 无限传说2 | 艾露迪 | 命中词条艾露迪，与《无限传说2》艾露不符，错配 |
| c187486 | 路德加 | 无限传说2 | 路德 | 命中词条路德，图为《洋地黄》封面插画，错配 |
| c187478 | 鲁恩 | 梦幻之星4 | 鲁恩王国 | 命中词条鲁恩王国，图为场景概念图，非角色 |
| c187471 | 艾卡 | 永恒的阿卡迪亚 | 艾卡 | 命中词条歧义（MM10EnkerArt 属洛克人系列），与《永恒的阿卡迪亚》艾卡不符 |
| c187461 | 拉姆斯 | 露娜银河之星 | 拉莫斯 | 图为《英雄联盟》龙龟同人，带贴吧水印，错配 |
| c187451 | 金月 | 皆大欢喜 | 金月真美 | 命中词条金月真美（声优本人），非《皆大欢喜》金月 |
| c187446 | 凯拉 | 纸钞屋：柏林 | 凯拉克斯 | 命中词条凯拉克斯（星际争霸2），非《纸钞屋：柏林》角色 |
| c187441 | 舰长 | 从海底出击 | 船长(萌属性) | 命中萌属性「舰长」通用立绘，非《从海底出击》角色 |
| c187348 | 欧菲 | 魔术士欧菲 | 欧菲香 | 命中词条欧菲香，图为磁带封面，错配 |
