# Hope Studio daily reels

Faceless animated reels for @hopestudio.uae. 1 a day at 7 pm Dubai. Fully automatic.

This runbook was updated on 12 Dec 2026 (demo style). It wins over anything older in the routine prompt about formats, length or the look. Posting, account, voice and music rules in the routine prompt still apply.

**Before choosing a topic or writing anything, read explainer/LEARNINGS.md (updated every morning from real numbers) and follow the rules for your page.**

## The strategy (updated 12 Dec 2026)
Goal (owner, 12 Dec 2026): FOLLOWERS first. The page stays faceless: our 3D robot mascot is the host, the voice is the free AI voice.
Owner's call on 12 Dec 2026, after studying a reel he liked (@theagentbro_, "ChatGPT can call 10,000 leads"): switch to result first tutorials. Show a money or time result for a Dubai business, then demo exactly how to get it, then a comment keyword trigger.
Audience: Dubai business owners first (real estate, clinics, restaurants, salons, gyms, cafes, coaches, founders), creators second.
Instagram ranks by watch time, likes per reach and sends per reach. Comments on a keyword plus "follow first so the DM reaches you" turn viewers into followers. Every reel still has to be worth sending to one specific person.

Why: the first 19 reels (3 to 11 Dec) got a median of 24 views; 77% swiped away in 3 seconds. The flat text style looked like every agency. The owner wants the demo style: mascot host, formula hook, real looking app screens, something moving every half second.

## Formats (pick one per day)
1. AI tutorial demo (main format, up to 5 a week). One AI or app trick that gets a Dubai business a clear result (more leads, more bookings, more reviews, hours saved, a month of content). Hook = the result. Then the live demo (chat app, cursor, file, typed prompt, results streaming in), then the payoff number, then the comment trigger. Tools: ChatGPT, Claude, Gemini, Canva, CapCut, WhatsApp Business, Instagram, Google Business Profile, Meta Business Suite, Excel or Sheets. Only features that exist today: confirm in the tool's official help page or announcement before writing (search every run). A prompt trick that any chatbot can do needs no source, but never claim a feature, price or number you have not confirmed.
2. Money breakdown (about once a week). A Dubai or UAE brand or trend and the one lesson any business can copy, shown with numbers (cards or month or counter visuals). Facts from two reliable outlets (Gulf News, The National, Khaleej Times, Arabian Business). Brand names and facts only, never logos, nothing negative or unproven.
3. Stop doing this (about once a week). One costly mistake a business makes on Instagram, WhatsApp or Google, and the fix, demoed.
Never the same tool or topic as the last 3 rows of posted.md. Never repeat a topic in posted.md.

## Comment trigger (every reel)
End scene = the comment visual: "Comment <KEYWORD>" headline, a comment being posted, a DM arriving from hopestudio.uae, the Follow button tapped. Voice: "Comment <keyword>, and I'll send you <the exact prompt / the checklist / the steps>. Follow first, so the DM reaches you."
The keyword is one short word in capitals that matches the topic (REVIEWS, LEADS, MENU, BOOK).
Someone must really send that DM. So every run adds a row to dm-replies.md: date, keyword, and the exact text to send (the full prompt or steps, ready to paste, no dashes). The run's message to the owner names the keyword and says the reply is in dm-replies.md.

## Writing a reel (retention first)
- First frame already shows the formula row and the badge (engine 3 does this). The badge is the result in 2 to 4 words ("30 Reels Free", "10,000 Calls", "Bookings x2").
- First voice line = the promise in one breath, under 5 seconds, no warm up, no "Did you know".
- Whole reel 20 to 30 seconds, 4 or 5 scenes: hook, demo, live result, payoff number, comment trigger.
- Short punchy voice lines, like a live demo: "Then watch. Review one? A before and after. Review two? A chat skit." Every visual beat lands on a word.
- Screen text: plain English, title case badges, *asterisks* around the one word to highlight in a title.
- No hyphens or dashes anywhere. Never mention where the team is located.

## Engine 3 (default from 12 Dec 2026): demo style
Set "engine": 3. Copy specs/examples/v4-demo.json (the approved test reel, tests/v3-test-reviews.mp4).
The look: deep navy background with a cobalt glow, lime accents, Bricolage Grotesque headlines, 3D robot mascot host at the bottom (engine/host3d.js, three.js) that lip syncs to the voice, captions 3 words at a time above the host with the spoken word in lime.
Scene fields:
- "formula": the hook equation row, e.g. ["reviews","+","ai","=","1f3ac"]. Items are tiles (reviews, ai, whatsapp, instagram, calendar, phone, hope), "+", "=", "→" or a Twemoji code from engine/emoji (add more SVGs from the @twemoji/svg npm package if needed). Repeat the same formula on following scenes to keep it on screen; leave it out on the comment scene.
- "head": {"style":"badge","lines":["30 Reels Free"]} (lime pill) or {"style":"title","lines":["Paste your *reviews*"]} (white with a lime highlight).
- "host": mascot cues [{"at":"word","pose":"point|up|present|wave|both|think|idle","face":"happy|wow"}]. Point when showing the demo, up and wow on the big number, wave on Follow.
- "pops": emoji pops [{"e":"1f92f","at":"word","x":880,"y":620}]. Keep them right of the stage, y 600 to 750, so they never cover the headline.
- "visual" kinds:
  - connect: a, b (tiles), at, label. Two tiles join with a glowing cable. Good hook.
  - chat: app (default ChatGPT), file, file_sub, file_at, prompt, prompt_at, send_at, replies [{e,t,s,at}], instant (true = prompt already sent, use for the results scene). A cursor attaches the file, the prompt types itself, results stream in.
  - cards: n, cols, from, to, label, at, end_at, states [[label,colour]]. Grid of lead or customer cards flipping status while a counter runs.
  - month: to, label, at, end_at. A big counter fills a 30 day grid.
  - steps: items [{t,at}]. Numbered steps that tick in.
  - comment: word, type_at, dm_at, follow_at, dm, others [{u,t}] (invented handles only). The comment trigger end scene.
Timing fields ending in _at take a word from that scene's voice line (first word starting with it) or seconds.
Old engines: "engine": 2 (Big DM blue look) and 1 still work for old specs.

## Double check (required before posting)
1. Sense check: read every screen line and voice line in order as a busy shop owner with no context. Is every claim true and sourced? Does the demo match how the tool really works today?
2. Render, then look at frames from the start, middle and end of every scene: no overlapping or cut text, the badge and title never collide with the stage, emoji never cover text, the mascot's arms stay in frame, each beat lands on its word.
3. Clock: whole reel 20 to 30 seconds.
4. Score it 1 to 10 for "would a Dubai business owner send this to someone or comment the keyword". Below 8, rewrite and re-render.
5. dm-replies.md has the reply for this reel's keyword.

## Build
pip install --break-system-packages kokoro-onnx soundfile numpy playwright
python3 make_reel.py specs/<f>.json reels/<f>.mp4
Engine 3 renders the 3D mascot with WebGL in headless Chromium (SwiftShader flags are set in make_reel.py). A 26 second reel takes about 4 minutes.
Background music is original, made by bgm.py, ducked under the voice (5 styles: lofi, house, pop, cinematic, trap; use a different "music_style" from the last reel in posted.md, matching the mood). "music_volume" default 0.16, 0.14 suits demo reels.
Voice (free, local): "voice": "bm_george:0.5+bm_fable:0.5", "lang": "en-gb", "speed": 1.15, "pitch": 0.97. Online voice services (ElevenLabs, Higgsfield) are not used.

## Post
Push to main. URL: https://cdn.jsdelivr.net/gh/hellomanjinder03-byte/hope-studio-reels@<commit sha>/reels/<f>.mp4 (always use the commit sha, never @main, so the CDN never serves an old copy)
Composio Instagram proxy: POST /40396750086636020/media (media_type=REELS, video_url, caption, share_to_feed=true, is_ai_generated as below), wait for FINISHED, POST /40396750086636020/media_publish. Log in posted.md, including the format number from Formats.

AI label rule (Meta): animated graphics, text and music never need the label. A realistic AI voice does. So set is_ai_generated=true on every reel that uses the AI voice (Kokoro). Leave it off (false) only when every voice line in the reel is a real human recording passed in through the scene "audio" field, or the reel has no voice at all. Posting an AI voice reel without the label risks losing recommendations.

## Captions
Hook line with the result, two or three short sentences with the how, then "Comment <KEYWORD> and I'll send you <the thing>. Follow first so the DM reaches you.", then 5 hashtags including #dubaibusiness. No dashes.

## Trial reels
Not possible for now: the Composio Instagram post tool has no trial option, and the proxy is not allowed (it posts with the wrong account). Post normally.

## Weekly boost (owner does it in the app)
A separate Saturday check tells the owner which reel had the best shares per reach. The owner boosts it with about AED 30 (UAE, age 25 to 55, business interests, goal: profile visits).

## Weekly review (every Sunday run, before making the reel)
Read only. Never change or delete posts.
1. Composio Instagram, account hopestudio.uae (account id instagram_cardo-titi, confirm the username first). INSTAGRAM_GET_IG_USER_MEDIA with insights.metric(views,reach,saved,shares,ig_reels_avg_watch_time) for the last 7 reels, and INSTAGRAM_GET_IG_MEDIA_INSIGHTS metric reels_skip_rate for each. Also followers_count from INSTAGRAM_GET_USER_INFO.
2. Add one row per reel to the Weekly numbers table in posted.md: date, format, views, reach, shares, saves, skip rate, average watch seconds. Then one line: the week's median views and shares, follower count, best reel and why.
3. Plan next week: repeat the best format and hook style, drop what lost. Targets: skip rate under 60%, at least 1 share per 100 reach.
4. A fresh, honest result from this review can be the day's "We tested it" reel.
