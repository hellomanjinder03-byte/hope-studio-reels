"""Find a reuse-licensed real photo via Openverse and download a usable size.

find_photos(query) -> list of candidates (dicts with url, w, h, lic, by, src, landing)
fetch(candidate)   -> (PIL.Image, credit string)
"""
import io, time, urllib.parse
import requests
from PIL import Image, ImageOps

UA = {"User-Agent": "ExplainerPagesBot/1.0 (bymanjinder.com)"}


def find_photos(query, n=8):
    """Openverse first (short timeout), then Wikimedia Commons search as a fallback."""
    try:
        return _openverse(query, n)
    except Exception:
        return find_photos_commons(query, n)


def find_photos_commons(query, n=8):
    r = requests.get("https://commons.wikimedia.org/w/api.php", headers=UA, timeout=20, params={
        "action": "query", "format": "json", "generator": "search", "gsrsearch": f"filetype:bitmap {query}",
        "gsrnamespace": 6, "gsrlimit": n, "prop": "imageinfo", "iiprop": "url|size|extmetadata"})
    out = []
    for pg in (r.json().get("query", {}).get("pages", {}) or {}).values():
        ii = (pg.get("imageinfo") or [{}])[0]; md = ii.get("extmetadata", {})
        lic = md.get("LicenseShortName", {}).get("value", "")
        if not lic or "fair use" in lic.lower() or "non-free" in lic.lower():
            continue
        import re as _re
        by = _re.sub("<[^>]+>", "", md.get("Artist", {}).get("value", "")).strip()[:60]
        out.append({"url": (ii.get("url") or "").split("?")[0], "w": ii.get("width"), "h": ii.get("height"), "lic": lic.replace("CC ", "").lower(),
                    "by": by, "src": "wikimedia", "title": pg.get("title", "")[5:85], "landing": ii.get("descriptionurl")})
    return [c for c in out if (c["w"] or 0) >= 1000]


def _openverse(query, n=8):
    r = requests.get("https://api.openverse.org/v1/images/",
                     params={"q": query, "page_size": n, "license_type": "commercial,modification", "size": "large"},
                     headers=UA, timeout=15)
    r.raise_for_status()
    out = []
    for x in r.json().get("results", []):
        out.append({"url": x["url"], "w": x.get("width"), "h": x.get("height"),
                    "lic": (x["license"] + " " + (x.get("license_version") or "")).strip(),
                    "by": x.get("creator") or "", "src": x.get("source") or "",
                    "title": (x.get("title") or "")[:80], "landing": x.get("foreign_landing_url")})
    return out


def _wm_thumb(url, width):
    parts = urllib.parse.urlparse(url.split("?")[0]).path.split("/")
    name = parts[-1]
    return f"https://upload.wikimedia.org/wikipedia/commons/thumb/{parts[-3]}/{parts[-2]}/{name}/{width}px-{name}"


def credit(c, lang="en"):
    pre = "Foto: " if lang == "de" else "Photo: "
    if c.get("src") in ("unsplash", "pexels"):
        return pre + f"{c.get('by') or c['src'].title()} / {c['src'].title()}"
    if c.get("src") == "official":
        return pre + (c.get("by") or "official press image")
    lic = c["lic"].upper().replace("BY", "CC BY").replace("CC0 1.0", "CC0").replace("CC CC", "CC")
    where = "Wikimedia Commons" if c["src"] == "wikimedia" else (c["src"] or "Openverse")
    by = c["by"] or where
    return ("Foto: " if lang == "de" else "Photo: ") + f"{by}, {lic}, via {where}"


def _wm_api_thumb(url, width=1600):
    """Official thumbnail URL from the Commons API (direct thumbnail sizes get rate limited)."""
    name = urllib.parse.unquote(urllib.parse.urlparse(url).path.split("/")[-1])
    r = requests.get("https://commons.wikimedia.org/w/api.php", headers=UA, timeout=20, params={
        "action": "query", "format": "json", "titles": "File:" + name, "prop": "imageinfo",
        "iiprop": "url", "iiurlwidth": width})
    for pg in r.json().get("query", {}).get("pages", {}).values():
        ii = (pg.get("imageinfo") or [{}])[0]
        if ii.get("thumburl"):
            return ii["thumburl"]
    return None


def fetch(c, lang="en"):
    urls = [c["url"]]
    if "upload.wikimedia.org" in c["url"]:
        try:
            t = _wm_api_thumb(c["url"])
        except Exception:
            t = None
        urls = ([t] if t else []) + [_wm_thumb(c["url"], w) for w in (1280,)] + urls
    last = None
    for u in urls:
        for attempt in range(3):
            r = requests.get(u, headers=UA, timeout=25)
            last = r.status_code
            if r.status_code == 200 and r.headers.get("content-type", "").startswith("image"):
                im = ImageOps.exif_transpose(Image.open(io.BytesIO(r.content))).convert("RGB")
                return im, credit(c, lang)
            if r.status_code == 429 and attempt == 0:
                time.sleep(4)
            else:
                break
    raise RuntimeError(f"could not download photo ({last}): {c['url']}")
