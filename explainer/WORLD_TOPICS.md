> WORLD DECODED 2.0 (owner, 19 Dec 2026 00:05): HINDI PAGE STOPPED (@worlddecodedhindi: no more builds or posts). ENGLISH ONLY.
> The old flat paper / beige map look is RETIRED ("looks cheap, boring, all similar"). Every reel now uses the new look:
> mk.py + wdx.py ("situation room": near black blue, lit country slabs with drop shadow, graticule, city lights, beacons with
> pulse rings, glowing arcs, HUD corner brackets, mono tags, spotlit hero props, our own characters, vignette + grain).
> Quality bar: mk_eps/wd_draft2.py (the draft story rebuilt 19 Dec). Write each reel as mk_eps/wd_<id>.py, one scene per
> voice line, a different hero picture every 2 to 4 s, max 2 labels + caption, map opens zoomed out on the region then
> pushes in. Voice Brian (el_voice). 45 s max. Render, loudnorm -14 LUFS, qa_sheet.py MOTION PASS, look at the sheet,
> keep under 50 MB, story teaser with teaser.py. The facts rules below still apply in full.

> OWNER 17 Dec 2026 14:03: World Decoded animations were too basic. EVERY reel now: 45 s or less (6 or 7 beats),

> NO SHARED VIDEOS BETWEEN PAGES (owner, 18 Dec 2026): Instagram treats a second copy of the same video as a repost
> and cuts reach. The English and Hindi pages may share a TOPIC, never the same visuals. A Hindi reel must be its own
> build: different scene or setting, different characters or animal, different colour palette and camera moves, not
> just a new voice. AI label is OFF for animated reels (pipeline.AI_LABEL_ON = False).

> Before any script or scene: read PRESENTATION.md (one hero per shot, side on, colour = meaning, quiet effects).
> SAVE + SHARE only at the END (no save beat at the start). Every map beat uses "tall": true (big stage) and carries
> ILLUSTRATED PROPS from wdprops.py (soldiers on the front or border, prisoners or refugees walking a path, buses,
> trucks, tanks, jets, ships, missiles, blasts, fences on borders, flags with real stripe colours, UN blue helmets,
> buildings, documents, handshakes, money, oil barrels, live "counter" numbers) and a "ticker" list of 4 to 6 facts
> (put the sources in the ticker; set "foot": ""). Rule: something on screen must MOVE and something must be READABLE
> even when the narrator is not talking about it. At least 2 prop kinds per map beat. Keep props and labels inside
> x 80 to 900. Template: gold_specs/wd_swap2_en.json. Check stills of every beat before rendering.

> OWNER RULE 16 Dec 22:54: every reel 45 s or less (lessons aim 35 to 40 s, stories may use 45) AND full value (every on screen term explained). See QA.md "VALUE + LENGTH".

> OWNER RULE 16 Dec 2026: every reel 45 s or less (lessons 35 to 40 s); the save + share line moves to the END (no early save line). See QA.md.

# World Decoded topic plan (agreed 15 Dec 2026)

Pages: @worlddecoded (English, global angle) and @worlddecodedhindi (Hinglish, India's angle). 2 reels a day each.
Rule: every topic must pass the DM test: would someone send it to a friend saying "this is why X is happening"?
Neutral and factual always: no opinions on leaders, parties or sides; every fact from an official source or two
reliable outlets; say "claims" when only one side reports something.

## Default mix (owner can change)
* English page: 1 breaking reel (map hook) + 1 evergreen or series reel per day.
* Hinglish page: half India's neighbours and India angle stories, half world events told from India's side.
* Hormuz: only when something big happens (not a daily update series).
* Evergreen: about 1 in 3 reels.

## Format every reel
* A moving map in the first second, never a blank or text only screen.
* Hook = one question with a number or people ("Why are 19 Indian sailors in danger 3,000 km from home?").
* Right after the hook: "I'll explain exactly what's happening. Save this, or send it to yourself or a friend so you don't lose it." (Hindi: "Main poora samjhaata hoon. Ise save karo, ya khud ko ya kisi dost ko bhej do, taaki ye kho na jaaye.") Owner rule, every reel.
* End on a cheat sheet card people can save, then a share line naming who to send it to.

## Live topics as of 15 Dec 2026 (check they are still fresh before using)
1. Hormuz angles: 19 Indian sailors on a tanker hit 13 Dec (Hindi); 144 ships a day before the war vs under a tenth now;
   Russia and China veto of the UN resolution to reopen the strait.
2. Ganga water treaty expired 12 Dec 2026 with no replacement (Farakka Barrage map; 54 shared rivers, only the Ganga had a treaty).
3. Sheikh Hasina's possible return to Bangladesh (said 16 Dec, later said she will not announce the date). Facts only.
4. Ukraine: proposed ceasefires 31 Dec to 2 Jan and 6 to 8 Jan; Zelensky open to dropping NATO bid for now in exchange for guarantees.
5. China and Japan tensions over Taiwan; bomber patrols over the East China Sea (first island chain map).
6. US and Cuba: oil cut off after Venezuela, blackouts.

## Evergreen ideas (high saves)
* The 6 chokepoints that control the world's oil (Hormuz, Malacca, Suez, Bab el Mandeb, Panama, Bosporus).
* Why India buys Russian oil.
* Why Taiwan matters to your phone (chips).
* What a UN veto actually is.

## PROVEN ANGLES (idea scout, highest shares first; evergreen map stories, check every fact with 2 sources before building)
| status | source | shares / likes / views | idea |
|---|---|---|---|
| next, SCOUT 21 Dec, TIME SENSITIVE: post before 25 Dec | geoglobe_tales Dg2XRiBRtbH (62 s) | 14,052 / 118K / 1.75M | WHY CANADA SENDS BOSTON A GIANT CHRISTMAS TREE EVERY YEAR, FREE: World War I, Halifax (Nova Scotia) is a key port shipping troops and supplies; 6 Dec 1917 two ships collide in the narrow harbour channel, one carrying thousands of tons of explosives: the biggest man made blast of its time (about 2,000 killed, about 9,000 injured, 1,600+ homes destroyed), and a blizzard hits the next day. Within hours a relief train leaves Boston with doctors, medicine and food. Halifax sends a tree to say thank you; since 1971 it is every year, lit on Boston Common. OUR VERSION: globe zoom from Earth to Halifax harbour, two ship icons slide together, a white flash ring (no gore), snow falls, a glowing train line draws Boston to Halifax, then a tree travels the same route back each year with a year counter 1971 to 2026, lights up; close "a thank you that has lasted 100+ years". Check the numbers with 2 sources (Halifax Explosion death toll, the 1971 start). 45 s |
| next, SCOUT 22 Dec | geoallday DEals4EyH-B (59 s) | 1,559,609 / 1.79M / 26.9M | WHAT IF THE USA, CANADA AND MEXICO BECAME ONE COUNTRY? A map what-if: the three merge into one state. Economy: the richest country on Earth (the original says over $28 trillion GDP: US lead plus Canada's energy and Mexico's factories). Size: about 21.7 million km2, bigger than Russia (17.1M), nearly twice Europe. People: about 500 million, third after India and China. Military: the biggest defence budget and about 1.7 million troops. Ends: 'would you want it?' OUR VERSION: globe look, the three borders dissolve into one glowing shape, then 4 stat cards race the new country against Russia, China, India and the EU with counters rolling live; REFRESH every number with today's data (GDP about $30T US + about $2.2T Canada + about $1.9T Mexico; population about 340M + 41M + 131M; area 9.83M + 9.98M + 1.96M km2) from 2 sources; keep it a neutral thought experiment: no leaders, no parties, no annexation talk; 40 s; end 'which country would you add?' + SAVE + SHARE |
| next, SCOUT 22 Dec pm | geoglobe_tales DaA2UeFMcNR (63 s) | 729,606 / 2.61M / 48M | WHY COW MEAT IS CALLED BEEF: cow, pig, sheep, deer give beef, pork, mutton, venison, but chicken is still chicken. 1066: England speaks Old English; the Duke of Normandy crosses the Channel, wins and becomes king, so French becomes the language of the rulers. Peasants raised the animals and kept the English names (cow, pig, sheep, deer); the nobles ate the meat and used French ones (boeuf, porc, mouton, venaison), which became beef, pork, mutton, venison. Chicken stayed chicken because everyone ate it. OUR VERSION: map look: England and Normandy, an arrow crosses the Channel with a year counter to 1066, a crown moves; then a split screen FIELD (animal + English word) vs TABLE (plate + French word) and the words morph letter by letter (boeuf to beef); no portrait of the king, a plain crown icon only; FACT CHECK: chicken's French twin survived too as POULTRY (from poulet): say that, it makes the ending stronger; 40 s, end 'what other English words are secretly French?' + SHARE |
| next, SCOUT 22 Dec pm | geoglobe_tales DPJp9kpEdXy (97 s) | 235,826 / 912K / 25.5M | SPAIN'S HIDDEN NEIGHBOURS: on the map Spain has 2 land neighbours (France, Portugal), really more: LLIVIA, a Spanish town fully inside France about 2 km from the border (an enclave); PHEASANT ISLAND in a border river, Spain and France take turns, about 6 months each; ANDORRA between them (about 80,000 people); the UK at GIBRALTAR on Spain's southern tip; and AFRICA: Ceuta and Melilla border Morocco, plus Penon de Velez de la Gomera, an island joined to land by a sand strip, the shortest land border in the world (about 85 m). OUR VERSION: globe zoom to Iberia, a neighbour counter ticks 2, 3, 4, 5, 6 as each one pops with a flag pin and one line; keep Gibraltar to the plain fact (a British overseas territory, Spain claims it), no side taken; check every figure with 2 sources (Pheasant Island months, the 85 m length, Andorra population); 45 s, end 'which country has the strangest borders?' |
| next, SCOUT 21 Dec pm | geoglobe_tales DQKBGmdEalE | 133,888 / 311K / 9.7M | HOLLAND IS NOT A COUNTRY: Holland vs the Netherlands. The country is the Netherlands ("low lands"); it has 12 provinces and Holland is only two of them, North and South Holland, home to Amsterdam, Rotterdam and The Hague. It was once one rich province whose ships traded all over the world, so foreigners called the whole country Holland. And why "Dutch"? From an old word meaning "of the people", the common language as against Latin; English kept it for this one nation. OUR VERSION: globe zoom to Europe, the whole country lifts in orange, then 10 provinces drop back dark and only 2 stay lit (that is the hook picture), ships fan out on arcs from Amsterdam carrying the name HOLLAND to the world, water rises over the low land and a dike line holds it back, then the word Dutch splits into its old root. CHECK with 2 sources: about a quarter of the land is below sea level and about 60% could flood without defences (the original mixes these up). No national stereotypes. 45 s, end "send this to someone who still says Holland". Space it from the France and Netherlands border row |
| next, SCOUT 21 Dec pm | geoglobe_tales DIEcXoZpz9p | 82,851 / 143K / 6.9M | HOW THE USA GOT SO BIG, IN ONE MAP: 1776, 13 colonies on one coast; 1783 Treaty of Paris, land to the Mississippi; 1803 Louisiana Purchase from France doubles the country; Florida from Spain (1819 treaty); Texas joins (1845); war with Mexico brings the west (1848); the 49th parallel deal with Britain for Oregon (1846); Alaska bought from Russia (1867). OUR VERSION: the clearest map animation we can make: globe zooms to the east coast, each piece snaps on in orange with its year and HOW it was gained as a tag (WAR, BOUGHT, DEAL), a live area counter climbs; price tags for the two purchases ($15M in 1803, $7.2M in 1867) are the share moment; say plainly that Native nations already lived on this land and lost it. Neutral, no modern politics. CHECK every date and the "11 times bigger" claim (use our own area sum from an official source, it may be nearer 9 to 10). 45 s, end on the full map with all the years = SAVE frame |
| next, SCOUT 21 Dec | geoglobe_tales Dd1gLkAMrf9 (81 s) | 17,871 / 120K / 2.63M | HOW CAN FRANCE BORDER THE NETHERLANDS? Not in Europe: on the Caribbean island of Saint Martin, north French, south Dutch. After Columbus, Europeans fight over the Caribbean for 150 years; Spain holds the island, leaves; instead of another war the French and Dutch split it (Treaty of Concordia, 1648). The legend: a Frenchman and a Dutchman walk around the island in opposite directions from one point and the border goes where they meet; the Frenchman drank wine, the Dutchman gin, so France got the bigger part (say clearly it is a legend). The treaty never fixed the exact line, so disputes followed. OUR VERSION: globe spins from Europe (France and Netherlands not touching) across the Atlantic to a tiny island, two walkers race round the coast with a wine and a gin bottle icon, the border line snaps where they meet, area split counter; check the 1648 date and the area split with 2 sources. 45 s |
| next, SCOUT 20 Dec | stalemate_stateyt Dg1vtnphEqt (124 s) | 12,190 / 56K / 1.6M | WHY DID JORDAN AND IRAQ SWAP EMPTY DESERT? The border runs dead straight through empty desert, then suddenly zigzags. 1932: Britain ran both and drew a straight line between two hills about 85 miles apart, on paper only, no markers; the rulers were brothers so nobody cared. 1980: Iraq goes to war with Iran, needs this empty desert (moves aircraft and bases west), and the two countries end up swapping strips of land, which made the zigzag. OUR VERSION: globe look (wdg.py), zoom from the Earth to the straight line, draw it with a ruler, pulse the zigzag, animate the swap as two blocks sliding; 45 s, neutral, check the swap date and sizes first |
| next, SCOUT 21 Dec | geoglobe_tales DfqCufhh487 (83 s) | 11,464 / 84K / 1.74M | IS THE UK ONE COUNTRY OR FOUR? One king, one passport, one army, but four countries (England, Wales, Scotland, Northern Ireland), each with its own capital. How: England takes Wales (13th century, ring of castles); 1603 the Scottish king inherits the English throne and moves to London; 1707 Scotland agrees to a full union but keeps its own laws, courts and church = Great Britain; Ireland joins in 1801 (its parliament votes for union); after the Easter Rising and the war of independence most of Ireland leaves (1922), only the north stays: hence "United Kingdom of Great Britain and Northern Ireland". OUR VERSION: strictly neutral and factual, globe zoom to the islands, each piece lights up and snaps on with its year (1284, 1603, 1707, 1801, 1922), castle ring animation for Wales, the four flags as plain colour blocks (no logos), close "one state, four countries"; check every date with 2 sources. 45 s |
| next, SCOUT 21 Dec pm | geoglobe_tales DgAlmPgMz2S (86 s) | 10,945 / 131K / 2.8M | THE TINY ISLAND THAT WAS RICHER THAN AMERICA, THEN WENT BROKE: Nauru, a Pacific island with one ring road you can drive in about 30 minutes. In the 1970s, one of the richest places on Earth per person: no taxes, free homes, power, schools and hospitals, its own airline with 7 planes for about 8,000 people. The source: phosphate (fertilizer) from thousands of years of bird droppings and sea life, first shipped out by colonial powers, then sold by Nauru itself. It ran out, about 80% of the island was left mined rock, and by the early 2000s it was broke. Today it earns from hosting Australia's offshore migrant processing and from a citizenship programme (from $105,000). OUR VERSION: globe to an almost invisible dot, zoom until one orange ring road fills the screen; money counter and planes stack up while the middle of the island is dug away scoop by scoop (cause and effect in one picture), then the counter falls; lesson "a country can spend a fortune faster than it can earn one". CHECK with 2 sources: the per person claim and year, plane count, 80%, the current programme price. DROP "no questions asked" and the police chief's Lamborghini unless said as a legend; neutral wording on migration. 45 s |
| next, SCOUT 20 Dec | stalemate_stateyt Dg-k28Vhfa0 (94 s) | 9,709 / 99K / 2.8M | WHY THAILAND HAS NO SECOND CITY: every country has a big #2 (New York then LA, Tokyo then Osaka); Thailand has Bangkok and then you have to zoom in a lot: Chiang Mai, the second largest urban area, would need about 29 copies to match Bangkok. Why: Bangkok won the geography lottery (on the Chao Phraya river near the sea, fertile rice land above it; farmers ship rice down the river, merchants sell it to the world), so money, the king, roads and jobs all piled into one city. OUR VERSION: globe zoom to Thailand, Bangkok as a giant glowing tower vs tiny Chiang Mai, the 29 copies stacking up, river animation carrying rice; Hindi angle possible (India has many big cities, why?). Check the 29x figure with fresh population data |
| next, SCOUT 22 Dec | geoglobe_tales DemaFwSscs1 (73 s) | 8,182 / 120K / 2.6M | WHY THE CASPIAN SEA IS NOT A SEA: the largest lake on Earth by area, about 1,200 km (750 miles) long, 5 countries on its shores (Russia, Kazakhstan, Turkmenistan, Iran, Azerbaijan), storm waves as tall as a 3 storey building, over 1,000 m deep in places, and salty. What it lacks: a natural link to the ocean. Compare the Black Sea: Bosporus, Mediterranean, Gibraltar, Atlantic. Why salty: a remnant of the ancient Paratethys sea, plus salt the rivers bring in; ancient people called it a sea and the name stuck. OUR VERSION: globe look, trace the Black Sea's water path out to the Atlantic as a glowing line, then try the same from the Caspian and hit land on every side; the 5 flags light up around the shore; 40 s; check depth and length with 2 sources |
| next, SCOUT 20 Dec | stalemate_stateyt Dg35u_Bhuej (120 s) | 6,011 / 51K / 1.9M | THE PLAN TO TURN QATAR INTO AN ISLAND: one strip of desert is Qatar's only land link. 2017: Saudi Arabia, the UAE, Bahrain and Egypt cut ties, close the skies and that one border crossing (most of Qatar's milk came by truck through it), expecting Qatar to give in within weeks; it doesn't: a businessman flies in about 4,000 cows; Saudi Arabia then floats a plan for a canal along the border (Salwa canal) that would make Qatar an island; the rift ended in 2021. OUR VERSION: neutral and factual only (say what each side said, no labels like "hosts extremists" in our voice), globe zoom to the peninsula, the canal drawn as animated water, cows flying in as the hook; check the 2017 and 2021 dates and the canal status. Fits the Gulf audience (owner is in Dubai): keep it calm and balanced |
| next, SCOUT 20 Dec late | geoglobe_tales De7ufUdhgsn (62 s) | 34,558 / 347K / 9.1M | THE WORLD'S LONGEST FENCE (Australia's Dingo Fence): more than 5,500 km across 3 states, about London to New York; built to keep out the dingo (wild dog, up to 60 km/h, eats kangaroos); Europeans brought sheep, farmers lost flocks, traps and guns didn't work, so existing fences were improved and joined into one, sheep country on one side. OUR VERSION: globe zoom to Australia, the fence drawn live across the map, dingo running the length; check the length and year joined; Hindi angle: none needed, English evergreen |
| next, SCOUT 20 Dec late | geoglobe_tales DfNCpqWMuh3 (67 s) | 24,620 / 84K / 3.1M | WHY TIME ZONES GOT SO WEIRD (Canada vs USA): after clocks change in November, places 2,000 miles apart share a time and Vancouver and Seattle, 1 degree apart, are an hour apart, so the train timetable says 3 hours one way and 5 the other, both really about 4; because some provinces (the original says British Columbia, Alberta, Manitoba, the Northwest Territories) chose not to switch. CHECK FIRST: this may describe a hypothetical or a change that has not happened; confirm with 2 official sources which provinces really stopped changing clocks before building; if it is not real, drop it. Globe look with time zone bands sliding |
| next, SCOUT 20 Dec late | geoglobe_tales DfVz7oHs17R (114 s) | 23,361 / 69K / 2.0M | HOUSE VS SENATE IN 45 SECONDS: White House vs Capitol; Congress has 2 chambers: House 435 members, Senate 100; House seats by population (New York 26 districts, Wyoming 1), Senate 2 per state whatever the size; why both exist (big and small states compromise). OUR VERSION: strictly neutral civics, no parties or names, map of the US with seats popping per state, NY vs Wyoming side by side; check the current seat counts |

## HOW TO MAKE AND POST (approved build, 16 Dec 2026; first reel: Ganga treaty, gold_specs/wd_ganga_{en,hi}.json)
Pages: "wd" = @wor_lddecoded (English, Brian voice, el_voice) and "wdhi" = @worlddecodedhindi (Hindi, Bunty voice,
el_voice_hi(..., voice="bunty"), NEVER Brian for Hindi). Accounts in pipeline.py ACC. Always pass the account.
1. Topic: search the news (web search, last 48 hours). Pick the story most likely to be SENT to a friend; check
   explainer/worlddecoded_log.md so nothing repeats. Two reliable sources for every number. Neutral wording.
   English page = global angle; Hindi page = India's angle of the SAME story (or its own India story).
2. Spec: copy gold_specs/wd_ganga_en.json and _hi.json (format "explain"). 9 to 11 beats, 60 to 85 s.
   Beat 0: dark full map hook (map component "full": true, "dark": true, zoom "from" a wide box), head = the question.
   Beat 1: the save line (owner rule). Then map beats (pins, arrows "flow", "hl" countries), cards/big/equation,
   both sides card if there is a dispute, "what to watch" rules card, send card. Hindi: "cap" in Roman Hinglish,
   "vo" in Devanagari. Keep pill labels apart (label " " + "dy": -9999 hides an arrow label; add a separate pin).
   Head accent words must be readable on the map (no red on gold). Subtitles under ~40 characters.
   OWNER CHECKED ON HIS PHONE (16 Dec): keep every head under ~24 characters so it never touches the screen edges;
   keep map pins and labels inside x 80 to 880 (Instagram's like/comment/share buttons cover the right side) and
   above y 1500 (caption and username cover the bottom); never repeat the same words in the head and a card on
   one screen (the save beat head is "I'LL EXPLAIN *EVERYTHING*", the card says SAVE THIS); when a country is
   named in the hook, highlight it on the map, not just a dot.
   OWNER (16 Dec): animations must SHOW the story: start the hook zoomed out on the whole country so people know
   the map (camera keyframes: map "cams": [[0, wide_box], [3.3, close_box]]), draw the real river / route / border
   being talked about ("river": [[lon,lat],...], "draw": seconds, drawn as animated water), then zoom in. The save beat
   is ONE box with two words ("SAVE + SHARE" / "SAVE KARO, SHARE KARO") and no head, never SAVE THIS twice.
   Hook accent word in gold on dark maps. Template: gold_specs/wd_ganga_{en,hi}.json (v3).
3. Voice in the Composio workbench (session "wire"): el_voice("wd_<id>_en", lines), el_voice_hi("wd_<id>_hi", lines,
   voice="bunty"). voice_files in the spec = media/gold_voice/wd_<id>_<lang>_<i>.mp3. git pull.
4. Render: python3 -c "import json,goldreel; goldreel.render(json.load(open(SPEC)), OUT, tmp='/tmp/gr_<lang>')"
   (ALWAYS a separate tmp per language; parallel renders sharing /tmp/goldreel corrupt each other). Teaser is made
   automatically (<out>_story.mp4). Check a 16 frame sheet at >= 360 px wide before posting; fix and re render.
5. Push to reel-videos: worlddecoded/<id>.mp4 (+ _story.mp4), worlddecodedhi/<id>.mp4 (+ _story.mp4).
6. Post with reel_container (AI label automatic) + reel_finish, then reel_story in a NEW cell with the same URL.
   Caption: hook line + emoji, 2 short factual paragraphs, save line, send line, "Sources: ... Facts as of <date>.",
   8 hashtags. No hyphens or dashes anywhere. Log in explainer/worlddecoded_log.md (date, id, topic, both links).

## QUALITY GATE (mandatory)
Before queueing or posting ANY reel, pass every point in explainer/QA.md (run explainer/qa_sheet.py and check every frame). Never post a reel that fails it.

## GLOBE LOOK (owner picked 19 Dec 2026, replaces the situation room look)
- World Decoded must look NOTHING like money.animated. Use wdg.py (space black, 3D lit Earth, story country lifts off in ORANGE #FF6B3D, ice white text, Archivo Black headlines, glass panels with orange edge, CAP_STYLE captions). No gold, no navy rooms, no Anton.
- Quality bar: mk_eps/wd_draft3.py. Open on the whole Earth spinning to the country, zoom in, pins and great circle arcs for places, prop scenes over the planet horizon, end zooming back out with SAVE + SHARE pill.

## POST LOG (globe look, English only)
| date | id | topic | en | hi |
|---|---|---|---|---|
| 2026-12-19 10:00 | wd_sulina | Drones hit 3 cargo ships off Sulina, Romania (NATO) on 18 Dec: Panama tanker on fire, all 3 from Turkey, Romania sent rescue boats, helicopter, F16s after 7 radar targets; Sulina canal = Ukraine's main grain route, 10+ ships hit nearby since October; Romania has not said who, Russia denies targeting neighbours (Reuters, Spotmedia, Cyprus Inform, UA.NEWS) | https://www.instagram.com/reel/DhHoe0AyPab/ | stopped |
| 2026-12-19 19:50 | wd_ustroops | Trump at Mar a Lago on 18 Dec, next to President Lee Jae Myung: about 28,500 US troops could leave South Korea unless a trade and military cost deal; $90bn US trade deficit; Seoul pays 1.52 trillion won (about $1.1bn) this year; "if we can't, we'll have to leave"; US defence law limits troop cuts (Congress); Lee: more defence spending (Al Jazeera citing AP and Reuters, Korea Times, both 19 Dec) | https://www.instagram.com/reel/DhIsAcPPmod/ | stopped |
| 2026-12-20 09:58 | wd_japan | Japan cabinet (PM Sanae Takaichi) approved a record defence plan on 18 Dec, a year early: about 66.3 trillion yen (about $411bn) for 2027 to 2031, about 54% more than the 43 trillion yen 2022 plan; missile submarines, goal of 80,000 drones a year by 2030, interceptors for hypersonic weapons (over 5x speed of sound); decision on nuclear powered subs by March 2028 (engine, not weapons); plan calls China the greatest challenge; China: "neo militarism", North Korea criticised; three non nuclear principles kept (The Defense Post, HNGN, Latin Times, PiQ, Japan Times / Jiji) | https://www.instagram.com/reel/DhKM9o7BUV0/ | stopped |
| 2026-12-20 19:53 | wd_crimeabridge | Crimean Bridge attacked again overnight 19 to 20 Dec: Russia's installed Crimea head Sergei Aksyonov says Ukraine fired 200+ drones and missiles at it (Russia's claim, unverified), traffic stopped, Ukraine has not commented; second attack in days (Fri 18 Dec, rail halted for hours); November strikes dropped part of the road into the water, only trains cross since; bridge links Russia to Crimea (annexed from Ukraine 2014), a symbol of Moscow's control; holiday ceasefire starts 24 Dec (Al Jazeera, Irish Times / Bloomberg, Kyiv Independent, LIGA.net, all 20 Dec) | https://www.instagram.com/reel/DhLRMbIzjGE/ | stopped |
| 2026-12-21 10:00 | wd_unleader | UN has no agreed next leader: Guterres's term ends 31 Dec; 15 member Security Council held 11 informal votes, no winner; the 5 veto countries can each block anyone; top candidate got 10 of 15 votes with 2 vetoes against; council meets 21 Dec on a stand in for about two months, favourite Catherine Pollard (Guyana), would be first woman to lead the UN; last stand in 1961 (MercoPress and Sudan Tribune, both 21 Dec; Al Jazeera, Kyiv Independent 19 Dec; Swissinfo / EFE 18 Dec) | https://www.instagram.com/reel/DhMyMxFIRkE/ | stopped |
| 2026-12-21 20:00 | wd_gitmo | The US base inside Cuba that Cuba can't end: Guantanamo Bay, 45 square miles, leased 1903 as a coaling stop, 1934 treaty ends only if both agree or the US leaves, about $4,085 a year, checks not cashed after 1959, Cuba calls it illegal. News: hundreds more US troops to go there in the coming weeks, Pentagon says training, no operation ordered; Cuba open to talks and updating defence plans (Diario Libre, La Jornada, Moncloa, Uncovered Investigates citing NBC, CBS, NPR, all 21 Dec; Al Jazeera 20 Dec; Fox News 17 Dec; history NPR, VICE, Wikipedia, Mental Floss) | https://www.instagram.com/reel/DhN2Z2myc5n/ | stopped |
| 2026-12-22 10:05 | wd_pollard | First woman to run the UN in 81 years: Security Council (15 countries) unanimously recommended Catherine Pollard (Guyana, 66, at the UN since 1989, runs its budget) on Mon 21 Dec as caretaker secretary general, 1 Jan to 28 Feb; 11 failed attempts at a full time pick, any of the 5 veto powers can block; resolution bars her from the permanent job; 193 member General Assembly must approve; Guterres leaves 31 Dec (Al Jazeera, ABC News, both 22 Dec) | https://www.instagram.com/reel/DhPXQwOy9UF/ | stopped |
| 2026-12-22 19:50 | wd_khaem | Egypt finds 3,200 year old burial shaft tied to Prince Khaemwaset, son of Ramses II, "the world's first Egyptologist" (he restored monuments his ancestors built): announced Mon 21 Dec by PM Madbouly; Tabbet al Geish, South Saqqara, south of Cairo; 11 m shaft; team dug 5 years; sarcophagi inscribed for him and his mother Queen Isetnofret; a chamber still sealed; alabaster jars, amulets of carnelian, turquoise, faience; no word yet on mummies, experts await the peer reviewed study (France 24 with AP, archaeology.wiki, Nacionale, all 22 Dec; Daily News Egypt 21 Dec) | https://www.instagram.com/reel/DhQauIbBWYj/ | stopped |

> LESSON 22 Dec (wd_khaem): non news topic from the day's briefing (an archaeology find) avoids war claims and still has a map hook. horizon(c, g, dim, 31, -45)
> puts Egypt / the Mediterranean on the planet edge. Reusable props: pharaoh() headcloth bust, temple() blocks flying back into place, tablet() picture
> writing + magnifier, section() ground cut with a shaft and live depth ruler, sarc() body shaped coffin, jar(), amulet(), sealdoor(), chamber().
> loudnorm I=-12.7 after the acompressor landed at -14.4 LUFS, TP -1.4.

> LESSON 21 Dec (wd_gitmo): horizon() shows Arctic Canada behind prop scenes when lat is 24 to 40; pass lat about -42 to see the
> Caribbean at the edge. On the opening zoom, turn to the country faster than you zoom or it slides out of frame. Draw headlines
> after falling props. Reusable props there: base(), padlock(), key(), check(), warship(), soldier(), baymap().
> FOLLOW UP: Pollard result posted 22 Dec (wd_pollard). Cuba: check for news (government says GDP falls about 12% in 2026, Taipei Times 20 Dec).

> LESSON 21 Dec (wd_unleader): the living camera zooms 7%, so headlines at y=262 drift into the top bar by the end of a scene;
> use y=302 (the hl() wrapper in wd_unleader.py). Loudness that hits target: acompressor (as below), then volume to about -13.2 LUFS,
> then alimiter=limit=0.79:level=disabled at 176.4 kHz gives -14.15 LUFS, TP -1.9. Reusable props there: chair(), council(), seat().
> FOLLOW UP: the Security Council was due to decide on 21 Dec; check the result before using this story again.

> LESSON 20 Dec (wd_crimeabridge): el_voice names files by list index, so voicing lines in two batches with the same name
> overwrites lines 0 to 3. Voice all lines in one call (or rename locally). In world.json Crimea sits inside RUS as its own polygon;
> the episode lifts it out as a "CRM" entry so it can glow orange on its own. Two pass linear loudnorm still landed at -15.3;
> acompressor (threshold -26 dB, ratio 3.5, makeup 4) before loudnorm I=-13.3 TP=-1.6 gives -14.2 LUFS.

> LESSON 20 Dec (wd_japan): Brian calm reads about 2.5 words a second, so a 45 s reel needs about 110 words of script
> (the first 150 word draft came out at 62 s and 6 lines had to be voiced again). mk.py captions now shrink long chunks to fit.
> The generic person() figure is a man: never label it as a named woman (used the plan document as the hero instead).

> LESSON 19 Dec: jsDelivr refuses reel-videos files over about 20 MB (403), so re-encode the reel to about 19 MB
> (crf 22, maxrate 3200k) before pushing. Push videos with a blobless shallow fetch of reel-videos plus commit-tree
> (a full fetch of the branch times out); the GitHub contents API is blocked for writes.

> LESSON 19 Dec (wd_ustroops): the Composio ElevenLabs wallet ran out mid run (23 credits left after 5 of 7 lines). The last
> lines were voiced with the same Brian voice on the owner's own ElevenLabs account (account=EL_OWN). Single pass loudnorm
> landed at -15.5 LUFS; a two pass loudnorm (measured values, linear=true) hits -14.

> LESSON 22 Dec (wd_pollard): Composio took a few minutes to connect at the start; keep retrying ToolSearch "composio" while building.
> Hook frame 1 must show the story country: open FAR already turned to it (lon -48 for Guyana) and light it from frame 0.
> loudnorm I=-12.7 after the acompressor landed at -14.3 LUFS, TP -1.4. Reusable: bust() leader token, timeline(), gflag() (Guyana), ballotbox(), budget().
