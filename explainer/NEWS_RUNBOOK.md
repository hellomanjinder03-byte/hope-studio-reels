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
| DONE 20 Dec (mk_eps/brothers.py, queued 21 Dec 18:00) | FOUR BROTHERS, SAME $1,000 (richcardboard DfwtwhuJY-3, 5.9M views, 167K shares, 145 s): father gives 4 sons $1,000 each for a milk business. Son 1 buys 1 cow, $5 milk a day = $1,825 a year (organic growth). Son 2 rents 5 cows at $200 a year = $9,125 (lease financing). Son 3 rents 5, sells a year of milk upfront at 80% to the buyer for $7,300, rents 36 more: 41 x 365 x 5 x 0.8 = $59,860 (revenue based financing). Son 4 pools all $4,000: 20 cows, $29,200 upfront, 146 more, borrows $50,000 on the contracts, 250 more: 416 x 365 x 5 x 0.8 = $607,360 (group leverage). End: same $1,000, mindset was the difference, "Which son are you? Comment 1, 2, 3 or 4". Must fit 45 s: one line per son + the big number, cows filling the field as a counter; add a one line warning that leverage also multiplies losses |
| next (owner sent 19 Dec 12:51, build with four brothers) | ONE INCOME VS FIVE INCOMES (motionhabitsclub Dg43Gd9oTJZ, 308K likes, 36 s, song only, no voice): two men sit on platforms held up by glass pillars full of cash. Left: one pillar, WORK, he lounges with the TV. Right: WORK, then he builds SKILL, REAL ESTATE, INVESTMENTS, SOCIALS, a pillar at a time, his platform rises, counter '1 INCOME' vs '5 INCOMES'. Then left's WORK pillar is pulled out (job lost): 0 INCOMES, his platform drops onto a SAVINGS pillar that drains $5,000, $4,160, $2,600, $1,220, $180, $0. Right also loses WORK but still has 4 and stays up. Twist: right climbs down a ladder, sits with him and teaches a SKILL, left gets 1 INCOME back. OUR VERSION: same staging with our own characters, Liam narration (original is a song, never use its audio or lyrics), constant motion, hook = the pillar being pulled. 45 s max |
| DONE 18 Dec (posted as the first story reel) | The smartest scammer: 1,024 people, half get "up", half get "down", ten days later one man thinks you are a genius (reference DgYHdh0oNOO, our own characters and phone UI) |
| next (owner sent 18 Dec 23:48) | THE KID WHO CHEATS MIGHT END UP RICHEST (innerthinkings Df25E6JTO_3, 276K likes, 81 s): a kid never studies but knows every gap: which teacher leaves the grading sheet out, who trades notes for chips, three hours hiding answers in a gum wrapper for a 15 minute test; he is not lazy, he is learning how systems work; one day it clicks and he hunts problems people pay to fix. OUR ANGLE: do not praise cheating. Keep the twist (the energy he puts into shortcuts is a skill) and land it on: point that brain at real problems people will pay for. 45 s |
| next, SCOUT 20 Dec | BUY, BORROW, DIE (ifnomics Df6_thAI7pv, 140,838 shares / 528K likes, 6.2M views, 229 s): a $100,000 salary loses about 25 to 30% before it reaches the bank, yet the richest can legally owe almost no income tax. The playbook: BUY assets (shares, property) and never sell, so there is no income and no tax; the assets grow; BORROW against them at low interest to live (a loan is not income); when they DIE the heirs get the assets at today's value (US "step up in basis") so the old gains are never taxed. Salary taxed up to 37%, gains only when sold. OUR VERSION: no real names (the original cites 2021 leaked IRS files about named billionaires: say "some of the richest people" only), two characters: SALARY man (tax bite every payday, counter shrinks) vs ASSET owner (stack grows, borrows cash from a bank against it, never sells); 3 big stamped words BUY, BORROW, DIE; honest lines: it works only with big assets, loans cost interest and can be called if assets fall, US rules (check every rate the day it is made); end "Which side of the tax code are you on?" 45 s max |
| next, SCOUT 21 Dec | DUBAI IS BIG, MONACO IS DENSE (generous_gyan Dg44fIaxW08, 84,548 shares / 735K likes, 23.8M views, 38 s, Hindi): "you think Dubai is rich? next to Monaco it is a child": supercars are normal traffic, homes are palaces with helipads, it has the most expensive property on Earth because everyone is rich and nobody wants to sell: huge demand, almost no supply. OUR VERSION (money lesson, not a flex): SCALE vs CONCENTRATION: Dubai as a wide glowing city that keeps growing (millions of people, new land and towers added) vs Monaco as a tiny 2 km2 strip squeezed between mountains and sea where a fixed number of flats meets endless buyers, a price per square metre counter rolls up (use a sourced 2026 figure), cranes can only build up or into the sea; land a supply and demand lesson: scarce + wanted = expensive, the same reason gold holds value. Respectful to Dubai (the owner and audience are there): Dubai wins on scale, Monaco on density. DROP the original's false claims ("no middle class exists there": many workers live there or commute in from France); check population, area, millionaire share and price per m2 with 2 sources. Liam narration, constant motion, 45 s max, end "Which would you pick? Comment DUBAI or MONACO" |
| next, SCOUT 20 Dec | THE PIGEON AND THE MAYBE (mind_e_xposed DgH_Kekg2mG, 67,799 shares / 391K likes, 4.2M views, 105 s): a scientist puts two pigeons in two boxes with one lever. Pigeon 1 gets food every press: eats, rests, gets bored, barely presses by day 2. Pigeon 2 gets food at random (after 10 presses, after 1,000, sometimes never): presses morning and night, 1,000 times an hour, stops eating what it wins, keeps pressing; when the food is switched off, pigeon 1 stops fast, pigeon 2 keeps pressing for a very long time. "Maybe" hooks us harder than "yes". OUR VERSION (money angle): pigeon 2's box becomes a phone: slot spin, trading app candles, lottery ticket, 100x coin, the same random reward loop; press counter rolls live, food pile untouched; close: the apps that take your money are built like box 2, so set rules before you press. Two boxes side by side, constant motion, Liam narration, 45 s max |
| next, SCOUT 20 Dec | THE STUDENT WHO FAILS MAKES MORE MONEY (cryothum Dgz6bfuta8D, 64,772 shares / 48K likes, 725K views, 68 s): the straight A student never fails until adulthood, so his first real risk feels like a catastrophe; the student who failed every test got his failures early until failing stopped meaning anything about him. Everything that pays serious money carries a real chance of failing, that is why it pays; whoever cannot bear failing is locked out. At 25 both face the same chance to start something: the good student risks a 20 year record of never being wrong, the other risks one more F. "Failing early is the cheapest lesson you will ever pay for." OUR VERSION: two kids grow up side by side (report cards, red F stamps pile up on one, gold A's on the other), at 25 both stand at a door marked RISK: one freezes, one walks through, a money counter grows; keep it fair: not "fail on purpose", it is "get used to failing small and early". Different from the kid who cheats row (that one is about shortcuts). 45 s max |
| next, SCOUT 20 Dec late | YOUR 5% SAVINGS ACCOUNT, THE REAL MATH (ifnomics DfuMFSlIJH2, 16,272 shares / 53K likes, 720K views, 224 s): $10,000 at 5% = $500 in a year, you feel smart. Then tax takes up to 30% of the interest ($500 becomes $350), then inflation eats the value of the whole $10,000, so the real gain is close to zero or below; the bank lends your cash out at much higher rates. Close: savings accounts are for safety and an emergency fund, not for growing wealth. OUR VERSION: different from the inflation row already made (cash in a safe): here a jar labelled 5% fills with $500, then a TAX hand scoops, then an INFLATION fog shrinks the jar, live counter $10,500 to $10,350 to "real" value; the bank behind the counter lends the same cash at a much higher rate (use a sourced example); honest line: keep 3 to 6 months there, invest the rest for the long term. Check every rate the day it is made. 45 s max |
| DONE 19 Dec (built tonight) | Why your cash loses money every year (inflation, $10,000 shrinks) |
| next, SCOUT 21 Dec | WHY THE CINEMA ENTRY IS LUXURY AND THE EXIT IS A BACK CORRIDOR (generous_gyan DhIVCWYS0gQ, 6,965 shares / 18.6K likes, 994K views, 56 s, Hindi): entry = soft lights, music, premium interior so you FEEL rich, and a person who feels rich spends without thinking (the expensive popcorn and cold drink are where the cinema really earns); exit = plain, narrow and boring on purpose so nobody stops for photos and the hall empties fast for the next show. "The entry pulls you in to spend, the exit pushes you out." OUR VERSION: a money psychology story: our character walks through a glowing lobby while a SPEND METER climbs with each item (ticket, popcorn, drink, combo upgrade), then the camera follows him out a grey corridor that tilts and pushes him onto the street; close on 3 other places built the same way (casino with no clocks, supermarket with milk at the back, airport duty free you must walk through) and the lesson: when a place makes you feel rich, check your wallet. Keep claims general ("many cinemas"), no chain names or logos; 45 s, Liam, constant motion |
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

## MOTION RULE (owner, 19 Dec 2026): "more and more movement every single second"
- mk.py now runs a living camera on every scene (slow push in, drift, tiny tilt) plus drifting foreground dust. Never set EP["alive"] = False on money.animated.
- The shared city has windows switching, moving traffic lights, a blinking plane and a sweeping searchlight; spotlights sway.
- On top of that, every scene must have a NEW thing moving or appearing at least every 1 second: a number counting, a prop sliding in, a character gesture, a coin dropping, a chart drawing. No beat may hold still longer than 1 s.
- qa_sheet.py must say "still spans >= 1.5 s: none".

## HOOK RULE (owner, 19 Dec 2026: "movements are missing in the hook")
- The first line (hook) must be ACTION, never a character standing still. A new beat every 0.3 to 0.5 s.
- Use the hook kit in mk.py: punch() zoom kicks, shake(), flash(), rings() phone buzz, rain() falling cash, burst() cash exploding out, bill()/coin(), plus counters that roll live (balance, months, $ saved) and props that drop in with a thud.
- Reference hooks: trillion (buzz, phone flies up, balance rolls to $1 TRILLION, cheer + cash rain, 24h countdown), scam (texts pop in, SENT $50,000 slams, cash bursts out), cashrot (10 bundles thump down with counter, years flip, padlock slams), hundred (mobile spins, coin drops every 0.3 s, month counter).
- Cheering pose for person(): arm_r 2.4, fore_r 0.6, arm_l -2.4, fore_l -0.6.
