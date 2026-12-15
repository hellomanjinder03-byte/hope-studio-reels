# Explainer pages runbook

Four local Instagram explainer pages in the style of @merkytv ("the world explained every day"):

| Key | Handle | Country | Language | Time zone | Posting |
|---|---|---|---|---|---|
| uk | @britexplained | United Kingdom | English (UK spelling) | Europe/London | automatic |
| de | @deutschlanderklaert | Germany | German | Europe/Berlin | automatic |
| nz | @kiwiexplained | New Zealand | English (NZ spelling) | Pacific/Auckland | automatic |
| uae | @emiratesexplained | UAE | English | Asia/Dubai | owner approves by email first |

Goal: be the FIRST page in the country to explain the newest, most talked about, most shareable story.
Every post must make someone think "I have to send this to my friend". Sends and saves grow the page.

**Before choosing a topic or writing anything, read explainer/LEARNINGS.md (updated every morning from real numbers) and follow the rules for your page.**

## 1. Find the topic (most important step)

Freshness rule: the story must have broken or moved in the last 24 hours (ideally the last 6), or be a
"useful right now" topic (a deadline this week, a price change today, a holiday coming up, a match tonight).
Never post something the country already finished talking about days ago.

Research every run, at least 6 searches, in the page's language:
* Breaking and most read: the national news sites' most read lists and live pages
  (UK: BBC, Sky News, Guardian, Independent; DE: tagesschau, Spiegel, Zeit, Bild, n-tv;
  NZ: RNZ, NZ Herald, Stuff, 1News; UAE: WAM, Gulf News, Khaleej Times, The National, Dubai Media Office).
* What people search: Google Trends "trending now" for the country (trends.google.com/trending?geo=GB, DE, NZ, AE).
* Money and daily life: prices, bills, fuel, rent, tax, salaries, interest rates, benefits, new laws and rules
  starting soon, travel and airport changes, transport strikes, weather warnings, school and holiday dates.
* Sports: big matches, results, transfers, records, national team news (football, rugby, cricket, F1, etc.).
* Viral and interesting: stories blowing up on social media, record breaking facts, surprising stats,
  "things you didn't know" about the country, big brand or celebrity news tied to the country.
* World events, but ONLY through the country angle ("what this means for people in the UK").

Score each candidate out of 10 on: new (how recent), shareable (would people send it), useful or surprising,
local relevance. Pick the highest. Breaking big stories always win. Never repeat a topic already in posted.md
for that page unless there is a genuinely new development (then say what changed).

Facts: every number, date and name must be confirmed by an official source or two reliable outlets.
Sports scores only once the match is finished. Write in your own words; never copy article sentences.

UAE extra rules: only use official or major UAE outlets for UAE news, no rumours, nothing critical of the
government, rulers, religion or other countries' leaders, no politics opinions. Keep it positive and useful.

## 2. Write the post

Carousel spec (JSON) for render.py:
```json
{"page": "uk",
 "head": "Short punchy cover headline with *two* accent *words*",
 "slides": [["Slide title", ["A short paragraph.", "• A bullet becomes a card"]], ...],
 "stats": {"1": ["£20,000", "short label"]},
 "src": "Source name, short"}
```
* Cover headline: max about 60 characters, a hook that makes people swipe (number, change, warning, surprise).
* 3 to 5 inner slides, each 1 to 4 short lines. Plain simple words. The story must make sense with no context.
* stats: optional big number for an inner slide (key = inner slide number starting at 1).
* German page: everything in natural German.
* NEVER use hyphens or dashes ("-", "–", "—") anywhere in slides or captions. Rewrite instead.

Caption (written to be found in Instagram Search and Google, and to be sent):
* First line = hook that also contains the words people would SEARCH for this story, including the country or
  city name (e.g. "UK petrol prices: what changes on 1 January 🚗", "Dubai Salik new rates explained").
  Instagram and Google read the first line most.
* 2 to 4 short paragraphs with the key facts. Name the places (city, region, country) and the people,
  teams or brands in the story in plain text, so the post matches local searches.
* A question that people can answer in one word or a number ("Would you pay this? 👇"), comments help reach.
* A send line aimed at a specific person ("📩 Send this to someone who drives every day"). Sends to friends
  are the strongest signal for reaching non followers.
* "Source: ..." (German: "Quelle: ...").
* 3 to 5 hashtags: 1 or 2 broad local ones (#uk #dubai #deutschland #newzealand) plus 2 or 3 specific to the
  story (#salik #premierleague #bahnstreik). No banned or spammy tags, no long hashtag blocks.

Slides for reach:
* Cover: a big clear promise or surprise in under 10 words. The photo must show the actual subject.
* Slide 2 must ALSO work as a hook on its own: Instagram often re shows a carousel starting from slide 2 to
  people who did not swipe. Put the most surprising number or fact there.
* Keep it 4 to 7 slides total; each slide must make people want the next one.
* Never put another account's watermark, logo or screenshot in a slide (original content only).

## 3. Make and post it (Composio workbench)

Use COMPOSIO_REMOTE_WORKBENCH. Each cell has a hard 3 minute limit and the sandbox can reset at any time,
so run ONE step per cell. Files saved under /mnt/files persist.

```python
# Cell 1 (also run again after any reset)
import requests; exec(requests.get("https://raw.githubusercontent.com/hellomanjinder03-byte/hope-studio-reels/main/explainer/pipeline.py").text); setup()
# Cell 2: find a real photo (reuse licensed). Try 1 to 3 queries, pick the most fitting, eye catching one.
cands = photos_for("Big Ben London")
# Cell 3
keys = render_upload(SPEC, cands[INDEX], extra={2: (cands2[J], 0.3)})  # extra = photo panels with faces
# Cell 4 (only after checking slides, see below)
print(publish("uk", CAPTION, keys))
```
* Before publishing, look at the cover and at least one inner slide (upload_local_file gives an s3_url; or
  open the jpg with PIL and display it) and check nothing is cut or overflowing. Fix the text and re-render if so.
* Photos: real, reuse licensed photos only (Openverse or Wikimedia Commons via photos_for). Never use logos,
  screenshots or news agency photos.
* PHOTO SOURCES (owner's rule: proper, specific photos, but only from sources that allow reuse). Try in order:
  1. The actual subject from free licensed sources: `photos_for("exact name / venue / event")` (Wikimedia
     Commons, Flickr Creative Commons via Openverse). Best for public figures, places, teams, landmarks.
  2. Official images: government and public bodies (gov.uk and No 10 images are Open Government Licence;
     police, NHS, ministries, Dubai Media Office, WAM, NCM), or a company / club / event PRESS KIT or newsroom
     image made for media use. Find them with web search, then `official_photo(image_url, by="...")`.
  3. Real people and real scenes from `stock_photos("query", "unsplash")` or `stock_photos(..., "pexels")`
     (costs a fraction of a cent per photo from the Composio wallet: at most 2 searches of 8 per post).
     Use for everyday topics: shoppers, drivers, commuters, families, offices, weather, food prices.
  NEVER use news agency photos (Getty, Reuters, AP, AFP, PA, EPA, Shutterstock) or photos taken from news
  sites or social media posts. If a story is about a specific person and no licensed photo of them exists,
  use the most relevant real scene instead, never a look-alike.
* LOOK BEFORE YOU PICK (mandatory, carousels and reels): titles lie. For every photo you use, run
  `preview_photos("<id>_<n>", cands)` in the workbench, then on this machine `git pull` and open
  explainer/media/previews/<id>_<n>.jpg with the Read tool and actually look at the candidates.
  Only pick a photo that clearly shows THE ACTUAL SUBJECT of the story (the real place, event, person,
  team or object), is sharp, well lit and good looking, and is a real photo. Reject: composites or montages
  of landmarks, replicas or look-alikes, a different place or event, generic stock that does not match,
  blurry, dark, tiny, watermarked or text-heavy images, maps and logos. If nothing fits, search again with
  better queries (the exact venue, the person's full name, the event name plus year). If still nothing fits,
  use a clearly related real photo (the venue entrance, the city skyline at night) rather than a wrong one.
* FACES SELL. Use photos with real human faces as much as possible, and always photos of the actual topic:
  - If the story is about a person (politician, athlete, celebrity, CEO), the cover is a clear photo of THAT
    person's face. Search their full name; Commons has licensed photos of most public figures.
  - Sport: the actual player, manager or team celebrating, or fans in the stadium.
  - Money, prices, rules, transport, weather: real people in that scene (shoppers at a till, drivers at a
    petrol pump, commuters on a platform, people in the rain), in that country if possible.
  - Never present a random member of the public as involved in a negative story (crime, scandal, illness);
    use the place or a neutral scene there instead. Avoid children as the main subject.
* Use 2 or 3 photos per carousel: the cover plus a photo panel on 1 or 2 inner slides (pass
  extra={inner_slide_number: (candidate, focus)} to render_upload). Pick slides with short text for panels.
* Faces must never be cut off: set spec "photo_focus" (0 keeps the top of the photo, 0.5 centre; about 0.2
  to 0.35 when faces are high) and the focus value for each panel. Check the rendered slides.
* If publish fails, run recent_posts(page) before retrying so nothing is posted twice.
* The workbench sandbox is SHARED by all page runs at the same time, so generic variables (SPEC, CAPTION, keys,
  cands) can be overwritten by another run between cells. Use page prefixed names (NZ_SPEC, NZ_KEYS) and check
  every key name starts with your page ("nz_slide_") before publish. On 2026-12-08 this put German slides on @kiwiexplained.
* Never use COMPOSIO_PROXY_EXECUTE for Instagram (it posts to the default account). pipeline.publish already
  passes the right account and checks the username; if it says "STOP wrong account", stop and tell the owner.

## FINAL FRESHNESS CHECK (every carousel and reel, right before publishing)

Check today's date and the current local time in the page's country. Re read the headline, script and caption:
* If it says tonight, today, tomorrow, this weekend, starts at, or counts down to something, confirm that moment
  has NOT passed yet in that country. If it has, do not publish: rewrite it as the result or the news after the
  event (who won, what happened, what changes now), or pick a different story.
* Never publish a preview of an event that is over, a deadline that has passed, or prices that have changed.
* Do one quick search for the story to make sure nothing new happened since you wrote it.

## 4. Reply to comments (every run, before posting the new one)

Early replies tell Instagram a post is creating conversation. Run `unanswered_comments(page)` and reply to each
genuine comment with `reply_comment(page, comment_id, text)`: short, friendly, factual, in the page's language,
sounding like a local news page (no emojis spam, no links, never argue, never mention the owner or other pages).
If someone asks a question you can answer from the post's facts, answer it. Skip spam, insults and anything
political or offensive (leave those alone). Maximum 15 replies per run. UAE: keep replies extra neutral.

## 5. Log it

Add a row to explainer/posted.md: `| YYYY-MM-DD HH:MM (local) | page | topic | permalink |`.
Then `git pull --rebase origin main` and `git -c push.negotiate=true push origin HEAD:main` (retry once on conflict).

## UAE approval flow (emiratesexplained only)

The owner approves every UAE post by email.
1. Start of each UAE run (after the comment replies in step 4): search Gmail for replies to threads with subject starting "[Emirates Explained] Approve".
   For each pending item in explainer/pending/uae.md whose thread has a reply saying POST (or yes, ok, approve),
   (for items of type reel: publish with reel_container(page, caption, url) then reel_finish(page, cid))
   first run recent_posts("uae") and skip publishing if a post with the same caption start already exists
   (another run may have published it; just mark it posted), then check the facts are still current, then publish it with the saved keys (re-upload the slides from the repo
   folder if the keys are older than a few hours) and move it to posted.md. A reply saying NO or SKIP: remove it.
   Pending items older than 24 hours with no reply: drop them if they were time sensitive.
2. Then make a new post as normal but do NOT publish. Commit its slides to explainer/pending/uae/<id>/ and push,
   and email the owner (the connected Gmail account's own address) with subject
   "[Emirates Explained] Approve: <cover headline>", containing the caption and jsDelivr links to each slide
   (https://cdn.jsdelivr.net/gh/hellomanjinder03-byte/hope-studio-reels@<commit sha>/explainer/pending/uae/<id>/slide_N.jpg)
   and the line "Reply POST to publish, or SKIP." Add the item to explainer/pending/uae.md.

## Volume

5 scheduled runs a day per page. Each run posts 1 carousel. If there is a SECOND big fresh story that would be
missed by the next run, post it too (wait about 15 minutes between them). Maximum 7 posts per page per day.

## REELS (2 a day per page: uk, nz, uae; de once its German voice download is allowed)

Reels are how the pages reach non followers. EARLY SHARE LINE (owner rule 15 Dec 2026, every reel): right after the hook scene, one short voice line asking viewers to send it to a friend or to themselves so they do not lose it (German: "Schick das einem Freund oder dir selbst, damit du es nicht verlierst."). Same topic rules as carousels (freshest, most shareable story,
facts confirmed), but pick the single story of the moment people are most likely to SEND to a friend. It may
be a story that also got a carousel, as long as the reel is not a copy of the slides. Never repeat a reel topic
in posted.md (reels are logged with "reel" in the topic column).

Design (fixed, the owner approved it on 12 Dec): scene 1 is the HOOK, a full screen photo (a face or the most
striking image of the story) with a big white headline in the dark area at the bottom; the voice starts at once.
Later scenes: calm dark background, the photo in a rounded frame, plain white headline above it, centred white
captions below. No end screen. Everything stays inside Instagram's safe area. Do not change the design.
Length: 12 to 20 seconds total, 3 to 5 scenes, a new photo every 2 to 4 seconds. Put the follow and send
prompts in the caption, not in the video. The scene 1 headline is the hook (max about 6 words, the most
surprising fact or number), and the first voice line says it in under 2 seconds.

1. Write the script as a spec JSON at explainer/reel_specs/<id>.json (id like 20261209-uk-energy-cap):
   ```json
   {"page": "uk", "media_dir": "<id>",
    "scenes": [{"photo": 0, "focus": 0.3, "head": "Energy bills drop in January", "vo": "Good news if you pay energy bills..."},
               ...]}
   ```
   * 3 to 5 scenes, whole voiceover 12 to 20 seconds. Scene 1 is the hook: a surprising fact, number or
     question in the first 2 seconds ("Your energy bill is about to drop. Here's by how much.").
   * Voice lines: natural spoken English (German for de), short sentences, like a friend explaining it.
     Write numbers the way they are said ("thirty pounds"). No hyphens or dashes anywhere.
   * Headlines ("head"): max about 6 words, plain text (no stars).
   * Photos: 2 to 4 real photos, faces first (the people in the story, real people in the scene). "photo" is
     the index into the photos you push in step 2; "focus" 0 to 1 keeps faces in the frame (0.3 when high).
2. Photos (Composio workbench, one step per cell):
   `exec(...pipeline.py); setup()`, then `cands = photos_for("query")` for each photo, then
   `push_photos("<id>", [cands[i], cands[j], ...], lang)`. This saves them to explainer/media/<id>/ in the repo.
3. Render on THIS machine (not the workbench): `git pull`, then
   `python3 explainer/reel_local.py explainer/reel_specs/<id>.json /tmp/<id>.mp4`
   (first run installs the voice engine and downloads models, a few minutes). Open the printed _check.jpg
   with the Read tool and look at it: headline readable, faces in frame, captions not cut. Fix and re render
   if anything is wrong.
4. Host the video: commit it to the reel-videos branch (not main):
   `git fetch origin reel-videos && git worktree add /tmp/rv origin/reel-videos && cd /tmp/rv && git checkout -B reel-videos`,
   copy to `<page>/<id>.mp4`, commit, `git push origin reel-videos`, wait 60 seconds.
   URL: https://cdn.jsdelivr.net/gh/hellomanjinder03-byte/hope-studio-reels@<commit sha>/<page>/<id>.mp4
   If reel_finish says ERROR, test the URL: jsDelivr refuses the reel-videos branch once it passes 50 MB
   ("Package size exceeded"). Then use https://raw.githubusercontent.com/hellomanjinder03-byte/hope-studio-reels/<commit sha>/<page>/<id>.mp4 (worked 14 Dec).
5. Post (workbench): `print(reel_container(page, CAPTION, URL))` then `print(reel_finish(page, CID))`, then in a NEW cell `print(reel_story(page, CID, URL))` (ALWAYS pass the same video URL; a lost URL is why stories were skipped on 15 Dec) to share it to Stories. OWNER RULE: a Story NEVER shows the full reel (he wants viewers to visit the page). The render writes a short teaser `<name>_story.mp4` next to the reel (explainer/teaser.py: the hook, then a "watch the full video, tap our name above" card). Commit it with the reel; story_post only ever posts that teaser and skips the Story if it is missing (owner asked 14 Dec; if it says STORY WAIT, call `story_post(page, sid=SID)` again)
   (call reel_finish again if it says WAIT). Caption: same rules as carousel captions, plus a last line with
   the photo credits printed by reel_local.py ("Photos: ...").
   UAE: do NOT publish. Email the owner "[Emirates Explained] Approve reel: <headline>" with the caption and
   the video URL, and add it to explainer/pending/uae.md with type reel and the URL. The hourly approval check
   publishes it with reel_container + reel_finish after he replies POST.
6. Log it in explainer/posted.md (topic starts with "reel:"), commit the spec on main, push.
