# v344 立绘补齐审核记录（101 候选 → 入库 58 / 剔除 43）

采集：`python3 tools/artfill/collect_moe.py --inv ../work/v344/inventory_v344.json --limit 336 --pool all --threads 10 --tag v344 --id-from 187964`
结果：336 条池子（v344 新增条目）→ **101 候选 / 235 自动拒绝**（无词条或无主图）；候选读自 `cands.jsonl`，接触表 `work/artfill/v344/sheets/cmp_01..17.jpg` 逐条目检。

## 入库（58 条，均为萌娘百科公开词条主图，非 AI 非二创）

| art | 条目 | 编号 | 尺寸 | 字节 | 词条页 | 原图文件 |
|---|---|---|---|---|---|---|
| `art/13167.webp` | 小清水亚美（日本声优群像） | c188258 | 900×1200 | 148,226 | https://zh.moegirl.org.cn/%E5%B0%8F%E6%B8%85%E6%B0%B4%E4%BA%9A%E7%BE%8E | https://storage.moegirl.org.cn/moegirl/commons/d/d3/Koshimizu_Ami_2022.jpg |
| `art/13168.webp` | 中原麻衣（日本声优群像） | c188257 | 1501×2251 | 70,752 | https://zh.moegirl.org.cn/%E4%B8%AD%E5%8E%9F%E9%BA%BB%E8%A1%A3 | https://storage.moegirl.org.cn/moegirl/commons/8/83/Nakahara_Mai_25.jpg |
| `art/13169.webp` | 植田佳奈（日本声优群像） | c188256 | 1500×2000 | 151,336 | https://zh.moegirl.org.cn/%E6%A4%8D%E7%94%B0%E4%BD%B3%E5%A5%88 | https://storage.moegirl.org.cn/moegirl/commons/a/ab/Ueda2020.jpg |
| `art/13170.webp` | 斋藤千和（日本声优群像） | c188255 | 640×640 | 30,754 | https://zh.moegirl.org.cn/%E6%96%8B%E8%97%A4%E5%8D%83%E5%92%8C | https://storage.moegirl.org.cn/moegirl/commons/b/be/%E3%81%95%E3%81%84%E3%81%A8%E3%81%862.png |
| `art/13171.webp` | 日笠阳子（日本声优群像） | c188254 | 950×950 | 17,286 | https://zh.moegirl.org.cn/%E6%97%A5%E7%AC%A0%E9%98%B3%E5%AD%90 | https://storage.moegirl.org.cn/moegirl/commons/e/e0/HIKASAYOKO2024.jpg |
| `art/13172.webp` | 濑户麻沙美（日本声优群像） | c188253 | 660×906 | 34,070 | https://zh.moegirl.org.cn/%E6%BF%91%E6%88%B7%E9%BA%BB%E6%B2%99%E7%BE%8E | https://storage.moegirl.org.cn/moegirl/commons/5/58/Seto_Asami_HP.jpg |
| `art/13173.webp` | 石川由依（日本声优群像） | c188252 | 2048×2561 | 68,296 | https://zh.moegirl.org.cn/%E7%9F%B3%E5%B7%9D%E7%94%B1%E4%BE%9D | https://storage.moegirl.org.cn/moegirl/commons/b/b9/%E7%9F%B3%E5%B7%9D%E7%94%B1%E4%BE%9D_%E6%96%B0.jpg |
| `art/13174.webp` | 南条爱乃（日本声优群像） | c188251 | 1707×2560 | 45,198 | https://zh.moegirl.org.cn/%E5%8D%97%E6%9D%A1%E7%88%B1%E4%B9%83 | https://storage.moegirl.org.cn/moegirl/commons/5/58/%E5%8D%97%E6%9D%A1%E7%88%B1%E4%B9%83%E5%AE%98%E6%96%B9%E7%85%A7_2.jpg |
| `art/13175.webp` | 三森铃子（日本声优群像） | c188250 | 399×399 | 11,178 | https://zh.moegirl.org.cn/%E4%B8%89%E6%A3%AE%E9%93%83%E5%AD%90 | https://storage.moegirl.org.cn/moegirl/commons/1/16/%E4%B8%89%E6%A3%AE%E3%81%99%E3%81%9A%E3%81%933.jpg |
| `art/13176.webp` | 日高里菜（日本声优群像） | c188249 | 1001×1500 | 49,852 | https://zh.moegirl.org.cn/%E6%97%A5%E9%AB%98%E9%87%8C%E8%8F%9C | https://storage.moegirl.org.cn/moegirl/commons/3/3b/Hidaka_Rina_23.jpg |
| `art/13177.webp` | 井上麻里奈（日本声优群像） | c188248 | 1344×1776 | 72,014 | https://zh.moegirl.org.cn/%E4%BA%95%E4%B8%8A%E9%BA%BB%E9%87%8C%E5%A5%88 | https://storage.moegirl.org.cn/moegirl/commons/a/ab/Inoue_Marina2022.png |
| `art/13178.webp` | 大西沙织（日本声优群像） | c188247 | 2404×3209 | 77,972 | https://zh.moegirl.org.cn/%E5%A4%A7%E8%A5%BF%E6%B2%99%E7%BB%87 | https://storage.moegirl.org.cn/moegirl/commons/5/51/Oonishi_Saori_%E5%AE%A3%E6%9D%90%E5%86%99%E7%9C%9F.jpg |
| `art/13179.webp` | 古川慎（日本声优群像） | c188246 | 1787×2679 | 48,376 | https://zh.moegirl.org.cn/%E5%8F%A4%E5%B7%9D%E6%85%8E%28%E5%A3%B0%E4%BC%98%29 | https://storage.moegirl.org.cn/moegirl/commons/0/09/Furukawa2022.jpg |
| `art/13180.webp` | 木村良平（日本声优群像） | c188245 | 480×719 | 17,880 | https://zh.moegirl.org.cn/%E6%9C%A8%E6%9D%91%E8%89%AF%E5%B9%B3 | https://storage.moegirl.org.cn/moegirl/commons/4/45/Kimura_ryohei.jpg |
| `art/13181.webp` | 游佐浩二（日本声优群像） | c188244 | 1280×1923 | 62,340 | https://zh.moegirl.org.cn/%E6%B8%B8%E4%BD%90%E6%B5%A9%E4%BA%8C | https://storage.moegirl.org.cn/moegirl/commons/2/2e/Yusa_Kouji.jpg |
| `art/13182.webp` | 立花慎之介（日本声优群像） | c188243 | 960×1442 | 54,872 | https://zh.moegirl.org.cn/%E7%AB%8B%E8%8A%B1%E6%85%8E%E4%B9%8B%E4%BB%8B | https://storage.moegirl.org.cn/moegirl/commons/b/bc/Tachibana_Shinnosuke.jpg |
| `art/13183.webp` | 谷山纪章（日本声优群像） | c188242 | 689×978 | 25,158 | https://zh.moegirl.org.cn/%E8%B0%B7%E5%B1%B1%E7%BA%AA%E7%AB%A0 | https://storage.moegirl.org.cn/moegirl/commons/7/77/Taniyama_Kisho_26.jpg |
| `art/13184.webp` | 鸟海浩辅（日本声优群像） | c188241 | 1897×2709 | 166,614 | https://zh.moegirl.org.cn/%E9%B8%9F%E6%B5%B7%E6%B5%A9%E8%BE%85 | https://storage.moegirl.org.cn/moegirl/commons/f/fd/Toriumi_Kousuke_HD.png |
| `art/13185.webp` | 保志总一朗（日本声优群像） | c188240 | 1090×1150 | 78,150 | https://zh.moegirl.org.cn/%E4%BF%9D%E5%BF%97%E6%80%BB%E4%B8%80%E6%9C%97 | https://storage.moegirl.org.cn/moegirl/commons/a/aa/Hoshi_Souichirou.jpg |
| `art/13186.webp` | 铃村健一（日本声优群像） | c188239 | 1440×2159 | 140,344 | https://zh.moegirl.org.cn/%E9%93%83%E6%9D%91%E5%81%A5%E4%B8%80 | https://storage.moegirl.org.cn/moegirl/commons/f/f7/Suzumura_kenichi_HP.jpg |
| `art/13187.webp` | 大谷育江（日本声优群像） | c188238 | 600×900 | 41,192 | https://zh.moegirl.org.cn/%E5%A4%A7%E8%B0%B7%E8%82%B2%E6%B1%9F | https://storage.moegirl.org.cn/moegirl/commons/4/47/Ootani_Ikue_2.jpeg |
| `art/13188.webp` | 松本梨香（日本声优群像） | c188237 | 2731×4096 | 200,984 | https://zh.moegirl.org.cn/%E6%9D%BE%E6%9C%AC%E6%A2%A8%E9%A6%99 | https://storage.moegirl.org.cn/moegirl/commons/5/56/Matsumoto_Rika_23.jpg |
| `art/13189.webp` | 山寺宏一（日本声优群像） | c188236 | 853×1280 | 172,262 | https://zh.moegirl.org.cn/%E5%B1%B1%E5%AF%BA%E5%AE%8F%E4%B8%80 | https://storage.moegirl.org.cn/moegirl/commons/b/b3/Yamadera_Kouichi.jpeg |
| `art/13190.webp` | 高山南（日本声优群像） | c188235 | 1008×1445 | 148,310 | https://zh.moegirl.org.cn/%E9%AB%98%E5%B1%B1%E5%8D%97 | https://storage.moegirl.org.cn/moegirl/commons/8/89/Takayama_Minami.jpg |
| `art/13191.webp` | Ame（中国电竞名将群像） | c188207 | 1024×1024 | 117,506 | https://zh.moegirl.org.cn/%E7%8E%8B%E6%B7%B3%E7%85%9C | https://storage.moegirl.org.cn/moegirl/commons/3/32/%E7%8E%8B%E6%B7%B3%E7%85%9C-2022%E5%B9%B4%E5%AE%9A%E5%A6%86%E7%85%A7.png |
| `art/13192.webp` | 赵乾景（华语配音演员群像） | c188205 | 3690×5535 | 100,826 | https://zh.moegirl.org.cn/%E8%B5%B5%E4%B9%BE%E6%99%AF | https://storage.moegirl.org.cn/moegirl/commons/8/8f/%E8%B5%B5%E4%B9%BE%E6%99%AF.jpg |
| `art/13193.webp` | 谢莹（华语配音演员群像） | c188204 | 600×900 | 60,230 | https://zh.moegirl.org.cn/%E8%B0%A2%E8%8E%B9 | https://storage.moegirl.org.cn/moegirl/commons/9/9b/Xieying01.jpg |
| `art/13194.webp` | 马正阳（华语配音演员群像） | c188203 | 800×1186 | 33,526 | https://zh.moegirl.org.cn/%E9%A9%AC%E6%AD%A3%E9%98%B3 | https://storage.moegirl.org.cn/moegirl/commons/f/f6/Mazhengyang01.jpg |
| `art/13195.webp` | 陈张太康（华语配音演员群像） | c188201 | 2160×2795 | 206,168 | https://zh.moegirl.org.cn/%E9%99%88%E5%BC%A0%E5%A4%AA%E5%BA%B7 | https://storage.moegirl.org.cn/moegirl/commons/5/57/%E9%99%88%E5%BC%A0%E5%A4%AA%E5%BA%B701.jpg |
| `art/13196.webp` | 沈达威（华语配音演员群像） | c188200 | 800×1206 | 55,026 | https://zh.moegirl.org.cn/%E6%B2%88%E8%BE%BE%E5%A8%81 | https://storage.moegirl.org.cn/moegirl/commons/4/4d/Shendawei01.jpg |
| `art/13197.webp` | 赵岭（华语配音演员群像） | c188199 | 399×600 | 12,694 | https://zh.moegirl.org.cn/%E8%B5%B5%E5%B2%AD | https://storage.moegirl.org.cn/moegirl/commons/1/1d/Zhaoling01.jpg |
| `art/13198.webp` | 孙晔（华语配音演员群像） | c188198 | 715×1015 | 27,574 | https://zh.moegirl.org.cn/%E5%AD%99%E6%99%94 | https://storage.moegirl.org.cn/moegirl/commons/8/82/Sunye01.jpg |
| `art/13199.webp` | 安徒恩（地下城与勇士） | c188167 | 649×731 | 40,976 | https://zh.moegirl.org.cn/%E5%AE%89%E5%9B%BE%E6%81%A9 | https://storage.moegirl.org.cn/moegirl/commons/3/3d/%E5%AE%89%E5%9B%BE%E6%81%A9.png |
| `art/13200.webp` | 亚托克斯（英雄联盟） | c188165 | 1362×1086 | 83,552 | https://zh.moegirl.org.cn/%E4%BA%9A%E6%89%98%E5%85%8B%E6%96%AF | https://storage.moegirl.org.cn/moegirl/commons/f/f0/%E4%BA%9A%E6%89%98%E5%85%8B%E6%96%AF.jpg |
| `art/13201.webp` | 宿伞之魂（第五人格） | c188161 | 640×896 | 35,554 | https://zh.moegirl.org.cn/%E5%AE%BF%E4%BC%9E%E4%B9%8B%E9%AD%82 | https://storage.moegirl.org.cn/moegirl/commons/9/9b/White-Black_Guard.png |
| `art/13202.webp` | 柏林以东（重返未来1999） | c188156 | 642×966 | 37,068 | https://zh.moegirl.org.cn/%E6%9F%8F%E6%9E%97%E4%BB%A5%E4%B8%9C | https://storage.moegirl.org.cn/moegirl/commons/a/ac/Bkornblume.png |
| `art/13203.webp` | 红弩箭（重返未来1999） | c188155 | 778×1290 | 51,108 | https://zh.moegirl.org.cn/%E7%BA%A2%E5%BC%A9%E7%AE%AD | https://storage.moegirl.org.cn/moegirl/commons/0/09/Lilya.png |
| `art/13204.webp` | 凌阳（鸣潮） | c188151 | 814×930 | 77,350 | https://zh.moegirl.org.cn/%E5%87%8C%E9%98%B3 | https://storage.moegirl.org.cn/moegirl/commons/6/65/%E5%87%8C%E9%98%B3_%E7%AB%8B%E7%BB%98.png |
| `art/13205.webp` | 朱鸢（绝区零） | c188150 | 1300×1500 | 86,460 | https://zh.moegirl.org.cn/%E6%9C%B1%E9%B8%A2 | https://storage.moegirl.org.cn/moegirl/commons/f/f1/ZZZ_Chara_%E6%9C%B1%E9%B8%A2.png |
| `art/13206.webp` | 银枝（崩坏：星穹铁道） | c188147 | 1280×1280 | 92,142 | https://zh.moegirl.org.cn/%E9%93%B6%E6%9E%9D | https://storage.moegirl.org.cn/moegirl/commons/4/4a/%E9%93%B6%E6%9E%9D.jpg |
| `art/13207.webp` | 润水鸭（宝可梦） | c188134 | 1387×2176 | 62,948 | https://zh.moegirl.org.cn/%E6%B6%A6%E6%B0%B4%E9%B8%AD | https://storage.moegirl.org.cn/moegirl/commons/0/02/Pokemon_Gen9_Quaxly.png |
| `art/13208.webp` | 新叶喵（宝可梦） | c188132 | 1762×2168 | 78,536 | https://zh.moegirl.org.cn/%E6%96%B0%E5%8F%B6%E5%96%B5 | https://storage.moegirl.org.cn/moegirl/commons/3/32/Pokemon_Gen9_Sprigatito.png |
| `art/13209.webp` | 金狮子（怪物猎人） | c188131 | 1323×1010 | 98,786 | https://zh.moegirl.org.cn/%E9%87%91%E7%8B%AE%E5%AD%90 | https://storage.moegirl.org.cn/moegirl/commons/1/18/MHWI-Rajang_Render_001.png |
| `art/13210.webp` | 中岛洋子（奥特曼泽塔） | c188090 | 640×853 | 57,874 | https://zh.moegirl.org.cn/%E4%B8%AD%E5%B2%9B%E6%B4%8B%E5%AD%90 | https://storage.moegirl.org.cn/moegirl/commons/d/d8/%E3%83%8A%E3%82%AB%E3%82%B7%E3%83%9E_%E3%83%A8%E3%82%A6%E3%82%B3.png |
| `art/13211.webp` | 夏川遥辉（奥特曼泽塔） | c188088 | 768×1024 | 58,320 | https://zh.moegirl.org.cn/%E5%A4%8F%E5%B7%9D%E9%81%A5%E8%BE%89 | https://storage.moegirl.org.cn/moegirl/commons/8/88/Haruki_Natsukawa.jpg |
| `art/13212.webp` | 鞍马祢音（假面骑士极狐） | c188087 | 1024×1540 | 67,820 | https://zh.moegirl.org.cn/%E9%9E%8D%E9%A9%AC%E7%A5%A2%E9%9F%B3 | https://storage.moegirl.org.cn/moegirl/commons/3/3d/%E9%9E%8D%E9%A9%AC%E7%A5%A2%E9%9F%B3.jpg |
| `art/13213.webp` | 吾妻道长（假面骑士极狐） | c188086 | 1024×1540 | 137,024 | https://zh.moegirl.org.cn/%E5%90%BE%E5%A6%BB%E9%81%93%E9%95%BF | https://storage.moegirl.org.cn/moegirl/commons/e/e8/%E5%90%BE%E5%A6%BB%E9%81%93%E9%95%BF.jpg |
| `art/13214.webp` | 樱井景和（假面骑士极狐） | c188085 | 1024×1540 | 137,534 | https://zh.moegirl.org.cn/%E6%A8%B1%E4%BA%95%E6%99%AF%E5%92%8C | https://storage.moegirl.org.cn/moegirl/commons/e/e1/%E6%A8%B1%E4%BA%95%E6%99%AF%E5%92%8C.jpg |
| `art/13215.webp` | 浮世英寿（假面骑士极狐） | c188084 | 1362×2048 | 46,816 | https://zh.moegirl.org.cn/%E6%B5%AE%E4%B8%96%E8%8B%B1%E5%AF%BF | https://storage.moegirl.org.cn/moegirl/commons/4/46/%E6%B5%AE%E4%B8%96%E8%8B%B1%E5%AF%BF.jpg |
| `art/13216.webp` | 震荡波（变形金刚） | c188035 | 564×705 | 130,800 | https://zh.moegirl.org.cn/%E9%9C%87%E8%8D%A1%E6%B3%A2 | https://storage.moegirl.org.cn/moegirl/commons/f/f4/%E9%9C%87%E8%8D%A1%E6%B3%A2.jpg |
| `art/13217.webp` | 珊迪（海绵宝宝） | c188033 | 700×1245 | 39,928 | https://zh.moegirl.org.cn/%E7%8F%8A%E8%BF%AA%C2%B7%E5%A5%87%E5%85%8B%E6%96%AF | https://storage.moegirl.org.cn/moegirl/commons/b/b3/%E7%8F%8A%E8%BF%AA%C2%B7%E5%A5%87%E5%85%8B%E6%96%AF.jpeg |
| `art/13218.webp` | 爱丽丝·滋贝鲁库（刀剑神域） | c188028 | 1280×2138 | 66,098 | https://zh.moegirl.org.cn/%E7%88%B1%E4%B8%BD%E4%B8%9D%C2%B7%E6%BB%8B%E8%B4%9D%E9%B2%81%E5%BA%93 | https://storage.moegirl.org.cn/moegirl/commons/7/7a/Alice9.jpg |
| `art/13219.webp` | 神宗一郎（灌篮高手 THE FIRST SLAM DUNK） | c188010 | 840×1251 | 49,080 | https://zh.moegirl.org.cn/%E7%A5%9E%E5%AE%97%E4%B8%80%E9%83%8E | https://storage.moegirl.org.cn/moegirl/commons/5/56/Jin_Soichiro.png |
| `art/13220.webp` | 藤真健司（灌篮高手 THE FIRST SLAM DUNK） | c188009 | 960×1460 | 69,876 | https://zh.moegirl.org.cn/%E8%97%A4%E7%9C%9F%E5%81%A5%E5%8F%B8 | https://storage.moegirl.org.cn/moegirl/commons/c/c3/Fujima_Kenji.png |
| `art/13221.webp` | 赤木晴子（灌篮高手 THE FIRST SLAM DUNK） | c188008 | 640×960 | 83,270 | https://zh.moegirl.org.cn/%E8%B5%A4%E6%9C%A8%E6%99%B4%E5%AD%90 | https://storage.moegirl.org.cn/moegirl/commons/d/d3/%E8%B5%A4%E6%9C%A8%E6%99%B4%E5%AD%90%E6%B9%98%E5%8C%9710.jpeg |
| `art/13222.webp` | 嘴平伊之助（鬼灭之刃） | c187987 | 1985×2665 | 328,484 | https://zh.moegirl.org.cn/%E5%98%B4%E5%B9%B3%E4%BC%8A%E4%B9%8B%E5%8A%A9 | https://storage.moegirl.org.cn/moegirl/commons/1/1b/Inosuke.jpg |
| `art/13223.webp` | 天羽美羽（魔女之刃） | c187984 | 3120×4500 | 172,708 | https://zh.moegirl.org.cn/%E5%A4%A9%E7%BE%BD%E7%BE%8E%E7%BE%BD | https://storage.moegirl.org.cn/moegirl/commons/2/24/Amaha_Miu3.jpg |
| `art/13224.webp` | 照井龙（风都侦探） | c187978 | 1912×1080 | 46,974 | https://zh.moegirl.org.cn/%E7%85%A7%E4%BA%95%E9%BE%99 | https://storage.moegirl.org.cn/moegirl/commons/4/4d/W_accel.png |

## 剔除（43 条，逐条原因）

- c188269 Hanni：图为拼贴插画「Hann」，与 TWICE Hanni 不符 → 错配拒
- c188267 Winter：图为 RWBY 的 Winter Schnee，非 aespa Winter → 错配拒
- c188206 孙睿：词条为「孙睿扬」，与本条「孙睿」非同一人 → 错配拒
- c188202 胡良伟：361×498 视频截图感且模糊 → 低清拒
- c188196 林簌：自拍照右下角带水印 → 带水印拒
- c188195 谷江山：人物海报带大字「谷江山」→ 带字拒
- c188171 巴辛姆·伊本·伊沙克：官方主视觉带「BASIM」文字与 logo → 带字拒
- c188170 刘禅：词条为「刘禅(原型)」，非王者荣耀角色立绘 → 错配拒
- c188168 灵吉菩萨：剧情 CG 带字幕台词 → 带字/截图拒
- c188160 清姬：词条为「清姬(神女控)」，角色不符 → 错配拒
- c188159 卫宫：词条为「卫宫邸」地图截图 → 错配拒
- c188158 伏特加：词条为「伏特加酒」瓶装照片 → 错配拒
- c188157 黄金船：赛马娘海报带大段宣传文字 → 带字拒
- c188154 桃井：词条为「桃井莓」，非蔚蓝档案桃井 → 错配拒
- c188153 阿露：纯色背景加日文歌词，无角色 → 错配拒
- c188152 白芷：白发形象与鸣潮白芷官方设定不符 → 错配拒
- c188148 瓦尔特：角色介绍卡带大段文字 → 带字拒
- c188145 莱欧斯利：官方角色卡带「WRIOTHESLEY / 莱欧斯利」与 logo → 带字拒
- c188096 夏江：带大字「夏江南」且为其他作品角色 → 错配/带字拒
- c188062 徐福贵：图为阴阳师角色，非《活着》徐福贵 → 错配拒
- c188037 爵士：动画教室场景截图，非变形金刚爵士 → 错配拒
- c188036 铁皮：图为葫芦娃角色金离瞳，非变形金刚铁皮 → 错配拒
- c188034 痞老板：动画截图 → 截图拒
- c188026 高杉晋助：银魂主视觉带 logo 与版权字样 → 带字拒
- c188025 桂小太郎：动画截图 → 截图拒
- c188021 赞因：角色设定正背双视图 → 多视角拒
- c188014 丘比：画风更像同人插画，非官方 → 疑似二创拒
- c188012 伊莎贝拉·约克：剧场版动画截图 → 截图拒
- c188000 叶修：游戏 SSR 卡面 UI 截图带文字与星级 → 截图拒
- c187998 花城：同人风格插画并带水印字样 → 二创拒
- c187995 蜘蛛格温：漫画封面带「SPIDER-GWEN」标题 → 带字拒
- c187994 声波：背景杂乱且尺寸偏小 451×558 → 低清拒
- c187993 红蜘蛛：卡牌框带「the final」等文字 → 带字拒
- c187983 天羽雅音：杂志扫描图带版权文字与水印 → 带字拒
- c187977 鸣海亚树子：综艺节目截图 → 截图拒
- c187976 左翔太郎：特摄宣传照带版权水印 → 带水印拒
- c187975 新垣绫濑：泳装插图，角色为未成年设定 → 不采用
- c187974 高坂京介：漫画分镜带对白气泡 → 带字拒
- c187973 高坂桐乃：书籍扫描页带印刷说明文字与页码 → 带字拒
- c187971 米夏·涅库罗：电视动画截图 → 截图拒
- c187969 艾露莎·舒卡勒托：DVD 封面带「FAIRY TAIL」标题与卷号 → 带字拒
- c187968 露西·哈特菲利亚：素材带姓名标签文字 → 带字拒
- c187967 纳兹·多拉格尼尔：动画截图右下带版权标记 → 截图拒
