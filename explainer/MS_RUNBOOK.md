# MONEY STORY PAGE (@gamesxau, page key "ms") — owner, 17 Dec 2026
Wordless stick figure money stories (music + soft sound effects, no voice), remakes of the most viewed reels on
@xeno.explained, @pathlightvisuals, @finance.arc01, @stickmans.explain. Same structure and idea, our own small twists.
Engine: explainer/ms.py, episodes in explainer/ms_eps/<id>.py. Length: like the original (owner allowed it for this page).
Goal later: send viewers to the owner's client's Telegram with comment keyword CTAs (waiting for the owner's details).
Read PRESENTATION.md first. Owner rules: characters must match the reference exactly in role and body (CEO big belly,
manager small belly, worker flat; CEO gives the manager a handful, the manager passes ONE coin down).

## POSTER (scheduled twice a day, 08:55 and 15:55 Dubai; owner: 2 reels a day, 9 am and 4 pm)
1. Workbench: exec pipeline.py from main; setup().
2. Load explainer/ms_queue.json from main. Take the first item with "posted" null whose "not_before" (Dubai time) has passed.
   None due: post nothing and say so.
3. URL = https://raw.githubusercontent.com/hellomanjinder03-byte/hope-studio-reels/<sha>/<video>
   print(reel_container("ms", caption, URL)); print(reel_finish("ms", CID)) (repeat on WAIT).
   Then Story with the teaser only: story_post("ms", <same base>/<story>) (repeat with sid on WAIT). Never the full reel.
   On "ERR publish" check recent_posts("ms") before retrying so nothing posts twice.
4. Write the permalink into the item's "posted" in ms_queue.json, commit, push.

## STUDIO (scheduled daily 02:17 Dubai): keep the queue full
Goal: at least 4 unposted reels in ms_queue.json at all times (2 posts a day). Make 2 new reels per run (more if the
queue has fewer than 4). not_before: the next free slots, "<date> 08:30" (morning) and "<date> 15:30" (evening).
1. Topic = the next unused row of TOPICS below (mark it DONE with the date). Before building, fetch the reference reel
   (GETANYAPI_INSTAGRAM_REEL_TRANSCRIPT with host_video true, then curl the hostedUrl) and make a frame sheet
   (ffmpeg fps=1/1, tile). STUDY IT FULLY: who does what, in which order, body shapes, what passes to whom, the ending.
   Match the story beat by beat; change only small details (setting, numbers, colours, the final words).
2. Write explainer/ms_eps/<id>.py with the ms.py helpers (person(... P with belly ...), coin, pile, glow, label).
   Render stills first (python3 ms.py <id> still out.jpg t...), fix, then render, run qa_sheet.py (MOTION PASS), check
   every frame: text inside safe areas, nothing overlapping, characters readable. Make the Story teaser (teaser.py <mp4> en).
3. Push mp4 + teaser to the reel-videos branch under gamesxau/ (fetch origin reel-videos, rebase FETCH_HEAD, push),
   add the queue item with the new sha and a caption (hook line, 1 to 2 lines of meaning, a send/tag/comment ask,
   8 hashtags, no hyphens or dashes), commit and push main.
4. Wordless reels (music + soft sound effects from media/sfx, never loud). Use the original's length.

### TOPICS (most viewed reels from the reference pages, in order)
| status | source | idea |
|---|---|---|
| DONE 17 Dec | xeno.explained Dg-YPgUJHYD | pipeline: CEO, manager, worker and one coin |
| DONE 17 Dec | pathlightvisuals DgVhB4NBVUt | 4 minds dig for treasure |
| DONE 17 Dec | finance.arc01 DgD6-DVCnM0 | 900 sales vs 95: more sales, less profit |
| DONE 18 Dec | xeno.explained Dg_uhUPpg_6 (4.7M) | "The step that saved him was the first one he broke" |
| SKIPPED 18 Dec | stickmans.explain Dgr13Jgz7_B (3.8M) | Champagne guy bids $200M accidentally (130 s voiced 3D dialogue story, cannot be told wordless with stick figures) |
| DONE 18 Dec | pathlightvisuals Dgam5yKBsvn (2.8M) | "Can he reach 5?" two easy reps, then Ego |
| DONE 19 Dec | pathlightvisuals DfOxfoKAFpC (8.7M) | Same $10K, two very different lives (car vs invest) |
| MOVED 18 Dec to @money.animated (owner) | richcardboard DfwtwhuJY-3 (5.9M views, 166K shares) | Four brothers, same $1,000, same cows |
| DONE 20 Dec (race, 22 Dec 08:30) | flowwmindset DfXzZbXuh6U (134K likes, 25 s) | "Which mindset are you?" RACE: 4 neon stick runners on a night stadium track, each with a name tag: OBSESSION (yellow), DISCIPLINE (blue), EGO (red), MOTIVATION (orange). 3 2 1 start. Ego sprints ahead ("CAMERA ON ME." "EASY." "WHO'S THE SLOW GUY?"), Discipline "same pace.", Obsession "faster." then "not enough.". Motivation drops back: "I'll go hard tomorrow." "...I'm done." and stops. Ego burns out and collapses ("NOT LIKE THIS!"). Obsession gets a red injury glow on the leg ("I'M FINE."), Discipline "just keep going.". Finish line: 1ST OBSESSION limps across, 2ND DISCIPLINE "so close.", Obsession "WORTH IT.". Speech bubbles are tiny one or two word lines. Our version: same beats and lines, our own stadium and colours; keep it 2+ days away from the other 4 minds reels (diggers, reach 5) so the page does not repeat itself |
| DONE 19 Dec | thoughtlinevisuals DfwUAt7ozQD (70K likes, 19 s) | SAME SALARY, DIFFERENT FUTURE: 3 stacked floors, POOR MINDSET (red), MIDDLE CLASS MINDSET (gold), RICH MINDSET (teal), each gets +$3,000 a year. Year 1 to 5 with a progress bar at top. Poor buys phone, gold chain, shopping, new TV: balance stays $0. Middle saves in a bin while an INFLATION card eats value: $1,167 then $15,000. Rich buys business, invest, assets tiles: a gold coin tower grows $12,711 then $186,000 and rises through the floors. Poor: "BY LUCK!", middle: "WHAT?!", rich slaps poor off the floor. End: "Your salary doesn't decide where you end up." Example numbers, not advice |
| DONE 20 Dec (pipes, 21 Dec 15:30) | thoughtlinevisuals Df2UEKtIbee (13K likes, 20 s) | BUCKETS VS PIPES: 2 floors, "Working for Money" (9 TO 5 JOB, carries 2 buckets SALARY/EXPENSES on a yoke, barrel $0 to $6,600) vs "Building Assets" (lays pipes: REAL ESTATE, CONTENT, SIDE BUSINESS, INVESTMENTS into a barrel $3,577 to $456,424). Day 1, Year 1, 3, 5, 10. Year 10 the bucket carrier collapses "MY SAVINGS!!", the pipe builder sleeps while money flows. End: "Stop carrying buckets. Start building pipes." |
| next (owner sent 18 Dec 23:15) | motionhabitsclub Dg23QDtIuRt (60K likes, 32 s) | DEGREE VS SKILL: split screen, two silhouettes with tags. Day 1: DEGREE graduates on a stage under fairy lights; SKILL repairs watches at a folding table in a dark alley under one street lamp. Year 3: DEGREE in a cold blue office cubicle (clock, diploma on the wall); SKILL has a small wooden shop "WATCHES". Year 10: DEGREE same desk; SKILL owns a lit gold boutique "SKILL" with spotlit watches, customers queue. End: both on the street, SKILL says "Come work for me." Warm vs cold lighting tells the story |
| next (owner sent 20 Dec 09:18) | lafangatoonsx DfEXSCmvI7C (128K likes, 39 s) | 5 MINI LESSONS, SIDE BY SIDE (neon purple stick figures, wordless, labels only): 1 MULTITASKING vs FOCUS: one digs many shallow holes, the other digs one deep shaft and strikes a glowing gem. 2 YOUR WORDS vs YOUR ACTIONS on a hanging scale: a pile of word bricks loses to one small glowing action. 3 MOTIVATED vs DISCIPLINED at the gym with a calendar: motivated quits after day 2 and slumps, disciplined trains to day 365 and gets big. 4 EASY NOW, HARDER LATER vs HARD NOW, EASY LATER: one rides a ball downhill into a pit, the other pushes it uphill then strolls. 5 THE POWER OF CONSISTENCY: a crowd pushes boulders uphill, drop out one by one (TOO SLOW, TOO HARD, NOT WORTH IT, THEY LAUGHED), one keeps going and crests at sunrise. OUR VERSION: same 5 side by side comparisons with money labels where it fits (spend vs invest, words vs actions), constant motion, 45 s max, end on SAVE + SHARE |
| next (owner sent 20 Dec 09:15) | grindpraxis Dg4xVdyILS8 (576K likes, 33 s) | TUG OF WAR UP THE HILL: night forest, a glowing cracked boulder labelled YOUR DREAM on a slope. YOU push it up from below; from above, grey figures push it back down: LAZINESS, FEAR, PHONE, OVERTHINKING, COMFORT, OPINIONS. Counter on top YOU vs THEM (1 vs 1, 2 vs 2 ... 7 vs 7): friends join behind you, enemies join above. A huge red SELF-DOUBT giant arrives and starts winning. Then a giant gold figure with a headband, CONSISTENCY, steps in behind you: counter rockets 110 vs 5, 340 vs 2, 2947 vs 1, infinity vs 0 while FAILURE, BAD DAY, NO RESULTS, COMPARISON, TOO LATE fall off. Boulder rolls over the top to an orange FINISH flag at sunrise, everyone cheers. End card: SELF-DOUBT IS BIG. CONSISTENCY IS BIGGER. OUR VERSION: our own characters, same push and counter, money angle (dream = first $10K saved / own business), constant motion, wordless with labels or short narration. 45 s max |
| next (owner sent 19 Dec 21:59) | brickbybrick.labs DhBatSbKJIV (763K likes, 39 s) | HARD WORK VS MONEY RACE: dark stage, two figures race to a FINISH line with live % counters on top (HARD WORK 3% vs MONEY 4%). White HARD WORK climbs every stair on foot; gold MONEY rides a glowing glass lift and an escalator. A boulder rolls at HARD WORK, he pushes it uphill (it turns red with effort) and smashes it; MONEY's bodyguard just shoves his boulder away. MONEY walks through glowing VIP doors while HARD WORK climbs blocks. Neck and neck at 93% vs 91%, MONEY hands HARD WORK a stack of cash, he stops, MONEY strolls to 100% and crosses FINISH. End card: MONEY ALWAYS WINS. OUR VERSION: our own characters, same race and counters, constant motion; add one honest closing line (money buys speed, so make your hard work buy assets) so it isn't just cynical. Wordless + music in the original; ours can stay wordless with on screen labels or add Liam style narration per page rules. 45 s max |
| next (owner sent 18 Dec 23:22) | rob.motion.studio DgLcx2RIRFp (135K likes, 21 s) | THE DEFAULT ROUTE: isometric 3D, a winding track with gates SCHOOL, UNIVERSITY, JOB, RETIREMENT, DEATH; pale grey figures walk it in a line, graduates in caps chained together near RETIREMENT. One yellow figure walks with them, looks around, then steps off the track ("HE CHOSE HIS OWN PATH"). Cut: dark room, the yellow figure at a desk with a monitor $0, a red thought bubble of the old crowd fades; monitor climbs $595,627 then $1,000,000, cash stacks on the desk, window turns to sunrise. End: "HE DECIDED TO FOLLOW HIS OWN PATH". Wordless, music only |
| next (owner sent 18 Dec 23:25) | rovo.stories DfuiRPDxd5H (110K likes, 20 s) | SAME SALARY, WHO HITS $100K FIRST?: 2x2 grid of spotlit booths, each a figure + glass jar + big balance: SPENDER (orange, a girlfriend keeps taking money, $6K then crashes to $5K, gets slapped, $0), INVESTOR (blue, $1K slow start, "COMPOUNDING +10%" bubble, jar fills fastest late: $57K, $88K, $100K FIRST and the girlfriend leaves the spender for him with hearts), SAVER (purple, steady $2K to $42K), HUSTLER (red, burnout "zzz" at $7K then recovers to $95K). Camera zooms into each booth in turn. Wordless, numbers tell it |
| next | finthe.penguin Dd34_IVIAMu (14.7M, 243K shares) | Your freedom number |
| next | xeno.explained Dg-cqsMpJke (1.1M) | Perfect is still standing in the rain (which brick are you adjusting) |
| next | pathlightvisuals DgIfb9VS3Xp (0.9M) | Studying with haters: 4 minds, same desk |
| next | pathlightvisuals DgVTbGkHMA4 (0.9M) | They tried to hold EGO down |
| next | richcardboard (55K) | Same vending machines, same $2,000, one brother |
| next | xeno.explained DhBkzq2JJga (1.0M) | The whole stadium cheering, still looking for two seats |
When the list runs low, scan @xeno.explained, @pathlightvisuals, @stickmans.explain, @finance.arc01, @richcardboard,
@finthe.penguin with GETANYAPI_INSTAGRAM_USER_REELS and add their most viewed new reels (money, work, mindset only).
