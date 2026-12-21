# DXB Explained (new Dubai explainer page, not created yet)

Owner brief (20 to 21 Dec 2026): a Dubai explainer page like @sellingdxb_team's animated posts. It must look
luxurious, sophisticated, corporate and premium, unlike the other pages, because it will later promote businesses.
Topics come only from proven most shared Dubai reels. Remake them in our own look.

## Look (approved 21 Dec 2026, "Yes, go with this")
- Real 3D city in three.js: dxb3d/world2.js, rendered in headless Chrome by dxb3d/render.mjs through d3.py.
- Dubai at dusk: navy sky to amber horizon, lit windows, Burj uplight, beacons blinking, fountain, palms, traffic, metro, yachts.
- Real landmark shapes: Burj Khalifa, Dubai Mall and Fountain, Address Downtown, Emirates Towers, Museum of the Future,
  Dubai Frame, Burj Al Arab, Ain Dubai, Cayan Tower, Atlantis, Palm Jumeirah, the DIFC Gate, Salik gate.
- Maps: real emirate borders (media/uae_emirates.json from Natural Earth), jewel colours, gold extrusion sides.
- Cards: dark smoked glass with a gold hairline (dxb.py dcard, hero, chip, label, save2), ivory serif text, gold kickers.
  The city is blurred behind every card (pass the card rect to d3.bg).
- Captions: DCAP2 (navy band, gold key words). Voice: Daniel (onwK4e9ZLuTAKqWW03F9), calm. Music m05 ambient piano.
- Never the old flat 2D dxb look (retired: owner said dull and cheap).

## Rules
- Every reel 45 s or less, hook first, one Save + Share box at the end, every number verified with a source in the episode docstring.
- QA: qa_sheet.py MOTION PASS, then look at the sheet: no camera inside a building, no card outside the safe area.

## How to make one
1. Script 6 lines, voice with el_voice(name, lines, voice_id=Daniel, calm=True), trim silences.
2. dxb3d/eps/<ep>.js: window.SHOT(t) camera keys per line, world controls (bands, palm, green, difc, map) and anchors (pts, ys).
3. mk_eps/<ep>.py: scenes paint d3.bg(EPID, c, g, glass_rects) then cards. EP has "cap": DCAP2, "alive": False, "motes": False.
4. python3 d3.py <ep> stills t1,t2 then python3 mk.py <ep> still out.jpg t1 t2 to check; /tmp/pipe.sh <ep> for the full render.

## Made (21 Dec 2026, samples for the owner)
| Episode | Topic | Proven reference |
|---|---|---|
| dxb_burj4 | What's inside all 163 floors of the Burj Khalifa | @koshliakn DetEif2NRYp, 78K shares |
| dxb_uae4 | UAE vs Dubai vs Abu Dhabi, real borders | @geoglobe_tales DSQCn4yCVZ5, 144K shares |
| dxb_tax4 | Zero income tax, so who pays for Dubai | @inside_decoded DeKRaX3HYWl, @money_decodded Db6B7dJPnVX |
| dxb_palm | Why the Palm doesn't wash away | @sellingdxb_team Palm breakwater DgrgX1Ts8jB, 1,737 shares |
| dxb_green | How Dubai stays green (recycled water) | @sellingdxb_team DgpVjnwMeUo, 782 shares |
| dxb_difc | DIFC, English courts inside Dubai | @mattkarevan De6rf-KqR0u, 18.5K shares |
| dxb_windows | Who cleans the Burj Khalifa's 24,000 windows | @foundersarchive window cleaning reels, 27M and 20M views |
| dxb_metro | Who drives the driverless metro | Dubai Metro reels, 3.5M views |
| dxb_airtaxi | DXB to Marina in 10 minutes by air taxi | flying taxi reels, 8.3M views |
| dxb_rain | How the UAE makes rain (cloud seeding) | cloud seeding reels, 3.6M views |
| dxb_plates | The 55 million dirham number plate | plate auction reels, 5.4M and 3.7M views |
| dxb_fountain | How the Dubai Fountain works | fountain maintenance reels, 9K likes |
| dxb_police | Why Dubai Police drives supercars | police supercar reels, 1.8M views |
| dxb_roads | How Sheikh Zayed Road keeps moving (Salik) | Dubai roads explained reels, 5M views |

3D notes: camera near plane is 3 m, keep the camera at least 3.5 m from any car. `s.clear` hides traffic near parked cars, `s.dense` packs Sheikh Zayed Road traffic into a window, `s.key` sets the car key light.

## Next proven topics
- AC power after sunset (@sellingdxb_team Dgsk0MdMpZb, 4,564 shares; transcript empty, research the facts first)
- Creek Harbour (@sellingdxb_team, 800 shares)
