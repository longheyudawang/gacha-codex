# -*- coding: utf-8 -*-
"""v224 六品类扩充：汇总 _*.py -> items_*.json / works.json，过滤撞名与不合格项并自检"""
import json, os, importlib.util, sys
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
CATS = ["manga", "anime", "film", "tv", "game", "celebrity"]
names = set(json.load(open("/tmp/v224_names.json")))
froms = set(json.load(open("/tmp/v224_froms.json")))
wi = set(json.load(open("/tmp/v224_wi.json")))

EXT = {
 "牧村美树": "她的善良与结局，成为整部作品最令人心痛的注脚。",
 "胖师父": "他的贪吃与热心，让乌龙院的日常总是热闹非凡。",
 "陆林轩": "她的直爽与坚持，让乱世中的同伴情谊更显珍贵。",
 "闻人元姝": "她的沉睡牵动着火行兄长的心，也让五行众人踏上险途。",
 "艾勒": "他在合租屋中横冲直撞，是万圣街最活跃的开心果。",
 "阿极": "他总能在哥哥们手忙脚乱时，用冷静把局面拉回正轨。",
 "唐朝阳": "随着计划推进，他与老搭档之间的分歧也渐渐浮出水面。",
 "黄欢": "她的倔强与冲动，让一桩意外迅速演变成难以收拾的局面。",
 "正雅": "她的热情与奔走，让这个受伤的家庭感受到邻里之间的暖意。",
 "廉锡镇": "他表面的忠诚与暗中的交易，让整支行动小队陷入重重危机。",
 "速射炮": "他看似粗枝大叶，却总在关键时刻做出让人意外的选择。",
 "吴秀完": "他随口的调侃常点破搭档心事，是沉重案件里难得的轻松调剂。",
 "善华": "她几乎不说一句话，却在无声相处里慢慢找回被理解的温度。",
 "金乐": "他与同伴们在严酷训练中结下情谊，也坚定了最后的反抗之心。",
 "李科长": "他的态度转变并非偶然，而是看见了案件背后被忽略的疑点。",
 "仁祖": "他在主战与主和之间反复权衡，承受着王座难以言说的重量。",
 "金尚宪": "他以近乎固执的坚守维护礼法与气节，让主和派也心生敬意。",
 "绫濑佳乃": "她在感情中跌跌撞撞，却始终用坦率守护着姐妹间的情谊。",
 "哈洛朗": "他的提醒与随后的失踪，为雪山酒店蒙上一层更深的阴影。",
 "玛丽": "她与蒂姆在平凡的日子里相互扶持，把普通生活过得温暖有趣。",
 "蒂姆的父亲": "他用亲身经历告诉儿子，真正的幸福是与所爱之人认真度过每一天。",
 "剑齿虎": "他穷追不舍的猎杀，让罗根不得不直面那段被刻意遗忘的过去。",
 "顾剑": "他明知前路凶险，仍选择把守护小枫当作自己一生的使命。",
 "海太": "他在寄宿屋的日常里插科打诨，也认真面对自己的青春烦恼。",
 "金胤圣": "他温润的外表下藏着难以言说的心意，在宫廷风云中默默守护所爱。",
 "王银": "他对家人的重视与对王位的迟疑，让这个角色显得格外真实动人。",
 "都海秀": "她的证词与抉择，在真相浮出水面的过程中起到了关键作用。",
 "崔今英": "她的才华与嫉妒交织，让人既惋惜又难以真正憎恨这个角色。",
 "多田哲也": "他对礼的真心与体面退出，让这段三角关系多了几分温柔与遗憾。",
 "爱吃甜食的老人": "他对食物的讲究与挑剔，反倒让深夜食堂多了几分生活趣味。",
 "贝冢森尾": "她在职场中同样努力打拼，是悦子身边难得直率又可靠的朋友。",
 "濑名洋介": "他的理想与窘境让半泽看见企业家的另一面，也促成两人的合作。",
 "拉斯特·科尔": "他与马蒂跨越多年追查真相，在阴郁案件中展现出近乎偏执的坚持。",
 "古斯塔沃": "他不动声色的执行力，让巴勃罗的帝国在暴力中维持着恐怖秩序。",
 "佩吉·奥尔森": "她从秘书一步步成长为独当一面的文案，在职场中证明了自己的价值。",
 "厄利希·巴赫曼": "他在投资圈的张扬作风与犀利判断，为硅谷创业故事添了不少笑料。",
 "托尼·阿尔梅达": "他经验丰富、重情重义，是杰克在反恐局中最信赖的老搭档之一。",
 "弗兰克·加拉格": "他的油滑与偶尔流露的聪明，总让这个家庭在麻烦里越陷越深。",
 "菲奥娜·加拉格": "她在贫困与责任之间拼命挣扎，渴望有一天能真正为自己而活。",
 "早濑优香": "她在社团里操心账目与秩序，是伙伴们离不开的可靠存在。",
 "法师": "她以元素法术在怪群中打出成片伤害，是清图效率极高的远程角色。",
 "艾什": "她在攻防之间穿梭自如，以精准爆破为队伍撕开胜利的缺口。",
 "热切": "他的铝热炸药能切开加固墙面，是进攻战术中极具标志性的一环。",
 "电击": "她与搭档默契配合，利用无人机侦察与电击干扰打乱对手部署。",
 "野猪骑士": "他越过河道直扑防御塔的打法简单直接，是速攻卡组的经典核心。",
 "苔丝": "她在后方默默支援队友，以细心与体贴成为分析员信赖的伙伴。",
 "茉莉安": "她在战斗中冲锋在前，以果断利落的风格赢得队友的信任。",
 "薇儿丹蒂": "她温和而坚定，以自身力量对抗视骸，守护着脆弱的平衡。",
 "波塞冬": "她举止沉稳、富有威严，以海洋之力在战线上撑起可靠的防线。",
 "震离": "她出手如雷光般迅捷，凌厉连招让敌人几乎没有喘息的机会。",
 "墨丘利": "他为暖暖提供帮助，却似乎藏着更深的打算，是剧情的关键推手。",
 "文徵明": "他的书画造诣与文人风骨，为江南城镇的营造增添典雅气息。",
 "帕斯卡": "她以冷静理性的分析引导小队前进，是云端计划的重要研究者。",
 "克罗琦": "她以坚实防御保护队友，在危险的数据战斗中总是冲在最前面。",
 "苏尔": "她在队伍中承担冲锋陷阵的职责，作战风格果断而直接。",
 "井上尚弥": "他横跨多个级别夺得世界拳王头衔，被认为是日本拳击的代表人物。",
 "山中伸弥": "他因发现诱导多能干细胞技术获得诺贝尔生理学或医学奖，为再生医学带来突破。",
 "孙正义": "他以敏锐的投资眼光和敢于冒险的风格，成为全球科技投资领域的重要人物。",
 "金惠秀": "她可塑性强，能够驾驭多种角色，是韩国影视圈极具代表性的女演员。",
 "J.K.罗琳": "她的《哈利·波特》系列被译为多种语言并改编为电影，深受全球读者喜爱。",
 "斯蒂芬·金": "他擅长惊悚与悬疑题材，多部作品被改编为影视经典，影响深远。",
 "基利安·姆巴佩": "他速度极快、终结能力出色，曾率法国队夺得世界杯冠军，后加盟皇家马德里。",
 "埃隆·马斯克": "他推动电动汽车与商业航天发展，以大胆目标和高调风格在科技界备受关注。",
 "斯蒂芬·霍金": "他研究宇宙学与黑洞理论，以《时间简史》等科普作品影响全球读者。",
}

import importlib.util as _iu
_sp=_iu.spec_from_file_location("v224_ext", os.path.join(D,"_ext.py")); _sm=_iu.module_from_spec(_sp); _sp.loader.exec_module(_sm); EXT.update(_sm.EXT2)

DROP = {"车恩尚","金叹","崔英道","白承灿","卓艺珍","罗俊模","金洙元","吉罗琳","李英俊","金微笑","李成延","陈道俊","陈养喆","莫现民","白贤祐","尹恩成","解树"}

def load(cat):
    p = os.path.join(D, "_%s.py" % cat)
    spec = importlib.util.spec_from_file_location("m_%s" % cat, p)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m.WORKS, m.ITEMS

allworks, allitems, problems = {}, {}, []
skipped = Counter(); short = []; dupnames = []; dupbios = []
seen_names, seen_bios = {}, {}
RAR = {"mythic", "legendary", "epic"}
used_works = set()
for cat in CATS:
    W, I = load(cat)
    kept = []
    for row in I:
        row = list(row)
        work, name, title, role, tagline, bio, rarity = row
        if name in names or name in froms or name in DROP:
            skipped[cat] += 1; continue
        if work not in W:
            problems.append("作品无定义 %s (%s)" % (work, name)); continue
        if rarity not in RAR:
            problems.append("稀有度非法 %s %s" % (name, rarity)); continue
        bio = bio + EXT.get(name, "")
        row[5] = bio
        if not (60 <= len(bio) <= 120):
            short.append((cat, name, len(bio))); continue
        if name in seen_names:
            dupnames.append((name, seen_names[name], cat)); continue
        if bio in seen_bios:
            dupbios.append((name, seen_bios[bio])); continue
        seen_names[name] = cat; seen_bios[bio] = name
        kept.append(tuple(row)); used_works.add((cat, work))
    allitems[cat] = kept
for cat in CATS:
    W, I = load(cat)
    for k, v in W.items():
        if (cat, k) not in used_works: continue
        if k in allworks: problems.append("作品重复 %s" % k)
        for f in ("t", "r", "y", "d", "w", "k"):
            if not str(v.get(f, "")).strip(): problems.append("作品字段空 %s.%s" % (k, f))
        allworks[k] = v
    wk = len([1 for (c, w) in used_works if c == cat])
    print("%-9s 候选 %3d 条 -> 采用 %3d 条（撞名跳过 %d） 作品 %2d" % (cat, len(I), len(allitems[cat]), skipped[cat], wk))
if short: print("SHORT", len(short), short)
if dupnames: print("DUPNAME", dupnames[:20])
if dupbios: print("DUPBIO", dupbios[:10])
total = sum(len(v) for v in allitems.values())
new_works = [k for k in allworks if k not in wi and k not in froms]
new_wi = [k for k in allworks if k not in wi]
print("总采用", total, "作品表", len(allworks), "全新作品(不在wi也不在froms)", len(new_works), "写入workInfo", len(new_wi))
reg = Counter()
for cat, rows in allitems.items():
    W, _ = load(cat)
    for r in rows: reg[W[r[0]]["r"]] += 1
print("地域:", dict(reg))
rc = Counter()
for cat, rows in allitems.items():
    for r in rows: rc[r[6]] += 1
print("稀有度:", dict(rc))
if problems or short or dupnames or dupbios:
    print("PROBLEMS", len(problems), problems[:20]); sys.exit(1)
for cat in CATS:
    json.dump(allitems[cat], open(os.path.join(D, "items_%s.json" % cat), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(allworks, open(os.path.join(D, "works.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("OK -> items_*.json / works.json")