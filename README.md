# Hope Studio daily reels

Faceless animated reels for @hopestudio.uae. 1 a day at 7 pm Dubai. Fully automatic.

This runbook was updated on 11 Dec 2026. Where the routine's own prompt says "three points", "title, three points, end" or to research what is new this week, the Formats, Finding topics and Writing rules below win: hook plus 2 points or one skit, 12 to 20 seconds. Posting, account, voice and music rules in the routine prompt still apply.

## The strategy (updated 11 Dec 2026)
Goal (owner, 12 Dec 2026): FOLLOWERS first. The page stays faceless (AI voice, animated). There is no client work to show yet, so skip format 4.
Give away so much real value that viewers think: "if this is free, imagine working with them."
Audience: Dubai business owners first (real estate, clinics, restaurants, salons, coaches, founders), creators and personal brands second.
Instagram ranks by watch time, likes per reach and sends per reach. Sends bring new people. So every reel must be something a viewer would DM to one specific person: their social media person, their partner, a friend who runs a business.

Why this changed: the first 19 reels (3 to 11 Dec) got a median of 24 views and 4 shares in total. About 77% of viewers swiped away in the first 3 seconds and the average watch was about 6 seconds. The page has almost no followers, so nearly every viewer is a stranger who decides in one second. Settings tips and Instagram news get saved, not sent, and every agency posts them. The best reel (Stop reposting, 155 views) warned people about something they were doing.

## Formats (pick one per day)
Rotate so the same format never runs two days in a row. Check the last 3 rows of posted.md.
1. Client chat skit (most shareable, use it at least twice a week). A funny, true to life WhatsApp chat between a Dubai business owner and their content agency or social media person. Build it with the chat visual: 4 to 6 short bubbles that pop in on cue words. The joke is a thing every agency hears ("Can it go viral by Friday?", "Budget? Exposure.", "Make the logo bigger", "Post daily but no budget for shoots"). End ask: "Send this to your social media person." Keep it kind: laugh with clients, never at a real person or business, no real names.
2. Industry callout. Name one type of Dubai business in the hook and give it one specific fix. Rotate industries (salons, clinics, restaurants, real estate agents, gyms, cafes, coaches). Hook example: "Dubai salon owners, your bio is losing bookings." End ask names the same person: "Send this to a salon owner you know."
3. We tested it. Real numbers from @hopestudio.uae itself (pull them read only through Composio, see Weekly review). Show the number, what it means, what we are changing. Hook example: "We posted 19 reels. 77% swiped in 3 seconds." End ask: "Send this to someone posting every day with no growth." Never make up or round numbers in our favour.
4. Before and after. A real client's reel or profile before and after, with real numbers. ONLY use a client listed in client-okays.md with their okay written there. If that file has no client, skip this format.
6. Dubai brand story (broad reach, about twice a week). How a Dubai or UAE brand, café, product or trend blew up, and the one lesson any business can copy. Example hook: "This Dubai chocolate bar went global without ads." Facts from two reliable outlets (Gulf News, The National, Khaleej Times, Arabian Business). Only the brand name and facts, never logos, nothing negative or unproven. End ask: "Send this to someone starting a business."
5. Quick win (settings tip, app tip, Instagram update). At most ONE a week. Frame it as a warning or a mistake ("Stop doing this"), not a feature tour, and still name who to send it to.

Series pill text (pick the best fit): Dubai brand story · Client chats · Dubai business · We tested it · Before and after · Stop doing this · Steal this hook · Growth truth · Instagram update

## Finding topics (every run)
1. Read posted.md: never repeat a topic, never run the same format two days running, and follow the Weekly numbers notes (do more of what beat the median).
2. For skits and callouts, base the joke or the fix on real, common situations. Web search what Dubai business owners and agencies complain about or ask this week if you need fresh angles.
3. For quick wins, prefer proven topics (talked about by several sources) over clever ideas.
4. Safety: news only if confirmed by an official Instagram or Meta source or two reliable outlets. No real people, client names or competitors mocked.

## Writing a reel (retention first)
People decide in the first second, then leave whenever the screen stops changing. So:
- First second: name the viewer ("Dubai salon owners") or show the result or the punchline setup. Frame one already shows the full headline and visual (engine 2 does this). No warm up, no "Did you know", no "Instagram just".
- First voice line: under 2 seconds spoken (about 6 words or fewer). Put the detail in the next line.
- Whole reel 12 to 20 seconds. That means a hook plus 2 points (or one skit), not 3 points. Each point's voice line is one short sentence (under 5 seconds). Cut any word that does not add value.
- Each point gets its own visual that SHOWS the point (a chat, a phone doing the step, a myth being stamped, a number counting, a before and after). Never a scene that is only text. The screen changes at least every 2 seconds.
- Screen headline: max 6 words, 2 lines. Put the key word in *asterisks* to make it lime.
- End: always name the exact person to send it to, matching the hook ("Send this to your social media person", "Send this to a clinic owner you know"), shown as a DM being sent (chat visual). Never "share with 5 friends".
- Plain English. No hyphens or dashes anywhere. Never mention where the team is located.

## The look: Big DM (from 12 Dec 2026)
Our reels must not look like every other agency page (black background, orange glow, grid, big uppercase captions). Every reel uses the Big DM look, which is on by default ("theme": "bigdm" in the spec; leave it in).
- Colours: cobalt blue background (#2436FF), lime accent (#D6FF3B) for key words, buttons and the active caption word, white text, deep navy (#0B1240) for text on lime. No orange.
- Type: Bricolage Grotesque, extra bold, lowercase, for headlines and captions.
- Chats: incoming bubbles white, our bubbles lime. Client chat skits are the hero format, so lean on the chat visual.
- Motion: scenes slide up into place, and a white paper plane crosses the screen with a dotted trail on every cut. That plane is our signature.
- Example in this look: specs/examples/v3-bigdm-skit.json.
- If the frames in this look come out broken (overlapping or cut text, unreadable captions, the plane covering a headline), set "theme": "classic" in the spec for that day, re-render, and write what broke in posted.md so it gets fixed.

## Engine 2 (default): scene visuals
Every scene takes "type" (title, point, end), "lines", optional "num"/"label" (points) or "kicker" (title), "vo", and a "visual". Copy specs/examples/v2-myths.json.
Visual kinds and their fields. Timing fields ending in _at take a word from that scene's voice line (the first word that starts with it, so pick a unique word) or seconds:
- stack: items (3 short lines), stamp ("MYTH", "WRONG", "OLD"). Cards slam in with stamps. Best hook visual for lists of mistakes or myths.
- myth: myth, truth, truth_label, strike_at, flip_at. Myth card gets struck out and stamped, then flips to the truth.
- compare: bad, good, good_at. Wrong way vs right way.
- counter: from, to, label, prefix, suffix, at, end_at. A big number counting with a ring. Use for any stat.
- chart: bars (numbers), labels, hi (index to highlight), prefix, suffix.
- steps: items (2 to 4 short steps). Checklist ticking off.
- list: phone settings screen. title, rows, hi (row index), toggle (true to flip a switch), tap_at, toast. Use for "turn this on" tips: rows must match the real app wording.
- compose: phone post editor. title, button, field (label above the text, default Caption), text (typed out), or from + typo + text (fixes a typo), tags (chips), tap_at, toast.
- calendar: phone calendar filling with posts. title, days, done_at, toast.
- chat: phone DM. name, msgs [{"me":true,"reel":true,"t":""},{"t":"reply"}]. Default for the end scene. For client chat skits use it in the title and point scenes too: name is the client (e.g. "Client"), each msg has t (one short line) and optional at (a word from the scene's voice line or seconds) so bubbles pop in on cue. me:true bubbles are the agency side.
- icon: name (hashtag, calendar, pencil, send, eye, heart, clock, chart, bell, sparkle, lock, play, check, phone, camera, user, msg, star, money, link), orbit (3 icon names). Fallback only.
Use at least 2 different visual kinds per reel (a client chat skit may be all chat scenes).
Safe zone: keep the top 280 px empty (Instagram puts its Reels and Friends tabs and back button there). The old top bar (logo, series pill, progress bar) is hidden for this reason. Nothing new goes above the headline. Sound effects (whoosh, pop, click, thud) are added automatically on transitions and visual beats.
Old engine: add "engine": 1 to a spec to use the previous text only style.

## Double check (required before posting)
0. Look: the frames are in the Big DM look (cobalt, lime, lowercase type, paper plane on cuts) and nothing is orange.
1. Sense check: read every screen line and voice line in order. Does it make sense to a busy shop owner with no context? Is every claim true and sourced? Is each step correct in the current app?
2. Render, then look at frames from the start, middle and end of every scene: no overflowing, overlapping or cut text, captions readable, each visual beat lands on the right word, the screen changes at least every 2 seconds.
3. Check the clock: first voice line under 2 seconds, whole reel 12 to 20 seconds. Fix and re-render if not.
4. Score it 1 to 10 for "would someone DM this to one specific person". Name that person. Below 8, rewrite and re-render.

## Build
pip install --break-system-packages kokoro-onnx soundfile numpy playwright
python3 make_reel.py specs/<f>.json reels/<f>.mp4
Background music is original, made by bgm.py, automatically ducked under the voice (5 styles: lofi, house, pop, cinematic, trap. Use a different "music_style" from the last reel in posted.md every time, matching the mood of the topic). Set "music_volume" (default 0.16) in a spec to adjust, or "music": false to turn it off.
Voice (free, runs locally): "voice": "bm_george:0.5+bm_fable:0.5", "lang": "en-gb", "speed": 1.1, "pitch": 0.97. Online voice services (ElevenLabs, Higgsfield) are not used.

## Post
Push to main. URL: https://cdn.jsdelivr.net/gh/hellomanjinder03-byte/hope-studio-reels@<commit sha>/reels/<f>.mp4 (always use the commit sha, never @main, so the CDN never serves an old copy)
Composio Instagram proxy: POST /40396750086636020/media (media_type=REELS, video_url, caption, share_to_feed=true, is_ai_generated as below), wait for FINISHED, POST /40396750086636020/media_publish. Log in posted.md, including the format number from Formats.

AI label rule (Meta): animated graphics, text and music never need the label. A realistic AI voice does. So set is_ai_generated=true on every reel that uses the AI voice (Kokoro). Leave it off (false) only when every voice line in the reel is a real human recording passed in through the scene "audio" field, or the reel has no voice at all. Posting an AI voice reel without the label risks losing recommendations.

## Captions
Hook line, one or two short value sentences, a send ask that names the person (same as the reel's end), then "Follow @hopestudio.uae for more like this.", 5 hashtags including #dubaibusiness. No dashes.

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
