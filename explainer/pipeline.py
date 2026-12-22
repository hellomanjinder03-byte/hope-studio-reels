"""Workbench helpers for the explainer pages. Run each step in its OWN workbench cell (3 minute limit).

Cell 1:  exec(requests.get(RAW + "pipeline.py").text); setup()
Cell 2:  cands = photos_for("query")            # list titles, pick the best index
Cell 3:  keys = render_upload(spec, cands[i])   # renders slides, uploads, returns child_image_files
Cell 4:  print(publish(page, caption, keys))    # checks username, posts, returns permalink

Files persist in /mnt/files/explainer between cells and resets, so after a reset just run Cell 1 again
and reload with json.load(open(STATE)).
"""
import os, sys, json, time, contextlib, io, io as _io, requests

REPO = "hellomanjinder03-byte/hope-studio-reels"
RAW = f"https://raw.githubusercontent.com/{REPO}/main/explainer/"
def _pick_base():
    for b in ("/mnt/files/explainer", "/tmp/explainer"):
        try:
            os.makedirs(b, exist_ok=True)
            open(b + "/.w", "w").write("ok")
            return b
        except Exception:
            continue
    return "/tmp/explainer"


B = _pick_base()  # persistent storage when it works, /tmp otherwise
STATE = B + "/state.json"
ACC = {
    "dt": ("instagram_ough-chamma", "29979394868413045", "darktruth.explained"),      # was britexplained
    "dthi": ("instagram_inter-tshi", "29586520624313637", "darktruth.explainedhindi"),  # was kiwiexplained
    "wd": ("instagram_rain-delict", "29467743496210849", "wor_lddecoded"),
    "wdhi": ("instagram_hong-spiced", "29230775019947827", "worlddecodedhindi"),
    "uae": ("instagram_voile-uncall", "28853850970961316", "emiratesexplained"),
    "de": ("instagram_weeda-blader", "29409155158710973", "deutschlanderklaert"),
    "xau": ("instagram_vamp-cheth", "28427641153578633", "xauexplained"),
    "xauhi": ("instagram_doer-bande", "29461616033498526", "xauexplainedhindi"),
    "ms": ("instagram_elodes-betony", "29530737216547733", "gamesxau"),
    "mk": ("instagram_colin-thoric", "40796511143330769", "money.animated"),   # What If Money | Animated (18 Dec 2026)             # money story page (17 Dec 2026)
}


def setup():
    os.makedirs(B, exist_ok=True)
    for f in ["render.py", "photos.py"]:
        r = requests.get(RAW + f, timeout=30); r.raise_for_status()
        open(f"{B}/{f}", "w").write(r.text)
    sys.path[:] = [x for x in sys.path if not x.startswith("/mnt/files") or x == B]
    if B not in sys.path:
        sys.path.insert(0, B)
    import importlib
    importlib.invalidate_caches()
    global render, photos
    import render, photos
    importlib.reload(render); importlib.reload(photos)
    render.FONT_DIR = B + "/fonts"
    render.ensure_fonts()
    print("ready")


def photos_for(query, n=12):
    cs = photos.find_photos(query, n)
    for i, c in enumerate(cs):
        print(i, c["src"], c["lic"], c["w"], "x", c["h"], "|", c["title"])
    return cs


def render_upload(spec, cand, lang=None, extra=None):
    """cand = cover photo candidate. extra = {inner_slide_number: (candidate, focus)} for photo panels
    (faces and real scenes) on inner slides. spec may set photo_focus for the cover crop."""
    lang = lang or ("de" if spec["page"] == "de" else "en")
    im, cr = photos.fetch(cand, lang)
    credits = [cr]
    sp = {}
    for k, v in (extra or {}).items():
        c, f = v if isinstance(v, tuple) else (v, 0.35)
        pim, pcr = photos.fetch(c, lang)
        sp[str(k)] = (pim, f)
        if pcr not in credits:
            credits.append(pcr.split(": ", 1)[-1] if credits else pcr)
    spec = dict(spec, photo_url=cand.get("landing") or cand["url"], photo_credit="; ".join(credits))
    out = f"{B}/out/{spec['page']}_{int(time.time())}"
    paths = render.Renderer(spec, im, sp).render(out)
    keys = []
    for p in paths:
        with contextlib.redirect_stdout(_io.StringIO()):
            r, e = upload_local_file(p)  # noqa: F821 (workbench builtin)
        keys.append({"name": f"{spec['page']}_{os.path.basename(p)}", "mimetype": "image/jpeg", "s3key": r["s3key"],
                     "s3_url": r.get("s3_url")})
    json.dump({"spec": spec, "keys": keys, "out": out}, open(STATE, "w"), ensure_ascii=False)
    print(len(keys), "slides ready in", out, "| credit:", spec["photo_credit"])
    return [{k: v for k, v in x.items() if k != "s3_url"} for x in keys]


def _run(slug, args, acc):
    with contextlib.redirect_stdout(_io.StringIO()):
        return run_composio_tool(slug, args, account=acc)  # noqa: F821 (workbench builtin)


def publish(page, caption, keys):
    acc, igid, uname = ACC[page]
    info, e = _run("INSTAGRAM_GET_USER_INFO", {"ig_user_id": "me", "fields": "id,username"}, acc)
    if (info or {}).get("data", {}).get("username") != uname:
        return ("STOP wrong account", info, e)
    cont, e = _run("INSTAGRAM_CREATE_CAROUSEL_CONTAINER",
                   {"ig_user_id": igid, "caption": caption, "child_image_files": keys}, acc)
    if e:
        return ("ERR container", str(e)[:300])
    cid = (cont.get("data") or {}).get("id")
    pub, e = _run("INSTAGRAM_POST_IG_USER_MEDIA_PUBLISH",
                  {"ig_user_id": igid, "creation_id": str(cid), "max_wait_seconds": 90}, acc)
    if e:
        return ("ERR publish, check recent_posts before retrying", str(e)[:300], cid)
    mid = (pub.get("data") or {}).get("id")
    pl, e = _run("INSTAGRAM_GET_IG_MEDIA", {"ig_media_id": str(mid), "fields": "permalink"}, acc)
    return ("OK", mid, ((pl or {}).get("data") or {}).get("permalink"))


def recent_posts(page, n=10):
    acc, igid, _ = ACC[page]
    r, e = _run("INSTAGRAM_GET_IG_USER_MEDIA", {"ig_user_id": igid, "fields": "id,permalink,timestamp,caption", "limit": n}, acc)
    items = ((r or {}).get("data") or {}).get("data") or []
    for x in items:
        print(x.get("timestamp"), x.get("permalink"), "|", (x.get("caption") or "")[:70].replace("\n", " "))
    return items


def unanswered_comments(page, n_posts=6):
    """Comments on the latest posts that the page has not replied to yet."""
    acc, igid, uname = ACC[page]
    r, e = _run("INSTAGRAM_GET_IG_USER_MEDIA", {"ig_user_id": igid, "fields": "id,caption", "limit": n_posts}, acc)
    out = []
    for m in ((r or {}).get("data") or {}).get("data") or []:
        c, e = _run("INSTAGRAM_GET_IG_MEDIA_COMMENTS",
                    {"ig_media_id": m["id"], "fields": "id,text,username,timestamp,replies{username}", "limit": 50}, acc)
        for x in ((c or {}).get("data") or {}).get("data") or []:
            if x.get("username") == uname:
                continue
            reps = ((x.get("replies") or {}).get("data")) or []
            if any(y.get("username") == uname for y in reps):
                continue
            out.append({"comment_id": x["id"], "user": x.get("username"), "text": x.get("text"),
                        "post": (m.get("caption") or "")[:60].replace("\n", " ")})
    for x in out:
        print(x)
    return out


def reply_comment(page, comment_id, text):
    acc = ACC[page][0]
    r, e = _run("INSTAGRAM_POST_IG_COMMENT_REPLIES", {"ig_comment_id": str(comment_id), "message": text}, acc)
    return ("ERR", str(e)[:200]) if e else ("OK", (r or {}).get("data"))


def push_photos(media_id, cands, lang="en", max_side=1700):
    """Workbench side of a reel: download the chosen photos and save them to the repo at
    explainer/media/<media_id>/photo_N.jpg (+ credits.json) through the Composio GitHub connection,
    so the scheduled machine can render the reel. Returns the list of credits."""
    import base64
    from PIL import Image
    owner, repo = REPO.split("/")
    credits = []
    for n, c in enumerate(cands):
        im, cr = photos.fetch(c, lang)
        im.thumbnail((max_side, max_side), Image.LANCZOS)
        p = f"/tmp/photo_{n}.jpg"; im.save(p, quality=88)
        b64 = base64.b64encode(open(p, "rb").read()).decode()
        r, e = _run_gh("GITHUB_CREATE_OR_UPDATE_FILE_CONTENTS", {
            "owner": owner, "repo": repo, "branch": "main", "path": f"explainer/media/{media_id}/photo_{n}.jpg",
            "message": f"Reel photos {media_id} ({n})", "content": b64})
        if e:
            raise RuntimeError(f"github upload failed: {str(e)[:300]}")
        credits.append(cr)
        print(n, im.size, cr)
    r, e = _run_gh("GITHUB_CREATE_OR_UPDATE_FILE_CONTENTS", {
        "owner": owner, "repo": repo, "branch": "main", "path": f"explainer/media/{media_id}/credits.json",
        "message": f"Reel photo credits {media_id}", "content": json.dumps(credits, ensure_ascii=False)})
    return credits


def _run_gh(slug, args):
    with contextlib.redirect_stdout(_io.StringIO()):
        return run_composio_tool(slug, args, account="github_jon-avahi")  # noqa: F821 (workbench builtin)


def push_voice(media_id, spec):
    """German reels only: the Piper voice download is blocked on the scheduled machine, so make the voice
    here (newsreel.py must be exec'd and tts_setup() done) and save vo_N.wav + durs.json to the repo."""
    import base64
    owner, repo = REPO.split("/")
    d = make_voice(spec)  # noqa: F821 (from newsreel.py)
    files = [f"vo_{i}.wav" for i in range(len(spec["scenes"]) + 1)] + ["durs.json"]
    for f in files:
        b64 = base64.b64encode(open(f"{T}/{f}", "rb").read()).decode()  # noqa: F821
        r, e = _run_gh("GITHUB_CREATE_OR_UPDATE_FILE_CONTENTS", {
            "owner": owner, "repo": repo, "branch": "main", "path": f"explainer/media/{media_id}/{f}",
            "message": f"Reel voice {media_id}", "content": b64})
        if e:
            raise RuntimeError(f"github upload failed: {str(e)[:300]}")
    print("voice pushed", d)
    return d


_REEL_URLS = {}  # reel container id -> video url, so reel_finish can share the same video to Stories


def story_post(page, video_url=None, sid=None, wait=150):
    """Owner asked 14 Dec 2026: every new reel also goes to the page's Story (same video, AI label on).
    Run it in its own cell. If it returns ("STORY WAIT", sid), call story_post(page, sid=sid) again."""
    acc, igid, _ = ACC[page]
    if not sid:
        video_url = story_url(video_url or "")
        if not video_url:
            return ("STORY SKIP: no _story.mp4 teaser next to the reel. Make it with explainer/teaser.py, "
                    "commit it, then call story_post again. Never post the full reel to Stories.",)
    if not sid:
        cont, e = _run("INSTAGRAM_POST_IG_USER_MEDIA", {"ig_user_id": AI_LABEL(igid), "media_type": "STORIES",
                                                       "video_url": video_url}, acc)
        if e:
            return ("STORY ERR container", str(e)[:150])
        sid = (cont.get("data") or {}).get("id")
    t = time.time()
    while time.time() - t < wait:
        st, e = _run("INSTAGRAM_GET_IG_MEDIA", {"ig_media_id": str(sid), "fields": "status_code"}, acc)
        code = ((st or {}).get("data") or {}).get("status_code")
        if code == "FINISHED":
            pub, e = _run("INSTAGRAM_POST_IG_USER_MEDIA_PUBLISH",
                          {"ig_user_id": igid, "creation_id": str(sid), "max_wait_seconds": 60}, acc)
            return ("STORY ERR publish", str(e)[:150]) if e else ("STORY OK", sid)
        if code == "ERROR":
            return ("STORY ERROR processing", sid)
        time.sleep(8)
    return ("STORY WAIT", sid)


def story_url(video_url):
    """Owner rule (15 Dec 2026): a Story NEVER shows the full reel, only the teaser <name>_story.mp4 that the
    renderers write (teaser.py: opening hook plus a "watch the full video on our page" card).
    Returns the teaser url, or None if it is missing (then the Story is skipped, never the full reel)."""
    if video_url.endswith("_story.mp4"):
        return video_url
    if video_url.endswith(".mp4"):
        alt = video_url[:-4] + "_story.mp4"
        try:
            if requests.head(alt, timeout=15, allow_redirects=True).status_code == 200:
                return alt
        except Exception:
            pass
    return None


def reel_story(page, cid, video_url=None):
    """Share a reel just published to Stories. ALWAYS pass video_url: workbench cells can lose memory between
    calls, so the stored url is only a fallback (this is why gold stories were skipped on 15 Dec 2026)."""
    url = video_url or _REEL_URLS.get(str(cid))
    return story_post(page, url) if url else ("STORY SKIP: pass video_url, e.g. reel_story(page, CID, URL)",)


AI_LABEL_ON = False   # owner, 18 Dec 2026: off for our animated reels (Instagram: cartoons and animations need no label)


def AI_LABEL(igid):
    """Every reel has an AI voiceover, so Meta requires the AI info label. The Composio tool has no
    is_ai_generated field, so the flag rides on the URL: .../<igid>/media?is_ai_generated=true#
    (the # drops the rest of the tool's path). Verified 14 Dec 2026: is_ai_generated comes back true."""
    return f"{igid}/media?is_ai_generated=true#" if AI_LABEL_ON else igid


def reel_container(page, caption, video_url, cover_offset_ms=600):
    """Create the Instagram reel container from a public mp4 URL (jsDelivr link to the reel-videos branch).
    Checks the username first. Returns ("CONTAINER", id) or an error tuple."""
    acc, igid, uname = ACC[page]
    info, e = _run("INSTAGRAM_GET_USER_INFO", {"ig_user_id": "me", "fields": "id,username"}, acc)
    if (info or {}).get("data", {}).get("username") != uname:
        return ("STOP wrong account", info, e)
    # DUPLICATE GUARD (22 Dec: boxquiz was posted twice on xau): never post a caption whose first line matches one of the last 15 posts
    first = (caption or "").strip().split("\n")[0].strip()[:60]
    rp, _e = _run("INSTAGRAM_GET_IG_USER_MEDIA", {"ig_user_id": igid, "fields": "id,permalink,caption", "limit": 15}, acc)
    for x in ((rp or {}).get("data") or {}).get("data") or []:
        if first and (x.get("caption") or "").strip().split("\n")[0].strip()[:60] == first:
            return ("STOP already posted", x.get("permalink"), "mark this item posted with that link and take the next one")
    cont, e = _run("INSTAGRAM_POST_IG_USER_MEDIA", {"ig_user_id": AI_LABEL(igid), "media_type": "REELS", "video_url": video_url,
                                                   "caption": caption, "share_to_feed": True,
                                                   "thumb_offset": cover_offset_ms}, acc)
    if e:
        return ("ERR container", str(e)[:300])
    cid = (cont.get("data") or {}).get("id")
    _REEL_URLS[str(cid)] = video_url
    return ("CONTAINER", cid)


def reel_finish(page, cid, publish=True, wait=150):
    """Wait for Instagram to process the reel, then publish it. Call again if it returns WAIT."""
    acc, igid, _ = ACC[page]
    t = time.time()
    while time.time() - t < wait:
        st, e = _run("INSTAGRAM_GET_IG_MEDIA", {"ig_media_id": str(cid), "fields": "status_code,status"}, acc)
        code = ((st or {}).get("data") or {}).get("status_code")
        if code == "FINISHED":
            if not publish:
                return ("READY", cid)
            pub, e = _run("INSTAGRAM_POST_IG_USER_MEDIA_PUBLISH",
                          {"ig_user_id": igid, "creation_id": str(cid), "max_wait_seconds": 60}, acc)
            if e:
                return ("ERR publish, check recent_posts before retrying", str(e)[:300])
            mid = (pub.get("data") or {}).get("id")
            pl, e = _run("INSTAGRAM_GET_IG_MEDIA", {"ig_media_id": str(mid), "fields": "permalink"}, acc)
            link = ((pl or {}).get("data") or {}).get("permalink")
            return ("OK", mid, link, "NEXT: run reel_story(page, cid) in a new cell to share it to Stories")
        if code == "ERROR":
            return ("ERROR processing", (st or {}).get("data"))
        time.sleep(10)
    return ("WAIT", cid)


def preview_photos(name, cands, cols=4, max_n=12):
    """Contact sheet of numbered candidate photos so the run can LOOK at them before choosing.
    Saves explainer/media/previews/<name>.jpg to the repo (via the GitHub connection). On the scheduled
    machine: git pull, then open that file with the Read tool and pick by index."""
    import base64
    from PIL import Image, ImageDraw, ImageFont
    owner, repo = REPO.split("/")
    cw, ch = 400, 300
    cands = cands[:max_n]
    rows = (len(cands) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * cw, rows * (ch + 46)), (20, 20, 24))
    d = ImageDraw.Draw(sheet)
    try:
        f = ImageFont.truetype(os.path.join(render.FONT_DIR, "Inter.ttf"), 20)
    except Exception:
        f = ImageFont.load_default()
    for i, c in enumerate(cands):
        x, y = (i % cols) * cw, (i // cols) * (ch + 46)
        try:
            u = c["url"]
            if "upload.wikimedia.org" in u:
                u = photos._wm_api_thumb(u, 500) or u
            r = requests.get(u, headers=photos.UA, timeout=20)
            im = Image.open(io.BytesIO(r.content)).convert("RGB")
            im.thumbnail((cw - 8, ch - 8))
            sheet.paste(im, (x + (cw - im.width) // 2, y + (ch - im.height) // 2))
        except Exception as e:
            d.text((x + 10, y + 10), "failed", font=f, fill=(255, 80, 80))
        d.rectangle((x + 6, y + 6, x + 46, y + 40), fill=(255, 210, 0))
        d.text((x + 14, y + 10), str(i), font=f, fill=(0, 0, 0))
        d.text((x + 8, y + ch + 8), (c.get("title") or "")[:34], font=f, fill=(220, 220, 220))
    p = f"/tmp/preview_{name}.jpg"; sheet.save(p, quality=82)
    b64 = base64.b64encode(open(p, "rb").read()).decode()
    r, e = _run_gh("GITHUB_CREATE_OR_UPDATE_FILE_CONTENTS", {
        "owner": owner, "repo": repo, "branch": "main", "path": f"explainer/media/previews/{name}.jpg",
        "message": f"Photo preview {name}", "content": b64})
    print("preview saved: explainer/media/previews/%s.jpg" % name, "(error: %s)" % str(e)[:200] if e else "")
    return p



def stock_photos(query, source="unsplash", n=8, orientation=None):
    """Real, high quality photos from Unsplash or Pexels (free to use, no attribution required, we still credit).
    Best for everyday scenes with real people (shoppers, drivers, commuters, families, offices, weather).
    Paid through the Composio wallet: about $0.002 per Unsplash photo and $0.004 per Pexels photo, so keep n at
    8 or less and use free sources (photos_for) first for specific people, places and events."""
    slug = "GETANYAPI_UNSPLASH_SEARCH_PHOTOS" if source == "unsplash" else "GETANYAPI_PEXELS_SEARCH_PHOTOS"
    args = {"query": query, "limit": int(n), "max_cost_usd": "0.06"}
    if orientation:
        args["orientation"] = orientation
    with contextlib.redirect_stdout(_io.StringIO()):
        r, e = run_composio_tool(slug, args)  # noqa: F821 (workbench builtin)
    if e:
        print("stock search failed:", str(e)[:200]); return []
    items = ((((r or {}).get("data") or {}).get("output") or {}).get("data") or {}).get("photos") or []
    out = []
    for x in items:
        url = (x.get("image") or "").replace("w=1080", "w=1800") or x.get("imageFull") or x.get("imageOriginal")
        if source == "pexels":
            url = x.get("image") or x.get("imageOriginal")
        out.append({"url": url, "w": x.get("width"), "h": x.get("height"), "lic": source, "src": source,
                    "by": x.get("photographer") or "", "title": (x.get("alt") or x.get("description") or "")[:80],
                    "landing": x.get("url") or x.get("photographerUrl")})
    for i, c in enumerate(out):
        print(i, c["src"], c["w"], "x", c["h"], "|", c["title"])
    return out


def official_photo(image_url, by, title="", landing=None):
    """Candidate for an official image: government (UK gov.uk and No 10 images are under the Open Government
    Licence), police, NHS, ministries, UAE government media offices, or a company / club / event PRESS KIT or
    newsroom image published for media use. `by` is the credit, e.g. "UK Government (OGL)", "Dubai Media Office",
    "Emirates press office". Never use news agency photos (Getty, Reuters, AP, AFP, PA, EPA) this way."""
    return {"url": image_url, "w": None, "h": None, "lic": "official", "src": "official", "by": by,
            "title": title[:80], "landing": landing or image_url}


HI_BUNTY = "FZkK3TvQ0pjyDmT8fzIW"   # native Hindi, punchy (owner picked 16 Dec 2026): quiz, hooks, short lessons
HI_VIRAJ = "FmBhnvP58BK0vz65OOj7"   # native Hindi narrator (owner picked 16 Dec 2026): story reels, Aman series, legends
EL_OWN = "elevenlabs_thram-anacid"  # owner's own ElevenLabs account (native Hindi voices only work here)


def el_voice_hi(name, texts, voice="bunty", calm=True):
    """HINDI VOICE (owner, 16 Dec 2026: Brian reading Hindi sounded bad; use a NATIVE Hindi voice).
    voice: "bunty" (default) or "viraj". Write the lines as everyday spoken Hindi with trading words in English letters."""
    return el_voice(name, texts, voice_id=HI_VIRAJ if voice == "viraj" else HI_BUNTY, account=EL_OWN, calm=calm)


def el_voice(name, texts, voice_id="nPczCjzI2devNBz1zQrb", account=None, calm=True):
    # calm=True (owner, 16 Dec 2026: narration "too over speedy, pushed just to deliver the speech"): a slower,
    # more natural read (speed 0.92, more stable, a little more expression). Write "..." where a pause belongs.
    """ElevenLabs voice (Brian, owner approved 14 Dec 2026 for the Hindi gold page) for each line, pushed to
    explainer/media/gold_voice/<name>_<i>.mp3 on main. Paid from the Composio wallet (about $0.08 per 1,000
    characters). Returns the list of repo paths relative to explainer/, for the spec's "voice_files"."""
    import base64
    paths = []
    for i, t in enumerate(texts):
        r, e = None, None
        for k in range(3):
            vs = ({"stability": 0.55, "similarity_boost": 0.8, "style": 0.3, "use_speaker_boost": True, "speed": 0.92}
                  if calm else {"stability": 0.45, "similarity_boost": 0.8, "style": 0.15, "use_speaker_boost": True})
            if k == 2:
                vs.pop("speed", None)   # last try without speed in case the connector rejects it
            _a = {"voice_id": voice_id, "text": t, "model_id": "eleven_multilingual_v2", "voice_settings": vs}
            r, e = (run_composio_tool("ELEVENLABS_TEXT_TO_SPEECH", _a, account=account) if account
                    else run_composio_tool("ELEVENLABS_TEXT_TO_SPEECH", _a))
            if not e:
                break
            time.sleep(3)
        f = ((r or {}).get("data") or {}).get("file") or {}
        u = f.get("s3url") or f.get("url")
        if not u:
            return ("ERR voice", i, str(e)[:200])
        data = requests.get(u, timeout=60).content
        rel = f"media/gold_voice/{name}_{i}.mp3"
        _, e = run_composio_tool("GITHUB_CREATE_OR_UPDATE_FILE_CONTENTS", {
            "owner": "hellomanjinder03-byte", "repo": "hope-studio-reels", "path": "explainer/" + rel,
            "message": f"gold voice {name} {i}", "content": base64.b64encode(data).decode(), "branch": "main"},
            account="github_jon-avahi")
        if e:
            return ("ERR push", i, str(e)[:200])
        paths.append(rel)
    return paths
