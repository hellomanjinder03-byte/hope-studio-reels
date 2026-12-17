# MONEY STORY PAGE (@gamesxau, page key "ms") — owner, 17 Dec 2026
Wordless stick figure money stories (music + soft sound effects, no voice), remakes of the most viewed reels on
@xeno.explained, @pathlightvisuals, @finance.arc01, @stickmans.explain. Same structure and idea, our own small twists.
Engine: explainer/ms.py, episodes in explainer/ms_eps/<id>.py. Length: like the original (owner allowed it for this page).
Goal later: send viewers to the owner's client's Telegram with comment keyword CTAs (waiting for the owner's details).
Read PRESENTATION.md first. Owner rules: characters must match the reference exactly in role and body (CEO big belly,
manager small belly, worker flat; CEO gives the manager a handful, the manager passes ONE coin down).

## POSTER (scheduled daily 13:13 Dubai)
1. Workbench: exec pipeline.py from main; setup().
2. Load explainer/ms_queue.json from main. Take the first item with "posted" null whose "not_before" (Dubai time) has passed.
   None due: post nothing and say so.
3. URL = https://raw.githubusercontent.com/hellomanjinder03-byte/hope-studio-reels/<sha>/<video>
   print(reel_container("ms", caption, URL)); print(reel_finish("ms", CID)) (repeat on WAIT).
   Then Story with the teaser only: story_post("ms", <same base>/<story>) (repeat with sid on WAIT). Never the full reel.
   On "ERR publish" check recent_posts("ms") before retrying so nothing posts twice.
4. Write the permalink into the item's "posted" in ms_queue.json, commit, push.
