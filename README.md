# Hope Studio daily reels

Faceless animated reels for @hopestudio.uae. Posted every day at 7 pm Dubai, fully automatic.

## Series rotation (by day of year, mod 5)
0 Instagram update · 1 Turn this on · 2 App of the week · 3 Steal this hook · 4 Before you post

## Daily run
1. Pick today's series. Research the topic on the web.
2. Safety rule: news (Instagram update, app news) goes out only if confirmed by an official Instagram or Meta source, or two reliable outlets. Otherwise switch to an evergreen series for the day.
3. Write `specs/YYYY-MM-DD-slug.json` (see existing specs). 5 scenes: title, 3 points, end. Short lines, one orange highlight per scene, plain words.
4. `pip install --break-system-packages kokoro-onnx soundfile playwright numpy && python3 make_reel.py specs/<f>.json reels/<f>.mp4`
5. Look at 5 frames before posting.
6. Commit and push to main. Video URL: `https://cdn.jsdelivr.net/gh/hellomanjinder03-byte/hope-studio-reels@main/reels/<f>.mp4`
7. Post through Composio Instagram: create container via Graph API proxy with `media_type=REELS`, `video_url`, `caption`, `is_ai_generated=true`; wait until FINISHED; publish.
8. Log the permalink in `posted.md`.

## Caption rules
Hook line, 2 short sentences of value, a share or save ask, 5 hashtags. No hyphens or dashes anywhere. Never mention team locations.
