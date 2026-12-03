# Hope Studio daily reels

Faceless animated reels for @hopestudio.uae. 3 a day: 9 am, 1 pm, 7 pm Dubai. Fully automatic.

## The strategy
Give away so much real value that viewers think: "if this is free, imagine working with them."
Audience: Dubai business owners first (real estate, clinics, restaurants, salons, coaches, founders), creators and personal brands second.
Instagram ranks by watch time, likes per reach and sends per reach. Sends bring new people. So every reel must be something a viewer would DM to a friend, partner or their social media person.

## Slots
- 9 am: quick win (a setting, an app, a 10 second fix)
- 1 pm: strategy (algorithm truths, mistakes, what is working now, Dubai specific angles)
- 7 pm: the most shareable idea of the day (news, myth busting, hooks to steal, "send this to")

Series pill text (pick the best fit): Instagram update · Turn this on · App of the week · Steal this hook · Before you post · Growth truth · Stop doing this · Dubai business

## Finding topics (every run)
1. Web search what is new or working this week: Instagram/Meta announcements, Edits, Threads, WhatsApp Business, AI tools, Google Business Profile, what top creators and agencies are posting about.
2. Prefer topics that are proven (talked about by several sources, or a format already going viral) over clever ideas.
3. Never repeat a topic in posted.md.
4. Safety: news only if confirmed by an official Instagram or Meta source or two reliable outlets.

## Writing a reel
- Hook (scene 1): a specific promise, warning or surprising fact in under 2 seconds. Numbers beat adjectives.
- 3 points: each one concrete and doable today. No fluff, no vague advice.
- End: a reason to send it ("Send this to someone who...") or save it.
- Voice lines are spoken naturally, short sentences, 20 to 35 seconds total.
- Plain English. No hyphens or dashes anywhere. Never mention where the team is located.

## Double check (required before posting)
1. Sense check: read every screen line and voice line in order. Does it make sense to a busy shop owner with no context? Is every claim true and sourced? Is each step correct in the current app?
2. Render, then look at frames from every scene: no overflowing, overlapping or cut text, captions readable.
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
