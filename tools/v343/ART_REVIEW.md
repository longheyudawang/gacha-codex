# v343 立绘补齐审核记录（24 候选 → 入库 6 / 剔除 18）

采集：`python3 tools/artfill/collect_moe.py --inv ../work/v343/inventory_v343.json --limit 318 --pool all --threads 10 --tag v343 --id-from 187646`
结果：318 条池子 → **24 候选 / 294 自动拒绝**（无词条或无主图）；候选读自 `cands.jsonl`，接触表 `work/artfill/v343/sheets/cmp_01..04.jpg` 逐条目检。

## 入库（6 条，均为萌娘百科公开词条主图，非 AI 非二创）

| art | 条目 | 编号 | 尺寸 | 字节 | 词条页 | 原图文件 |
|---|---|---|---|---|---|---|
| `art/13161.webp` | 六道骸（家庭教师HITMAN REBORN） | c187650 | 1380×2054 | 117,320 | https://zh.moegirl.org.cn/%E5%85%AD%E9%81%93%E9%AA%B8 | https://storage.moegirl.org.cn/moegirl/commons/5/55/Rokudou.Mukuro_Katekyo_Hitman_Reborn%21.png |
| `art/13162.webp` | 五代雄介（蒙面超人） | c187665 | 1000×1000 | 89,512 | https://zh.moegirl.org.cn/%E4%BA%94%E4%BB%A3%E9%9B%84%E4%BB%8B | https://storage.moegirl.org.cn/moegirl/commons/4/4a/%E4%BA%94%E4%BB%A3%E9%9B%84%E4%BB%8B2.jpg |
| `art/13163.webp` | 安杰洛·梭裴（机动战士高达UC） | c187698 | 1058×1324 | 152,520 | https://zh.moegirl.org.cn/%E5%AE%89%E6%9D%B0%E6%B4%9B%C2%B7%E6%A2%AD%E8%A3%B4 | https://storage.moegirl.org.cn/moegirl/commons/5/58/Angelo.JPG |
| `art/13164.webp` | 由井正雪（Fate/Samurai Remnant） | c187831 | 473×756 | 44,188 | https://zh.moegirl.org.cn/%E7%94%B1%E4%BA%95%E6%AD%A3%E9%9B%AA | https://storage.moegirl.org.cn/moegirl/commons/7/79/FateSR_characters_image_04_01.png |
| `art/13165.webp` | 多罗蒂娅·科耶特（Fate/Samurai Remnant） | c187833 | 472×828 | 48,320 | https://zh.moegirl.org.cn/%E5%A4%9A%E7%BD%97%E8%92%82%E5%A8%85%C2%B7%E7%A7%91%E8%80%B6%E7%89%B9 | https://storage.moegirl.org.cn/moegirl/commons/f/fb/FateSR_characters_image_06_01.png |
| `art/13166.webp` | 唐三（斗罗大陆：魂师对决） | c187854 | 1080×1715 | 68,872 | https://zh.moegirl.org.cn/%E5%94%90%E4%B8%89 | https://storage.moegirl.org.cn/moegirl/commons/b/b0/Tangsan.jpg |

## 剔除（18 条，逐条原因）

- c187857 朱竹清：画面右下带「斗罗大陆」游戏 logo → 带 logo 拒
- c187856 戴沐白：竖版宣传 banner，带大段文字与 logo → 带字拒
- c187855 小舞：画面带「斗罗大陆」logo → 带 logo 拒
- c187853 女帝：标题插画「女帝的日常」→ 非角色立绘拒
- c187845 斯莫克：图为蒙面忍者形象，与 GTA 圣安地列斯人物不符 → 错配拒
- c187843 门先生：图为另一作品角色（OCR 指向「伯特利·亚伯拉罕」）→ 错配拒
- c187827 田中摩美美：左下带手写签名水印 → 带水印拒
- c187808 拟人：图为草稿风多人场景 → 非立绘 / 错配拒
- c187807 新田：图为女性泳装角色，与真女神转生3「新田」不符 → 错配拒
- c187805 冰川：图为海边夜景插画，无角色主体 → 错配拒
- c187763 小暮：图为另一动画角色（OCR 指向「小暮奈奈子」）→ 错配拒
- c187751 乔布：图为带 Apple logo 与英文字样的二次创作感插画 → 错配 / 带字拒
- c187716 针目缝：420×570 仅 29KB → 低清拒
- c187704 条河麻耶：蓝发角色与条河麻耶不符 → 错配拒
- c187684 可蕾娜·库克米拉：310×482 仅 14KB 且带角色名字幕 → 低清带字拒
- c187673 夏提雅·布拉德弗伦：角色设定多视角拼图 + 日文台词 → 多视角 / 带字拒
- c187664 南光太郎：四张剧照拼图 → 拼图拒
- c187663 风见志郎：510×324 仅 11KB → 低清拒