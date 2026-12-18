"""World Decoded: the US starts automatic draft registration for men 18 to 25 (takes effect 18 Dec 2026).
English (@wor_lddecoded) = global angle, light US maps; Hindi (@worlddecodedhindi) = India's angle (green card
holders on the list, F1 and H1B visa holders left out), its own build: dark full screen maps, India to US flight,
different props, camera moves and cards (owner 18 Dec: no shared videos between pages).
Writes gold_specs/wd_draft_en.json and wd_draft_hi.json.
Facts (each in two or more sources: Military.com 16 Dec, Fox LA / Fox 5 NY, National Herald, India Weekly, WSJ via
India Weekly): Section 535 of the FY2026 NDAA (signed 18 Dec 2025) makes the Selective Service register eligible men
automatically from 18 Dec 2026 (agenda lists 19 Dec); men from 18 until they turn 26; male US citizens incl. those
living abroad and male immigrants living in the US; nonimmigrants who keep lawful status (F1 students, H1B workers)
are exempt; women not covered; about 4 million eligible men were unregistered at the end of 2025; no draft is
happening: Congress and the president would have to act; not registering could mean up to 5 years in prison or a
$250,000 fine, and loss of federal jobs, student aid and citizenship eligibility; it is unclear whether men will be
notified. Last US draft ended 1973 (Selective Service history)."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
US = [-126.0, 22.0, -66.0, 52.0]
DC = [-77.04, 38.9]
HIDE = {"label": " ", "dy": -9999}
IND_FLAG = [[1.0, 0.6, 0.2], [1.0, 1.0, 1.0], [0.07, 0.53, 0.03]]


def hl(codes, col, at=0.0):
    return dict({"at": at, "hl": codes, "col": col}, **HIDE)


EN_TICK = ["Takes effect 18 Dec 2026", "Ages 18 until 26", "Citizens abroad and immigrants in the US included",
           "Visa holders who keep their status: not added", "Penalty for not registering: up to 5 years or a $250,000 fine", "No draft is happening",
           "Sources: Military.com, Fox News, Wall Street Journal"]
HI_TICK = ["18 Dec 2026 se laagu", "Umar 18 se 26 se pehle tak", "Green card wale list mein",
           "F1 aur H1B status sahi hai toh bahar", "Koi draft abhi nahi ho raha",
           "Sources: Military.com, Fox News, National Herald"]

# ---------------- ENGLISH: light US maps, crowds, counter, Capitol ----------------
en_hook = {"type": "map", "full": True, "dark": True, "view": US,
           "cams": [[0, [-170.0, -5.0, -20.0, 75.0]], [2.2, US]], "cam_dur": 1.6,
           "steps": [hl(["USA"], "blue", 0.2),
                     {"at": 2.6, "props": [{"kind": "crowd", "n": 5, "at": [-97.0, 34.0], "s": 1.7, "col": "slate"}]},
                     {"on": "million", "props": [{"kind": "counter", "at": [-97.0, 43.5], "value": 4, "suffix": " MILLION",
                                            "col": "gold", "size": 60, "dur": 1.0, "label": "NEVER SIGNED UP"}]}]}

en_who = {"type": "map", "tall": True, "view": US, "ticker": EN_TICK,
          "steps": [hl(["USA"], "slate"),
                    {"at": 0.2, "props": [{"kind": "crowd", "n": 4, "at": [-100.0, 40.0], "s": 1.7, "col": "gold",
                                           "label": "AGE 18 TO 25", "ldy": 34}]},
                    {"on": "abroad", "props": [{"kind": "plane", "path": [[-76.0, 40.0], [-68.0, 47.0]], "s": 0.9,
                                           "speed": 0.35}]},
                    {"on": "abroad", "pin": [-73.5, 42.0], "label": "EVEN ABROAD", "col": "blue", "dx": -150, "dy": -30},
                    {"on": "immigrants", "props": [{"kind": "doc", "at": [-115.0, 34.5], "s": 1.6, "label": "IMMIGRANTS",
                                           "ldy": 40}]}]}

en_why = {"type": "map", "tall": True, "view": US, "ticker": EN_TICK,
          "steps": [hl(["USA"], "slate"),
                    {"at": 0.3, "props": [{"kind": "doc", "at": [-104.0, 41.0], "s": 1.8, "label": "SIGN UP YOURSELF",
                                           "ldy": 44}]},
                    {"on": "skipping", "props": [{"kind": "clock", "at": [-100.0, 33.0], "s": 1.8, "label": "UP TO 5 YEARS",
                                           "ldy": 38}]}]}

en_draft = {"type": "map", "tall": True, "view": US, "ticker": EN_TICK,
            "steps": [hl(["USA"], "slate"),
                      {"at": 0.2, "props": [{"kind": "soldier", "n": 3, "at": [-100.0, 37.0], "s": 1.6,
                                             "col": "slate", "label": "NO DRAFT NOW", "ldy": 36}]},
                      {"on": "congress", "pin": DC, "label": "CONGRESS", "col": "red", "dx": -40, "dy": -10},
                      {"on": "congress", "props": [{"kind": "building", "at": [-81.0, 35.5], "s": 1.5, "col": "white"}]},
                      {"on": "last", "badge": "LAST DRAFT ENDED IN 1973", "col": "ink", "badge_y": 1230}]}

en = {"format": "explain", "lang": "en", "handle": "@wor_lddecoded", "foot": "", "beats": [
    {"theme": "dark", "accent": "gold", "head": "*AUTO* DRAFT LIST",
     "vo": "From today, America adds young men to its draft list automatically... about four million never signed up.",
     "cap": "From today, America adds young men to its draft list automatically... about 4 million never signed up.",
     "show": [en_hook]},
    {"theme": "light", "head": "WHO GETS *ADDED*",
     "vo": "Men from eighteen to twenty five... citizens, even abroad, and immigrants in the US.",
     "cap": "Men from 18 to 25... citizens, even abroad, and immigrants in the US.",
     "show": [en_who]},
    {"theme": "light", "head": "THE *EXCEPTIONS*",
     "vo": "Not on it? Women... and visa holders who keep their status.",
     "cap": "Not on it? Women... and visa holders who keep their status.",
     "show": [{"type": "cards", "title": "NOT ADDED",
               "rows": [["WOMEN", "EXEMPT"], ["STUDENT VISA", "EXEMPT"], ["WORK VISA", "EXEMPT"]]}]},
    {"theme": "light", "head": "WHAT *CHANGED*",
     "vo": "Before, men signed up themselves... skipping it could mean up to five years in prison.",
     "cap": "Before, men signed up themselves... skipping it could mean up to 5 years in prison.",
     "show": [en_why]},
    {"theme": "light", "head": "IS IT A *DRAFT*?",
     "vo": "So is this a draft? No... that needs Congress and the president. The last draft ended in nineteen seventy three.",
     "cap": "So is this a draft? No... that needs Congress and the president. The last draft ended in 1973.",
     "show": [en_draft]},
    {"theme": "dark", "head": "",
     "vo": "Save this, and send it to a guy who's eighteen to twenty five.",
     "cap": "Save this, and send it to a guy who's 18 to 25.",
     "show": [{"type": "save", "text": "SAVE + SHARE", "sub": "send it to a guy who's 18 to 25"}]}]}

# ---------------- HINDI: dark full maps, India to US flight, green card doc, flags ----------------
WIDE = [-135.0, -10.0, 100.0, 72.0]
hi_hook = {"type": "map", "full": True, "dark": True, "view": US,
           "cams": [[0, WIDE], [3.0, US]], "cam_dur": 1.8,
           "steps": [hl(["IND"], "orange", 0.1), hl(["USA"], "blue", 0.6),
                     {"at": 0.3, "props": [{"kind": "plane", "path": [[77.0, 28.0], [20.0, 55.0], [-74.0, 41.0]],
                                            "s": 1.0, "loop": False, "speed": 0.4}]},
                     {"at": 3.4, "props": [{"kind": "flag", "at": [-99.0, 38.5], "s": 2.2, "stripes": IND_FLAG}]},
                     {"at": 3.9, "props": [{"kind": "crowd", "n": 3, "at": [-97.0, 32.0], "s": 1.8, "col": "sand"}]}]}

hi_list = {"type": "map", "full": True, "dark": True, "view": [-110.0, 20.0, -68.0, 50.0], "ticker": HI_TICK, "ticker_y": 1170,
           "from": US,
           "steps": [hl(["USA"], "blue"),
                     {"at": 0.3, "props": [{"kind": "crowd", "n": 4, "at": [-97.0, 36.0], "s": 1.8, "col": "gold",
                                            "label": "US CITIZEN 18 SE 25", "ldy": 46}]},
                     {"on": "green", "props": [{"kind": "doc", "at": [-84.0, 30.5], "s": 1.8, "label": "GREEN CARD",
                                            "ldy": 52},
                                           {"kind": "flag", "at": [-92.0, 30.0], "s": 1.5, "stripes": IND_FLAG,
                                            "delay": 0.3}]}]}

hi_cit = {"type": "map", "full": True, "dark": True, "view": [-92.0, 28.0, -68.0, 46.0], "ticker": HI_TICK, "ticker_y": 1170,
          "from": [-110.0, 20.0, -68.0, 50.0],
          "steps": [hl(["USA"], "slate"),
                    {"at": 0.4, "props": [{"kind": "doc", "at": [-81.0, 37.0], "s": 2.0, "label": "CITIZENSHIP",
                                           "ldy": 58}]},
                    {"at": 2.6, "props": [{"kind": "crowd", "n": 3, "at": [-85.0, 34.0], "s": 1.7, "col": "sand"}]}]}

hi_draft = {"type": "map", "full": True, "dark": True, "view": [-86.0, 32.0, -68.0, 45.0], "ticker": HI_TICK, "ticker_y": 1170,
            "from": [-100.0, 25.0, -66.0, 50.0],
            "steps": [hl(["USA"], "slate"),
                      {"at": 0.3, "pin": DC, "label": "WASHINGTON", "col": "red", "dx": 0, "dy": 0},
                      {"at": 0.6, "props": [{"kind": "building", "at": [-76.0, 37.3], "s": 1.6, "col": "white"}]},
                      {"on": "nahi", "props": [{"kind": "soldier", "n": 3, "at": [-80.5, 37.6], "s": 1.5,
                                             "col": "slate", "label": "BHARTI NAHI", "ldy": 36}]}]}

hi = {"format": "explain", "lang": "hi", "handle": "@worlddecodedhindi", "foot": "", "beats": [
    {"theme": "dark", "accent": "gold", "head": "*VISA* WALE SAFE?",
     "vo": "अमेरिका आज से जवान लड़कों को ड्राफ़्ट लिस्ट में अपने आप जोड़ रहा है... तो भारतीयों का क्या?",
     "cap": "America aaj se jawan ladkon ko draft list mein apne aap jod raha hai... toh Bharatiyon ka kya?",
     "show": [hi_hook]},
    {"theme": "dark", "accent": "gold", "head": "LIST MEIN *KAUN*",
     "vo": "अठारह से पच्चीस साल के अमेरिकी नागरिक... और ग्रीन कार्ड वाले भारतीय भी।",
     "cap": "18 se 25 saal ke American citizen... aur green card wale Bharatiya bhi.",
     "show": [hi_list]},
    {"theme": "light", "head": "*RAHAT* KISKO",
     "vo": "एफ़ वन स्टूडेंट और एच वन बी वाले... स्टेटस सही है, तो बाहर हैं।",
     "cap": "F1 student aur H1B wale... status sahi hai, toh bahar hain.",
     "show": [{"type": "rules", "title": "LIST SE BAHAR",
               "items": ["F1 student visa", "H1B work visa", "Shart: status sahi ho"]}]},
    {"theme": "dark", "accent": "gold", "head": "*GREEN CARD* WALE",
     "vo": "ग्रीन कार्ड वाले ध्यान दें... रजिस्ट्रेशन न हुआ, तो नागरिकता पर असर पड़ सकता है।",
     "cap": "Green card wale dhyan dein... registration na hua, toh citizenship par asar pad sakta hai.",
     "show": [hi_cit]},
    {"theme": "dark", "accent": "gold", "head": "KYA YE *BHARTI* HAI?",
     "vo": "तो क्या ये फ़ौज की भर्ती है? नहीं... उसके लिए कांग्रेस और राष्ट्रपति का अलग फ़ैसला चाहिए।",
     "cap": "Toh kya ye fauj ki bharti hai? Nahi... uske liye Congress aur President ka alag faisla chahiye.",
     "show": [hi_draft]},
    {"theme": "light", "head": "",
     "vo": "इसे सेव करो, और अमेरिका वाले दोस्त को भेजो।",
     "cap": "Ise save karo, aur America wale dost ko bhejo.",
     "show": [{"type": "save", "text": "SAVE KARO, SHARE KARO", "sub": "America wale dost ko bhejo"}]}]}

for s, lang in ((en, "en"), (hi, "hi")):
    s["voice_files"] = [f"media/gold_voice/wd_draft_{lang}_{i}.mp3" for i in range(len(s["beats"]))]
    blob = json.dumps(s, ensure_ascii=False)
    for bad in ("\u2013", "\u2014"):
        assert bad not in blob, bad
    for b in s["beats"]:
        for k in ("vo", "cap", "head"):
            assert "-" not in b.get(k, ""), (lang, k, b.get(k))
    assert "-" not in json.dumps([EN_TICK, HI_TICK]), "dash in ticker"
    json.dump(s, open(os.path.join(HERE, f"wd_draft_{lang}.json"), "w"), ensure_ascii=False, indent=1)
    print(lang, sum(len(b["vo"].split()) for b in s["beats"]), "words", [len(b["head"]) for b in s["beats"]])
