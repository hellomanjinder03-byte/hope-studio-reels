# IDEAS SCOUT (owner, 20 Dec 2026: "go through Instagram 2 times a day for all the pages, find the most shared ideas, remake and post them; keep learning and innovating on your own")

Runs twice a day. It only FINDS ideas and writes them into each page's topic list; the studios build them, the posters post them.

## Pages and where ideas go
| page | key | what fits | reference pages to scan (add new strong ones you find) | write to |
|---|---|---|---|---|
| @xauexplained (English) | xau | gold and trading education | trading.playbook.official, masterofbulls9, thetraderboy_back, the_wolf.trader, ikkatrader_official, tradinggaintg, wot.daily, hyperpropcom | SHARE_TOPICS.md (rows tagged EN) |
| @xauexplainedhindi | xauhi | gold and trading education in Hindi, different topics from English | 121pips, tradinggaintg, tradewith_gopal, dollarswithprasad, the_money_monk01, generous_gyan (gold/money topics), thetraderboy_back | SHARE_TOPICS.md (rows tagged HI) |
| @money.animated | mk | "What if" investing and money story animations | investinganimations, richcardboard, innerthinkings, motionhabitsclub, ifnomics, mind_e_xposed, cryothum, neuronvisuals | NEWS_RUNBOOK.md STORIES table |
| @gamesxau | ms | money mindset animated stories (wordless, stick figures, races, lanes, counters) | brickbybrick.labs, grindpraxis, lafangatoonsx, thatsneilryan, rob.motion.studio, rovo.stories, flowwmindset, thoughtlinevisuals, motionhabitsclub | MS_RUNBOOK.md TOPICS table |
| @wor_lddecoded | wd | geopolitics and world explainers | stalemate_stateyt, mapwise01, geotoldofficial, plus top geopolitics explainer pages you find by search | WORLD_TOPICS.md proven angles |

## Steps (keep it cheap: about 1 user reels call per reference page, max 0.05 USD each)
1. For each page, pull recent reels of its reference pages with GETANYAPI_INSTAGRAM_USER_REELS (require_fields ["reshares"], jq to keep code, likes, reshares, views, durationSeconds, caption[0:110]). Also one GETANYAPI_INSTAGRAM_REELS_SEARCH per page with a topic keyword to discover new pages.
2. Rank by shares (reshares), then shares per view. Keep only reels with at least 2,000 shares, or 100K likes for wordless animation pages where shares are hidden. Skip memes, talking heads, real people as characters, news that is stale, and anything already in the page's list (check the shortcode).
3. For the top 1 to 3 new ideas per page, get the transcript (and a frame sheet for wordless ones) and write a row with: shortcode, page, shares/likes/views, length, a beat by beat description of what happens, and OUR VERSION notes (our characters, money angle, 45 s max, constant motion). Put the highest share ideas first among the "next" rows.
4. Owner sent ideas always stay ahead of scout ideas.
5. Commit and push. Reply in 5 short lines: ideas added per page with their share counts.

## Scout log and lessons
- 20 Dec 22:40: first run. Gold loan auction reel (tradinggaintg DgfLyAoxTni, 129,923 shares) skipped for Hindi because the studio is already voicing goldloan_hi. Liquidity (121pips DhFvqSkTYfR, 16,778) and FVG (DhIRHRSTo60, 14,296) Hindi analogies skipped: English posted sweep and FVG reels in the last 30 days. Squeeze (wot.daily Dg_mFXCi6qL) already built.
- Transcript calls: do NOT pass jq (the result shape is data.items[0] with text, hostedUrl, shortcode; jq changes the idempotency semantics and a retry with the same key fails 409). Call with _save_result_to_file, then read text and hostedUrl from the workbench file. hostedUrl downloads work with curl from the shell; frame sheet: ffmpeg fps=16/duration, scale=240, tile=8x2.
- User reels: shortcode field is "code"; filter in jq with select(.reshares >= 1000 or .likes >= 50000) to keep output small. Search results have no reshares: pull the creator's user reels to get shares.
