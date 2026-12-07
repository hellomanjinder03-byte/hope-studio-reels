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

Caption: hook line with one emoji, 2 to 4 short paragraphs with the key facts, a question to drive comments
("... 👇"), a share line ("📩 Send this to ..."), "Source: ..." (German: "Quelle: ..."), then 4 to 6 hashtags.

## 3. Make and post it (Composio workbench)

Use COMPOSIO_REMOTE_WORKBENCH. Each cell has a hard 3 minute limit and the sandbox can reset at any time,
so run ONE step per cell. Files saved under /mnt/files persist.

```python
# Cell 1 (also run again after any reset)
import requests; exec(requests.get("https://raw.githubusercontent.com/hellomanjinder03-byte/hope-studio-reels/main/explainer/pipeline.py").text); setup()
# Cell 2: find a real photo (reuse licensed). Try 1 to 3 queries, pick the most fitting, eye catching one.
cands = photos_for("Big Ben London")
# Cell 3
keys = render_upload(SPEC, cands[INDEX])
# Cell 4 (only after checking slides, see below)
print(publish("uk", CAPTION, keys))
```
* Before publishing, look at the cover and at least one inner slide (upload_local_file gives an s3_url; or
  open the jpg with PIL and display it) and check nothing is cut or overflowing. Fix the text and re-render if so.
* Photos: real, reuse licensed photos only (Openverse or Wikimedia Commons via photos_for). Prefer a photo of
  the actual place, person, team or object in the story. Never use logos or news agency photos.
* If publish fails, run recent_posts(page) before retrying so nothing is posted twice.
* Never use COMPOSIO_PROXY_EXECUTE for Instagram (it posts to the default account). pipeline.publish already
  passes the right account and checks the username; if it says "STOP wrong account", stop and tell the owner.

## 4. Log it

Add a row to explainer/posted.md: `| YYYY-MM-DD HH:MM (local) | page | topic | permalink |`.
Then `git pull --rebase origin main` and `git -c push.negotiate=true push origin HEAD:main` (retry once on conflict).

## UAE approval flow (emiratesexplained only)

The owner approves every UAE post by email.
1. Start of each UAE run: search Gmail for replies to threads with subject starting "[Emirates Explained] Approve".
   For each pending item in explainer/pending/uae.md whose thread has a reply saying POST (or yes, ok, approve),
   check the facts are still current, then publish it with the saved keys (re-upload the slides from the repo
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
