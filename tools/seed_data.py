# -*- coding: utf-8 -*-
"""Generates the initial data/ tree for the wordlist site.

Run:  python3 tools/seed_data.py
Edit the lists below (or just use the Word Studio in the browser) and re-run.
"""
import json, os

BASE = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data"))


def W(en, pos="", zh="", ex=""):
    return {"en": en, "pos": pos, "zh": zh, "ex": ex}


def group(gid, title, words):
    return {"id": gid, "title": title, "words": words}


def dump(path, obj):
    full = os.path.join(BASE, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
    n = sum(len(g["words"]) for g in obj.get("groups", []))
    print(f"  {path:<44} {len(obj.get('groups', [])):>2} groups, {n:>4} words")


# ---------------------------------------------------------------- Cambridge --

C_LEVELS = []

C_LEVELS.append(("starters", "Starters", "Pre A1 · Cambridge English Qualifications", [
    group("animals", "Animals", [
        W("cat", "n.", "猫"), W("dog", "n.", "狗"), W("bird", "n.", "鸟"), W("fish", "n.", "鱼"),
        W("horse", "n.", "马"), W("cow", "n.", "奶牛"), W("sheep", "n.", "绵羊"), W("goat", "n.", "山羊"),
        W("duck", "n.", "鸭子"), W("chicken", "n.", "鸡"), W("frog", "n.", "青蛙"),
        W("mouse", "n.", "老鼠"), W("elephant", "n.", "大象"), W("giraffe", "n.", "长颈鹿"),
        W("monkey", "n.", "猴子"), W("tiger", "n.", "老虎"), W("lion", "n.", "狮子"),
        W("bear", "n.", "熊"), W("rabbit", "n.", "兔子"), W("spider", "n.", "蜘蛛"),
        W("crocodile", "n.", "鳄鱼"), W("snake", "n.", "蛇"), W("hippo", "n.", "河马"),
        W("lizard", "n.", "蜥蜴"), W("panda", "n.", "熊猫"),
    ]),
    group("body", "Body & face", [
        W("arm", "n.", "手臂"), W("ear", "n.", "耳朵"), W("eye", "n.", "眼睛"), W("face", "n.", "脸"),
        W("foot", "n.", "脚"), W("hair", "n.", "头发"), W("hand", "n.", "手"), W("head", "n.", "头"),
        W("leg", "n.", "腿"), W("mouth", "n.", "嘴"), W("nose", "n.", "鼻子"), W("body", "n.", "身体"),
        W("finger", "n.", "手指"), W("tooth", "n.", "牙齿"),
    ]),
    group("clothes", "Clothes", [
        W("dress", "n.", "连衣裙"), W("hat", "n.", "帽子"), W("jacket", "n.", "夹克"),
        W("shirt", "n.", "衬衫"), W("shoe", "n.", "鞋"), W("skirt", "n.", "裙子"),
        W("sock", "n.", "袜子"), W("trousers", "n.", "长裤"), W("T-shirt", "n.", "T 恤"),
        W("shorts", "n.", "短裤"), W("glasses", "n.", "眼镜"),
    ]),
    group("colours", "Colours", [
        W("black", "adj.", "黑色的"), W("blue", "adj.", "蓝色的"), W("brown", "adj.", "棕色的"),
        W("green", "adj.", "绿色的"), W("grey", "adj.", "灰色的"), W("orange", "adj.", "橙色的"),
        W("pink", "adj.", "粉色的"), W("purple", "adj.", "紫色的"), W("red", "adj.", "红色的"),
        W("white", "adj.", "白色的"), W("yellow", "adj.", "黄色的"),
    ]),
    group("family", "Family & friends", [
        W("baby", "n.", "婴儿"), W("brother", "n.", "兄弟"), W("sister", "n.", "姐妹"),
        W("dad", "n.", "爸爸"), W("mum", "n.", "妈妈"), W("grandfather", "n.", "祖父"),
        W("grandmother", "n.", "祖母"), W("family", "n.", "家庭"), W("friend", "n.", "朋友"),
        W("cousin", "n.", "堂/表兄弟姐妹"), W("aunt", "n.", "姑/姨"), W("uncle", "n.", "叔/舅"),
    ]),
    group("food", "Food & drink", [
        W("apple", "n.", "苹果"), W("banana", "n.", "香蕉"), W("bread", "n.", "面包"),
        W("cake", "n.", "蛋糕"), W("carrot", "n.", "胡萝卜"), W("cheese", "n.", "奶酪"),
        W("chips", "n.", "薯条"), W("egg", "n.", "鸡蛋"), W("ice cream", "n.", "冰淇淋"),
        W("juice", "n.", "果汁"), W("milk", "n.", "牛奶"),
        W("potato", "n.", "土豆"), W("rice", "n.", "米饭"), W("tomato", "n.", "西红柿"),
        W("water", "n.", "水"), W("burger", "n.", "汉堡"), W("sandwich", "n.", "三明治"),
        W("sausage", "n.", "香肠"), W("lemon", "n.", "柠檬"), W("mango", "n.", "芒果"),
        W("onion", "n.", "洋葱"), W("pasta", "n.", "意大利面"),
    ]),
    group("home", "The home", [
        W("bath", "n.", "浴缸"), W("bed", "n.", "床"), W("bedroom", "n.", "卧室"),
        W("chair", "n.", "椅子"), W("door", "n.", "门"), W("house", "n.", "房子"),
        W("kitchen", "n.", "厨房"), W("lamp", "n.", "台灯"), W("living room", "n.", "客厅"),
        W("mirror", "n.", "镜子"), W("sofa", "n.", "沙发"), W("table", "n.", "桌子"),
        W("window", "n.", "窗户"), W("cupboard", "n.", "橱柜"), W("box", "n.", "盒子"),
        W("mat", "n.", "垫子"),
    ]),
    group("places", "Places & directions", [
        W("park", "n.", "公园"), W("shop", "n.", "商店"), W("street", "n.", "街道"),
        W("beach", "n.", "海滩"), W("zoo", "n.", "动物园"), W("school", "n.", "学校"),
        W("garden", "n.", "花园"), W("hospital", "n.", "医院"), W("café", "n.", "咖啡馆"),
        W("library", "n.", "图书馆"), W("supermarket", "n.", "超市"), W("cinema", "n.", "电影院"),
        W("museum", "n.", "博物馆"),
    ]),
    group("school", "School", [
        W("book", "n.", "书"), W("classroom", "n.", "教室"), W("crayon", "n.", "蜡笔"),
        W("desk", "n.", "课桌"), W("eraser", "n.", "橡皮"), W("pen", "n.", "钢笔"),
        W("pencil", "n.", "铅笔"), W("pupil", "n.", "小学生"), W("teacher", "n.", "老师"),
        W("bag", "n.", "书包"), W("ruler", "n.", "尺子"), W("pencil case", "n.", "铅笔盒"),
        W("board", "n.", "黑板"), W("computer", "n.", "电脑"),
    ]),
    group("leisure", "Sports & leisure", [
        W("ball", "n.", "球"), W("bike", "n.", "自行车"), W("football", "n.", "足球"),
        W("game", "n.", "游戏"), W("kite", "n.", "风筝"), W("doll", "n.", "娃娃"),
        W("painting", "n.", "画"), W("photo", "n.", "照片"), W("radio", "n.", "收音机"),
        W("television", "n.", "电视"), W("camera", "n.", "相机"), W("guitar", "n.", "吉他"),
        W("piano", "n.", "钢琴"), W("toy", "n.", "玩具"), W("teddy bear", "n.", "泰迪熊"),
        W("train", "n.", "火车"),
    ]),
    group("time", "Time", [
        W("afternoon", "n.", "下午"), W("morning", "n.", "上午"), W("day", "n.", "天"),
        W("week", "n.", "星期"), W("year", "n.", "年"), W("birthday", "n.", "生日"),
        W("holiday", "n.", "假期"), W("today", "adv.", "今天"), W("night", "n.", "夜晚"),
        W("clock", "n.", "钟"),
    ]),
    group("transport", "Transport", [
        W("bus", "n.", "公共汽车"), W("car", "n.", "小汽车"), W("boat", "n.", "小船"),
        W("plane", "n.", "飞机"), W("lorry", "n.", "卡车"), W("helicopter", "n.", "直升机"),
        W("motorbike", "n.", "摩托车"),
    ]),
    group("work", "Work", [
        W("doctor", "n.", "医生"), W("dentist", "n.", "牙医"), W("farmer", "n.", "农夫"),
        W("nurse", "n.", "护士"), W("police officer", "n.", "警察"), W("cook", "n.", "厨师"),
        W("driver", "n.", "司机"),
    ]),
    group("world", "The world around us", [
        W("tree", "n.", "树"), W("flower", "n.", "花"), W("sun", "n.", "太阳"),
        W("moon", "n.", "月亮"), W("star", "n.", "星星"), W("sea", "n.", "海"),
        W("river", "n.", "河"), W("rain", "n.", "雨"), W("snow", "n.", "雪"),
        W("grass", "n.", "草"), W("sand", "n.", "沙子"), W("cloud", "n.", "云"),
        W("sky", "n.", "天空"),
    ]),
    group("verbs", "Verbs", [
        W("come", "v.", "来"), W("eat", "v.", "吃"), W("go", "v.", "去"), W("have", "v.", "有"),
        W("like", "v.", "喜欢"), W("live", "v.", "住"), W("look", "v.", "看"), W("play", "v.", "玩"),
        W("read", "v.", "读"), W("run", "v.", "跑"), W("sit", "v.", "坐"), W("sleep", "v.", "睡觉"),
        W("swim", "v.", "游泳"), W("walk", "v.", "走"), W("write", "v.", "写"), W("drink", "v.", "喝"),
        W("jump", "v.", "跳"), W("sing", "v.", "唱歌"), W("draw", "v.", "画画"), W("count", "v.", "数"),
        W("open", "v.", "打开"), W("close", "v.", "关上"), W("put", "v.", "放"), W("ride", "v.", "骑"),
        W("talk", "v.", "说话"), W("watch", "v.", "观看"), W("wear", "v.", "穿"),
    ]),
    group("adjectives", "Adjectives", [
        W("big", "adj.", "大的"), W("small", "adj.", "小的"), W("long", "adj.", "长的"),
        W("short", "adj.", "短的"), W("happy", "adj.", "高兴的"), W("sad", "adj.", "伤心的"),
        W("hot", "adj.", "热的"), W("cold", "adj.", "冷的"), W("new", "adj.", "新的"),
        W("old", "adj.", "旧的"), W("good", "adj.", "好的"), W("bad", "adj.", "坏的"),
        W("fast", "adj.", "快的"), W("slow", "adj.", "慢的"), W("clean", "adj.", "干净的"),
        W("dirty", "adj.", "脏的"), W("beautiful", "adj.", "美丽的"), W("young", "adj.", "年轻的"),
    ]),
]))

C_LEVELS.append(("movers", "Movers", "A1 · Cambridge English Qualifications", [
    group("animals", "Animals", [
        W("dolphin", "n.", "海豚"), W("whale", "n.", "鲸鱼"), W("shark", "n.", "鲨鱼"),
        W("parrot", "n.", "鹦鹉"), W("puppy", "n.", "小狗"), W("kitten", "n.", "小猫"),
        W("penguin", "n.", "企鹅"), W("kangaroo", "n.", "袋鼠"), W("butterfly", "n.", "蝴蝶"),
        W("bat", "n.", "蝙蝠"), W("insect", "n.", "昆虫"), W("farm animal", "n.", "农场动物"),
    ]),
    group("body", "Body & face", [
        W("neck", "n.", "脖子"), W("shoulder", "n.", "肩膀"), W("knee", "n.", "膝盖"),
        W("stomach", "n.", "胃"), W("back", "n.", "背部"), W("beard", "n.", "胡须"),
        W("moustache", "n.", "小胡子"),
    ]),
    group("clothes", "Clothes", [
        W("coat", "n.", "外套"), W("glove", "n.", "手套"), W("scarf", "n.", "围巾"),
        W("sweater", "n.", "毛衣"), W("uniform", "n.", "制服"), W("pocket", "n.", "口袋"),
        W("boots", "n.", "靴子"),
    ]),
    group("food", "Food & drink", [
        W("biscuit", "n.", "饼干"), W("pancake", "n.", "煎饼"), W("salad", "n.", "沙拉"),
        W("soup", "n.", "汤"), W("sugar", "n.", "糖"), W("salt", "n.", "盐"),
        W("pepper", "n.", "胡椒"), W("butter", "n.", "黄油"), W("jam", "n.", "果酱"),
        W("flour", "n.", "面粉"), W("coconut", "n.", "椰子"), W("snack", "n.", "零食"),
    ]),
    group("home", "The home", [
        W("balcony", "n.", "阳台"), W("bathroom", "n.", "浴室"), W("ceiling", "n.", "天花板"),
        W("floor", "n.", "地板"), W("fridge", "n.", "冰箱"), W("garage", "n.", "车库"),
        W("stairs", "n.", "楼梯"), W("wall", "n.", "墙"), W("blanket", "n.", "毯子"),
        W("pillow", "n.", "枕头"), W("towel", "n.", "毛巾"), W("soap", "n.", "肥皂"),
    ]),
    group("school", "School", [
        W("lesson", "n.", "课"), W("test", "n.", "测验"), W("exam", "n.", "考试"),
        W("homework", "n.", "作业"), W("project", "n.", "项目"), W("break", "n.", "课间休息"),
        W("dictionary", "n.", "字典"), W("glue", "n.", "胶水"), W("scissors", "n.", "剪刀"),
        W("maths", "n.", "数学"), W("English", "n.", "英语"), W("science", "n.", "科学"),
    ]),
    group("places", "Places", [
        W("airport", "n.", "机场"), W("bridge", "n.", "桥"), W("castle", "n.", "城堡"),
        W("factory", "n.", "工厂"), W("farm", "n.", "农场"), W("market", "n.", "市场"),
        W("mountain", "n.", "山"), W("island", "n.", "岛"), W("station", "n.", "车站"),
        W("village", "n.", "村庄"), W("city", "n.", "城市"), W("town", "n.", "城镇"),
    ]),
    group("leisure", "Sports & leisure", [
        W("basketball", "n.", "篮球"), W("tennis", "n.", "网球"), W("swimming", "n.", "游泳"),
        W("cycling", "n.", "骑自行车"), W("chess", "n.", "国际象棋"), W("comic", "n.", "漫画"),
        W("magazine", "n.", "杂志"), W("newspaper", "n.", "报纸"), W("video game", "n.", "电子游戏"),
        W("club", "n.", "俱乐部"), W("party", "n.", "聚会"), W("competition", "n.", "比赛"),
        W("prize", "n.", "奖品"),
    ]),
    group("time", "Time & frequency", [
        W("hour", "n.", "小时"), W("minute", "n.", "分钟"), W("month", "n.", "月份"),
        W("weekend", "n.", "周末"), W("yesterday", "adv.", "昨天"), W("tomorrow", "adv.", "明天"),
        W("always", "adv.", "总是"), W("never", "adv.", "从不"), W("sometimes", "adv.", "有时"),
        W("usually", "adv.", "通常"),
    ]),
    group("verbs", "Verbs", [
        W("arrive", "v.", "到达"), W("buy", "v.", "买"), W("catch", "v.", "抓住"),
        W("choose", "v.", "选择"), W("climb", "v.", "爬"), W("cook", "v.", "烹饪"),
        W("cry", "v.", "哭"), W("dance", "v.", "跳舞"), W("decide", "v.", "决定"),
        W("drive", "v.", "驾驶"), W("explain", "v.", "解释"), W("feel", "v.", "感觉"),
        W("find", "v.", "找到"), W("finish", "v.", "完成"), W("forget", "v.", "忘记"),
        W("give", "v.", "给"), W("happen", "v.", "发生"), W("hear", "v.", "听见"),
        W("help", "v.", "帮助"), W("hide", "v.", "躲藏"), W("hold", "v.", "拿着"),
        W("invite", "v.", "邀请"), W("know", "v.", "知道"), W("learn", "v.", "学习"),
        W("leave", "v.", "离开"), W("listen", "v.", "听"), W("lose", "v.", "丢失"),
        W("meet", "v.", "遇见"), W("need", "v.", "需要"), W("pay", "v.", "付款"),
        W("remember", "v.", "记得"), W("send", "v.", "寄"), W("show", "v.", "展示"),
        W("speak", "v.", "说话"), W("spend", "v.", "花费"), W("start", "v.", "开始"),
        W("stay", "v.", "停留"), W("take", "v.", "拿"), W("tell", "v.", "告诉"),
        W("think", "v.", "思考"), W("travel", "v.", "旅行"), W("try", "v.", "尝试"),
        W("understand", "v.", "理解"), W("visit", "v.", "拜访"), W("wait", "v.", "等待"),
        W("wake up", "v.", "醒来"), W("wash", "v.", "洗"), W("win", "v.", "赢"),
    ]),
    group("adjectives", "Adjectives", [
        W("angry", "adj.", "生气的"), W("afraid", "adj.", "害怕的"), W("busy", "adj.", "忙的"),
        W("careful", "adj.", "小心的"), W("cheap", "adj.", "便宜的"), W("expensive", "adj.", "贵的"),
        W("difficult", "adj.", "难的"), W("easy", "adj.", "容易的"), W("exciting", "adj.", "令人兴奋的"),
        W("famous", "adj.", "著名的"), W("funny", "adj.", "有趣的"), W("hungry", "adj.", "饿的"),
        W("thirsty", "adj.", "渴的"), W("interesting", "adj.", "有趣的"), W("kind", "adj.", "善良的"),
        W("lazy", "adj.", "懒的"), W("lucky", "adj.", "幸运的"), W("noisy", "adj.", "吵闹的"),
        W("quiet", "adj.", "安静的"), W("strong", "adj.", "强壮的"), W("tired", "adj.", "疲倦的"),
        W("wonderful", "adj.", "极好的"),
    ]),
]))

C_LEVELS.append(("flyers", "Flyers", "A2 · Cambridge English Qualifications", [
    group("animals", "Animals", [
        W("dinosaur", "n.", "恐龙"), W("eagle", "n.", "鹰"), W("owl", "n.", "猫头鹰"),
        W("squirrel", "n.", "松鼠"), W("camel", "n.", "骆驼"), W("octopus", "n.", "章鱼"),
        W("jellyfish", "n.", "水母"), W("wing", "n.", "翅膀"), W("feather", "n.", "羽毛"),
    ]),
    group("body", "Body & health", [
        W("elbow", "n.", "肘"), W("wrist", "n.", "手腕"), W("ankle", "n.", "脚踝"),
        W("chest", "n.", "胸部"), W("skin", "n.", "皮肤"), W("bone", "n.", "骨头"),
        W("blood", "n.", "血"), W("brain", "n.", "大脑"),
    ]),
    group("clothes", "Clothes & accessories", [
        W("belt", "n.", "腰带"), W("bracelet", "n.", "手链"), W("necklace", "n.", "项链"),
        W("ring", "n.", "戒指"), W("costume", "n.", "服装"), W("pyjamas", "n.", "睡衣"),
        W("sandals", "n.", "凉鞋"), W("umbrella", "n.", "雨伞"),
    ]),
    group("food", "Food & drink", [
        W("bean", "n.", "豆"), W("cereal", "n.", "麦片"), W("chopsticks", "n.", "筷子"),
        W("fork", "n.", "叉子"), W("knife", "n.", "刀"), W("spoon", "n.", "勺子"),
        W("plate", "n.", "盘子"), W("bowl", "n.", "碗"), W("cup", "n.", "杯子"),
        W("bottle", "n.", "瓶子"), W("dessert", "n.", "甜点"), W("honey", "n.", "蜂蜜"),
        W("olive", "n.", "橄榄"), W("pizza", "n.", "披萨"), W("seafood", "n.", "海鲜"),
        W("vegetable", "n.", "蔬菜"),
    ]),
    group("home", "The home", [
        W("air conditioner", "n.", "空调"), W("curtain", "n.", "窗帘"), W("cushion", "n.", "靠垫"),
        W("drawer", "n.", "抽屉"), W("gate", "n.", "大门"), W("key", "n.", "钥匙"),
        W("roof", "n.", "屋顶"), W("shelf", "n.", "架子"), W("sink", "n.", "水槽"),
        W("tap", "n.", "水龙头"), W("toilet", "n.", "厕所"),
    ]),
    group("places", "Places & the world", [
        W("harbour", "n.", "港口"), W("hotel", "n.", "酒店"), W("stadium", "n.", "体育场"),
        W("theatre", "n.", "剧院"), W("university", "n.", "大学"), W("tower", "n.", "塔"),
        W("waterfall", "n.", "瀑布"), W("desert", "n.", "沙漠"), W("forest", "n.", "森林"),
        W("lake", "n.", "湖"), W("ocean", "n.", "海洋"), W("planet", "n.", "行星"),
        W("space", "n.", "太空"),
    ]),
    group("school", "School subjects", [
        W("biology", "n.", "生物"), W("geography", "n.", "地理"), W("history", "n.", "历史"),
        W("chemistry", "n.", "化学"), W("physics", "n.", "物理"), W("literature", "n.", "文学"),
        W("subject", "n.", "科目"), W("term", "n.", "学期"), W("timetable", "n.", "课程表"),
    ]),
    group("work", "Work & jobs", [
        W("artist", "n.", "艺术家"), W("engineer", "n.", "工程师"), W("journalist", "n.", "记者"),
        W("lawyer", "n.", "律师"), W("manager", "n.", "经理"), W("mechanic", "n.", "机械师"),
        W("musician", "n.", "音乐家"), W("pilot", "n.", "飞行员"), W("scientist", "n.", "科学家"),
        W("soldier", "n.", "士兵"), W("writer", "n.", "作家"),
    ]),
    group("verbs", "Verbs", [
        W("accept", "v.", "接受"), W("agree", "v.", "同意"), W("allow", "v.", "允许"),
        W("believe", "v.", "相信"), W("borrow", "v.", "借入"), W("break", "v.", "打破"),
        W("build", "v.", "建造"), W("carry", "v.", "携带"), W("celebrate", "v.", "庆祝"),
        W("change", "v.", "改变"), W("check", "v.", "检查"), W("collect", "v.", "收集"),
        W("compare", "v.", "比较"), W("continue", "v.", "继续"), W("cover", "v.", "覆盖"),
        W("cross", "v.", "穿过"), W("describe", "v.", "描述"), W("discover", "v.", "发现"),
        W("dream", "v.", "做梦"), W("enter", "v.", "进入"), W("exercise", "v.", "锻炼"),
        W("explore", "v.", "探索"), W("follow", "v.", "跟随"), W("hope", "v.", "希望"),
        W("hurry", "v.", "匆忙"), W("improve", "v.", "提高"), W("invent", "v.", "发明"),
        W("join", "v.", "加入"), W("laugh", "v.", "笑"), W("lift", "v.", "举起"),
        W("move", "v.", "移动"), W("notice", "v.", "注意到"), W("offer", "v.", "提供"),
        W("practise", "v.", "练习"), W("prepare", "v.", "准备"), W("promise", "v.", "承诺"),
        W("protect", "v.", "保护"), W("pull", "v.", "拉"), W("push", "v.", "推"),
        W("receive", "v.", "收到"), W("repair", "v.", "修理"), W("return", "v.", "返回"),
        W("save", "v.", "拯救"), W("score", "v.", "得分"), W("sell", "v.", "卖"),
        W("share", "v.", "分享"), W("shout", "v.", "喊"), W("solve", "v.", "解决"),
        W("surprise", "v.", "使惊讶"), W("throw", "v.", "扔"), W("touch", "v.", "触摸"),
        W("worry", "v.", "担心"),
    ]),
    group("adjectives", "Adjectives", [
        W("ancient", "adj.", "古老的"), W("brave", "adj.", "勇敢的"), W("bright", "adj.", "明亮的"),
        W("comfortable", "adj.", "舒适的"), W("dangerous", "adj.", "危险的"),
        W("delicious", "adj.", "美味的"), W("different", "adj.", "不同的"), W("empty", "adj.", "空的"),
        W("full", "adj.", "满的"), W("favourite", "adj.", "最喜爱的"), W("foreign", "adj.", "外国的"),
        W("friendly", "adj.", "友好的"), W("heavy", "adj.", "重的"), W("light", "adj.", "轻的"),
        W("modern", "adj.", "现代的"), W("narrow", "adj.", "窄的"), W("polite", "adj.", "礼貌的"),
        W("popular", "adj.", "流行的"), W("possible", "adj.", "可能的"), W("proud", "adj.", "自豪的"),
        W("serious", "adj.", "严肃的"), W("sharp", "adj.", "锋利的"), W("special", "adj.", "特别的"),
        W("strange", "adj.", "奇怪的"), W("terrible", "adj.", "可怕的"), W("thick", "adj.", "厚的"),
        W("thin", "adj.", "薄的"), W("unusual", "adj.", "不寻常的"), W("useful", "adj.", "有用的"),
        W("wide", "adj.", "宽的"),
    ]),
]))

C_LEVELS.append(("ket", "KET", "A2 Key · topic vocabulary (starter set)", [
    group("travel", "Travel & transport", [
        W("advertisement", "n.", "广告"), W("appointment", "n.", "预约"), W("baggage", "n.", "行李"),
        W("booking", "n.", "预订"), W("brochure", "n.", "小册子"), W("check-in", "n.", "办理登机"),
        W("delay", "n./v.", "延误"), W("departure", "n.", "出发"), W("destination", "n.", "目的地"),
        W("flight", "n.", "航班"), W("guidebook", "n.", "旅游指南"), W("journey", "n.", "旅程"),
        W("luggage", "n.", "行李"), W("passport", "n.", "护照"), W("platform", "n.", "站台"),
        W("souvenir", "n.", "纪念品"), W("suitcase", "n.", "手提箱"), W("trip", "n.", "旅行"),
    ]),
    group("shopping", "Shopping & money", [
        W("cash", "n.", "现金"), W("cash machine", "n.", "取款机"), W("customer", "n.", "顾客"),
        W("department store", "n.", "百货商店"), W("discount", "n.", "折扣"), W("hire", "v.", "租用"),
        W("receipt", "n.", "收据"), W("refund", "n.", "退款"), W("shop assistant", "n.", "店员"),
        W("wallet", "n.", "钱包"),
    ]),
    group("services", "Services & places", [
        W("chemist", "n.", "药店"), W("entrance", "n.", "入口"), W("exit", "n.", "出口"),
        W("exhibition", "n.", "展览"), W("hairdresser", "n.", "理发师"), W("prescription", "n.", "处方"),
        W("reservation", "n.", "预订"), W("bookshop", "n.", "书店"),
    ]),
    group("work", "Work & study", [
        W("colleague", "n.", "同事"), W("boss", "n.", "老板"), W("training", "n.", "培训"),
        W("experience", "n.", "经验"), W("instruction", "n.", "说明"), W("equipment", "n.", "设备"),
    ]),
    group("everyday", "Everyday life", [
        W("arrangement", "n.", "安排"), W("available", "adj.", "可用的"), W("cancel", "v.", "取消"),
        W("complain", "v.", "抱怨"), W("contact", "v.", "联系"), W("crowded", "adj.", "拥挤的"),
        W("furniture", "n.", "家具"), W("guest", "n.", "客人"), W("insurance", "n.", "保险"),
        W("message", "n.", "信息"), W("pollution", "n.", "污染"), W("recommend", "v.", "推荐"),
        W("traffic", "n.", "交通"), W("weather forecast", "n.", "天气预报"),
    ]),
]))

C_LEVELS.append(("pet", "PET", "B1 Preliminary · topic vocabulary (starter set)", [
    group("personal", "Personal & social", [
        W("achievement", "n.", "成就"), W("advice", "n.", "建议"), W("ambition", "n.", "抱负"),
        W("attitude", "n.", "态度"), W("ceremony", "n.", "仪式"), W("charity", "n.", "慈善"),
        W("community", "n.", "社区"), W("confident", "adj.", "自信的"), W("culture", "n.", "文化"),
        W("embarrassed", "adj.", "尴尬的"), W("generation", "n.", "一代人"), W("habit", "n.", "习惯"),
        W("honest", "adj.", "诚实的"), W("independent", "adj.", "独立的"), W("jealous", "adj.", "嫉妒的"),
        W("patience", "n.", "耐心"), W("personality", "n.", "个性"), W("reliable", "adj.", "可靠的"),
        W("sensitive", "adj.", "敏感的"), W("volunteer", "n.", "志愿者"),
    ]),
    group("study", "Study & work", [
        W("apply", "v.", "申请"), W("attend", "v.", "参加"), W("benefit", "n.", "好处"),
        W("challenge", "n.", "挑战"), W("effort", "n.", "努力"), W("knowledge", "n.", "知识"),
        W("manage", "v.", "设法"), W("opportunity", "n.", "机会"), W("progress", "n.", "进步"),
        W("qualify", "v.", "取得资格"), W("schedule", "n.", "日程"), W("successful", "adj.", "成功的"),
    ]),
    group("society", "Environment & society", [
        W("accommodation", "n.", "住宿"), W("climate", "n.", "气候"), W("convenient", "adj.", "方便的"),
        W("develop", "v.", "发展"), W("encourage", "v.", "鼓励"), W("environment", "n.", "环境"),
        W("influence", "n./v.", "影响"), W("population", "n.", "人口"), W("pressure", "n.", "压力"),
        W("prevent", "v.", "阻止"), W("provide", "v.", "提供"), W("reduce", "v.", "减少"),
        W("situation", "n.", "情况"), W("solution", "n.", "解决办法"), W("tradition", "n.", "传统"),
    ]),
    group("verbs", "Useful verbs", [
        W("afford", "v.", "负担得起"), W("appreciate", "v.", "感激"), W("avoid", "v.", "避免"),
        W("consider", "v.", "考虑"), W("expect", "v.", "期望"), W("imagine", "v.", "想象"),
        W("impress", "v.", "使印象深刻"), W("organize", "v.", "组织"), W("refuse", "v.", "拒绝"),
        W("regret", "v.", "后悔"), W("remind", "v.", "提醒"), W("suggest", "v.", "建议"),
        W("survive", "v.", "生存"), W("translate", "v.", "翻译"), W("warn", "v.", "警告"),
    ]),
]))

C_LEVELS.append(("fce", "FCE", "B2 First · academic vocabulary (starter set)", [
    group("verbs", "Academic verbs", [
        W("acknowledge", "v.", "承认"), W("anticipate", "v.", "预料"), W("assess", "v.", "评估"),
        W("assume", "v.", "假定"), W("boost", "v.", "促进"), W("clarify", "v.", "澄清"),
        W("compensate", "v.", "补偿"), W("confront", "v.", "面对"), W("convince", "v.", "说服"),
        W("devise", "v.", "设计"), W("diminish", "v.", "减少"), W("distinguish", "v.", "区分"),
        W("eliminate", "v.", "消除"), W("enhance", "v.", "提高"), W("establish", "v.", "建立"),
        W("evaluate", "v.", "评估"), W("exaggerate", "v.", "夸大"), W("facilitate", "v.", "促进"),
        W("implement", "v.", "实施"), W("justify", "v.", "证明正当"), W("maintain", "v.", "维持"),
        W("mitigate", "v.", "减轻"), W("obtain", "v.", "获得"), W("perceive", "v.", "察觉"),
        W("persist", "v.", "坚持"), W("pursue", "v.", "追求"), W("reinforce", "v.", "加强"),
        W("reveal", "v.", "揭示"), W("sustain", "v.", "维持"), W("undermine", "v.", "削弱"),
        W("verify", "v.", "核实"),
    ]),
    group("adjectives", "Academic adjectives", [
        W("adequate", "adj.", "足够的"), W("ambiguous", "adj.", "模糊的"), W("apparent", "adj.", "明显的"),
        W("authentic", "adj.", "真实的"), W("beneficial", "adj.", "有益的"), W("coherent", "adj.", "连贯的"),
        W("comprehensive", "adj.", "全面的"), W("considerable", "adj.", "相当大的"),
        W("consistent", "adj.", "一致的"), W("controversial", "adj.", "有争议的"),
        W("crucial", "adj.", "关键的"), W("diverse", "adj.", "多样的"), W("evident", "adj.", "明显的"),
        W("fundamental", "adj.", "根本的"), W("inevitable", "adj.", "不可避免的"),
        W("innovative", "adj.", "创新的"), W("legitimate", "adj.", "合法的"), W("optimistic", "adj.", "乐观的"),
        W("precise", "adj.", "精确的"), W("profound", "adj.", "深刻的"), W("prominent", "adj.", "突出的"),
        W("reluctant", "adj.", "不情愿的"), W("rigid", "adj.", "僵硬的"), W("significant", "adj.", "重要的"),
        W("sophisticated", "adj.", "复杂的"), W("substantial", "adj.", "大量的"), W("vague", "adj.", "模糊的"),
        W("vulnerable", "adj.", "脆弱的"),
    ]),
    group("nouns", "Academic nouns", [
        W("consensus", "n.", "共识"), W("compromise", "n.", "妥协"), W("hypothesis", "n.", "假设"),
        W("incentive", "n.", "激励"), W("infrastructure", "n.", "基础设施"), W("notion", "n.", "概念"),
        W("phenomenon", "n.", "现象"), W("strategy", "n.", "策略"), W("tendency", "n.", "趋势"),
        W("threshold", "n.", "门槛"),
    ]),
]))

# ------------------------------------------------- Team Together (placeholders) --

TT_SAMPLE_UNIT_1 = [
    W("hello", "excl.", "你好"), W("goodbye", "excl.", "再见"), W("name", "n.", "名字"),
    W("boy", "n.", "男孩"), W("girl", "n.", "女孩"), W("one", "num.", "一"),
    W("two", "num.", "二"), W("three", "num.", "三"), W("red", "adj.", "红色的"),
    W("blue", "adj.", "蓝色的"), W("yellow", "adj.", "黄色的"), W("green", "adj.", "绿色的"),
]

TT_BOOKS = []
for b in range(1, 6):
    units = []
    for u in range(1, 10):
        title = f"Unit {u}"
        words = TT_SAMPLE_UNIT_1 if (b == 1 and u == 1) else []
        units.append(group(f"unit-{u}", title, words))
    TT_BOOKS.append((f"book-{b}", f"Book {b}", f"Team Together · Level {b}", units))

# ------------------------------------------------ Crest Science (placeholders) --

CS_GRADES = [
    ("grade-1", "Grade 1", "Star Awards"),
    ("grade-2", "Grade 2", "Star Awards Plus"),
    ("grade-3", "Grade 3", "Super Star Award"),
    ("grade-4", "Grade 4", "Super Star Awards Plus"),
    ("grade-5", "Grade 5", "Discovery Award"),
]

CS_SAMPLE = [
    W("plant", "n.", "植物"), W("leaf", "n.", "叶子"), W("root", "n.", "根"),
    W("stem", "n.", "茎"), W("seed", "n.", "种子"), W("soil", "n.", "土壤"),
    W("water", "n.", "水"), W("light", "n.", "光"), W("air", "n.", "空气"),
    W("grow", "v.", "生长"), W("living thing", "n.", "生物"), W("habitat", "n.", "栖息地"),
]

# Keep Cambridge source-data merges stable when the seed script is re-run.
for _i, (_cid, _title, _subtitle, _groups) in enumerate(C_LEVELS):
    if _cid in ("starters", "movers", "flyers"):
        _path = os.path.join(BASE, "cambridge", _cid + ".json")
        if os.path.exists(_path):
            with open(_path, "r", encoding="utf-8") as _file:
                _data = json.load(_file)
            C_LEVELS[_i] = (_cid, _data["title"], _data["subtitle"], _data["groups"])

def main():
    print("Writing data/ ...")
    sections = []

    camb = []
    for cid, title, sub, groups in C_LEVELS:
        dump(f"cambridge/{cid}.json", {"id": cid, "title": title, "subtitle": sub, "groups": groups})
        total = sum(len(g["words"]) for g in groups)
        camb.append({"id": cid, "title": title, "subtitle": sub,
                     "file": f"data/cambridge/{cid}.json", "count": total})
    sections.append({"id": "cambridge", "title": "Cambridge", "collections": camb})

    tt = []
    for bid, title, sub, groups in TT_BOOKS:
        dump(f"team-together/{bid}.json", {"id": bid, "title": title, "subtitle": sub, "groups": groups})
        total = sum(len(g["words"]) for g in groups)
        tt.append({"id": bid, "title": title, "subtitle": sub,
                   "file": f"data/team-together/{bid}.json", "count": total})
    sections.append({"id": "team-together", "title": "Team Together", "collections": tt})

    cs = []
    for gid, title, sub in CS_GRADES:
        crest_path = os.path.join(BASE, "crest-science", gid + ".json")
        if os.path.exists(crest_path):
            with open(crest_path, "r", encoding="utf-8") as crest_file:
                existing = json.load(crest_file)
            groups = existing["groups"]
            title = existing["title"]
            sub = existing["subtitle"]
        else:
            groups = [group("unit-1", "Unit 1", CS_SAMPLE if gid == "grade-1" else [])]
            for u in range(2, 9):
                groups.append(group(f"unit-{u}", f"Unit {u}", []))
        dump(f"crest-science/{gid}.json", {"id": gid, "title": title, "subtitle": sub, "groups": groups})
        total = sum(len(g["words"]) for g in groups)
        cs.append({"id": gid, "title": title, "subtitle": sub,
                   "file": f"data/crest-science/{gid}.json", "count": total})
    sections.append({"id": "crest-science", "title": "Crest Science", "collections": cs})

    # ESL (Grade 1-5 x Semester 1-2 x units) lives in its own module
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import esl_data
    sections.append(esl_data.build(BASE))

    manifest = {
        "site": {
            "title": "Wordlist",
            "subtitle": "Cambridge · Team Together · Crest Science",
        },
        "sections": sections,
    }
    full = os.path.join(BASE, "manifest.json")
    with open(full, "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=1)
    print(f"  manifest.json  {len(sections)} sections")


if __name__ == "__main__":
    main()
