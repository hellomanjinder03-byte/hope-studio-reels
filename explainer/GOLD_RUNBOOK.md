> OWNER RULE 17 Dec 2026: topics come ONLY from SHARE_TOPICS.md (proven share winners, remade with the same structure). No invented topics.

> COMMENT FOR A FREE GUIDE (owner chose 18 Dec 14:18, ALL XAU reels, English and Hindi): every reel gets its own one page
> cheat sheet and its own one word keyword (DXY, FVG, CANDLE, RISK...; never reuse a keyword on the same page). Build it with
> `PYTHONPATH=. python3 guide.py <name> en|hi` from guides/<name>.py (steps, one diagram, one common mistake, disclaimer),
> look at the png, then commit guides/out/<name>_<lang>.pdf to main. Last voice line: "Comment <WORD> and I'll send you the
> free guide. Share this with a friend who trades gold." (Hindi: "Comment karo <WORD>, free guide bhej denge. Aur gold
> trader dost ko share karo."). End box: COMMENT <WORD> + SHARE (one box, replaces SAVE + SHARE). Caption first line:
> "Comment <WORD> for the free <topic> cheat sheet". The keyword goes in the queue item as "keyword" and "guide" (pdf path).
> Delivery is our own bot (repo hope-studio-autodm, owner chose 18 Dec over ManyChat): add every new keyword to
> guides/keywords.json (page, keyword, lang, link, dm) and commit it BEFORE the reel posts. Nobody adds rules by hand.
>
> XAU HINDI OWN QUEUE (owner approved 18 Dec 10:06): new gold items list only "xau" in pages. @xauexplainedhindi gets its own
> items (pages: {"xauhi": ...}): @wot.daily remakes and the Hindi references the owner sends (DXY, FVG, daily candle),
> built with the director skill 3D style (director_films/), 1 a day, never a re-voice of an English reel.
> NO SHARED VIDEOS BETWEEN PAGES (owner, 18 Dec 2026): Instagram treats a second copy of the same video as a repost
> and cuts reach. The English and Hindi pages may share a TOPIC, never the same visuals. A Hindi reel must be its own
> build: different scene or setting, different characters or animal, different colour palette and camera moves, not
> just a new voice. AI label is OFF for animated reels (pipeline.AI_LABEL_ON = False).
>
> XAU HINDI SERIES "TRADING ZERO SE" (owner chose 18 Dec 11:50): the Hindi page's daily reel is now a numbered series.
> Day 0 = the ocean opener (SHARE_TOPICS row 121pips Dg4U3mxI20_): 3D ocean, trader wades deeper, depth marks are the
> topics, no risk management = drowning, ends "comment I AM READY" + SAVE + SHARE, 40 s. Build it at the next studio run.
> Then one lesson a day, each with a "DAY N" badge at top left (inside the safe area) and a one line "kal: <next topic>"
> tease before the save box (19 days, owner approved 18 Dec 12:18, numbers checked first): 1 what is a candle,
> 2 candle colours and wicks (REFERENCE: generous_gyan DfKLH7VSZdO, 20.6M views, 303K shares, 52 s: 6 candle patterns, each
> named with an everyday Hindi picture: hammer = hathoda, shooting star = ulta hathoda, three white soldiers = fauji,
> three black crows = kaale kauve, marubozu = khamba; show each object turning into its candle), 3 support, 4 resistance, 5 trend (HH HL), 6 downtrend (LH LL), 7 break of structure,
> 8 liquidity (where stops sit), 9 sweep, 10 FVG, 11 daily candle plan (theliquiditylabin), 12 DXY vs gold,
> 13 timeframes, 14 the 1% risk rule (stop loss + position size in one reel: where the stop goes, then the lot size
> that makes that stop cost 1%; stop loss and position size alone were weak, 0.6M and 0.2M views), 15 risk reward,
> 16 leverage, 17 news days, 18 full trade start to finish, 19 recap: the whole series on one chart. Use @wot.daily
> remakes and Hindi references for each topic
> where one fits (check the reference really is about that topic before building). Director 3D style, Bunty voice, explain every term, every reel still stands alone. 1 a day, never a
> re-voice of an English reel. Track the day number in gold_queue.json item ids (hi_day00, hi_day01, ...).

> Before any script or scene: read PRESENTATION.md (one hero per shot, side on, colour = meaning, quiet effects).

> OWNER RULE 16 Dec 2026: every reel 45 s or less (lessons 35 to 40 s); the save + share line moves to the END (no early save line). See QA.md.
> REWORK FIRST (owner, 16 Dec 22:05): every studio run, BEFORE making new reels, takes the next 3 unposted reels in
> gold_queue.json that are over 45 s or still have the early save line (made before 16 Dec 22:00: stop_sweep,
> buy_or_sell_01, roadmap, explain_spread, explain_twoloss, explain_3numbers, explain_winrate, explain_gap,
> explain_atrstop), tightens the script to about 100 words, removes the early save line, puts ONE "SAVE + SHARE" box
> with the save line at the end, re voices (native Hindi voice), re renders, passes the QA.md gate, pushes and
> updates the queue sha. Already fixed: exitdoor, aman_day03, legend_bnf.

# XAU Explained: daily runbook

Pages (Composio Instagram accounts, always pass the account, never the default):
* xau   = @xauexplained       (English, UK and UAE traders)       account instagram_vamp-cheth
* xauhi = @xauexplainedhindi  (Hinglish, India and Gulf traders)   account instagram_doer-bande
Both are mapped in pipeline.py ACC, so reel_container("xau", ...) and reel_container("xauhi", ...) work.

Repo: hellomanjinder03-byte/hope-studio-reels (main has the code, reel-videos branch hosts the mp4s).
Git commits end with the session trailer the task gives you, if any.

**Before choosing a topic or writing anything, read explainer/LEARNINGS.md (updated every morning from real numbers) and follow the rules for your page.**

## A. STUDIO run (once a day, makes the day's reels, posts nothing)

RENDER RULE: render reels ONE AT A TIME. goldreel.py uses shared temp files, so two renders running at the same
time overwrite each other and produce broken videos (happened 15 Dec). Check every mp4 with ffprobe before queuing.
EARLY SHARE LINE (owner rule, 15 Dec 2026, EVERY reel, both languages, lessons and Aman episodes): beat 1 = the hook
(the pain or the surprising number). Right after the hook, in the SAME first beat, say what you will explain and ask
for the save or send: EN "I'll break it down step by step. Save this, or send it to yourself or a friend right now,
so you don't lose it." HI vo "मैं स्टेप बाय स्टेप समझाता हूँ। इसे अभी सेव करो, या खुद को या किसी दोस्त को भेज दो,
ताकि ये खो ना जाए।" cap "Main step by step samjhaata hoon. Ise abhi save karo, ya khud ko ya kisi dost ko bhej do,
taaki ye kho na jaaye." You may vary the wording a little so it does not sound copy pasted, but keep all three parts:
promise to explain, save, send to yourself or a friend. The ending still names WHO to send it to.
BEGINNER TEST (owner, 15 Dec 2026, top rule): before voicing, read the script as someone who knows only a little
trading. Every term is explained in plain words the first time (a stop loss = "an automatic exit"), every "why"
is answered (who is buying, who is selling, why they do it), use one everyday comparison (a ceiling in a room),
and the screen shows exactly what the voice says at that moment. If any line only gives information without
making it understood, rewrite it. Clarity beats length: 60 to 95 s is fine when it is needed.
The hook must SHOW the idea happening (hooks.py "chartplay": the concept plays out on a live chart), never just
numbers or text.
STRICT SCRIPT RULES (owner, 15 Dec 2026, from @wot.daily: a new page whose sweep reel got 13,501 views while our
sweep reel got about 150 on the same idea; their support and resistance reel got 110,789 views and 641 shares):
* LENGTH (revised 15 Dec after the owner rejected the 35 to 49 s cuts): OVERRIDDEN 16 Dec: HARD CAP 45 s (lessons aim 35 to 40 s), see QA.md (old note: aim for 45 to 65 s); technical deep dives may
  run longer. Do NOT cut by chopping sentences into fragments: that made the voice choppy and broke the animations.
* EVERY BEAT needs at least about 3 s of speech (9 or more words) so its cards, counters and checklists finish
  animating before the next scene. Never a 5 word beat.
* NUMBERS IN THE VOICE LINE ARE ALWAYS WRITTEN AS WORDS ("thirteen thousand six hundred dollars", not "13,600"),
  because the voice misreads digits. Digits only in on screen text and in "cap".
* NATURAL DELIVERY: speak like a person explaining to a friend, in flowing sentences. Short and clear, not clipped.
* LINE 1 = the viewer's own pain or the payoff in plain words, max 10 words, no jargon ("Price hit your stop, then
  went straight back up." not "See these equal lows on gold?").
* CLEAR LINES: one fact per sentence, mostly under 15 words, but joined naturally so it flows when spoken.
* TOY NUMBERS FIRST: explain with simple round numbers ("the low is at 100, price pokes to 99") before any gold price.
* WHERE IT FAILS: every lesson has a short honest "Where it fails" beat (when the idea does not work). It builds
  trust and gets saves. Never promise or hype ("then gold flies and you're in" is banned).
* ONE IDEA per reel. Teach the mechanism (who is buying, who is selling, why), not a list of tips.
* SIGN OFF is always the same: "Follow for the next one." plus who to send it to. Keep the early save line short:
  "Save this, or send it to a friend, so you don't lose it."
HOOK RULES (owner, 15 Dec 2026, every gold reel):
* PAYOFF FIRST: the first sentence states the result or the number ("He turned $13,600 into $153 million...",
  "This group promises 500 pips a day, zero losses..."), then opens a gap ("one rule most traders break"), then the
  early share line. Never start with backstory ("In the year 2000...").
* NO generic first screen: never the old dark screen with one glowing number. Beat 1 uses "hook" (hooks.py), chosen
  by topic: "paper" (newspaper front page) for trader stories; "terminal" (with "phone": true for chats or groups)
  for scams, warnings and chart setups; "slab" (bold gold) for money numbers, rules and roadmaps ("dots": N for steps).
  Every element must appear on a spoken word ("at"), and the payoff must be on screen in the first second.
* MOCKUPS AND GRAPHICS: show the thing being talked about: a drawn scene (bedroom_scene style illustration, never a
  real person's face or a news photo), a phone chat, a broker screen, Aman reacting. More graphics, fewer plain cards.
HOOK DATA (perf check 16 Dec 2026 23:07, reels 9 to 40 h old; views EN / HI, avg watch):
  winners: crowd ceiling "watch a ceiling turn into a floor" 1325 / 133, 11.7 s (BUT a close copy of @wot.daily, so it
  proves the format, not our hook); "$20 move, why did you lose more" 256 / 1193, 12.4 s; "50 pips, $5 $50 or $500?"
  179 / 744; series trailer 1568; Day 1 1205 / 127. losers: scam signals "your friend's group might be a scam"
  115 / 113, HI avg watch 2.9 s (instant swipe); Aman Day 2 130 / 117, 7.5 s at 9 h (too young, watch again).
  LESSONS: (1) WATCH IT HAPPEN beats READ A WARNING. Frame 1 must show something moving toward a result (price
  breaking, a number counting, money draining), with the payoff in the line ("Watch this group turn $500 into $40").
  Never open on a warning or an accusation to read ("might be a scam", "you are doing it wrong"). (2) A concrete
  money question with options ("$5, $50 or $500?") holds people: use it for every number lesson. (3) Breakouts land
  on one language at random, so keep making both and never judge a topic on one page. (4) Proven topics and formats
  are fine to reuse, but rebuild them as our own story (Aman, Bull and Bear), never as a copy.
TOPIC RULE: read the SHARE FORMATS list in LEARNINGS.md and pick topics from it: at least 1 of each day's lessons
must be a protect your money check, a legend trader story, or a myth buster; the rest cheat sheets or roadmaps.

How many lessons: 4 per day until 21 December 2026 (launch week), then 2 per day. Each lesson = 1 English + 1 Hindi reel.
AMAN SERIES PAUSED (owner, 17 Dec 2026 20:25: stick to share proven topics; arena Day 3 got 159 views in 3 h). Do NOT make Aman episodes. The 17:47 slot takes the next share remake from SHARE_TOPICS.md (queue it with "not_before": "<date> 17:00").
(old rule, paused:) PLUS ONE AMAN STORY EPISODE every day (next day number in order): follow explainer/AMAN_SERIES.md. Make the episode first.
Queue it with "series": "aman" and "not_before": "<today> 17:00" so it posts in the evening, after the day's lessons.
SKIP the episode if gold_queue.json still holds an Aman episode not yet posted on both pages (one episode a day, never two).

1. Clone the repo, `cd explainer`. Read GOLD_TOPICS.md (formula, audience, topic list) and list gold_specs/ to see which topics are done
   (file names like fake_breakout_en.json). Never repeat a topic. When the list runs out, invent new ones at the same level.
   If today has a big scheduled gold event (US CPI, NFP, FOMC, PCE; check with one quick web search), make ONE of the lessons
   about how that event moves gold and how to stay safe on that day. Teaching only, no prediction.
2. [RETIRED 19 Dec 2026 for XAU English, see XAU LOOK RULE at the bottom: use split.py] CHART LESSONS USED THE EXPLAINER STYLE (owner approved 15 Dec 2026): "format": "explain" (explain.py). Copy the structure
   of gold_specs/explain_lotsize_en.json exactly: dark hook beat with a big counting number, then light beats with a
   kinetic top line, a big headline with one *accent* word, and objects (goldbar, coins, cards with counting values and
   per row up/down icons, chart with a measure box, equation, rules, series bar). No bottom captions in this format.
   CLARITY RULES (owner said the first draft was not clear): define every term before using it; one idea per beat;
   follow ONE example from the hook to the end (same trade, same numbers); use an everyday comparison; the rules beat is
   a worked example with real numbers, not a formula. keep it 45 s or less (lessons 35 to 40 s) and still teach the full idea.
   TEACHING MOVES that make explanations land (owner reference 15 Dec, @tradingkitab "Day 12: Liquidity"):
   a) Open with the viewer's pain as a question, then "it's not bad luck" and an OPEN LOOP: "at the end I'll show it on
      a real gold chart, so stay till the end". Then pay it off.
   b) Define the idea in ONE line first ("Liquidity is simply the orders sitting above or below a level").
   c) Always answer "why?" out loud: "Why? Because the people who sold have their stop just above that high."
   d) Make the invisible visible: show stop losses as glowing dots pooled above highs / below lows (chart "pools").
   e) A mini cliffhanger halfway: "But how do big players know where the most money sits? That's next."
   f) Number things as you say them ("First... Second... Third...") and finish with a 3 line recap.
   g) Real proof only with verified data: real dates and prices from a reliable source, labelled "past chart, not a signal";
      otherwise say "example chart".
   Voice: English = el_voice (Brian). Hindi = el_voice_hi (see 2b, never Brian). Hindi: Devanagari "vo", Hinglish "cap" (shown in
   the top line), Hinglish heads and labels. Each lesson is part of a "Gold Basics" style series: set the series bar part.
   (The older "lesson" format below is kept only for reference.)
2-old. Write each lesson as a spec. Study gold_specs/sweep_en.json and gold_specs/fake_breakout_en.json first and copy their style.
   * Audience: they already trade and know candles and stop loss, but still lose. Simple words, real depth: always explain the
     hidden WHY (who is on the other side, where the orders sit), then the trade plan (entry, stop, what to wait for).
   * Title: max 2 lines, about 36 characters, *stars* around the 1 or 2 gold words. Check with
     `python3 -c "import goldreel as g; print(g.title_img('...').size)"`: height must be 338 (2 lines).
   * 5 or 6 beats: hook pain, hidden why, show it on the chart, trade plan, rules card, CTA. 25 to 40 seconds in English.
   * Chart: use "path" (see path_candles in goldreel.py) to draw the exact setup. Segments {"n","to","name"} and wick candles
     {"wick":"down"|"up","to","close","name"}. Levels take a price number or a meta name (name_p, name_hi, name_lo, name_x);
     use "above": true when candles sit just under the line, "side": "right" to put the label on the right.
     Tags take "dy" to move them down if they cover a line. Arrows: {"at":"last","dir":"up"|"down"}.
   * Rules card: 3 or 4 items, each under about 34 characters so each fits one line.
   * EXPLAIN LIKE TO A FRIEND (owner feedback 14 Dec): every voice line is a full, simple spoken sentence,
     never a list of fragments. The rules beat walks through the steps out loud: "So here's the simple rule.
     First, wait for ... Second, only enter when ... Third, put your stop ... And it works best when ...".
     Each step says what to do in everyday words (Hindi: "Pehla, wait karo jab tak ... Doosra, entry tabhi lo jab ...").
     The rules card items stay short (they light up one by one as the voice reads them).
   * Last beat: {"cta": {"save": true}} and a voice line like "Save this, and send it to a trader who ...". Do not
     promise a free guide (no ManyChat yet).
   * Hindi spec: same chart and beats, "lang": "hi". "vo" in Devanagari (for the voice), "cap" in Hinglish Roman script
     (on screen), Hinglish title, notes and rules. Keep trading words in English (stop loss, wick, breakout, entry).
   * No buy or sell calls, no live price targets, no "guaranteed", no hyphens or dashes in any on screen text.
2b. HINDI VOICE (owner, 16 Dec 2026): NEVER Brian or any English voice for Hindi. Use el_voice_hi(name, lines, voice="bunty")
   for quiz, hook and lesson reels, voice="viraj" for story reels (Aman series, legends). It runs on the owner's own
   ElevenLabs account. Hindi lines = everyday spoken Hindi, trading words in English letters (buy, sell, candle, stop loss,
   breakout, retest, setup, confirmation). No formal or bookish Hindi words.
   In the Composio workbench: exec pipeline.py (see section B step 1), then
   `print(el_voice_hi("<topic>_hi", [b["vo"] for b in spec["beats"]], voice="bunty"))` with the Hindi spec's Devanagari lines. It pushes one
   mp3 per beat to explainer/media/gold_voice/ and returns their paths. `git pull` in the shell, then set the Hindi spec's
   "voice_files" to that list. Costs about 5 cents a reel from the Composio wallet. English keeps the free local voice.
3. Render each: `python3 goldreel.py gold_specs/<topic>_en.json /tmp/gold_out/<topic>_en.mp4` (about 2 to 3 minutes each,
   one per command). The first render installs the voice model, give it time.
   Check every reel: extract frames at 3 s, the tag beat, the rules beat and the last second
   (`ffmpeg -ss T -i X -frames:v 1 f.png`), join them into one sheet and LOOK at it with the Read tool. Fix overlaps
   (title over chart, labels over candles, card over caption, anything past x 930 or under y 1480) and re-render.
4. Commit the specs to main (explainer/gold_specs/). Commit the mp4s to the reel-videos branch as xau/<topic>.mp4 and
   xauhi/<topic>.mp4 (`git fetch origin reel-videos:refs/remotes/origin/reel-videos`, worktree, push). Note the commit sha.
5. Write the captions and add one queue item per lesson to explainer/gold_queue.json on main (append, keep order):
   {"id": "<topic>", "sha": "<reel-videos sha>", "pages": {"xau": {"video": "xau/<topic>.mp4", "caption": "..."},
    "xauhi": {"video": "xauhi/<topic>.mp4", "caption": "..."}}, "posted": {}}
   Caption: a hook line ending with 👇, 2 or 3 short lines of the why, the rules as a numbered list, then
   "Save this ... and send it to ...", then "Education only, not financial advice." (Hindi: "Sirf education ke liye,
   financial advice nahi."), then 8 hashtags (#xauusd #goldtrading ... ; Hindi adds #tradinghindi #forextradingindia).
   No hyphens or em dashes anywhere.
6. Commit and push. Done.

## B. POSTER run (several times a day, posts the next reel on each page)

1. Workbench: `import requests; exec(requests.get("https://raw.githubusercontent.com/hellomanjinder03-byte/hope-studio-reels/main/explainer/pipeline.py").text); setup()`
2. Load the queue: `requests.get("https://raw.githubusercontent.com/hellomanjinder03-byte/hope-studio-reels/main/explainer/gold_queue.json").json()`
   For each page in ["xau", "xauhi"]: the first item whose "posted" has no entry for that page.
   Skip any item whose "not_before" (Asia/Dubai time) is still in the future; take the next due one. PRIORITY: if an item with "series": "aman" is due and unposted, post it FIRST (the daily episode must go out in the 17:47 slot even when lessons are waiting).
   URL = https://raw.githubusercontent.com/hellomanjinder03-byte/hope-studio-reels/<sha>/<video>
   `print(reel_container(page, caption, URL))` then `print(reel_finish(page, CID))` (call reel_finish again on WAIT).
   Then, in a NEW cell, `print(reel_story(page, CID, URL))` (ALWAYS pass the same video URL; a lost URL is why stories were skipped on 15 Dec) to share it to Stories. OWNER RULE: a Story NEVER shows the full reel (he wants viewers to visit the page). The render writes a short teaser `<name>_story.mp4` next to the reel (explainer/teaser.py: the hook, then a "watch the full video, tap our name above" card). Commit it with the reel; story_post only ever posts that teaser and skips the Story if it is missing (on STORY WAIT call `story_post(page, sid=SID)` again).
   reel_container() refuses a caption already posted in the last 15 posts ("STOP already posted"): then record that link as posted and move to the next item. On "ERR publish", check recent_posts(page) before retrying so nothing posts twice.
3. Record each permalink in that item's "posted" (clone the repo in the shell, edit explainer/gold_queue.json, commit, push).
4. Queue empty for a page: post nothing and say so. Never make or render reels in a poster run.

## AI label
Every reel has an AI voiceover, so Meta requires the "AI info" label. reel_container() and newsreel.publish_reel()
add it automatically (AI_LABEL in pipeline.py). Never create a reel container without it.


## QUIZ SERIES (Buy or Sell?)
See GOLD_TOPICS.md SERIES: BUY OR SELL?. Comments are the goal here (plus shares). Queue with "series":"quiz". Never more than one quiz per day per page.

## CROWD STORY REELS (owner approved 16 Dec 2026: "keep making these")
Stick figure stories in the @wot.daily style, our own design. Engine: explainer/crowd.py (figures, poses, props, strip).
Approved examples to copy: explainer/crowdreel.py (ceiling to floor) and explainer/squeezereel.py (short squeeze).
Make ONE new crowd story per studio day (EN + HI), as one of the day's lessons. For each new topic write
explainer/crowd_<topic>.py by copying the closest example and changing the choreography.
RULES (the owner rejected the first version for these):
* EVERY sentence is acted out on screen: the action on screen is exactly what the voice says at that moment
  (jump, shove, launch, panic, flip jacket colour, run in, fall, roll the ball). Never people standing while the voice explains.
* Sellers red jackets, buyers green, price = gold coin head hero or the gold ball. Jackets flip colour when someone changes side.
* Camera moves: start zoomed in on the action, zoom out, zoom in on the group the line is about.
* 30 to 50 seconds, 8 to 10 short lines, one idea, hook line first, then the save line, a "Where it fails" beat, "Follow for the next one".
* Labels: short uppercase pills in empty space, never on a character, never on the chart. Check stills of EVERY beat at
  360x640 or larger before rendering, and a 16 frame sheet after.
* Voices: English el_voice (Brian), Hindi el_voice_hi voice="bunty". Topic ideas: stop hunt, fake breakout, liquidity grab,
  why news spikes reverse, trend vs range, why a gap fills, FOMO buyers at the top, double top trap.
* Queue with "series": "crowd". Post at most one crowd story per day per page.


## POSTING VOLUME (owner, 16 Dec 2026)
3 reels a day per gold page from 17 Dec: 11:47, 17:47 (Aman story) and 21:47. The studio makes 3 a day: the Aman episode, one crowd story and one lesson or quiz. Quality over volume.

## QUALITY GATE (mandatory)
Before queueing or posting ANY reel, pass every point in explainer/QA.md (run explainer/qa_sheet.py and check every frame). Never post a reel that fails it.

## XAU HINDI GETS ITS OWN CONTENT (owner, 17 Dec 2026 14:17)
@xauexplainedhindi no longer posts the English reels in Hindi. It posts Hindi remakes of @wot.daily reels (bubble, leverage,
timeframes, position sizing, FVG magnet, then each new wot.daily reel), same script structure, our own words and characters,
3D camera, ElevenLabs sound effects (media/sfx). Built with the director skill (director_films/<id>/film.js: three.js 3D,
direction sheet first, `direct.mjs check` must pass) plus director_films/<id>/overlay.py for voice, Roman captions, hook and
labels. Fallback engine without the skill: depth3d.py + depth_eps/. First example: bubble_hi (awaiting owner approval;
nothing queues until he approves). English page and every other page keep their current plan.
Render cost: about 1.2 s a frame at --scale 0.75 --blur 1 (25 min for a 40 s reel) on the 2 core workspace.

## XAU LOOK RULE (owner, 19 Dec 2026: "old animations are boring and not following our rules")
- The white card "explain" format (explain.py, cards/rules/equation beats, 70 to 96 s) is RETIRED for XAU English. Never queue it again.
- Every XAU reel is built on split.py with "alive": True (moving grid, scanning line, breathing zoom), black gold chart stage, 45 s or less (aim 35 to 40), Brian calm.
- Quality bar episodes: split_eps/twoloss2.py, winrate2.py, spread2.py, gap2.py, atrstop2.py, roadmap2.py, candles5.py, fvg3.py, dxy2.py. Shared helpers: split_eps/kit.py (hero candles, zones, notes, badges, save box).
- Every beat shows something on frame 1 (no empty starts), something new moves or appears every second, and numbers count up live.
- No Aman in XAU English reels (series paused): say "he" or "a trader".
- qa_sheet.py must say MOTION PASS, then check the sheet by eye for overlaps.

## ORDER RULE (owner, 19 Dec 2026: "post the most shared first, focus on shares and saves")
- Queue order = proven share count of the original reel, highest first.
- NO MADE UP TOPICS AT ALL (owner 19 Dec: "delete those made up reels, our page is new, focus on already proven ideas"). Every XAU reel must be a remake of a reel with a proven high share count (thousands of shares). The 5 invented rebuilds sit in gold_held.json and must never post.
- Our own page data (19 Dec): best = gold holiday liquidity reel (44 shares, 39 saves) and the 30 day series opener (19 shares, 32 saves); invented single lessons (lot size, win rate, pips) got 0 to 1 shares. So remakes of proven reels only.
- Next proven remakes to build: 6 golden rules (ikkatrader DgRo7SHT33W, 11K shares), FVG + golden pocket (tradinggaintg DgpRQKlRP8w), candlestick patterns guide (trading.playbook DfewtBvAltl, 30.7K), rounded bottom + golden zone (masterofbulls9 DfGWhhJBrBy, 5.3K / 1.05M).

## STORY TEASER CHECK (19 to 20 Dec slip: 4 remakes posted without Stories because no _story.mp4 was committed)
- Every queued video MUST have <name>_story.mp4 (teaser.py) in the SAME reel-videos commit as the reel, because story_post looks for it next to the video URL at that sha. Before queueing, HEAD-check the teaser URL returns 200.

## XAU HINDI PLAN (owner, 20 Dec 2026 21:40: "give it more time, keep Hindi and English content different")
- @xauexplainedhindi KEEPS posting, 3 a day like English, but ALWAYS different topics from the English page.
- Hindi topics ONLY from Hindi or Hinglish gold/trading reels with the most shares (e.g. 121pips, tradinggaintg, generous_gyan gold topics, tradewith_gopal, dollarswithprasad, the_money_monk01, thetraderboy_back), found by the twice daily idea scout (IDEAS_SCOUT.md) or a fresh scan ranked by shares. No made up topics.
- Never reuse a topic the English page posted in the last 30 days. Mark Hindi rows in SHARE_TOPICS.md with "(HI)".
- Hindi voice: el_voice_hi, "bunty" for lessons, "viraj" for stories. Never an English voice for Hindi. Everyday spoken Hindi, trading words in English letters. Roman captions.
- Build: split.py ("alive": True) for chart lessons, or the engine that best matches the reference (crowd/story engines are fine for Hindi story reels). 45 s max, MOTION PASS, Story teaser in the same commit.
- Queue Hindi items with "pages": {"xauhi": {...}} only.

## 22 DEC LESSON (owner: "the 2 recent posts performed really bad, you will kill my page reach")
- goldpocket (proven by likes only) and roundbottom (5K shares) got 155 to 159 views, 0 shares, 5 to 7 s watch time. Niche jargon topics with weak hooks.
- New bar: source reel must have 10K+ shares (prefer 50K+). Likes alone never count. steps3 (800 shares) moved to held.
- Formats that work for this page: quizzes (buy_or_sell_01 had the longest watch time, 22.9 s), timely warnings (gold_holiday 5.4K views), candlestick and beginner topics. Hook must ask the viewer a question or show the payoff in frame 1.
- Next: boxquiz (the.rumers 151K shares), candlequiz (the.rumers quiz format 50K + priyanshu.trdr candles 1.33M).

## OWNER RULE 22 DEC 19:35 (story style rebuild)
"Make sure you copy the reels which already have a lot of share count." Every xau reel is a remake of a reel with
10K+ shares (prefer 50K+), built in the STORY style (characters acting out every line, like stop_sweep 22.1 s watch,
buy_or_sell_01 22.9 s, Aman 15 s). Plain chart list reels (split.py) held only 5 to 8 s: do not use them for xau.
Rebuild queue: candlequiz (the.rumers quiz 50K + priyanshu.trdr 1.33M), tf3 (24,133 shares). Show the owner before posting.

## 25 DEC STUDIO NOTE
- split.py word cues: x.ws("Buy.") never matches (the word is compared without its punctuation), so the cue silently
  falls back to 30% of the beat. Write bare words, and pass nth when a word repeats ("buy" also matches "buyers").
- Keep lower stage content (y > 850) left of x 930: Instagram's right buttons sit there (charts now end at 930).
- xauhi got 2 reels, not 3: the remaining 10K+ HI rows were an EN repeat (4 phases ~ roadmap) or the same time map as
  sona24_hi. The next scout should look for fresh Hindi people/story reels (legend, money mistake) for xauhi.

## 26 DEC STUDIO NOTE
- xau got 3 (greeddesk 72,798, mothercandle 16,303, firstcandle 11,090), xauhi got 3 (sonabolta_hi 74,722, chandisona_hi
  11,701, smc5_hi 10,273). The 4 older xau items (candlequiz, tf3, aman_day04, legend_bnf) are on hold (not_before 2099),
  so they do not count as waiting. firstcandle was picked over piyushk.fx DgAOCAFz8WC (11,161, near tie) because it
  carries a time map beat (London 12:00, New York 18:30 Dubai, winter), the format LEARNINGS ranks first.
- No minus sign on screen (no hyphen rule): show a loss in red under a "LOSS TODAY" label (greeddesk.py money()).
- ElevenLabs pushes from 3 parallel threads can collide on main ("is at X but expected Y"): re voice only the failed
  lines under a temp name and git mv them into place.
- Render is fast (about 15 s per 40 s reel on split.py); loudnorm two pass + volume lift lands within 0.3 LU of -14.

## 27 DEC STUDIO NOTE
- xau 0 waiting (the 4 held items do not count), xauhi 1 (types_hi): made 3 + 3. xau: goldday (time map, trading_with_gs 13,980),
  trapped (story with a 3 rules card, piyushk.fx 11,161), smcroad (roadmap, chartswithharsh 10,273, its own look vs smc5_hi).
  xauhi: potli_hi (chintukesawaal 34,755, Viraj), kangan_hi (budgetedbittu 14,474, Bunty), aaina_hi (psychologytrading 7,848, Viraj).
  potli_hi and kangan_hi sit before types_hi in the queue (share order); aaina_hi after it.
- The idea scout wallet was still empty, so no fresh scan; every pick came from measured rows in SHARE_TOPICS.md.
- Viraj and Bunty reads carry 0.5 to 1 s pauses inside a line: shrinking every pause over 0.45 s to 0.32 s (numpy, then re encode)
  cut 6 to 9 s from a Hindi reel without speeding the voice. Still needed one line dropped (potli GST line) and 3 kangan lines re voiced shorter.
- Loudness: plain gain from the ebur128 measure plus alimiter, measured again and corrected, lands within 0.5 LU of -14
  (the two pass linear loudnorm stayed at -13.4 when the target needed more than 6 dB of gain).

## 28 DEC STUDIO NOTE
- xau 0 waiting (the 4 held items do not count), xauhi 1 (aaina_hi): made 3 xau + 2 xauhi. xau: words12 (12 word cheat sheet,
  trading_with_gs 65,827, the LEARNINGS next idea), goldtest (glass of water density test, voltrex_44 31,559), shortsell
  (borrowed coin, humphreytalks 28,791). xauhi: karat_hi (22K vs 18K, roshnideshmukhh 114,828), jeweller_hi (3 bill checks,
  easyhaiifinance 39,732), both queued before aaina_hi (share order). Only 2 Hindi: the other 10K+ HI rows clash with English
  topics posted in the last 30 days (0.01 lot vs explain_lotsize, the well's risk tools vs explain_onepercent and rules6, 4 phases
  vs roadmap) or repeat whatis_hi; the next scout should find fresh Hindi rows.
- Voices: generate all lines in one workbench cell (ThreadPoolExecutor, no git), then push the mp3s from the workbench one by one
  with GITHUB_CREATE_OR_UPDATE_FILE_CONTENTS and git pull. The shell cannot download composio or r2 links (proxy 403).
- explainer/tighten.py now does the pause shrink (pauses over 0.45 s cut to 0.32 s, ends trimmed) in place.
- reel-videos: a fetch of that branch in the main clone hangs. Clone it alone: `git clone --filter=blob:none --no-checkout
  --single-branch --branch reel-videos URL dir`, then GIT_INDEX_FILE=tmp git read-tree HEAD, hash-object -w each mp4,
  update-index --cacheinfo, write-tree, commit-tree -p HEAD, update-ref, push. Takes under a minute.

## 29 DEC STUDIO NOTE
- xau 0 waiting (the 4 held items do not count), xauhi 0: made 3 + 3. xau: smc24 (12 SMC letters acted out on one live chart,
  jtradrfx 47,772), rulelock (4 locks, agora.circle 19,153), stuck (volume profile made of little traders, cache.capital 10,236).
  xauhi: hallmark_hi (code table + 22K tag vs 750 stamp + rate maths + HUID, mrnewsmk 738,607, Bunty), etf_hi (gold ETF vs app
  digital gold, SEBI 8 Nov 2025 caution, rochit.unfiltered 53,897, Bunty), khabar_hi (good news, price falls, sarafa bazaar,
  _the_trade_logic 18,144, Viraj). Queued in share order per page.
- Facts checked: BIS grades 14K585, 18K750, 20K833, 22K916, 23K958, 24K995, 9K375 (July 2025); 875 is NOT a BIS grade though
  most hallmark reels list it. SEBI 8 Nov 2025 named the regulated routes: gold ETFs, exchange traded commodity derivatives, EGRs.
- The anton font has no multiplication sign (it drew like a dash): write "x" on screen, never the times symbol.
- All 45 voice lines in one workbench cell (6 threads, about 40 s), then pushed one by one in two cells (150 s budget each).
- Keep PYTHONDONTWRITEBYTECODE=1 when rendering: the repo tracks __pycache__ and a dirty tree blocks git pull --rebase.

## 30 DEC STUDIO NOTE
- xau 0 waiting (the 4 held items do not count), xauhi 0: made 3 + 3. xau: prob (brain wants certainty vs probability, pjtradesnq 11,254),
  vwap (VWAP + 9 EMA hold and exit rule with the sideways fail day, ryanbands_ 9,034), fear (fear and greed crowd + plan card, 0x100x 8,499).
  xauhi: import_hi (if India skipped gold for a year, professorofhow 878,108, Bunty), dubai_hi (why Dubai gold is cheaper: London fix
  + tax, geosukhwant 35,930, Bunty), demo_hi (demo profit, exam fees gone, fx__biz 16,720, Viraj). Queued in share order per page.
- Facts checked: India gold duty 6% to 15% from 13 May 2026 (10% basic + 5% AIDC), GST on gold still 3% (GST 2.0), so about 18.45%
  over the world rate; FY26 gold imports 71.98 billion dollars (FY25 58), 721 tonnes (757), Switzerland about 40%, UAE over 16%,
  South Africa about 10% (Commerce Ministry via PTI); UAE: 99% investment gold zero rated, jewellery 5% VAT.
- New helper split_eps/kit30.py: stage card, mood meter (FEAR to GREED), plan rows, tiles, EMA and a value line for split.py.
- A fresh clone works fast with `git clone --filter=blob:none --single-branch --branch main` (the old shallow clone's pull hung 2 min).
- Loudness: one gain pass from ebur128 + alimiter, measured and corrected once more, lands within 0.5 LU of -14.
- Next EN rows by shares: tori.trades 5 worst habits (6,969), algovistra close not wick (5,854), ic_funded stop on the beach (5,554).
  Next HI: boomingbulls 0.01 lot (clashes explain_lotsize), dollarswithprasad Day 1 (close to whatis_hi): the HI list needs a fresh scout.

## 31 DEC STUDIO NOTE
- xau 0 waiting (the 4 held items do not count), xauhi 0: made 2 + 2, not 3 + 3, on purpose: LEARNINGS (31 Dec) runs a 2 reels a day
  test with formats 1 to 3 only and stories paused on xau, and the remaining proven rows were stories (orderflowgoblin), plain concept
  lessons (algovistra), a second stop loss reel the same day (ic_funded) or a series trailer with no lesson (the_money_monk01 Dgef5drN8s7).
  xau: lizard (financialmindlab 11,822, stop loss = the tail, recovery table), habits (tori.trades 6,969, 5 habit cheat sheet).
  xauhi: locker_hi (generous_gyan 435,575, money guide with a doubt hook, Bunty), tola_hi (goldgalleryslalah 323,509, Bunty).
- Every caption now opens with the send line (LEARNINGS 31 Dec), and the last voice line names who to send it to.
- Facts checked: RBI locker rules (2021, in force 2022): liability up to 100 x annual rent; RBI gold loan directions (June 2025, from
  1 Apr 2026): LTV 85% up to 2.5 lakh, 80% for 2.5 to 5 lakh, 75% above 5 lakh; 1 tola = 11.6638 g.
- tighten.py needs `pip install soundfile` in a fresh workspace (it failed silently when the output was hidden).
- The HI list needs a fresh scout: the next HI rows clash with English (0.01 lot, the well's risk tools) or repeat whatis_hi.

## 1 JAN STUDIO NOTE
- xau 0 waiting (the 4 held items do not count), xauhi 0: made 2 + 2, keeping the LEARNINGS 2 reels a day test (runs to 2 Jan) and
  its rule that xau drops psychology remakes. xau: lab (can labs make gold, things__explained 25,934, myth buster), goldbar (how a bar
  is made, solomoonwisdom 6,292, below the 10K bar but the only proven non psychology EN row left besides stories and plain concept
  lessons; the roadmap row clashes with the 19 Dec roadmap). xauhi: salary_hi (Papa 3,000 vs you 30,000 in grams, whiteboard_wealth
  67,151, Bunty), k24_hi (why no 24K jewellery, learnerbytes_ 40,012, Bunty). Queued in share order per page.
- Facts checked: CERN ALICE (May 2025) about 86 billion gold nuclei over 2015 to 2018 = about 29 picograms; Marathon Fusion (2025) is a
  preprint plan (5,000 kg a year per GW projected), no plant; 1995 India gold about Rs 4,658 per 10 g. Today's India rate was not
  confirmed by search, so salary_hi shows it as an example rate (14,000 a gram).
- The goldbar episode file is split_eps/bar.py (voice prefix bar_en); the queue id and video are goldbar.
- Reference videos from media.getanyapi.com download fine from the shell (curl, 200), so frame sheets can be made locally.
- Lists of EN rows left: stories (orderflowgoblin, soovwrld), plain concept lessons (algovistra, masterofbulls9, OTE, candles part 2),
  event reels (Fed, use before the late January FOMC). Both pages need a fresh scout for money guides and roadmaps.

## 2 JAN STUDIO NOTE
- xau 0 waiting (the 4 held items do not count), xauhi 0: made 2 + 2, keeping the LEARNINGS rule of 2 a day on xauhi and the xau plan
  (English versions of the proven xauhi money guides for Dubai buyers). xau: goldtola (goldgalleryslalah 323,509, Dubai 10 tola bar =
  116.64 g, example 400 AED a gram), karat (roshnideshmukhh 114,828, 24K/22K/21K/18K). xauhi, from a fresh keyword scan (the HI list had
  no proven money guides left): huid_hi (ca.poojaonfinance DeTbhe7tjoo 150,658, BIS Care HUID check), exch_hi (roshnideshmukhh
  DemjwWmxWA8 90,793, old gold exchange = sale, 12.5% LTCG, remaking instead). Queued in share order per page.
- Facts checked: LTCG on gold over 24 months 12.5% without indexation (2026 rules pages); 2006 India gold about Rs 8,400 per 10 g;
  HUID 6 characters, mandatory since 1 July 2021, BIS Care verifies purity, item type and jeweller and takes complaints; 10 tola bar 116.64 g.
- Good HI scan queries for money guides: 'purana sona bechne par kitna milta hai', 'huid gold check', 'making charge gold hindi'.
  Most jeweller bill and rate formula reels (marketians DJLZ1_Szfyd 377,742; pankush.chhabra DB_ejKfyy_h 69,649) repeat the
  hallmark_hi rate formula: skip them. New page worth watching: roshnideshmukhh (two 90K+ share money guides).
- git grep in the blob:none clone fetches blobs and hangs: use plain grep -r on the working tree for shortcode dedupe.
