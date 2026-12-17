"""World Decoded: India and EU sign their free trade deal (Brussels, 16 Dec 2026).
One script and one set of visuals for both pages; only voice, labels and beat order change.
Writes gold_specs/wd_indiaeu_en.json and wd_indiaeu_hi.json.
Facts (each in two or more sources: Outlook India, IntelliNews, Daily Pioneer, Al Jazeera, Dainik Jagran):
signed 16 Dec 2026 in Brussels; about 2 billion people; talks began 2007; India's tax on EU cars from up to 110% to 10%
within a quota of 250,000 cars a year; wine up to 150% to 20 to 30%; spirits up to 150% to 40%; about $33 billion of
Indian labour intensive exports tax free; 90.7% of India's exports to the EU at zero duty on day one; India keeps
dairy out, EU keeps beef, sugar, rice out; European Parliament must approve; cuts expected in 2027."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
EU = ["AUT", "BEL", "BGR", "HRV", "CYP", "CZE", "DNK", "EST", "FIN", "FRA", "DEU", "GRC", "HUN", "IRL", "ITA", "LVA",
      "LTU", "LUX", "MLT", "NLD", "POL", "PRT", "ROU", "SVK", "SVN", "ESP", "SWE"]
BRUSSELS, DELHI, MUMBAI = [4.35, 50.85], [77.2, 28.6], [72.88, 19.0]
SEA = [[3.6, 51.4], [-2.0, 49.8], [-8.6, 44.0], [-8.6, 37.5], [-5.6, 36.0], [3.0, 37.6], [15.0, 35.6], [25.0, 33.9],
       [32.3, 31.4], [32.6, 29.8], [35.0, 26.5], [39.0, 20.0], [43.3, 12.8], [51.0, 12.8], [60.0, 16.0], [68.0, 18.6],
       [72.5, 18.9]]
WIDE = [-17.0, -6.0, 117.0, 70.0]
TALL = [-14.0, 0.0, 92.0, 66.0]
INDIA_FLAG = [[1.0, 0.6, 0.2], [0.97, 0.97, 0.97], [0.07, 0.53, 0.03]]
HIDE = {"label": " ", "dy": -9999}


def hl(codes, col, at=0.0):
    return dict({"at": at, "hl": codes, "col": col}, **HIDE)


def hook_map():
    return {"type": "map", "full": True, "dark": True, "view": WIDE,
            "cams": [[0, [-60.0, -25.0, 150.0, 80.0]], [2.3, WIDE]], "cam_dur": 1.6,
            "steps": [hl(EU, "blue", 0.0), hl(["IND"], "orange", 0.5),
                      {"at": 2.6, "arrow": [BRUSSELS, DELHI], "col": "gold", "flow": True, "bend": 0.18, **HIDE},
                      {"at": 3.2, "props": [
                          {"kind": "handshake", "at": [41.0, 47.0], "s": 1.7},
                          {"kind": "doc", "at": [41.0, 36.5], "s": 1.3, "delay": 0.4}]}]}


def cars_map(lang, ticker):
    lab = {"en": ("CARS TO INDIA", "MUMBAI", "INDIA'S TAX ON EU CARS"),
           "hi": ("CARS BHARAT KI OR", "MUMBAI", "EU CARS PAR TAX")}[lang]
    return {"type": "map", "tall": True, "view": TALL, "ticker": ticker,
            "steps": [hl(EU, "blue"), hl(["IND"], "orange"),
                      {"at": 0.0, "props": [{"kind": "ship", "path": SEA, "n": 3, "col": "blue", "s": 1.1,
                                             "speed": 0.07, "label": lab[0], "ldy": 40}]},
                      {"at": 0.6, "pin": MUMBAI, "label": lab[1], "col": "ink", "dx": -70, "dy": 0},
                      {"at": 1.6, "props": [{"kind": "counter", "at": [52.0, 45.0], "from": 110, "value": 10,
                                             "suffix": "%", "col": "gold", "label": lab[2], "size": 72, "dur": 2.6}]}]}


def india_map(lang, ticker):
    lab = {"en": ("INDIA TO EUROPE", "TAX FREE", "EXPORTS"), "hi": ("BHARAT SE EUROPE", "TAX FREE", "EXPORT")}[lang]
    return {"type": "map", "tall": True, "view": TALL, "ticker": ticker,
            "steps": [hl(EU, "blue"), hl(["IND"], "orange"),
                      {"at": 0.0, "props": [{"kind": "ship", "path": SEA[::-1], "n": 3, "col": [1.0, 0.55, 0.15],
                                             "s": 1.1, "speed": 0.07, "label": lab[0], "ldy": 40},
                                            {"kind": "flag", "at": [74.0, 26.0], "stripes": INDIA_FLAG, "s": 1.3}]},
                      {"at": 1.2, "props": [{"kind": "money", "at": [64.0, 31.0], "s": 1.3, "label": lab[2]}]},
                      {"at": 2.0, "props": [{"kind": "counter", "at": [22.0, 56.5], "value": 33, "prefix": "$",
                                             "suffix": " BN", "col": "green", "label": lab[1], "size": 72,
                                             "dur": 1.8}]}]}


EN_TICK = ["Signed in Brussels, 16 Dec 2026", "Talks began in 2007", "Car tax cut covers up to 250,000 cars a year",
           "Wine: up to 150% down to 20 to 30%", "90.7% of India's exports to the EU: zero duty on day one",
           "Sources: Outlook India, IntelliNews, Al Jazeera"]
HI_TICK = ["16 Dec 2026, Brussels mein sign", "Baatcheet 2007 mein shuru hui", "Car tax cut: saal mein 2.5 lakh cars tak",
           "Wine: 150% tak se 20 se 30%", "Bharat ke 90.7% export par pehle din zero duty",
           "Sources: Outlook India, IntelliNews, Al Jazeera"]

en = {"format": "explain", "lang": "en", "handle": "@wor_lddecoded", "foot": "", "beats": [
    {"theme": "dark", "accent": "gold", "head": "*2 BILLION* PEOPLE",
     "vo": "Two billion people, one trade deal. India and the EU just signed it, after nearly twenty years. So what changes?",
     "cap": "Two billion people, one trade deal. India and the EU just signed it, after nearly 20 years. So what changes?",
     "show": [hook_map()]},
    {"theme": "light", "head": "EUROPE'S *SIDE*",
     "vo": "Europe's side: India's tax on European cars will fall from up to a hundred and ten percent... to ten.",
     "cap": "Europe's side: India's tax on European cars will fall from up to 110%... to 10%.",
     "show": [cars_map("en", EN_TICK)]},
    {"theme": "light", "head": "INDIA'S *SIDE*",
     "vo": "India's side: thirty three billion dollars of clothes, leather, shoes and seafood will enter Europe tax free.",
     "cap": "India's side: $33 billion of clothes, leather, shoes and seafood will enter Europe tax free.",
     "show": [india_map("en", EN_TICK)]},
    {"theme": "light", "head": "WHAT STAYS *OUT*",
     "vo": "Some things stay out. India protects its dairy. Europe protects beef, sugar and rice.",
     "cap": "Some things stay out. India protects its dairy. Europe protects beef, sugar and rice.",
     "show": [{"type": "cards", "title": "KEPT OUT OF THE DEAL", "rows": [["INDIA", "DAIRY"], ["EUROPE", "BEEF, SUGAR, RICE"]]}]},
    {"theme": "light", "head": "WHAT TO *WATCH*",
     "vo": "It's not live yet. Europe's Parliament has to approve it first... the tax cuts are expected in twenty twenty seven.",
     "cap": "It's not live yet. Europe's Parliament has to approve it first... the tax cuts are expected in 2027.",
     "show": [{"type": "rules", "title": "2 STEPS LEFT", "items": ["European Parliament vote", "Tax cuts expected in 2027"]}]},
    {"theme": "dark", "head": "",
     "vo": "Save this, and send it to someone who works in trade.",
     "cap": "Save this, and send it to someone who works in trade.",
     "show": [{"type": "save", "text": "SAVE + SHARE", "sub": "send it to someone who works in trade"}]}]}

hi = {"format": "explain", "lang": "hi", "handle": "@worlddecodedhindi", "foot": "", "beats": [
    {"theme": "dark", "accent": "gold", "head": "*2 ARAB* LOG, EK DEAL",
     "vo": "दो अरब लोग, एक ट्रेड डील। भारत और यूरोप ने करीब बीस साल बाद साइन कर दिए। तो बदलेगा क्या?",
     "cap": "2 arab log, ek trade deal. Bharat aur Europe ne kareeb 20 saal baad sign kar diye. Toh badlega kya?",
     "show": [hook_map()]},
    {"theme": "light", "head": "BHARAT KO *KYA* MILA",
     "vo": "पहले भारत। कपड़े, चमड़ा, जूते और सीफ़ूड... करीब तैंतीस अरब डॉलर का माल, यूरोप में बिना टैक्स जाएगा।",
     "cap": "Pehle Bharat. Kapde, chamda, joote aur seafood... kareeb 33 arab dollar ka maal, Europe mein bina tax jaayega.",
     "show": [india_map("hi", HI_TICK)]},
    {"theme": "light", "head": "EUROPE KO *KYA* MILA",
     "vo": "और यूरोप की कारों पर भारत का टैक्स, एक सौ दस परसेंट तक से गिरकर... सिर्फ़ दस परसेंट होगा।",
     "cap": "Aur Europe ki cars par Bharat ka tax, 110% tak se girkar... sirf 10% hoga.",
     "show": [cars_map("hi", HI_TICK)]},
    {"theme": "light", "head": "KYA *BAHAR* RAHA",
     "vo": "डील से बाहर क्या रहा? भारत की डेयरी, और यूरोप का बीफ़, चीनी और चावल।",
     "cap": "Deal se bahar kya raha? Bharat ki dairy, aur Europe ka beef, cheeni aur chawal.",
     "show": [{"type": "cards", "title": "DEAL SE BAHAR", "rows": [["BHARAT", "DAIRY"], ["EUROPE", "BEEF, CHEENI, CHAWAL"]]}]},
    {"theme": "light", "head": "AB *DEKHNA* KYA HAI",
     "vo": "अभी ये लागू नहीं हुई। पहले यूरोपियन पार्लियामेंट की मंज़ूरी... फिर दो हज़ार सत्ताईस में टैक्स कटौती की उम्मीद है।",
     "cap": "Abhi ye laagu nahi hui. Pehle European Parliament ki manzoori... phir 2027 mein tax katauti ki ummeed hai.",
     "show": [{"type": "rules", "title": "2 CHEEZEIN", "items": ["European Parliament ka vote", "Tax katauti 2027 mein"]}]},
    {"theme": "dark", "head": "",
     "vo": "इसे सेव करो, और उसको भेजो जो बिज़नेस या एक्सपोर्ट में है।",
     "cap": "Ise save karo, aur usko bhejo jo business ya export mein hai.",
     "show": [{"type": "save", "text": "SAVE + SHARE", "sub": "Save karo, aur usko bhejo jo business ya export mein hai"}]}]}

for s, lang in ((en, "en"), (hi, "hi")):
    s["voice_files"] = [f"media/gold_voice/wd_indiaeu_{lang}_{i}.mp3" for i in range(len(s["beats"]))]
    txt = json.dumps(s, ensure_ascii=False)
    for bad in ("-", "\u2013", "\u2014"):
        for b in s["beats"]:
            for k in ("vo", "cap", "head"):
                assert bad not in b.get(k, ""), (lang, k, b.get(k))
    json.dump(s, open(os.path.join(HERE, f"wd_indiaeu_{lang}.json"), "w"), ensure_ascii=False, indent=1)
    print(lang, sum(len(b["vo"].split()) for b in s["beats"]), "words", [len(b["head"]) for b in s["beats"]])
