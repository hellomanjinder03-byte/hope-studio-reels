"""Aman Day 3: trend (higher highs, higher lows). Street journey style, owner approved idea 16 Dec 2026."""
UP = [100, 102, 101, 103.5, 102.5, 105, 104, 106.5, 105.5, 108]
DOWN = [108, 106, 107, 104.5, 105.5, 103, 103.8, 102, 102.5, 100.5, 101, 99.2]

EP = {
    "beats": [
        {"st": "milestone", "p": {"big": "3"}, "pose": "scratch", "expr": "confused", "close": 0.0, "acts": [[0, "scratch", "confused"], [0.55, "shrug", "worried"]], "sym": [[0.05, "?"], [0.65, "sweat"]],
         "signs": [{"id": "TREND?", "x": 270, "h": 160, "at": 0.75, "col": (0.99, 0.85, 0.3)}]},
        {"st": "stairs", "p": {"dir": "up", "peak": "HH", "dip": "HL"}, "pose": "point", "expr": "excited", "acts": [[0, "think", "neutral"], [0.25, "point", "happy"], [0.75, "cheer", "excited"]], "sym": [[0.77, "spark"]],
         "signs": [{"id": "UPTREND", "x": 0, "h": 600, "at": 0.2, "col": (0.16, 0.72, 0.42), "fg": (1, 1, 1)}]},
        {"st": "stairs", "p": {"dir": "down", "peak": "LH", "dip": "LL"}, "pose": "point", "expr": "worried", "acts": [[0, "point", "neutral"], [0.5, "idle", "worried"]], "sym": [[0.55, "sweat"]],
         "signs": [{"id": "DOWNTREND", "x": 0, "h": 600, "at": 0.08, "col": (0.90, 0.27, 0.30), "fg": (1, 1, 1)}]},
        {"st": "board", "p": {"path": DOWN, "seed": 5, "draw_to": 0.55,
                              "tags": [{"i": 5, "t": "AMAN", "col": (0.26, 0.48, 0.92)}]},
         "pose": "phone", "expr": "happy", "close": 0.84, "acts": [[0, "phone", "happy"], [0.8, "idle", "shocked"]], "sym": [[0.8, "!"]]},
        {"st": "stairs", "p": {"dir": "up", "peak": "HH", "dip": "HL"}, "pose": "point", "expr": "happy", "close": 0.8, "acts": [[0, "point", "neutral"], [0.72, "idle", "shocked"]], "sym": [[0.72, "!"]],
         "signs": [{"id": "BREAK", "x": 0, "h": 600, "at": 0.6, "col": (0.90, 0.27, 0.30), "fg": (1, 1, 1)}]},
        {"st": "end", "p": {"big": "4", "btn": "SAVE + SHARE"}, "pose": "wave", "expr": "excited", "acts": [[0, "wave", "happy"], [0.55, "cheer", "excited"]], "sym": [[0.58, "spark"]]},
    ],
    "en": {
        "handle": "@xauexplained",
        "hook": ["DAY 3: ONE GREEN DAY", "IS NOT A TREND"],
        "signs": {"TREND?": "TREND?", "DIRECTION": "DIRECTION", "UPTREND": "UPTREND", "DOWNTREND": "DOWNTREND",
                  "NO TREND": "NO TREND", "BREAK": "STAIRS BROKEN"},
        "p": {"0": {"sub": "3 KM"},
              "3": {"cross": "won", "label": "GOLD  H1  DOWNTREND"},
              "4": {"broken": "broken"},
              "5": {"sub": "4 KM", "q": "Ever fought the trend?", "btn": "SAVE + SHARE"}},
        "cap": ["Day three. Aman saw one green day... and bought gold. The next morning, it fell.", "Here's what he missed. An uptrend climbs like stairs. Each high higher... each dip higher too.", "A downtrend is the same stairs... going down.", "That's where Aman was. One green candle in a falling market. The trend won.", "So watch the last step. If price breaks below it, the stairs are broken. Wait.", "Tomorrow, support and resistance. Save this... and tell me, have you ever fought the trend?"],
    },
    "hi": {
        "handle": "@xauexplainedhindi",
        "hook": ["DAY 3: EK GREEN DIN", "TREND NAHI HOTA"],
        "signs": {"TREND?": "TREND?", "DIRECTION": "DIRECTION", "UPTREND": "UPTREND", "DOWNTREND": "DOWNTREND",
                  "NO TREND": "KOI TREND NAHI", "BREAK": "SEEDHI TOOTI"},
        "p": {"0": {"sub": "3 KM"},
              "3": {"cross": "jeet", "label": "GOLD  H1  DOWNTREND"},
              "4": {"broken": "toot"},
              "5": {"sub": "4 KM", "q": "Kabhi trend se lade ho?", "btn": "SAVE + SHARE"}},
        "cap": ["Day 3. Aman ne bas ek green din dekha... aur gold khareed liya. Agli subah, gold gir gaya.", "Usse kya chhoot gaya? Uptrend seedhiyon jaisa chadhta hai. Har high thoda upar... har dip bhi thoda upar.", "Downtrend wahi seedhiyan hain... bas neeche jaati hui.", "Aman wahin tha. Girte market mein ek green candle. Trend jeet gaya.", "Aakhri seedhi pe nazar rakho. Price uske neeche toota, to seedhi toot gayi. Ruko.", "Kal, support aur resistance. Ise save karo... aur batao, kabhi trend se lade ho?"],
        "vo": ["डे थ्री। अमन ने बस एक ग्रीन दिन देखा... और गोल्ड ख़रीद लिया। अगली सुबह, गोल्ड गिर गया।", "उससे क्या छूट गया? अपट्रेंड सीढ़ियों जैसा चढ़ता है। हर हाई थोड़ा ऊपर... हर डिप भी थोड़ा ऊपर।", "डाउनट्रेंड वही सीढ़ियाँ हैं... बस नीचे जाती हुई।", "अमन वहीं था। गिरते मार्केट में एक ग्रीन कैंडल। ट्रेंड जीत गया।", "आख़िरी सीढ़ी पे नज़र रखो। प्राइस उसके नीचे टूटा, तो सीढ़ी टूट गई। रुको।", "कल, सपोर्ट और रेज़िस्टेंस। इसे सेव करो... और बताओ, कभी ट्रेंड से लड़े हो?"],
    },
}
