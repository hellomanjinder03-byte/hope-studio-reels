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
        {"st": "stairs", "p": {"dir": "up", "peak": "HH", "dip": "HL"}, "pose": "point", "expr": "happy", "acts": [[0, "think", "neutral"], [0.3, "point", "happy"], [0.8, "cheer", "excited"]], "sym": [[0.05, "?"], [0.82, "spark"]],
         "signs": [{"id": "LOWS", "x": 0, "h": 600, "at": 0.1, "col": (0.99, 0.85, 0.3)}]},
        {"st": "end", "p": {"big": "4", "btn": "SAVE + SHARE"}, "pose": "wave", "expr": "excited", "acts": [[0, "wave", "happy"], [0.55, "cheer", "excited"]], "sym": [[0.58, "spark"]]},
    ],
    "en": {
        "handle": "@xauexplained",
        "hook": ["DAY 3: ONE GREEN DAY", "IS NOT A TREND"],
        "signs": {"TREND?": "TREND?", "DIRECTION": "DIRECTION", "UPTREND": "UPTREND", "DOWNTREND": "DOWNTREND",
                  "NO TREND": "NO TREND", "BREAK": "STAIRS BROKEN", "LOWS": "CHECK THE LOWS"},
        "p": {"0": {"sub": "3 KM"},
              "3": {"cross": "won", "label": "GOLD  H1  DOWNTREND"},
              "5": {"sub": "4 KM", "q": "Ever fought the trend?", "btn": "SAVE + SHARE"}},
        "cap": ["Day three. Aman saw one green day... and bought gold. Next morning, it fell.", "He never checked the trend. In an uptrend, price makes higher highs... and higher lows. Like stairs going up.", "A downtrend is the opposite. Lower highs... and lower lows. Stairs going down.", "Gold was in a downtrend. Aman bought one green candle, and the trend won.", "So before you buy, check the lows. Are they getting higher? If not, wait.", "Tomorrow, support and resistance. Save this, and tell me... have you ever fought the trend?"],
    },
    "hi": {
        "handle": "@xauexplainedhindi",
        "hook": ["DAY 3: EK GREEN DIN", "TREND NAHI HOTA"],
        "signs": {"TREND?": "TREND?", "DIRECTION": "DIRECTION", "UPTREND": "UPTREND", "DOWNTREND": "DOWNTREND",
                  "NO TREND": "KOI TREND NAHI", "BREAK": "SEEDHI TOOTI", "LOWS": "LOWS DEKHO"},
        "p": {"0": {"sub": "3 KM"},
              "3": {"cross": "jeet", "label": "GOLD  H1  DOWNTREND"},
              "5": {"sub": "4 KM", "q": "Kabhi trend se lade ho?", "btn": "SAVE + SHARE"}},
        "cap": ["Day 3. Aman ne ek green din dekha... aur gold khareed liya. Agli subah, gir gaya.", "Usne trend check nahi kiya. Uptrend mein price higher high... aur higher low banata hai. Upar jaati seedhiyan.", "Downtrend ulta hai. Lower high... aur lower low. Neeche jaati seedhiyan.", "Gold downtrend mein tha. Aman ne ek green candle khareedi, aur trend jeet gaya.", "To khareedne se pehle lows dekho. Upar ja rahe hain? Nahi, to ruko.", "Kal, support aur resistance. Ise save karo... aur batao, kabhi trend se lade ho?"],
        "vo": ["डे थ्री। अमन ने एक ग्रीन दिन देखा... और गोल्ड ख़रीद लिया। अगली सुबह, गिर गया।", "उसने ट्रेंड चेक नहीं किया। अपट्रेंड में प्राइस हायर हाई... और हायर लो बनाता है। ऊपर जाती सीढ़ियाँ।", "डाउनट्रेंड उल्टा है। लोअर हाई... और लोअर लो। नीचे जाती सीढ़ियाँ।", "गोल्ड डाउनट्रेंड में था। अमन ने एक ग्रीन कैंडल ख़रीदी, और ट्रेंड जीत गया।", "तो ख़रीदने से पहले लोज़ देखो। ऊपर जा रहे हैं? नहीं, तो रुको।", "कल, सपोर्ट और रेज़िस्टेंस। इसे सेव करो... और बताओ, कभी ट्रेंड से लड़े हो?"],
    },
}
