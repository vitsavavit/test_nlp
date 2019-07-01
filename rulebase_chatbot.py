patterns = {'greeting': ['hi', 'hello', 'ดี', 'สวัสดี', 'ว่าไง', 'ฮาโหล'],
            'purchase': ['ticket', 'buy', 'reserve'],
            'refund': ['return', 'refund'],
            'howru': ['สบายดีไหม', 'เป็นไง', 'สบายดีบ่'],
            'great': ['สบายดี', 'ก็ดี', 'ดีนะ'],
            'whatisewit': ['ewit คือ', 'อีวิทคือ', 'ewit', 'ewitewit', 'บริษัททำ'],
            'whoispake': ['พี่เอก', 'พี่เอกคือใคร', 'พี่เอกเป็นใคร'],
            'name': ['ชื่ออะไร', 'ชื่อว่า', 'your name', 'ชื่อว่า', 'ชื่อไร'],
            'cando': ['ทำไรได้บ้าง', 'ทำอะไรได้', 'ทำไร'],
            'end': ['จบการนำเสนอ', 'จบแล้ว', 'จบ'],
            'bye': ['ไปแล้วนะ', 'ลาก่อน', 'bye', 'บาย'],
            'bad': ['ทำไมไม่เก่ง', 'ไม่เก่ง'],
            'fight': ['หาเรื่อง', 'ใส่เดี่ยว', 'ซักฝุ่น', 'ก็มาดิ', 'ต่อย'],
            'why': ['ทำไม'],

            }


class IntentClassifier(object):
    def __init__(self, patterns):
        self.patterns = patterns

    def classify(self, text):
        for intent, pattern in self.patterns.items():
            for word in pattern:
                if word in text.lower():
                    return intent
        return "general"


class TextGenerator(object):
    def generate(self, intent):
        if intent == "greeting":
            return "สวัสดีครับ ผมชื่อ บอทโน๊ะ"
        if intent == "purchase":
            return "We have tickets to Paris, London, Berlin, Bern and Barcelona"
        if intent == "refund":
            return "Oh, we feel sorry about that, please email support@chatbot with your " + \
                   "request and it will be processed withing 1-2 business days."
        if intent == "name":
            return "ชื่อ บอทโน๊ะ ครับ"
        if intent == "howru":
            return "สบายดีครับ แล้วคุณล่ะ?"
        if intent == "great":
            return "เยี่ยมเลย!"
        if intent == "whatisewit":
            return "ผมก็ไม่รู้ครับ น่าจะต้องลองไปถามพี่เอกดู.."
        if intent == "whoispake":
            return "ก็พี่ที่สอนเธอไง"
        if intent == "cando":
            return "คุยได้ครับ.. ได้แค่นั้นจริง ๆ T T"
        if intent == "bye":
            return "เดี๋ยว! จะรีบไปไหน อยู่คุยกันก่อนสิครับ.."
        if intent == "end":
            return "ขอบคุณทุก ๆ ท่านมากครับ สำหรับวันนี้ขอลาไปก่อนครับ ~"
        if intent == "bad":
            return "ก็คนสอนไม่ดีอะครับ.."
        if intent == "why":
            return "ไม่รู้ครับ ผมบอกได้แค่นี้"
        if intent == "fight":
            return "ก็มาดิค้าบบ"
        return "ผมไม่เข้าใจคำถามครับ Dev สร้างมาไม่ดีเท่าไหร่"


tg = TextGenerator()
iClassifier = IntentClassifier(patterns)

states = ["greeting", "refund", "purchase", "howru", "great", "whatisewit", "whoispake", "cando", "", "end", "bad",
          "why", "fight"]

state = "init"
count_end = 0
count_bye = 0
while True:
    if state == "init":
        print("> " + "สวัสดีครับ ผมชื่อ บอทโน๊ะ~")
    text = input()
    action = iClassifier.classify(text)
    if state == "init" and action == "greeting":
        state = "greeting"
        print("> " + tg.generate("greeting"))
    elif action == "empty":
        print("> " + tg.generate("empty"))
    elif count_bye > 2 and action == "bye":
        state = "bye"
        print("> " + "พูดขนาดนี้ ไปก็ได้ครับ")
    elif action == "bye":
        state = "bye"
        count_bye += 1
        print("> " + tg.generate("bye"))
    elif action == 'end':
        print("> " + tg.generate("end"))
        break
    elif count_end >= 3:
        print("> " + "ผมไม่คุยด้วยแล้ว บายครับ.")
        break
    elif state == action:
        print("> " + "จะพิมพ์ซ้ำทำไมครับ?")
    elif action == "purchase":
        state = "purchase"
        print("> " + tg.generate("purchase"))
    elif action == "refund":
        state = "refund"
        print("> " + tg.generate("refund"))
    elif action == "howru":
        state = "howru"
        print("> " + tg.generate("howru"))
    elif action == "great":
        state = "great"
        print("> " + tg.generate("great"))
    elif action == "whatisewit":
        state = "whatisewit"
        print("> " + tg.generate("whatisewit"))
    elif action == "whoispake":
        state = "whoispake"
        print("> " + tg.generate("whoispake"))
    elif action == "cando":
        state = "cando"
        print("> " + tg.generate("cando"))
    elif action == "bad":
        state = "bad"
        print("> " + tg.generate("bad"))
    elif action == "why":
        state = "why"
        print("> " + tg.generate("why"))
    elif action == "fight":
        state = "fight"
        count_bye + 1
        print("> " + tg.generate("fight"))
    elif action == "name":
        state = "name"
        count_bye += 1
        print("> " + tg.generate("name"))
    else:
        count_end += 1
        print("> " + tg.generate("general"))
