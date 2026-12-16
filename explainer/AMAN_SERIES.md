> ARENA STYLE IS THE SERIES STYLE FROM DAY 3 (owner approved 17 Dec 2026 00:02: "this is very good, keep the other reels like that").
> Build every new episode with arena.py: copy arena_eps/aman_day04.py (beats are small functions; Bull = buyers lifts green
> candles, Bear = sellers slams red ones, Aman between them). Open on Aman's painful moment, live counters on the spoken
> word, terms taught step by step with comparisons (QA.md "TEACH IT STEP BY STEP"), full words before codes, one rule,
> SAVE + SHARE at the end, next day teaser. 35 to 40 s. Check stills of EVERY beat before the full render.
> The old street engine (street.py) is retired for new episodes.

> OWNER RULE 16 Dec 2026: every reel 45 s or less (lessons 35 to 40 s); the save + share line moves to the END (no early save line). See QA.md.

# "Gold from Zero: 30 Days with Aman" (story series, both gold pages)

## FROM DAY 3: STREET JOURNEY STYLE (owner approved 16 Dec 2026, after studying @tradewith_gopal "Day 1 of 30")
Every episode from Day 3 is made with explainer/street.py (episode file explainer/street_eps/aman_dayNN.py, copy
aman_day03.py): Aman, with AMAN on his tee, rides his scooter down one bright street; each idea is a STATION
(milestone, flag, board, stairs, range, kiosk, end; add new station types to street.py when a topic needs one,
e.g. floors and ceilings for support and resistance); signboards pop on the spoken word; the payoff hook headline
is on screen from frame 1; ends with tomorrow's topic, a comment question and FOLLOW. OWNER FIX (16 Dec): while a
stairs/range/kiosk station explains, the street fades back and the station sits on a clean teaching panel; any new
station type that explains must use the same clean panel (no busy buildings behind tags or text).
English voice el_voice (Brian), Hindi el_voice_hi voice="viraj". Voice files aman_dayNN_<lang>_<i>.mp3.
Render: python3 street.py aman_dayNN <lang> out.mp4, teaser.py, then the QA.md gate (qa_sheet.py MOTION PASS).
Day 3 (trend) is made and queued for 17 Dec 17:47.
AMAN ACTING (owner, 16 Dec: "Aman can be better", chose bigger and more acting): every beat gets "acts"
[[fraction, pose, expr], ...] so his pose and face change with the words (think, point, cheer, shrug, scratch, phone,
wave; happy, excited, proud, worried, confused, shocked, neutral), "sym" reaction pops beside his head (?, !, sweat,
spark), and the 2 or 3 big moments get "close": fraction (camera opens tight on his face, holds, pulls back). Put
close-ups right AFTER the action they react to (after the stairs break, after the trade fails), never over it.
Copy street_eps/aman_day03.py.

Owner approved 14 Dec 2026 after studying @the_money_monk01's Raju series (1.8M plays). We copy the IDEA (a relatable
beginner, daily episodes, a story people follow), never their character, art, names or lines.

Aman: 22, just finished college, first job, teal jacket, white tee with a gold candle logo (story.py draws him).
Trailer posted 14 Dec. Day 1 is made and queued (posts 15 Dec, evening slot). Then ONE episode a day, in order.

## Every episode (spec "format": "story", files gold_specs/aman_dayNN_en.json and _hi.json)
Copy the structure of gold_specs/aman_day01_en.json exactly:
1. "room" scene: name "DAY N", sub = topic in 2 or 3 words, Aman in a fitting pose/expr. Story hook: what Aman did or
   felt today, usually a beginner mistake the viewer has made too ("Aman bought the first green candle he saw...").
2. 3 or 4 "chart" scenes on the episode's "path": the concept shown step by step with tags, levels and arrows,
   Aman reacting (expr confused, then shocked, then happy). Always the hidden WHY in plain words.
3. "rules" scene: 3 or 4 short items; the voice walks through them: "First... Second... Third...".
4. "follow" scene: day = N+1, a one line teaser for tomorrow's topic, "Follow, so you don't miss Day N+1".
Voice: natural storyteller, talks to "you", short sentences, 35 to 40 seconds (HARD CAP 45 s, see QA.md). Hindi in Devanagari "vo" plus Hinglish
"cap", trading words in English. English voiced with el_voice (Brian), Hindi with el_voice_hi(..., voice="viraj") and "voice_files" set, like Day 1.
Caption: "Day N of 30: <topic>" hook line, 2 lines of story, the rules, "Follow for Day N+1", education only line.
Scenes available: sky, room, jargon, board, together, climb, follow, chart, rules (see story.py).

## Curriculum (zero to confident, one per day)
1 Reading candles (done)        2 Why long wicks matter         3 Trend: higher highs, higher lows
4 Support and resistance        5 Timeframes: H4, H1, M15       6 Pips and lot size on gold
7 The stop loss: why and where  8 The 1% risk rule              9 Risk to reward 1:2
10 Sessions: Asia, London, NY   11 News days (CPI, NFP)          12 Fake breakouts
13 Liquidity: equal highs/lows  14 Stop hunts (sweeps)           15 Break of structure
16 Buying the pullback          17 Fair value gaps               18 Order blocks, simply
19 Round numbers                20 The dollar (DXY) and gold     21 Spread and slippage
22 The trading journal          23 Revenge trading               24 Overtrading
25 Your first trading plan      26 Backtesting                   27 Demo before live
28 Prop firm rules              29 One full trade, start to end  30 Graduation: what next


EARLY SHARE LINE (owner rule 15 Dec 2026): right after the opening hook of every episode, Aman or the narrator says "Save this, or send it to yourself or a friend, so you don't lose it" (Hindi: "Ise abhi save karo, ya khud ko ya kisi dost ko bhej do, taaki ye kho na jaaye"). See GOLD_RUNBOOK.md.

## OPENING (perf check 16 Dec 2026): Aman Day 1 and Day 2 hold only 7 to 9 s on average, the lowest of all our reels.
Open each new episode on the painful moment itself, moving: the chart doing the thing to Aman (price falling after he
bought, the wick taking his stop) with the hook headline, then cut to Aman reacting. Never open on a still face.
