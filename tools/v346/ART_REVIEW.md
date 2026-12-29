# v346 立绘补齐审核记录（非 AI、非二创，逐条目检 + 1:1 接触表目检）

- 输入：`work/v346/inventory_v346.json`（v346 新增 382 条，id c188702–c189083）。
- 采集：`python3 tools/artfill/collect_moe.py --limit 382 --pool all --threads 10 --tag v346 --id-from 188702 --inv work/v346/inventory_v346.json`，130 s。
- 结果：31 候选（`work/artfill/v346/cands.jsonl`）/ 351 自动拒收（`reject.jsonl`，多数为萌娘百科无词条、无主图、短边不足、pHash 重复等）。
- 人工终审：6 张 1:1 接触表 `work/artfill/v346/sheets/cmp_01..06.jpg` 逐张目检 → **入库 18 / 剔除 13**。

## 入库 18 张（art/13235–13252，共 867,512 B，原图未降质）

| art | 条目 id | 角色 | 作品 | 词条页面 | 原图文件名 | 尺寸 |
|---|---|---|---|---|---|---|
| 13235 | c188721 | 丰川祥子 | BanG Dream Ave Mujica | https://zh.moegirl.org.cn/丰川祥子 | Sakiko250426.png | 562×826 |
| 13236 | c188722 | 若叶睦 | BanG Dream Ave Mujica | https://zh.moegirl.org.cn/若叶睦 | Mutsumi250426.png | 562×1002 |
| 13237 | c188723 | 三角初华 | BanG Dream Ave Mujica | https://zh.moegirl.org.cn/三角初华 | (见 art_map.json imgurl) | 703×1002 |
| 13238 | c188724 | 八幡海铃 | BanG Dream Ave Mujica | https://zh.moegirl.org.cn/八幡海铃 | (见 art_map.json) | 492×899 |
| 13239 | c188725 | 祐天寺若麦 | BanG Dream Ave Mujica | https://zh.moegirl.org.cn/祐天寺若麦 | (见 art_map.json) | 506×871 |
| 13240 | c188728 | 本田未央 | 偶像大师 灰姑娘女孩 | https://zh.moegirl.org.cn/本田未央 | (见 art_map.json) | 640×800 |
| 13241 | c188731 | 春日未来 | 偶像大师 百万现场 | https://zh.moegirl.org.cn/春日未来 | (见 art_map.json) | 642×802 |
| 13242 | c188732 | 最上静香 | 偶像大师 百万现场 | https://zh.moegirl.org.cn/最上静香 | (见 art_map.json) | 642×802 |
| 13243 | c188733 | 伊吹翼 | 偶像大师 百万现场 | https://zh.moegirl.org.cn/伊吹翼 | (见 art_map.json) | 642×802 |
| 13244 | c188734 | 箱崎星梨花 | 偶像大师 百万现场 | https://zh.moegirl.org.cn/箱崎星梨花 | (见 art_map.json) | 642×802 |
| 13245 | c188735 | 上原步梦 | LoveLive! 虹咲 | https://zh.moegirl.org.cn/上原步梦 | (见 art_map.json) | 503×896 |
| 13246 | c188736 | 中须霞 | LoveLive! 虹咲 | https://zh.moegirl.org.cn/中须霞 | (见 art_map.json) | 532×946 |
| 13247 | c188740 | 高海千歌 | LoveLive! Sunshine | https://zh.moegirl.org.cn/高海千歌 | (见 art_map.json) | 570×800 |
| 13248 | c188743 | 津岛善子 | LoveLive! Sunshine | https://zh.moegirl.org.cn/津岛善子 | (见 art_map.json) | 570×800 |
| 13249 | c188750 | 城户真司 | 假面骑士 龙骑 | https://zh.moegirl.org.cn/城户真司 | (见 art_map.json) | 700×377 |
| 13250 | c188751 | 秋山莲 | 假面骑士 龙骑 | https://zh.moegirl.org.cn/秋山莲 | (见 art_map.json) | 1000×563 |
| 13251 | c188752 | 浅仓威 | 假面骑士 龙骑 | https://zh.moegirl.org.cn/浅仓威 | (见 art_map.json) | 1920×1080 |
| 13252 | c188754 | 雾岛美穗 | 假面骑士 龙骑 | https://zh.moegirl.org.cn/雾岛美穗 | (见 art_map.json) | 750×1000 |

> 全部精确标题匹配（title 与条目名一致），来源 URL / 原图地址 / 尺寸逐条记录在 `tools/v346/art_map.json`。

## 剔除 13 张及原因

| 条目 | 命中词条 | 原因 |
|---|---|---|
| c189024 科斯 | 科斯魔 | 错配（另一游戏角色） |
| c188930 不知火 | 不知火芙蕾雅 | 错配（VTuber） |
| c188920 爱布拉娜 | 死芒 | 错配（不同角色） |
| c188870 莉赛特 | 莉赛特·卡拉 | 错配（不同作品同名角色） |
| c188857 杜兰（达尔克） | 杜兰达尔 | 错配（武器） |
| c188856 卡娜 | 卡娜斯 | 错配（不同角色） |
| c188854 伊莎 | 伊莎蓓尔 | 错配 |
| c188846 橘咲 | 橘咲夜 | 错配 |
| c188833 赵杨仙 | 赵杨 | 错配 |
| c188755 圆大古 | 圆大梧 | 非精确匹配，实拍图身份不确定 |
| c188749 双涡轮 | 双涡轮 | 卡面插画带游戏特效/UI 元素，非纯立绘 |
| c188720 椎名立希 | 椎名立希 | 带招牌文字（Ri…）且画面有第二人 |
| c188705 谷 | 谷边由美 | 错配（真人演员） |

## 备注

- 余 364 条保持「暂无立绘 · 程序化档案卡」，如实计入待补资源。
- 未使用任何 AI 生成、同人、二创、玩家截图或 cos 素材。
