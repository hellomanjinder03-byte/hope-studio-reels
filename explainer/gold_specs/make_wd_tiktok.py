"""World Decoded: EU fines TikTok EUR 1.91 billion over addictive design (Brussels, 17 Dec 2026).
One script and one set of visuals for both pages; only voice, labels and the hook angle change.
Writes gold_specs/wd_tiktok_en.json and wd_tiktok_hi.json.
Facts (each in two or more sources: European Commission press release, Euronews, The Next Web, EUobserver):
fine EUR 1.91 billion announced 17 Dec 2026, the largest Digital Services Act fine so far; the EU says TikTok did not
properly assess or reduce the harm of its addictive design (infinite scroll, autoplay, highly personalised feed),
especially for minors; TikTok must change the design in the EU, add effective screen time breaks and keep minors off
the app at night; 3 months to pay; action plan by end of May 2027; missed orders can bring daily penalties of up to
5% of average daily worldwide turnover; 189 million EU users (Euronews, TNW); TikTok strongly disagrees and will
appeal in the EU courts. India banned TikTok with 58 other apps on 29 June 2020 (Al Jazeera, CBS News)."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
EU = ["AUT", "BEL", "BGR", "HRV", "CYP", "CZE", "DNK", "EST", "FIN", "FRA", "DEU", "GRC", "HUN", "IRL", "ITA", "LVA",
      "LTU", "LUX", "MLT", "NLD", "POL", "PRT", "ROU", "SVK", "SVN", "ESP", "SWE"]
BRUSSELS = [4.35, 50.85]
EUROPE = [-13.0, 34.0, 33.0, 64.0]
HIDE = {"label": " ", "dy": -9999}


def hl(codes, col, at=0.0):
    return dict({"at": at, "hl": codes, "col": col}, **HIDE)


def hook_map(lang):
    if lang == "en":
        return {"type": "map", "full": True, "dark": True, "view": EUROPE,
                "cams": [[0, [-40.0, 15.0, 60.0, 75.0]], [2.4, EUROPE]], "cam_dur": 1.6,
                "steps": [hl(EU, "blue", 0.2),
                          {"at": 1.0, "pin": BRUSSELS, "label": "BRUSSELS", "col": "gold", "dx": -80, "dy": -40},
                          {"at": 2.9, "props": [{"kind": "phone", "at": [-4.0, 44.0], "s": 1.5},
                                                {"kind": "euro", "at": [21.0, 47.0], "s": 1.8, "delay": 0.5, "label": "\u20ac1.9 BN FINE", "ldy": 30}]}]}
    wide = [-30.0, 5.0, 108.0, 80.0]
    return {"type": "map", "full": True, "dark": True, "view": wide,
            "cams": [[0, [-45.0, -20.0, 130.0, 75.0]], [2.4, wide]], "cam_dur": 1.6,
            "steps": [hl(["IND"], "orange", 0.2), hl(EU, "blue", 1.2),
                      {"at": 0.6, "props": [{"kind": "phone", "at": [70.0, 12.0], "s": 1.3, "stop": True,
                                             "label": "TIKTOK BAND, 2020", "ldy": 34}]},
                      {"at": 2.9, "props": [{"kind": "phone", "at": [2.0, 40.0], "s": 1.1},
                                            {"kind": "euro", "at": [30.0, 40.0], "s": 1.6, "delay": 0.5, "label": "\u20ac1.9 ARAB", "ldy": 30}]}]}


def feed_map(lang, ticker):
    lab = {"en": ("EU USERS", "ENDLESS FEED", "AUTOPLAY"), "hi": ("EU USERS", "ANTHEEN FEED", "AUTOPLAY")}[lang]
    return {"type": "map", "tall": True, "view": EUROPE, "ticker": ticker,
            "steps": [hl(EU, "blue"),
                      {"at": 0.2, "props": [{"kind": "phone", "at": [-3.5, 40.0], "s": 1.15, "label": lab[1], "ldy": 30},
                                            {"kind": "phone", "at": [9.5, 50.5], "s": 1.15, "delay": 0.4},
                                            {"kind": "phone", "at": [24.0, 45.0], "s": 1.15, "delay": 0.8,
                                             "label": lab[2], "ldy": 30}]},
                      {"at": 1.6, "props": [{"kind": "counter", "at": [21.0, 59.0], "value": 189, "suffix": " M",
                                             "col": "gold", "label": lab[0], "size": 64, "dur": 2.0}]}]}


def fix_map(lang, ticker):
    lab = {"en": ("SCROLL STOPS", "KIDS OFF AT NIGHT", "SCREEN BREAKS"),
           "hi": ("SCROLL RUKE", "RAAT MEIN BACCHE OFF", "SCREEN BREAK")}[lang]
    return {"type": "map", "tall": True, "view": EUROPE, "ticker": ticker,
            "steps": [hl(EU, "blue"),
                      {"at": 0.2, "props": [{"kind": "phone", "at": [-3.0, 43.0], "s": 1.25, "stop": True,
                                             "label": lab[0], "ldy": 30}]},
                      {"at": 1.4, "props": [{"kind": "clock", "at": [9.0, 52.5], "s": 1.5, "label": lab[2], "ldy": 30}]},
                      {"at": 2.6, "props": [{"kind": "phone", "at": [23.0, 45.5], "s": 1.25, "night": True,
                                             "label": lab[1], "ldy": 30}]}]}


EN_TICK = ["Announced 17 Dec 2026 in Brussels", "Largest fine yet under the EU's Digital Services Act",
           "Missed orders: daily penalties up to 5% of daily global turnover",
           "TikTok says it will appeal in EU courts",
           "Sources: European Commission, Euronews, The Next Web"]
HI_TICK = ["17 Dec 2026, Brussels mein faisla", "EU ke Digital Services Act ka ab tak ka sabse bada jurmana",
           "Order na maana toh roz ka penalty, daily global kamai ka 5% tak",
           "TikTok EU court mein appeal karega",
           "Sources: European Commission, Euronews, The Next Web"]

en = {"format": "explain", "lang": "en", "handle": "@wor_lddecoded", "foot": "", "beats": [
    {"theme": "dark", "accent": "gold", "head": "*\u20ac1.9 BILLION* FINE",
     "vo": "Europe just fined TikTok one point nine billion euros... not for a video, but for how it keeps you scrolling.",
     "cap": "Europe just fined TikTok \u20ac1.9 billion... not for a video, but for how it keeps you scrolling.",
     "show": [hook_map("en")]},
    {"theme": "light", "head": "WHAT THE *EU* FOUND",
     "vo": "The EU says TikTok didn't properly check the harm of an endless feed... and videos that play on their own.",
     "cap": "The EU says TikTok didn't properly check the harm of an endless feed... and videos that play on their own.",
     "show": [feed_map("en", EN_TICK)]},
    {"theme": "light", "head": "WHAT MUST *CHANGE*",
     "vo": "Now it must change that in Europe... real screen breaks, and kids off the app at night.",
     "cap": "Now it must change that in Europe... real screen breaks, and kids off the app at night.",
     "show": [fix_map("en", EN_TICK)]},
    {"theme": "light", "head": "THE *DEADLINES*",
     "vo": "It has three months to pay... and till the end of May twenty twenty seven to send a plan.",
     "cap": "It has 3 months to pay... and till the end of May 2027 to send a plan.",
     "show": [{"type": "rules", "title": "WHAT HAPPENS NEXT",
               "items": ["Pay within 3 months", "Plan by end of May 2027", "Miss it: daily penalties"]}]},
    {"theme": "light", "head": "TIKTOK'S *SIDE*",
     "vo": "TikTok strongly disagrees... and will appeal in the EU courts.",
     "cap": "TikTok strongly disagrees... and will appeal in the EU courts.",
     "show": [{"type": "cards", "title": "BOTH SIDES",
               "rows": [["EU SAYS", "ADDICTIVE"], ["TIKTOK", "WILL APPEAL"]]}]},
    {"theme": "dark", "head": "",
     "vo": "Save this, and send it to someone who can't stop scrolling.",
     "cap": "Save this, and send it to someone who can't stop scrolling.",
     "show": [{"type": "save", "text": "SAVE + SHARE", "sub": "send it to someone who can't stop scrolling"}]}]}

hi = {"format": "explain", "lang": "hi", "handle": "@worlddecodedhindi", "foot": "", "beats": [
    {"theme": "dark", "accent": "gold", "head": "*\u20ac1.9 ARAB* KA FINE",
     "vo": "भारत में टिकटॉक बंद है... फिर भी ये ख़बर आपके लिए है। यूरोप ने उस पर एक दशमलव नौ अरब यूरो का जुर्माना लगाया है।",
     "cap": "Bharat mein TikTok band hai... phir bhi ye khabar aapke liye hai. Europe ne us par \u20ac1.9 arab ka jurmana lagaya hai.",
     "show": [hook_map("hi")]},
    {"theme": "light", "head": "JURMANA *KYUN*",
     "vo": "वीडियो के लिए नहीं... ऐप के डिज़ाइन के लिए। कभी ख़त्म न होने वाली फ़ीड, और अपने आप चलती वीडियो।",
     "cap": "Video ke liye nahi... app ke design ke liye. Kabhi khatam na hone wali feed, aur apne aap chalti video.",
     "show": [feed_map("hi", HI_TICK)]},
    {"theme": "light", "head": "AB *KYA* BADLEGA",
     "vo": "अब यूरोप में स्क्रीन ब्रेक देने होंगे... और रात में बच्चों को ऐप से दूर रखना होगा।",
     "cap": "Ab Europe mein screen break dene honge... aur raat mein bacchon ko app se door rakhna hoga.",
     "show": [fix_map("hi", HI_TICK)]},
    {"theme": "light", "head": "*DEADLINE* KYA HAI",
     "vo": "जुर्माना तीन महीने में भरना है... और प्लान मई दो हज़ार सत्ताईस के अंत तक।",
     "cap": "Jurmana 3 mahine mein bharna hai... aur plan May 2027 ke ant tak.",
     "show": [{"type": "rules", "title": "AAGE KYA HOGA",
               "items": ["3 mahine mein payment", "May 2027 tak plan", "Chooka toh roz penalty"]}]},
    {"theme": "light", "head": "TIKTOK KA *PAKSH*",
     "vo": "टिकटॉक इस फ़ैसले से असहमत है... और यूरोप की अदालत में अपील करेगा।",
     "cap": "TikTok is faisle se asahmat hai... aur Europe ki adaalat mein appeal karega.",
     "show": [{"type": "cards", "title": "DONO PAKSH",
               "rows": [["EU KEHTA", "ADDICTIVE"], ["TIKTOK", "APPEAL KAREGA"]]}]},
    {"theme": "dark", "head": "",
     "vo": "इसे सेव करो, और उसको भेजो जो स्क्रॉल करना बंद ही नहीं करता।",
     "cap": "Ise save karo, aur usko bhejo jo scroll karna band hi nahi karta.",
     "show": [{"type": "save", "text": "SAVE + SHARE", "sub": "usko bhejo jo scroll karna band nahi karta"}]}]}

for s, lang in ((en, "en"), (hi, "hi")):
    s["voice_files"] = [f"media/gold_voice/wd_tiktok_{lang}_{i}.mp3" for i in range(len(s["beats"]))]
    for bad in ("-", "\u2013", "\u2014"):
        for b in s["beats"]:
            for k in ("vo", "cap", "head"):
                assert bad not in b.get(k, ""), (lang, k, b.get(k))
        assert bad not in json.dumps([s.get("foot"), EN_TICK, HI_TICK], ensure_ascii=False), bad
    json.dump(s, open(os.path.join(HERE, f"wd_tiktok_{lang}.json"), "w"), ensure_ascii=False, indent=1)
    print(lang, sum(len(b["vo"].split()) for b in s["beats"]), "words", [len(b["head"]) for b in s["beats"]])
