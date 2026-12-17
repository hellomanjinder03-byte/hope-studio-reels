# QUALITY GATE for every reel (owner, 16 Dec 2026: "make sure in future all the animations and videos are perfect")

**Read PRESENTATION.md first** (owner, 17 Dec 2026): one hero per shot, side on staging, colour only for meaning, max 2 labels plus the caption, effects never under the voice, mute test and busy test before posting.
Applies to every page: XAU Explained, World Decoded, Dark Truth. A reel that has not passed this gate is never
queued or posted. Fix and re render as many times as needed; if it still fails, skip the slot and say why in the run
summary rather than posting something weak.

1. Run `python3 explainer/qa_sheet.py <reel.mp4>` and open the sheet with the Read tool. Look at EVERY frame.
   Red zones = Instagram's buttons (right), caption/username (bottom) and top bar, as on the owner's phone.
2. Text: no text in a red zone; nothing touches the screen edges (keep 60 px margins); every label sits fully inside
   its card or pill; no two labels overlap each other or the thing they point at; no word repeated on the same screen
   (never "SAVE THIS" as head AND card); accent colours readable on their background (no red on gold, no blue on blue).
3. MOTION GATE (owner, 16 Dec: "I want the best quality, the animations must be very good"): qa_sheet.py prints
   MOTION PASS or FAIL. FAIL lists every span of 1.5 s or more where the picture goes still; give each one real
   movement (camera push or drift, the character acting, a line drawing on, a number counting, particles) and render
   again until it prints PASS. Both engines now keep a slow camera push on every beat and drifting dust on dark
   screens, so a FAIL means the story itself has a dead moment: fix the choreography, not just the background.
   Quality bar for movement: easing on every move (no linear starts or stops for characters), anticipation before
   big actions, overlap (secondary parts settle after the main move), characters react to what is said, and the
   camera follows the action. Compare against the approved reels: crab (fable.py), Ganga v3 (wd_ganga), crowd ceiling.
4. Animation follows the words: each line's subject is on screen and moving when it is spoken (the river is drawn
   when the river is mentioned, the crab climbs when it climbs, the price breaks when it breaks). No dead screens:
   something moves in every beat.
4. Maps: open zoomed out on the whole country/region so people recognise it, highlight every country named, draw the
   river/route/border being discussed, then zoom in. Pins and labels inside x 80 to 920 and above y 1400 (on the owner's phone the username sits at y 1430 and the caption below it, so anything lower is hidden).
5. Hook: first frame is not blank or generic; the payoff (number/result) or the question is on screen in the first
   second; the save + share line comes right after the hook, as ONE box with two words.
6. Audio: native Hindi voice for Hindi (never Brian), music under the voice, no clipped or cut words at the end.
7. Facts and rules: numbers match the sources; no hyphens or dashes anywhere; gold pages education only with the
   disclaimer; World Decoded neutral; Dark Truth no diagnoses or self harm content.
8. Story teaser exists (<name>_story.mp4) and the AI label is on (reel_container does this).
Write one line in the run summary: "QA passed: <what you checked and fixed>".

## DISTRIBUTION RULES (from the 16 Dec data review: avg watch 7 to 16 s on 60 to 90 s reels)
* Length: lessons and explainers 35 to 55 s; cut slow intros; the hook and payoff land in the first 2 seconds.
* Never post two reels on the same topic on the same page within 48 hours (16 Dec: two "ceiling to floor" reels
  the same day; the second, stronger one got 1,305 views, the first 170).
* Space posts at least 3 hours apart per page; never several at the same minute (14 Dec batch of 3 did ~150 each).
* Every run checks the last posts' reach: if a new reel shows reach under 10 after 2 hours, flag it to the owner
  (possible account restriction: he checks Settings > Account status > recommendation eligibility).

## ORIGINALITY RULE (16 Dec 2026 review vs @wot.daily: their ceiling reel 180K views, our close remake 1.3K)
Instagram ranks the original above close copies in recommendations (Mosseri 2022; repost rules tightened Apr 2026).
References are for PRINCIPLES only (hook style, pacing, one world, objects, series). Never post a reel whose topic,
format and story beats all match a recent reel by another creator, especially one that already went viral.
Every reel needs its own angle: a gold specific example, our own character (Aman), our own story or data.
Held for rework: crowd_squeeze (explainer/gold_held.json).

## OWNER RULES 16 Dec 2026, 21:52 (ALL PAGES, override any older runbook line that says otherwise)
* Every reel under 45 seconds (English and Hindi). Write the script for about 38 to 42 s; Hindi runs longer, so
  write it tighter. qa_sheet: duration over 45 s = FAIL.
* NO save / share line at the start any more. Hook, then the value, then ONE "SAVE + SHARE" box with the voice
  line at the END, after the value. (Replaces the early share line rule in GOLD_RUNBOOK, AMAN_SERIES, WORLD_TOPICS,
  DARKTRUTH_RUNBOOK.)

## NARRATION PACE (owner, 16 Dec 2026, 22:46: "sounds too over speedy, pushed just to deliver the speech")
* Under 45 s is reached by saying LESS, never by talking faster. One idea per reel. Word budget about 80 to 90 words
  in English (Hindi a little fewer) for a 40 s reel.
* Write how a person talks to a friend: short natural sentences, contractions, a small question ("Here's what he
  missed."), and "..." where a breath belongs. No lists of facts read in one breath.
* Voices use calm=True (speed 0.92, steadier, a bit more expression) and at least 0.5 s between lines.
* Listen check: if a line sounds rushed, cut words from it and re voice; never speed it up to fit.

## VALUE + LENGTH (45 s cap) (owner, 16 Dec 2026, 22:54: "deliver value plus not go over 40 seconds and do all the other things simultaneously")
* HARD CAP (final, owner 16 Dec 23:04 "do whatever is good for reach"): every reel on every page is 45 s or less.
  Lessons (Aman, gold explainers, World Decoded) aim for 35 to 40 s; stories (fables, squeeze, legends) may use the full 45 s.
  Length comes from the content: never cut the core lesson to save time, never pad. Check the rendered length before queueing.
* Calm pace never means thin. Cut story padding, never the lesson: every term shown on screen (HH, HL, LH, LL, any label)
  must be said and explained in the voice. A beginner must leave with one rule they can use on a chart.
* Script check before voicing: (1) the hook, (2) the full lesson in plain words, (3) one usable rule, (4) save + share at the end,
  about 85 to 95 English words. If it does not fit 45 s, drop a side idea, not the core lesson.

## TEACH IT STEP BY STEP, IN SYNC (owner, 16 Dec 2026 23:56: "higher high and lower lows were not explained properly")
* Every new term is SHOWN as it is SAID: the on screen step pops on the spoken word, never when a candle happens to finish.
* Show the comparison, not just the label: a "higher high" appears with a dashed line from the LAST high and an arrow up.
  Point by point: first one plain ("HIGH"), then each next one compared ("HIGHER HIGH").
* Full words the first time (HIGHER HIGH), short codes (HH) only after the term has been explained in that reel.
* While a term is being explained, dim everything else and draw nothing new on the chart.
* The voice line says the idea in plain words ("each high is higher than the last"), not only the term.
