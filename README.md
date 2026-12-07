# Hope Studio daily reels

Faceless animated reels for @hopestudio.uae. 1 a day at 7 pm Dubai. Fully automatic.

## The strategy
Give away so much real value that viewers think: "if this is free, imagine working with them."
Audience: Dubai business owners first (real estate, clinics, restaurants, salons, coaches, founders), creators and personal brands second.
Instagram ranks by watch time, likes per reach and sends per reach. Sends bring new people. So every reel must be something a viewer would DM to a friend, partner or their social media person.

## Slots
One reel a day, posted at 7 pm Dubai. As it is the only reel of the day, make it the strongest one, using whichever content type fits best:
- quick win (a setting, an app, a 10 second fix)
- strategy (algorithm truths, mistakes, what is working now, Dubai specific angles)
- the most shareable idea of the day (news, myth busting, hooks to steal, "send this to")

Series pill text (pick the best fit): Instagram update · Turn this on · App of the week · Steal this hook · Before you post · Growth truth · Stop doing this · Dubai business

## Finding topics (every run)
1. Web search what is new or working this week: Instagram/Meta announcements, Edits, Threads, WhatsApp Business, AI tools, Google Business Profile, what top creators and agencies are posting about.
2. Prefer topics that are proven (talked about by several sources, or a format already going viral) over clever ideas.
3. Never repeat a topic in posted.md.
4. Safety: news only if confirmed by an official Instagram or Meta source or two reliable outlets.

## Writing a reel (retention first)
People decide in the first second, then leave whenever the screen stops changing. So:
- Hook (scene 1): one bold claim or warning with a number, spoken in under 4 seconds. Frame one must already show the full headline and visual (engine 2 does this). Open a loop: promise something they only get by watching ("number 3 is the one everyone gets wrong").
- 3 points: each is ONE idea, voice line 1 to 3 short sentences (under 7 seconds), and each gets its own visual that SHOWS the point (a phone doing the step, a myth being stamped, a number counting, a before and after). Never a scene that is only text.
- Screen headline: max 6 words, 2 lines. Put the key word in *asterisks* to make it orange. The voice and the auto captions carry the detail, so no body paragraphs.
- End: a reason to send it, shown as a DM being sent (chat visual).
- Whole reel 20 to 32 seconds. Cut any sentence that does not add value.
- Plain English. No hyphens or dashes anywhere. Never mention where the team is located.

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
- chat: phone DM. name, msgs [{"me":true,"reel":true,"t":""},{"t":"reply"}]. Default for the end scene.
- icon: name (hashtag, calendar, pencil, send, eye, heart, clock, chart, bell, sparkle, lock, play, check, phone, camera, user, msg, star, money, link), orbit (3 icon names). Fallback only.
Use at least 3 different visual kinds per reel.
Safe zone: keep the top 280 px empty (Instagram puts its Reels and Friends tabs and back button there). The old top bar (logo, series pill, progress bar) is hidden for this reason. Nothing new goes above the headline. Sound effects (whoosh, pop, click, thud) are added automatically on transitions and visual beats.
Old engine: add "engine": 1 to a spec to use the previous text only style.

## Double check (required before posting)
1. Sense check: read every screen line and voice line in order. Does it make sense to a busy shop owner with no context? Is every claim true and sourced? Is each step correct in the current app?
2. Render, then look at frames from the start, middle and end of every scene: no overflowing, overlapping or cut text, captions readable, each visual beat lands on the right word, the screen changes at least every 2 seconds.
3. Score it 1 to 10 for "would someone DM this to a friend". Below 8, rewrite and re-render.

## Build
pip install --break-system-packages kokoro-onnx soundfile numpy playwright
python3 make_reel.py specs/<f>.json reels/<f>.mp4
Background music is original, made by bgm.py, automatically ducked under the voice (5 styles: lofi, house, pop, cinematic, trap. Use a different "music_style" from the last reel in posted.md every time, matching the mood of the topic). Set "music_volume" (default 0.16) in a spec to adjust, or "music": false to turn it off.
Voice (free, runs locally): "voice": "bm_george:0.5+bm_fable:0.5", "lang": "en-gb", "speed": 1.1, "pitch": 0.97. Online voice services (ElevenLabs, Higgsfield) are not used.

## Post
Push to main. URL: https://cdn.jsdelivr.net/gh/hellomanjinder03-byte/hope-studio-reels@<commit sha>/reels/<f>.mp4 (always use the commit sha, never @main, so the CDN never serves an old copy)
Composio Instagram proxy: POST /40396750086636020/media (media_type=REELS, video_url, caption, share_to_feed=true, is_ai_generated=true), wait for FINISHED, POST /40396750086636020/media_publish. Log in posted.md.

## Captions
Hook line, two short value sentences, a send or save ask, 5 hashtags including #dubaibusiness. No dashes.
