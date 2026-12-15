# -*- coding: utf-8 -*-
"""ESL 知识清单 — Grade 1-5 x Semester 1-2 x Units.

Source: uploads/ESL知识清单.docx
Each unit keeps its 词汇 (the wordlist), plus 句型 / 语法 / 核心话题 where the
source provides them — the site renders those above the word table.

Obvious OCR/typing slips in the source are corrected: giraff->giraffe,
solder->soldier, flish->fish, stationary->stationary (bike), pushup->push-up,
word car->word card, Patala->Potala, walk head->walk ahead.
"""
import json
import os


def U(title, words, patterns=None, grammar="", note=""):
    return {
        "title": title,
        "note": note,
        "patterns": patterns or [],
        "grammar": grammar,
        "words": words,
    }


# ------------------------------------------------------------------ Grade 1 --
G1S1 = [
    U("Unit 1 · It is a car",
      ["a car", "a ship", "a bus", "a boat", "an apple", "a pear", "a banana", "an orange"],
      ["What's this?", "Is this a …?", "Is that a …?", "Yes, it is.", "No, it isn't."]),
    U("Unit 2 · Colors",
      ["a bike", "a train", "a motorcycle", "a plane", "red", "yellow", "blue", "green",
       "purple", "orange"],
      ["What color is it?", "It is green.", "Is this your …?", "Is your toy plane purple?"]),
    U("Unit 3 · Stationery",
      ["a pen", "a pencil", "a ballpoint pen", "a pencil box", "a pencil case", "a schoolbag",
       "a desk", "a chair", "a bag", "a ruler", "an eraser", "a pencil sharpener", "a knife"],
      ["What's this?", "It is a pen."]),
    U("Unit 4 · Introductions and jobs",
      ["a boy", "a girl", "a student", "a teacher", "a man", "a woman", "a doctor", "a nurse",
       "a cook"],
      ["I am a student.", "She is a cook."]),
    U("Unit 5 · Adjectives of size and type",
      ["an elephant", "a giraffe", "a butterfly", "a bee", "a swan", "a sparrow"],
      ["The giraffe is very tall and its neck is long."]),
    U("Unit 6 · Prepositions",
      ["a horse", "a bear", "a rabbit", "a tiger", "a lion", "a dog", "a cat", "a fish", "a frog"],
      ["Where is it?", "It's inside / in front of / outside / by / behind …"],
      "方位介词"),
    U("Unit 7 · Describing positions",
      ["a pineapple", "a peach", "grapes", "a watermelon", "a tomato", "a mango", "a pumpkin",
       "a potato", "a basket", "the left hand", "the right hand"],
      ["It is on the right / left.", "It is to the right of / left of …",
       "It is outside the …", "They are on the …"]),
    U("Unit 8 · Numbers 0–100",
      ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten",
       "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen",
       "eighteen", "nineteen", "twenty", "thirty", "forty", "fifty", "sixty", "seventy",
       "eighty", "ninety", "one hundred"],
      ["How many cars are there?", "There are …",
       "The red one is bigger than the green one.",
       "The tree on the right is taller, and the tree on the left is shorter."]),
    U("Unit 9 · Clothes",
      ["black", "pink", "white", "a shirt", "a blouse", "a T-shirt", "a jacket", "a cap", "a hat"],
      ["This shirt is nice / smart / pretty.", "I like the green skirt more."]),
    U("Unit 10 · School life",
      ["a ball", "a table tennis ball", "a football", "a basketball", "a badminton",
       "a volleyball", "English", "Maths", "Music", "Art", "greater than", "less than"],
      ["Do you play …?", "Yes, I do.", "No, I don't.", "I am good at …", "I like … (doing)"]),
]

G1S2 = [
    U("Unit 1 · He is walking",
      ["walk", "run", "jump", "swim", "fly", "skate", "skip", "watch", "ski"],
      [], "现在进行时"),
    U("Unit 2 · Where is the boy",
      ["a fish in the river", "stars in the sky", "a boat on the lake", "a ship on the sea",
       "flowers in the vase", "a bridge over the river"],
      ["There is / are … in / on / under the …", "There are … left."], "方位介词"),
    U("Unit 3 · There is a lamp on the desk",
      ["a sofa", "an armchair", "a coffee table", "a computer", "a keyboard", "a printer",
       "a clock", "a lamp", "a bed"],
      ["There is a … on the desk."], "用方位介词描述房间的陈设"),
    U("Unit 4 · A cat comes into the kitchen",
      ["a glass", "a cup", "a pot", "a teapot", "a bowl", "a plate", "a dish", "a spoon"],
      ["—What time is it?", "—It is … o'clock."], "用 at … o'clock 表达一日常规"),
    U("Unit 5 · Lucy is a school girl",
      ["a head", "hair", "an eye", "an ear", "a nose", "a mouth", "a face"],
      ["She has …", "Her hair is …", "Her face is round."]),
    U("Unit 6 · Who is the baby",
      ["grandfather", "grandmother", "mother", "father", "daughter", "son",
       "is good at", "do well in", "runs fast", "jumps high", "plays … well"]),
    U("Unit 7 · What do they do?",
      ["a courier", "a driver", "a soldier", "a guide", "a postman", "a shop assistant",
       "a policeman", "a policewoman"]),
    U("Unit 8 · How much is this coat?",
      ["a coat", "a sweater", "a dress", "a vest", "a scarf", "a belt", "a tie", "a mask",
       "a helmet"],
      ["Can I help you?", "I want a …", "How about this one?", "How much is it?",
       "It is … yuan.", "Can you show me a …?", "I'll take it."]),
    U("Unit 9 · Nice to meet you",
      ["a child", "children", "China", "the USA", "Russia", "France", "the UK", "Japan",
       "India"],
      ["Are you from …?", "I am from …", "Do you come from …?", "I come from …"]),
    U("Unit 10 · He works in a factory",
      ["a factory", "a company", "a hospital", "a shop", "a supermarket", "a bus station",
       "a railway station", "a police station", "a post office", "a nursery",
       "a primary school", "a middle school"],
      ["He works in a …"]),
]

# ------------------------------------------------------------------ Grade 2 --
G2S1 = [
    U("Unit 1 · Days of the week",
      ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday",
       "weekdays", "weekends"],
      [], "", "表述一周的日程"),
    U("Unit 2 · Seasons and weather",
      ["sunny", "windy", "cloudy", "rainy", "snowy", "the Sun", "the Moon", "stars",
       "the Earth", "spring", "summer", "autumn", "winter", "before", "between", "after"],
      ["What's the weather like today?"], "", "描述四季的特征"),
    U("Unit 3 · Months of the year",
      ["January", "February", "March", "April", "May", "June", "July", "August",
       "September", "October", "November", "December", "plant trees", "grow flowers",
       "catch fireflies", "eat ice cream", "pick apples", "pick pears", "go fishing",
       "go camping", "go for a picnic"],
      ["What do you usually do in …?", "I sometimes / often …"],
      "一般现在时（Unit 1–3）"),
    U("Unit 4 · What's this in English?",
      ["a pair of boots", "a pair of gloves", "a pair of glasses", "a pair of scissors",
       "a pair of chopsticks", "a pair of compasses", "a pair of trousers", "a pair of pants",
       "a pair of jeans", "a pair of shoes", "a pair of stockings", "a pair of socks"],
      [], "用 a pair of 谈论衣物与个人物品"),
    U("Unit 5 · More or less?",
      ["longer", "shorter", "wider", "narrower", "taller", "bigger", "smaller", "heavier",
       "fewer", "more", "than"],
      ["This building is 15 meters shorter than that building."], "比较级 Comparison"),
    U("Unit 6 · Places in China",
      ["Tian'anmen Square", "the Great Wall", "the Palace Museum", "the Summer Palace",
       "the West Lake", "the Oriental Pearl TV Tower", "Zhongshan Mausoleum",
       "the Potala Palace", "Mount Tai", "Suzhou Gardens", "the Grand Canal",
       "the Three Gorges on the Yangtze River", "the Yangtze River", "the Yellow River"],
      ["Tian'anmen Square is in Beijing.", "It's colorful and beautiful.",
       "It rises in Qinghai, and flows through many places.", "I'm going to visit …",
       "Are you going to … by train?", "I visited … last year."]),
    U("Unit 7 · What did your uncle do?",
      ["a cashier", "a cleaner", "an accountant", "a designer", "a lawyer", "a judge",
       "a manager", "a gardener", "a firefighter", "a pilot", "a waiter", "a waitress"],
      ["Is she a …?", "What does your uncle do?", "I worked as a …"]),
    U("Unit 8 · What vegetables do you like?",
      ["cabbage", "Chinese cabbage", "cauliflower", "spinach", "broccoli", "string bean",
       "bean sprouts", "leek", "eggplant", "cucumber", "pumpkin", "white gourd"],
      ["Do you like …?", "Does your brother like …?",
       "I had a good time on the farm."], "一般过去时（Unit 6–8）"),
]

G2S2 = [
    U("Unit 1 · What time is it?",
      ["o'clock", "half past", "a quarter past", "a quarter to"],
      ["What time is it?", "It's …", "It's time to …"]),
    U("Unit 2 · How can I get to the hospital?",
      ["a cinema", "a theatre", "a gym", "a zoo", "a swimming pool", "a music room",
       "an art room", "a lab", "a computer room", "a dining room", "a playground",
       "go along", "turn right", "turn left", "at the … crossing", "walk ahead",
       "take the bus", "get off"],
      ["It's on the … floor.", "How can I get to …?"]),
    U("Unit 3 · How far is the supermarket?",
      ["a bike", "a taxi", "a truck", "a lorry", "a motorcycle", "a tractor", "a plane",
       "a helicopter", "a spaceship"],
      ["How far is …?", "It depends.", "The distance between … and … is about …",
       "far from", "I go to … by plane / bus / train / …"]),
    U("Unit 4 · Whose wallet is this?",
      ["a wallet", "a purse", "a comb", "a mirror", "a tooth", "a toothbrush",
       "a tube of toothpaste", "a bar of fancy soap"],
      ["Whose wallet is this?"]),
    U("Unit 5 · Telephone and messages",
      ["a telephone", "a cell phone", "a letter", "an envelope", "a stamp", "an email",
       "a text message"],
      ["Who is speaking?", "May I speak to …, please?", "Hold on, please.",
       "What are you going to do tomorrow?", "I'm going to …"]),
    U("Unit 6 · Which do you prefer?",
      ["a cup of coffee", "a cup of tea", "a glass of milk", "a bottle of mineral water",
       "a bottle of cola", "a can of soda", "an ice cream cone", "a cupcake",
       "a glass of juice"],
      ["Which do you prefer, … or …?", "I prefer … to …",
       "Would you like to have some …?", "Yes, please."]),
    U("Unit 7 · Food and sports",
      ["a bowl of porridge", "a bowl of rice", "a bowl of noodles", "a sandwich", "a hot dog",
       "a hamburger", "three pieces of bread", "two pieces of meat", "a shrimp", "overweight",
       "healthy food"],
      ["You need to eat more …", "You eat too much …"]),
    U("Unit 8 · The summer holiday is coming",
      ["Huangshan Mountain", "Stone Forest", "Huangguoshu Waterfall", "Lushan Mountain",
       "Hukou Waterfall", "Jiuzhai Valley", "Gulangyu Island", "Inner Mongolia Grassland"],
      ["It is in the south / north / east / west of …", "You can see … there.",
       "I'm going to … there."]),
]

# ------------------------------------------------------------------ Grade 3 --
G3S1 = [
    U("Unit 1 · Where were you born?",
      ["China", "America", "England", "a primary school", "a seaside city", "a tourist"],
      ["Where were you born?", "I was born in …", "Do you live in …?", "Yes, I do. / No, I don't.",
       "I live in …", "When did you move to …?"],
      "一般过去时（was/were, moved, visited）；情态动词 may / can；比较级与最高级",
      "询问与回答出生地、居住地；世界地理常识"),
    U("Unit 2 · My hometown",
      ["a hill", "a river", "a pond", "an orchard", "a farm", "a pine tree", "a peony",
       "a duck", "do housework"],
      ["as + adj. + as（和……一样）", "比较级 + than（比……更）", "the + 最高级（最……）"],
      "形容词比较级和最高级；there be 结构；宾语从句；一般过去时",
      "描述家乡、乡村生活；进行比较"),
    U("Unit 3 · Making a phone call",
      ["a phone call", "an email", "WeChat", "London", "Paris", "Tokyo", "a market",
       "an employment exchange"],
      ["This is … speaking.", "May I speak to …?", "Hold on, please.", "I'd like to call …",
       "Could you please help me with …?", "When is the best time to …?"],
      "一般过去时；现在进行时；You'd better do sth. 表建议",
      "打电话用语；表达意愿；介绍各国首都"),
    U("Unit 4 · A birthday present",
      ["a birthday card", "a carnation", "a rose", "bamboo", "a lotus", "cross the road",
       "behind the post office"],
      ["What's this? It looks like …", "Guess.", "You can make / send …", "What about …?",
       "Take the first turn on the left.", "Go past the …"],
      "情态动词 can 表建议；介词短语描述位置；I don't think that + 从句",
      "询问与识别物品；讨论礼物；问路与指路"),
    U("Unit 5 · Holidays and festivals",
      ["Spring Festival", "Christmas", "National Day", "lucky money", "a red envelope",
       "a stocking", "an ice sculpture", "Arbor Day", "Tree Planting Day"],
      ["What date is …?", "When is …?", "We usually … at …",
       "My parents would give me …", "What are you going to do?", "I'm going to …"],
      "一般将来时 be going to；节日前的介词 at / on",
      "中外节日；节日活动；描述季节性活动"),
    U("Unit 6 · What do you want to do?",
      ["a doctor", "a farmer", "a guide", "a scientist", "a policeman", "help", "grow",
       "design", "learn"],
      ["What do you want to be / do when you grow up?", "I want to be a …", "because …",
       "I like … / I'm good at …"],
      "want to be；because 原因状语从句；when 时间状语从句；if 条件状语从句",
      "谈论理想职业；解释原因；阅读幽默故事"),
]

G3S2 = [
    U("Unit 1 · How is rain formed?",
      ["droplets", "water vapor", "evaporate", "invisible", "gravity"],
      [], "", "水循环；雨的形成"),
    U("Unit 2 · Making new friends",
      ["a movie ticket", "a plane ticket", "a bus ticket", "a train ticket", "a seat",
       "an aisle"],
      [], "", "友谊；与朋友相约看电影；认识新朋友"),
    U("Unit 3 · What did you do last night?",
      ["a stationary bike", "a treadmill", "weights", "an exercise mat", "squat", "push-up"],
      ["spend … doing …", "You should …", "You can …", "You can also …"],
      "", "运动与健康；提建议；阅读幽默故事"),
    U("Unit 4 · Making a list",
      ["a bag of salt", "a bottle of soy sauce", "a bottle of vinegar", "a shopping list",
       "an airbus", "an airtrain"],
      [], "一般将来时", "购物清单；旅行计划"),
    U("Unit 5 · Five senses",
      ["a rope", "a blind man", "a fan", "a snake", "touch", "taste"],
      ["It feels …", "It looks like …", "Can I touch / taste / smell it?"],
      "", "感官；阅读《盲人摸象》"),
    U("Unit 6 · Making choices",
      ["a vendor", "a bowl of tofu pudding", "fried chicken steak", "a glass of bubble tea",
       "grilled squid", "a bowl of fish soup"],
      ["I'd like to have …", "Those look …", "That one looks …"], "", "谈论食物"),
]

# ------------------------------------------------------------------ Grade 4 --
G4S1 = [
    U("Unit 1 · Learn English by yourself!",
      ["a word card", "an English-Chinese dictionary", "a pocket handbook",
       "a cartoon picture", "a book cover", "an illustration book", "list", "come across",
       "look up", "surf the web"],
      ["I learn … by myself.", "You can … yourself.", "Have you …?"],
      "现在完成时", "学习方法交流"),
    U("Unit 2 · Have you ever been to Beijing?",
      ["the Temple of Heaven", "Beihai Park", "the Bird's Nest", "the Water Cube",
       "the CCTV Tower", "the National Grand Theater"],
      ["It is the first time I have come to …", "Have you ever been to …?",
       "He has gone to …"],
      "现在完成时", "谈论旅行经历；阅读相关文章"),
    U("Unit 3 · How long has he learned English?",
      ["an English training school", "an English training center", "a restaurant", "a hotel"],
      ["He has … for …", "I've … since …"],
      "现在完成时", "用现在完成时谈论学习 / 旅行经历"),
    U("Unit 4 · I haven't finished my book.",
      ["a raincoat", "a handbag", "a gold medal", "a silver medal", "a bronze medal"],
      ["I haven't … yet."], "现在完成时", "谈论未完成的工作"),
    U("Unit 5 · Tim's birthday is coming",
      ["a smartphone", "a nightcap", "a fair", "Jinggang Mountain"],
      [], "用将来时谈论生日安排", "谈论生日计划"),
    U("Unit 6 · She has watched the movie",
      ["the Monkey King", "a net", "a hole", "roll", "grab", "nibble"],
      [], "一般将来时和现在完成时", "电影与书籍"),
]

G4S2 = [
    U("Unit 1 · Who is calling?",
      ["a smartphone", "hang up the phone", "a street festival", "answer the phone",
       "take a message"],
      ["—Which do you prefer, A or B?", "—I prefer A to B.", "Who's that speaking, please?",
       "This is …"],
      "一般现在时 / 现在进行时 / 一般将来时；祈使句；宾语从句",
      "用英语打电话；讨论学习、生活、工作计划；表达评价性意见"),
    U("Unit 2 · What to buy?",
      ["a drawer", "a wardrobe", "a shopping mall", "a rocky road", "a mountain trail"],
      ["Have you done …?", "What about …?"],
      "被动语态", "表达喜恶和建议；注意“总—分—总”的语篇结构"),
    U("Unit 3 · English is spoken everywhere",
      ["a radio", "a university", "a chalkboard", "a worksheet", "multiply four by four",
       "scratch her hair"],
      ["I think …", "I believe …", "I'm afraid …"],
      "现在完成时；被动语态", "谈论生活、学习和个人喜恶；分享英语学习体会"),
    U("Unit 4 · My hometown has changed",
      ["a form", "a machine", "Yuelu Academy", "a candy", "pour", "cut into pieces",
       "be interested in sth. / doing sth.", "be good for sb.", "grow up", "sorts of",
       "be connected to", "leave for", "a lot", "set up"],
      ["… have / has done sth.", "It's so nice of you to say so."],
      "现在完成时；用 as well as 连接并列成分", "日常生活和学习生活；名胜古迹"),
]

# ------------------------------------------------------------------ Grade 5 --
G5S1 = [
    U("Unit 1 · What's the matter with you?",
      ["a clinic", "pain", "an operator", "a license plate", "a couch", "some pills"],
      ["Have you got a …?", "I've got …"], "现在完成时", "讨论身体状况"),
    U("Unit 2 · At the tailor shop",
      ["a tailor", "a tailor shop", "a piece of checked cloth", "an evening gown", "a collar",
       "sleeves"],
      ["What kind of garments would you like?", "What pattern do you prefer?",
       "I'd prefer …", "What style / fabric would you like?"],
      "介词的运用", "表达自己对服装的要求"),
    U("Unit 3 · Get ready for Christmas Day",
      ["a living room", "a fireplace", "Father Christmas", "youngsters", "clean the window",
       "the Great Britain"],
      ["Shall we …?", "What can we do to …?"], "", "圣诞节的习俗"),
    U("Unit 4 · At a dinner party",
      ["the roast duck", "lungs", "a butcher", "a butcher's", "Cheers!"],
      ["I'm glad you like it.", "Thank you for …"], "", "讨论派对的事情"),
]

G5S2 = [
    U("Unit 1 · Our school life",
      ["an elementary school", "a junior high school", "a senior high school", "an erhu",
       "a bass", "a flute"],
      ["He was born in China.", "Have you ever heard …?"],
      "用一般过去时描述过去的经历", "讨论校园生活"),
    U("Unit 2 · Welcome to Beijing",
      ["Jiayuguan", "Shanhaiguan", "a brick", "tamped earth", "a shepherd boy", "the flock"],
      ["Is it the first time that you have visited …?", "I didn't think that I could …",
       "He is not only …, but also …"],
      "宾语从句", "北京的历史和文化"),
    U("Unit 3 · Chinese culture is great!",
      ["Beijing Opera", "a lion dance", "qipao", "t'ai chi", "acupuncture", "guzheng",
       "a traditional Chinese painting", "a pair of chopsticks"],
      ["It is not good (adj.) enough to …"],
      "现在分词作后置定语；现在完成时的被动语态", "中国传统文化"),
    U("Unit 4 · Welcome to Yangzhou",
      ["a stewardess", "a passenger", "a hotel", "a Chinese character", "a headmaster"],
      ["It is in the west of Jiangsu Province.", "It is to the west of Yangzhou."],
      "定语从句", "介绍扬州的习俗"),
]

GRADES = [
    (1, [(1, G1S1), (2, G1S2)]),
    (2, [(1, G2S1), (2, G2S2)]),
    (3, [(1, G3S1), (2, G3S2)]),
    (4, [(1, G4S1), (2, G4S2)]),
    (5, [(1, G5S1), (2, G5S2)]),
]


def dump(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)


def build(base_dir):
    """Writes data/esl/*.json and returns the manifest section."""
    groups = []
    for grade, semesters in GRADES:
        colls = []
        for sem, units in semesters:
            gid = f"esl-g{grade}-s{sem}"
            out_groups = []
            total = 0
            for i, u in enumerate(units, 1):
                words = [{"en": w, "pos": "", "zh": "", "ex": ""} for w in u["words"]]
                total += len(words)
                out_groups.append({
                    "id": f"unit-{i}",
                    "title": u["title"],
                    "note": u["note"],
                    "patterns": u["patterns"],
                    "grammar": u["grammar"],
                    "words": words,
                })
            coll = {
                "id": gid,
                "title": f"Grade {grade} · Semester {sem}",
                "subtitle": f"ESL 知识清单 · {len(units)} units",
                "groups": out_groups,
            }
            dump(os.path.join(base_dir, "esl", gid + ".json"), coll)
            print(f"  esl/{gid}.json".ljust(46) + f"{len(units):>2} units, {total:>4} words")
            colls.append({
                "id": gid,
                "title": f"Grade {grade} · Semester {sem}",
                "short": f"Semester {sem}",
                "subtitle": f"{len(units)} units",
                "file": f"data/esl/{gid}.json",
                "count": total,
            })
        groups.append({"title": f"Grade {grade}", "collections": colls})
    return {"id": "esl", "title": "ESL", "groups": groups}


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    build(os.path.normpath(os.path.join(here, "..", "data")))
