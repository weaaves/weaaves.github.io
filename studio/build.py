# Builds the whole lisetskyi.com site.
# Run from the repo root: python3 studio/build.py
#   1. studio home (/ and /uk/) and landing pages for the games and Тести ПДР (from studio/pages.py)
#   2. the per-app generators: blinkwords (landing in 8 languages, privacy, support, guides), pdr, motorproof
#   3. shared root files: sitemap.xml, llms.txt, robots.txt
import os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from core import *  # noqa
import pages

written = []  # (url, lang) for the sitemap

def studio_home(lang):
    L = lang
    def cards(kind):
        out = []
        for a in APPS:
            if a["kind"] != kind or a["status"] == "hidden":
                continue
            pill = f'<span class="pill">{e(t(L, "soon_short"))}</span>' if a["status"] == "soon" else ""
            out.append(f'<a class="app" href="{app_url(a, L)}" style="--a:{a["accent"]}"><img src="/assets/apps/{a["slug"]}/icon.png" alt="" width="64" height="64" loading="lazy">'
                       f'<div><b>{e(a["name"].get(L, a["name"]["en"]))}</b><span>{e(a["tag"].get(L, a["tag"]["en"]))}</span>{pill}</div></a>')
        return '<div class="grid">' + "".join(out) + "</div>"
    intro = pages.STUDIO[L]
    body = (f'<div class="intro"><h1>{e(intro["h1"])}</h1><p>{e(intro["p"])}</p></div>'
            f'<h2>{e(t(L, "apps"))}</h2>{cards("app")}'
            f'<h2>{e(t(L, "games"))}</h2>{cards("game")}'
            f'<h2>{e(intro["about_h"])}</h2><div class="card"><p>{e(intro["about"])}</p>'
            f'<p class="small muted" style="margin:0">{e(t(L, "write"))} <a href="mailto:{EMAIL}">{EMAIL}</a></p></div>')
    alts = [("en", "/"), ("uk", "/uk/")]
    ld = {"@context": "https://schema.org", "@type": "Person", "name": OWNER, "url": BASE + "/",
          "email": EMAIL, "jobTitle": "Independent iOS developer",
          "makesOffer": [{"@type": "Offer", "itemOffered": {"@type": "MobileApplication", "name": a["name"]["en"],
                          "url": BASE + app_url(a, "en"), "operatingSystem": "iOS"}} for a in APPS if a["status"] == "live"]}
    url = home_url(L)
    written.append((url, L))
    return write(url.lstrip("/") + "index.html", page(
        title=intro["title"], desc=intro["p"], lang=L, canonical=url, body=body, alternates=alts, ld=ld,
        lang_links=alts))

def landing(slug, lang):
    a = BY_SLUG[slug]
    c = pages.APP_PAGES[slug][lang]
    L = lang
    meta = c["meta"]
    body = (f'<div class="hero"><img class="icon" src="/assets/apps/{slug}/icon.png" alt="" width="112" height="112">'
            f'<div><h1>{e(a["name"].get(L, a["name"]["en"]))}</h1><p class="sub">{e(a["tag"].get(L, a["tag"]["en"]))}</p>'
            f'<p class="meta">{e(meta)}</p>{store_button(a, L)}</div></div>')
    if c.get("banner"):
        body += f'<div class="banner"><img src="/assets/apps/{slug}/hero.jpg" alt="{e(c["banner"])}" loading="lazy"></div>'
    body += f'<p style="font-size:18px;margin-top:22px">{e(c["lead"])}</p>'
    shots = c.get("shots")
    if shots:
        body += '<div class="shots">' + "".join(
            f'<img src="/assets/apps/{slug}/{shots}-{i}.jpg" alt="{e(alt)}" width="210" loading="lazy">'
            for i, alt in enumerate(c["shot_alts"], 1)) + "</div>"
    for h, items in c["sections"]:
        body += f'<h2>{e(h)}</h2><ul>' + "".join(f"<li>{e(x)}</li>" for x in items) + "</ul>"
    if c.get("note"):
        body += f'<div class="card"><p style="margin:0">{e(c["note"])}</p></div>'
    body += (f'<div class="links"><a href="{a["privacy"]}">{e(t(L, "privacy"))}</a>'
             f'<a href="{a["support"]}">{e(t(L, "support"))}</a>'
             + (f'<a href="{appstore_url(a)}">App Store</a>' if a["status"] == "live" else "") + "</div>")
    url = app_url(a, L)
    alts = [(x, app_url(a, x)) for x in a["langs"] if x in pages.APP_PAGES[slug]]
    written.append((url, L))
    return write(url.lstrip("/") + "index.html", page(
        title=c["title"], desc=c["desc"], lang=L, canonical=url, body=body, app=a, alternates=alts,
        ld=app_ld(a, L, c["desc"], url), lang_links=alts))

def main():
    out = [studio_home("en"), studio_home("uk")]
    for slug, by_lang in pages.APP_PAGES.items():
        for lang in by_lang:
            out.append(landing(slug, lang))
    for rel in out:
        print("wrote", rel)
    # per-app generators
    for script in ("blinkwords/build.py", "blinkwords/build_guides.py", "pdr/build.py", "motorproof/build.py"):
        r = subprocess.run([sys.executable, os.path.join(ROOT, script)], cwd=ROOT, capture_output=True, text=True)
        if r.returncode:
            print(r.stdout, r.stderr)
            raise SystemExit(f"{script} failed")
        print(f"ran {script}: {len(r.stdout.splitlines())} lines")
    import site_files
    site_files.build(written)

if __name__ == "__main__":
    main()
