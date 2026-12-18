# MARKET NEWS ANIMATION PAGE (new English page, owner decided 18 Dec 22:39)
Reference: @investinganimations (studied 18 Dec). Owner: "same level of animations and same type of content".
Account: @money.animated, name "What If Money | Animated" (connected 18 Dec 23:39, page key `mk`, Composio instagram_colin-thoric, IG id 40796511143330769).
Posts: 2 a day (owner chose the mix 18 Dec 22:55):
- 09:30 slot: a "WHAT IF" investing reel (their signature hook). Investing scenarios with real numbers, NO real people acting or talking in invented scenes.
  Ideas: What if you put $1,000 in gold in 2000? What if everyone pulled their money from the banks tomorrow? What if the dollar lost its place as the world currency? What if you invested $10 a day from age 20? What if gold hit $10,000? What if you bought Bitcoin with your first salary?
- 18:30 slot: the big market news of the day explained, or a timeless money / scam story on quiet days (their most shared format).

## What the reference proves (their own numbers, 18 Dec)
| reel | views | shares | type |
|---|---|---|---|
| DfpTXiGoT3L "Nvidia's CEO got fired" | 1.31M | 17.4K | breaking news explained, 51 s |
| DgkXzFoqz5t "When will Bitcoin bottom?" | 1.10M | 14.2K | crash + history + range, 86 s |
| DgYHdh0oNOO "The smartest scammer" | 722K | 13.7K | money story, 1,024 people halving to one, 62 s |
| DgUD1EJotKw US market moves to 23 hour trading | 399K | 4.9K | news |
| "What if Elon hires Jensen" type | 130K to 650K | 0.4K to 3.4K | made up scenarios with real people: WEAK for shares, we do not make these |

## Look (match this level)
- Big two colour headline at the top on the first frame ("NVIDIA'S CEO" white / "GOT FIRED" red), karaoke caption at the bottom with the key word in gold.
- A new picture every 2 to 4 s: data cards (ticker with a big red or green %, market clock "opens 9:30 am", calendar page, earnings podium, revenue then vs now), phone screen mockups (portfolio app, notifications, chat), data grids (squares that halve), office / boardroom scenes.
- Dark navy background, one spotlight on the hero, colour only for meaning (red down, green up, gold = the key number).
- People: GENERIC characters only ("the CEO", "the board", "the trader", "Matt"). Never a caricature or likeness of a real person, never a real person saying invented lines. Company names and real numbers are fine; no company logos, use the name in plain type.
- NO HIGGSFIELD (owner has no subscription, 18 Dec): everything is built in our own engines, no paid AI video.
- Engines: director (3D scenes, phones, rooms), split.py / paper.py for charts and cards, depth3d.py fallback. VOICE = LIAM (owner picked 18 Dec 22:46 from 14 samples): `el_voice(name, texts, voice_id="TX3LPaxmHKxFdv7VOQHJ", calm=True)`, never Brian on this page. Short punchy sentences, questions, about 150 words a minute like the reference. PRESENTATION.md rules.


## LOOK LOCK (owner, 18 Dec 22:51: "I love the colors they are using and the type of details")
Palette, measured from their frames (guides: /tmp swatch also in media/news_palette.png):
BASE #0D0C14 (75% of every frame) · NIGHT #121421 · NAVY #1A2443 · PAPER #EDECE2 (headlines, captions) · GOLD #D2AC61 (key word,
key number, warm spotlights) · BRONZE #AA824A · RED #F04E61 (money down) · WINE #AB3E4D (red glows) · LIME #6FA20F (money up, tech) ·
SAGE #9BAB91 (small labels). Never pure black, never pure white, never neon blue.
Detail kit (every scene has 3 to 5 of these, like theirs):
- night city through a window: a grid of lit windows, some warm, some off; skyline silhouettes
- a warm spotlight cone from above with dust floating in it, a soft pool of light on the floor
- small labelled props: a name plaque on a desk, a box of belongings, a stack of folders, a calculator, a calendar page, a wall clock
- data cards with a thin glowing border, the big number in the middle, 3 or 4 small sub cards underneath (other tickers with their %)
- a tiny tag above the main card ("TODAY · PREMARKET", "REPORTS: BOARD MOVED TO OUST HIM") in small caps
- two line headline at the top: line 1 PAPER, line 2 the GOLD or RED or LIME word
- karaoke caption at the bottom, the spoken key word in GOLD
- soft vignette, light film grain, everything slightly rim lit

## Rules
- 45 s max (all pages rule). Hook = the payoff ("Nvidia's CEO just got fired. $500 billion gone before the market opened").
- NEWS ACCURACY: every number, date and name is checked against at least two sources published that day before the reel is built, and again before posting. If a fact cannot be confirmed, the reel does not post. Write the sources in the queue item ("sources").
- End: one question that makes people comment ("Would you still trust Nvidia without him?") + the one box COMMENT <WORD> + SHARE with a free one page guide (guide.py) where a guide fits; otherwise SAVE + SHARE.
- Caption ends "Not financial advice." No hashtags walls (3 max).

## STUDIO (nightly, 2 reels)
1. Search the day's biggest market stories (stocks, crypto, gold, big CEOs, rate decisions) and pick the one people will talk about most. Check facts (two sources).
2. Second reel: next unused row of STORIES below, or a second news story if the day is huge.
3. Build, QA (qa_sheet.py MOTION PASS, frame check, safe areas), push to reel-videos `mk/`, queue in mk_queue.json with slots 09:30 and 18:30 Dubai.

## STORIES (timeless money stories, in order)
| status | idea |
|---|---|
| next | The smartest scammer: 1,024 people, half get "up", half get "down", ten days later one man thinks you are a genius (reference DgYHdh0oNOO, our own characters and phone UI) |
| next | Why your cash loses money every year (inflation, $10,000 shrinks) |
| next | The $1 that became $1,000,000: what compounding really looks like day by day |
| next | How a "guaranteed 10% a month" scheme pays early investors with new money (Ponzi, step by step) |

## POSTER (scheduled 09:27 and 18:27 Dubai)
1. Pull main. Read mk_queue.json. Take the FIRST item with posted null whose not_before (Dubai time) has passed. None: reply "mk queue: nothing due" and stop.
2. Composio workbench: exec pipeline.py from GitHub raw, setup(). Confirm ACC["mk"] username is money.animated.
   url = https://raw.githubusercontent.com/hellomanjinder03-byte/hope-studio-reels/<sha>/<video>; cid = reel_container("mk", caption, url); reel_finish("mk", cid).
   Then in a NEW cell story_post("mk", story_url) with the item's story teaser (repeat with sid on WAIT). Never the full reel.
3. If a publish errors, check recent_posts("mk") before any retry so nothing posts twice. Never use COMPOSIO_PROXY_EXECUTE for Instagram.
4. Mark posted with time and permalink, commit, push (pull --rebase first).

## STUDIO (nightly 02:41 Dubai, 2 reels)
Keep 4 unposted items waiting. If 4 or more are unposted, stop ("queue full").
Each night make ONE "What if" reel (slot what_if, not_before <date> 09:00) and ONE news or money story reel (slot news_story, not_before <date> 18:00):
- Engine: mk.py with a new mk_eps/<id>.py, copying the craft of mk_eps/trillion.py and mk_eps/scam.py (the owner approved both, 18 Dec). Voice Liam via el_voice(..., voice_id="TX3LPaxmHKxFdv7VOQHJ").
- News: the biggest market story of the day, facts checked against two sources published that day, sources listed in the queue item. Stories: next unused row of STORIES, or a remake of a high share reel from @investinganimations with our own characters.
- No real people as characters, no invented quotes from real people, no logos. 45 s max (tempo 1.05, tail 1.2).
- Render, loudnorm to -14 LUFS, re-encode crf 23 maxrate 8M (GitHub 100 MB limit), qa_sheet.py MOTION PASS, look at the QA sheet and fix overlaps, teaser.py for the story, push to reel-videos mk/, append to mk_queue.json with a caption (hook line, 2 short paragraphs, comment question, "Not financial advice.", 3 hashtags max, no hyphens or dashes).
