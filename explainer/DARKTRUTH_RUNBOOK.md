> PAUSED 18 Dec 2026 23:27 by the owner: both studio and poster scheduled tasks are switched off (3 days, 13 to 438 views, 0 to 2 shares). Accounts and queue kept. Do not build or post until the owner restarts it.

> OWNER 17 Dec 2026 (beaver "topic very good, explain it better"): every fable must TEACH, not just name the term. After the title: (1) the definition in plain words, said on the title beat, (2) WHY it is a trap, shown with a card (e.g. GONE EITHER WAY), (3) one test question the viewer can use (e.g. STARTING TODAY, WOULD I CHOOSE THIS?) on a card in the last beat. Set fable.PHRASE_FROM = 6 in the story file so from the title beat on the captions are 4 word phrases, not single words.

> NO SHARED VIDEOS BETWEEN PAGES (owner, 18 Dec 2026): Instagram treats a second copy of the same video as a repost
> and cuts reach. The English and Hindi pages may share a TOPIC, never the same visuals. A Hindi reel must be its own
> build: different scene or setting, different characters or animal, different colour palette and camera moves, not
> just a new voice. AI label is OFF for animated reels (pipeline.AI_LABEL_ON = False).

> Before any script or scene: read PRESENTATION.md (one hero per shot, side on, colour = meaning, quiet effects).

> OWNER RULE 16 Dec 22:54: every reel 45 s or less (lessons aim 35 to 40 s, stories may use 45) AND full value (every on screen term explained). See QA.md "VALUE + LENGTH".

> OWNER RULE 16 Dec 2026: every reel 45 s or less (lessons 35 to 40 s); the save + share line moves to the END (no early save line). See QA.md.

# DARK TRUTH EXPLAINED (psychology fable reels), owner approved 16 Dec 2026

Pages: dt @darktruth.explained (English, Brian voice via el_voice) and dthi @darktruth.explainedhindi
(Hindi, native voice via el_voice_hi(..., voice="viraj") on the owner's own ElevenLabs account; NEVER Brian for Hindi).
Accounts are in pipeline.py ACC ("dt", "dthi"). Always pass the account. Never COMPOSIO_PROXY_EXECUTE for Instagram.
Volume: 2 reels a day per page, the same story on both pages (EN and HI versions).
Reference style: @unkindtruth_ ("[Term], Explained in N Seconds", 12M views on the snake and mice one). Copy the
STRUCTURE and storytelling, never their artwork or their stories. Ours: dark muted flat 2D drawn in cairo, thin white
outlines, one word caption at a time, a big term title card (Anton), then a human allegory, then a twist.

## HOOK (16 Dec 2026, first reel kept only 24% average watch time)
Every story sets hook1/hook2 in TXT (en and hi): a 2 line Anton headline on screen from frame 1 to the end of the save
beat, with the PAYOFF in it ("THE DOOR WAS OPEN." / "IT NEVER FLEW."). Open on the most striking moment of the
fable, close, already moving; never a slow wide establishing shot. Aim 40 to 55 s. Cards sit at y 1330 (the
caption covers everything below y 1400 on the phone).

## Story recipe (60 to 70 s, 12 to 14 voice lines)
1. Hook: the animal situation in one line, with the strange detail (e.g. "a bucket of crabs. With no lid.").
2. Save line: "Save this. You will understand why at the end." (HI: "Ise save kar lo. Aakhir mein samajh aayega kyun.")
3. 3 or 4 lines of the fable, acted out on screen line by line (movement must match the words).
4. "Psychologists have a name for this. [TERM]." -> title card beat.
5. One line definition in plain words.
6. "You think I am talking about [animals]." then the human version: everyday, relatable (family, friends, work,
   gym, money, relationships). Staircase / crowd / spotlight allegory, the hero in the crab colour (HERO).
7. A twist reveal (camera pulls back: the humans are in the same trap as the animals).
8. Punchy closing truth + "Send this to someone who ..." card.
No hyphens or dashes anywhere (script, captions, screen text). No real politicians or real people. No diagnoses,
no therapy advice, nothing about self harm. Everyday spoken Hindi, Hindi captions in Roman letters (cairo cannot shape
Devanagari).

## Build
* explainer/fable.py is the engine and story 1 (crab). For a new story write explainer/fables/<id>.py that imports
  fable (helpers: text, card, word_times, sky, stairs, spot, arm, icon, crowd figures via crowd.py, render loop) and
  adds its own animal drawing + per beat choreography, the same way fable.py does for the crab. Reuse the stairs,
  crowd, title card, caption, card and audio code; draw the new animal and scenes. Keep the look consistent.
* Voice: in the Composio workbench (session "wire"): exec pipeline.py, setup(), then
  el_voice("fable_<id>_en", EN_LINES) and el_voice_hi("fable_<id>_hi", HI_LINES, voice="viraj"). Files land in
  media/gold_voice/fable_<id>_<lang>_<i>.mp3; git pull to get them.
* Render: python3 <story>.py <lang> out.mp4 (about 2 min each, run in the foreground), then
  python3 teaser.py out.mp4 <lang> for the Story teaser (Stories NEVER get the full reel).
* CHECK before queueing: a 16 frame sheet at readable size (>= 360 px wide). Captions never overlap the scene or
  each other, nothing important covered, text inside cards, the action matches each line. Fix, then render once.
* Push to the reel-videos branch (worktree /tmp/rv or a fresh clone): darktruth/<id>.mp4, darktruth/<id>_story.mp4,
  darktruthhi/<id>.mp4, darktruthhi/<id>_story.mp4. Append {"id","term","sha"} to explainer/darktruth_queue.json.

## Post (both pages, one story per slot)
exec pipeline.py; setup(); for pg in ("dt","dthi"): check username, cid = reel_container(pg, caption, url) (AI label is
automatic), then reel_finish(pg, cid), then in a NEW cell reel_story(pg, cid, url). url =
https://raw.githubusercontent.com/hellomanjinder03-byte/hope-studio-reels/<sha>/darktruth[hi]/<id>.mp4
Caption: curiosity line + emoji, 2 short paragraphs (fable, then the human truth), "Save this... Send it to someone
who..." line, 8 hashtags (#psychology #<term> #mindset #selfimprovement #darkpsychology #humanbehavior ...).
Hindi caption in Hinglish (Roman letters). Mark the item posted (time + links) in darktruth_queue.json and push.

## Story backlog (original fables, pick the next unused; add new ones freely). DONE: crab mentality, learned helplessness (fables/bird.py), bystander effect (fables/sheep.py), sunk cost (fables/beaver.py), social proof (fables/penguin.py), spotlight effect (fables/deer.py), foot in the door (fables/fox.py)
learned helplessness (a bird that never leaves its open cage) | bystander effect (a sheep in the river, the whole
flock watches) | sunk cost (a beaver rebuilding a dam on a dry river) | social proof (penguins all jump after one) |
spotlight effect (a deer sure every eye is on it) | boiling frog | halo effect (a wolf in a shining coat) |
foot in the door (a fox asks the hen for one feather) | hedonic treadmill (a squirrel whose pile is never enough) |
gaslighting (a crow convincing a sparrow the sky is green) | imposter syndrome (a lion raised with sheep) |
scapegoating (the herd blames the goat) | Pygmalion effect (the gardener who talks to one plant) |
Dunning Kruger (the chick who thinks it can fly first) | anchoring (the elephant and the first price) |
reciprocity trap | cognitive dissonance (the fox and the grapes, our own retelling) | Stockholm style loyalty
(a dog loyal to the cruel owner) | Zeigarnik effect | Ben Franklin effect.

## QUALITY GATE (mandatory)
Before queueing or posting ANY reel, pass every point in explainer/QA.md (run explainer/qa_sheet.py and check every frame). Never post a reel that fails it.
