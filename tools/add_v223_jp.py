#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v223 日本地域补强：+27 条日本条目（漫画5/动画3/电影3/电视剧2/游戏7/名人7），使日本占比 ≥ 1/4。"""
import json, os, re, hashlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INDEX = os.path.join(ROOT, "web", "index.html")
CAT_STYLE = {"manga": ("#c8553d", "◈"), "anime": ("#7a5ac9", "◆"), "film": ("#2f6fb0", "❖"),
             "tv": ("#3f8f7a", "✦"), "game": ("#d08a2c", "⚔"), "celebrity": ("#b8860b", "☆")}
STARS = {"mythic": 5, "legendary": 4, "epic": 3, "rare": 2, "common": 1}
BASE_STAT = {"mythic": 86, "legendary": 76, "epic": 64, "rare": 54}

ROWS = [
 ("manga","怪物","约翰·李贝特","天才少年","关键角色","没有名字的怪物","漫画《MONSTER 怪物》中的关键人物，自幼在精英家庭长大，外表温和礼貌，内心却埋藏着难以言说的空洞与阴影，是整场连环事件的核心谜团。","legendary"),
 ("manga","怪物","妮娜·福特纳","大学生","主要角色","追寻真相的妹妹","漫画《MONSTER 怪物》的女主角，天马贤三曾经救下的女孩，成年后性格沉稳独立，为了追寻童年的记忆与真相，踏上横跨欧洲的危险旅程。","legendary"),
 ("manga","进击的巨人","法尔科·格莱斯","战士候补生","主要角色","善良的战士候补生","漫画《进击的巨人》中的战士候补生，性格善良而敏感，梦想着拥有自己的未来，在残酷的战争与阵营对立中努力守护身边重要的人，终究没能逃脱被卷入战火的命运。","legendary"),
 ("manga","鬼灭之刃","蝴蝶忍","虫柱","主要角色","微笑的虫柱","漫画《鬼灭之刃》中的鬼杀队虫柱，外表温柔爱笑，内心却背负着姐姐被害的深重仇恨，擅长调配毒药并以轻盈的身法讨伐恶鬼，笑颜之下是难以释怀的哀伤。","legendary"),
 ("manga","工作细胞","白细胞","免疫细胞","主角","守护身体的免疫卫士","漫画《工作细胞》中的主要角色之一，负责抹除入侵体内的细菌与病毒，工作时冷静果断、战斗力极强，面对可爱的红细胞却常常显得不知所措。","legendary"),
 ("anime","恐怖残响","九重新","少年","主角","以爆炸改写命运的复仇者","动画《恐怖残响》的主角之一，少年时期被机构带走后与其他孩子逃离，与同伴回到东京制造连环爆炸事件，向掩盖真相的体系发起挑战，试图揭开被夺走的过去。","legendary"),
 ("anime","秀逗魔导师","高里·卡布列夫","剑士","主角","迷糊强大的剑士","动画《秀逗魔导师》的男主角，实力高强的流浪剑士，光之剑的持有者。他性格迟钝、方向感极差，却总在莉娜遇到危险时挺身而出，笨拙之下藏着坚定的骑士信念。","legendary"),
 ("anime","无人知晓","福岛明","长子","主角","独自照顾弟妹的哥哥","电影《无人知晓》中的长子，母亲不告而别后独自承担起照顾三个弟妹的责任，在东京的小公寓里隐藏着没有大人照看的生活，努力让日常看起来和寻常家庭一样。","legendary"),
 ("film","无人知晓","福岛京子","长妹","主要角色","沉默懂事的妹妹","电影《无人知晓》中的次女，温柔留意着家里的开销与弟妹的情绪，在母亲离开后努力维持日常，尽量不让哥哥操心，用与年龄不相称的懂事支撑着这个家。","legendary"),
 ("film","无人知晓","福岛茂","次子","主要角色","渴望出门玩耍的男孩","电影《无人知晓》中的幼子，被要求待在家里不能出门，只能趴在阳台听外面的声音，他的渴望让隐藏的生活更显残酷，也让观众看见被大人遗弃的童年。","legendary"),
 ("film","菊次郎的夏天","菊次郎","流浪大叔","主角","不靠谱却温柔的旅伴","电影《菊次郎的夏天》中的中年大叔，受妻子之托陪小男孩正男寻找母亲，一路上吊儿郎当、爱耍小聪明，却在旅途中显出笨拙的善意，成为男孩意外的依靠。","legendary"),
 ("tv","重启人生","近藤麻美","公务员","主角","一次次重来的普通女孩","电视剧《重启人生》的主角，因意外去世后被告知要积累功德才能投胎做人，于是带着前世记忆反复重启人生，在一次次重来中试图改变亲友的命运，也重新认识平凡的幸福。","legendary"),
 ("tv","重启人生","河口美奈子","好友","主要角色","同样重启的朋友","电视剧《重启人生》中近藤麻美的好友，与主角一同经历人生重启，在一次次选择中重新理解友情、家人与平凡生活的意义，爽朗随性的性格为故事带来许多温暖。","legendary"),
 ("game","异度神剑3","弥央","送行者","主角","与诺亚并肩的送行者","游戏《异度神剑3》的主角之一，与诺亚等人同属送别阵亡者的特工，性格坚毅而克制，在六国战争与生命轮回的真相中寻找出路，逐渐理解生命应有的重量。","legendary"),
 ("game","异度神剑3","泰恩","战术家","主要角色","冷静缜密的战术家","游戏《异度神剑3》的主要角色，擅长分析与制定战术，外表冷静克制，在旅途中逐渐学会信任同伴，直面自己过去的选择，是队伍里不可或缺的头脑担当。","legendary"),
 ("game","战场女武神","艾莉西亚·梅尔吉奥","义勇兵","主角","从面包师到小队核心","游戏《战场女武神》的主角，原本是加利亚公国的面包师，因战争加入义勇兵第7小队，以乐观与坚强带动同伴，并隐藏着瓦尔基亚人的血统，在战场上面临身份与信念的考验。","legendary"),
 ("game","战场女武神","维尔金·巩特尔","坦克兵","主要角色","热爱坦克的老兵","游戏《战场女武神》中的义勇兵第7小队成员，喜爱大型机械与坦克，性格豪爽莽撞，却是战场上值得信赖的伙伴，常以乐观的态度冲淡战争带来的压抑。","legendary"),
 ("game","幻想传说","克雷斯·阿尔贝因","剑士","主角","踏上时空之旅的少年剑士","游戏《幻想传说》的主角，故乡被袭后踏上复仇与守护之旅，与同伴穿越时空、对抗黑暗势力，是传说系列的经典剑士形象，坚毅可靠、重视同伴。","legendary"),
 ("game","幻想传说","敏特·亚德涅特","法术师","主角","温柔的治愈术士","游戏《幻想传说》的女主角，擅长治愈术的法术师，性格温柔坚强，在旅途中为自己未能救下家人而自责，也逐渐成长起来，以治愈之力默默守护整个队伍。","legendary"),
 ("game","去月球","里弗·温克尔","老人","主角","执着于去月球的老人","独立游戏《去月球》中的临终老人，记忆支离破碎，却一直念叨着要去月球；两名记忆修改师回溯他的一生，拼出那段被遗忘的约定，也让隐藏在记忆深处的遗憾重见天日。","legendary"),
 ("celebrity","日本名人","安藤樱","演员","日本","实力派女演员","日本实力派女演员，以自然而有爆发力的表演著称，代表作有《小偷家族》《百元之恋》《重启人生》等，多次获得日本电影学院奖等重要奖项，塑造了许多鲜活的女性形象。","legendary"),
 ("celebrity","日本名人","满岛光","演员 / 歌手","日本","演员与歌手","日本演员、歌手，曾以组合 Folder5 出道，后凭《爱的曝光》《四重奏》《初恋》等作品展现细腻而富有张力的表演，气质独特，旋律感与角色塑造都备受好评。","legendary"),
 ("celebrity","日本名人","中谷美纪","演员","日本","冷艳与演技兼具","日本女演员，以《电车男》《被嫌弃的松子的一生》《神探伽利略》等作品为人熟知，兼具冷艳气质与扎实演技，能把复杂而悲剧性的角色演绎得令人动容。","legendary"),
 ("celebrity","日本名人","滨崎步","歌手","日本","日本流行乐代表人物","日本流行女歌手，1990 年代末起以《Boys & Girls》《SEASONS》等单曲走红，是日本流行音乐与时尚文化的代表人物之一，其唱片销量与舞台风格影响了一代听众。","legendary"),
 ("celebrity","日本名人","市川昆","导演","日本","日本电影大师","日本电影导演，与黑泽明等人并称，代表作《细雪》《犬神家一族》《东京奥林匹克》，以精雕细琢的画面与独特的电影语言闻名，作品兼具古典雅致与实验精神。","legendary"),
 ("celebrity","日本名人","小林正树","导演","日本","人道主义导演","日本电影导演，代表作《人间的条件》六部曲、《切腹》《怪谈》，作品以人道主义关怀与冷峻的形式感著称，对战争与人性进行深刻反思，风格严谨而富有力量。","legendary"),
 ("celebrity","日本名人","今村昌平","导演","日本","两获金棕榈的导演","日本电影导演，曾凭《楢山节考》《鳗鱼》两次获得戛纳电影节金棕榈奖，作品关注底层人物的生存状态与日本社会民俗，以粗粝而诚恳的镜头记录人性的复杂。","legendary"),
]
WORKS = {
 "无人知晓": {"t":"日本电影 · 家庭现实","d":"是枝裕和执导的电影，改编自真实事件，讲述四个孩子被母亲遗弃后在东京公寓里独自求生的故事，以克制平静的镜头呈现残酷现实。","w":"没有人知道他们曾经存在过。","k":"是枝裕和 / 家庭 / 社会现实 / 儿童"},
 "菊次郎的夏天": {"t":"日本电影 · 公路温情","d":"北野武执导的公路电影，讲述游手好闲的中年大叔菊次郎陪小男孩正男踏上寻母之旅，在一连串荒诞又温柔的相遇中各自获得治愈。","w":"这个夏天，我们都是没长大的孩子。","k":"北野武 / 公路 / 温情 / 童年"},
 "重启人生": {"t":"日本电视剧 · 奇幻生活","d":"日本电视台出品的奇幻生活剧，主角近藤麻美意外去世后获得重启人生的机会，带着前世记忆一次次重活，重新审视友情与平凡日常的价值。","w":"如果能重来，你想改变什么？","k":"奇幻 / 穿越 / 友情 / 日常"},
}

def main():
    html = open(INDEX, encoding="utf-8").read()
    if "__V223_JP_NEW__" in html:
        print("[skip] 已含 __V223_JP_NEW__"); return 0
    m = re.search(r'(<script id="workInfo" type="application/json">)(.*?)(</script>)', html, re.S)
    wi = json.loads(m.group(2))
    for k,v in WORKS.items():
        if k not in wi:
            wi[k] = v
    new_wi = json.dumps(wi, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    html = html[:m.start(2)] + new_wi + html[m.end(2):]

    ids = [int(x) for x in re.findall(r'"id":\s*"c(\d+)"', html)]
    nxt = max(ids) + 1
    print("new ids c%d .. c%d" % (nxt, nxt + len(ROWS) - 1))
    all_items = []
    for cat, work, name, title, role, tagline, bio, rarity in ROWS:
        assert 60 <= len(bio) <= 120, (name, len(bio))
        assert work in wi, work
        color, icon = CAT_STYLE[cat]
        h = hashlib.md5(name.encode()).digest()
        base = BASE_STAT[rarity]
        stats = [max(42, min(99, base + (h[i] % 21) - 8)) for i in range(6)]
        all_items.append({
            "id": "c%d" % nxt, "name": name, "zh": name, "from": work, "fromZh": work,
            "rarity": rarity, "stars": STARS[rarity], "title": title, "role": role,
            "tagline": tagline, "bio": bio, "cls": "anime", "clsName": "动画 · 漫画",
            "channel": "动画 · 漫画", "color": color, "icon": icon,
            "img": "", "al": "%s,%s,%s,%s" % (name, work, title, role),
            "src": "暂无立绘 · 程序化档案卡（待补官方公开立绘）；文字资料由本项目按公开资料整理",
            "faction": work, "stats": stats, "cat": cat,
        })
        nxt += 1
    payload = json.dumps(all_items, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    anchor = "CONFIG.items = CONFIG.items.concat(__V223_NEW__).filter((it) => !__PRUNE_IDS__.has(it.id));"
    pos = html.find(anchor)
    if pos < 0:
        print("[fail] anchor missing"); return 1
    pos += len(anchor)
    block = (
        "\n/* v223-jp：日本地域补强 27 条（漫画5/动画3/电影3/电视剧2/游戏7/名人7），使日本占比 ≥ 1/4 */\n"
        "const __V223_JP_ITEMS__ = %s;\n"
        "const __V223_JP_NEW__ = [];\n"
        "(function () {\n"
        "  const t = (typeof __V223_NEW__ !== 'undefined' && __V223_NEW__[0]) || CONFIG.items.find((x) => x && x.id === 'c141135');\n"
        "  if (!t) return;\n"
        "  const proto = Object.getPrototypeOf(t);\n"
        "  const set = (o, k, v) => Object.defineProperty(o, k, { value: v, writable: true, configurable: true, enumerable: true });\n"
        "  for (const o of __V223_JP_ITEMS__) {\n"
        "    const it = Object.create(proto);\n"
        "    Object.assign(it, t);\n"
        "    set(it, 'id', o.id); set(it, 'cardKey', o.id); set(it, 'name', o.name); set(it, 'zh', o.zh);\n"
        "    set(it, 'from', o.from); set(it, 'work', o.fromZh); set(it, 'zhFrom', o.fromZh);\n"
        "    set(it, 'fav', 0); set(it, 'al', o.al); set(it, 'artUrl', ''); set(it, 'portrait', ''); set(it, 'img', ''); set(it, 'portraitFile', '');\n"
        "    set(it, 'rarity', o.rarity); set(it, 'stars', o.stars); set(it, 'base', ''); set(it, 'form', ''); set(it, 'kind', ''); set(it, 'grade', ''); set(it, '__formAlias', 1);\n"
        "    set(it, 'cls', o.cls); set(it, 'clsName', o.clsName); set(it, 'curated', true); set(it, 'cat', 'curated');\n"
        "    set(it, 'title', o.title); set(it, 'role', o.role); set(it, 'bio', o.bio); set(it, 'description', o.bio); set(it, 'quote', ''); set(it, 'tagline', o.tagline);\n"
        "    set(it, 'jp', ''); set(it, 'cv', ''); set(it, 'stand', '\\u2014'); set(it, 'page', '');\n"
        "    set(it, 'meme', ''); set(it, 'weight', 1); set(it, 'color', o.color); set(it, 'icon', o.icon);\n"
        "    set(it, 'nameSub', ''); set(it, 'zhSub', ''); set(it, 'faction', o.faction); set(it, 'stats', o.stats); set(it, 'skills', []);\n"
        "    set(it, 'source', Object.assign({}, t.source, { channel: o.channel, art: o.src, image: o.src,\n"
        "      rights: '\\u89d2\\u8272\\u4e0e\\u4f5c\\u54c1\\u7248\\u6743\\u5f52\\u539f\\u4f5c\\u8005\\u53ca\\u7248\\u6743\\u65b9\\u6240\\u6709\\uff1b\\u672c\\u6761\\u6682\\u65e0\\u7acb\\u7ed8\\uff0c\\u4f7f\\u7528\\u7a0b\\u5e8f\\u5316\\u661f\\u8f68\\u6863\\u6848\\u5361\\u5c55\\u793a\\u3002',\n"
        "      text: '\\u6761\\u76ee\\u4ecb\\u7ecd\\u4e3a\\u672c\\u9879\\u76ee\\u6309\\u516c\\u5f00\\u8d44\\u6599\\u6574\\u7406\\u6f14\\u7ece\\uff0c\\u975e\\u5b98\\u65b9\\u8bbe\\u5b9a\\u3002' }));\n"
        "    __V223_JP_NEW__.push(it);\n"
        "  }\n"
        "})();\n"
        "CONFIG.items = CONFIG.items.concat(__V223_JP_NEW__).filter((it) => !__PRUNE_IDS__.has(it.id));\n"
        "(function () {\n"
        "  try {\n"
        "    for (const it of __V223_JP_NEW__) {\n"
        "      const s = it && it.source;\n"
        "      if (!s) continue; s.form = ''; s.kind = ''; s.work = it.work || it.faction || '';\n"
        "    }\n"
        "  } catch (e) {}\n"
        "})();\n"
    ) % payload
    html = html[:pos] + block + html[pos:]
    open(INDEX, "w", encoding="utf-8").write(html)
    sha = hashlib.sha256(html.encode()).hexdigest()[:16]
    print("OK items=%d wiKeys=%d size=%d sha16=%s" % (len(all_items), len(wi), len(html.encode()), sha))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
