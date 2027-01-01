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

ICONS = {
    "phone": '<rect x="6" y="2" width="12" height="20" rx="3"/><path d="M10 18h4"/>',
    "eye": '<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
    "repeat": '<path d="M4 12a8 8 0 1 0 3-6.2"/><path d="M4 4v4h4"/>',
    "mac": '<rect x="2" y="4" width="20" height="13" rx="2"/><path d="M8 21h8M12 17v4"/>',
}

def studio_home(lang):
    L = lang
    h = pages.HOME[L]
    bw = BY_SLUG["blinkwords"]
    mac = MAC_LIVE
    stats = "".join(f"<div><b>{e(n)}</b><span>{e(w)}</span></div>" for n, w in h["stats"])
    if mac:
        art = (f'<img class="mac" src="/assets/apps/blinkwords/mac-window.webp" alt="{e(h["mac_alt"])}" width="450" height="745">'
               f'<img class="bar" src="/assets/apps/blinkwords/mac-menubar{"-uk" if L == "uk" else ""}.webp" alt="{e(h["bar_alt"])}" width="378" height="263">')
    else:
        art = f'<img class="phone" src="/assets/apps/blinkwords/{L}-hero.webp" alt="{e(h["img_alt"])}" width="300" height="456">'
    hero = (f'<section class="split"><div><p class="badge">{e(h["badge_mac" if mac else "badge"])}</p>'
            f'<h1>{e(h["h1_mac" if mac else "h1"])}</h1><p class="lead">{e(h["lead_mac" if mac else "lead"])}</p>'
            f'<div class="ctas"><a class="btn" href="{appstore_url(bw)}">{APPLE_SVG}{e(t(L, "appstore"))}</a>'
            f'<a class="btn ghost" href="{app_url(bw, L)}">{e(h["more"])}</a></div>'
            f'<div class="stats">{stats}</div></div><div class="art">{art}</div></section>')
    feats = list(h["feats"]) + ([h["feat_mac"]] if mac else [])
    hero += '<div class="feats">' + "".join(
        f'<div class="feat"><svg viewBox="0 0 24 24" aria-hidden="true">{ICONS[i]}</svg><h3>{e(a)}</h3><p>{e(b)}</p></div>'
        for i, a, b in feats) + "</div>"
    cards = []
    for a in APPS:
        if a["slug"] == "blinkwords" or a["status"] == "hidden":
            continue
        pill = f'<span class="pill">{e(t(L, "soon_short"))}</span>' if a["status"] == "soon" else ""
        cards.append(f'<a class="app" href="{app_url(a, L)}"><img src="/assets/apps/{a["slug"]}/icon.png" alt="" width="60" height="60" loading="lazy">'
                     f'<div><b>{e(a["name"].get(L, a["name"]["en"]))}</b><span>{e(a["tag"].get(L, a["tag"]["en"]))}</span>{pill}</div></a>')
    faq = list(h["faq"])
    if mac:
        faq.insert(2, h["faq_mac"])
    intro = pages.STUDIO[L]
    body = (hero + f'<h2>{e(h["also"])}</h2><div class="grid">{"".join(cards)}</div>'
            f'<h2>{e(h["faq_h"])}</h2><div class="faq">'
            + "".join(f"<details{' open' if i == 0 else ''}><summary>{e(q)}</summary><p>{e(a)}</p></details>" for i, (q, a) in enumerate(faq))
            + f'</div><h2>{e(intro["about_h"])}</h2><div class="card" style="max-width:820px"><p>{e(intro["about"])}</p>'
            f'<p class="small muted" style="margin:0">{e(t(L, "write"))} <a href="mailto:{EMAIL}">{EMAIL}</a></p></div>')
    alts = [("en", "/"), ("uk", "/uk/")]
    person = {"@type": "Person", "@id": BASE + "/#artur", "name": OWNER, "url": BASE + "/",
              "email": EMAIL, "jobTitle": "Independent iOS developer",
              "makesOffer": [{"@type": "Offer", "itemOffered": {"@type": "MobileApplication", "name": a["name"]["en"],
                              "url": BASE + app_url(a, "en"), "operatingSystem": "iOS"}} for a in APPS if a["status"] == "live"]}
    faqld = {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}
    site = {"@type": "WebSite", "@id": BASE + "/#site", "url": BASE + "/", "name": OWNER, "inLanguage": L, "publisher": {"@id": BASE + "/#artur"}}
    ld = {"@context": "https://schema.org", "@graph": [site, person, faqld]}
    url = home_url(L)
    written.append((url, L))
    return write(url.lstrip("/") + "index.html", page(
        title=intro["title"], desc=h["lead_mac" if mac else "lead"], lang=L, canonical=url, body=body, alternates=alts, ld=ld,
        lang_links=alts, wide=True, og_image=f"/assets/apps/blinkwords/{L}-1.jpg"))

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
    if c.get("faq"):
        body += f'<h2>{e(c["faq_h"])}</h2>' + "".join(f"<h3>{e(q)}</h3><p>{e(x)}</p>" for q, x in c["faq"])
    if c.get("guides"):
        body += f'<h2>{e(c["guides_h"])}</h2><ul>' + "".join(f'<li><a href="{u}">{e(x)}</a></li>' for u, x in c["guides"]) + "</ul>"
    if c.get("note"):
        body += f'<div class="card"><p style="margin:0">{e(c["note"])}</p></div>'
    body += (f'<div class="links"><a href="{a["privacy"]}">{e(t(L, "privacy"))}</a>'
             f'<a href="{a["support"]}">{e(t(L, "support"))}</a>'
             + (f'<a href="{appstore_url(a)}">App Store</a>' if a["status"] == "live" else "") + "</div>")
    url = app_url(a, L)
    alts = [(x, app_url(a, x)) for x in a["langs"] if x in pages.APP_PAGES[slug]]
    written.append((url, L))
    ld = app_ld(a, L, c["desc"], url)
    if c.get("faq"):
        ld = [ld, {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
              {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": x}} for q, x in c["faq"]]}]
    return write(url.lstrip("/") + "index.html", page(
        title=c["title"], desc=c["desc"], lang=L, canonical=url, body=body, app=a, alternates=alts,
        ld=ld, lang_links=alts))

def main():
    out = [studio_home("en"), studio_home("uk")]
    for slug, by_lang in pages.APP_PAGES.items():
        for lang in by_lang:
            out.append(landing(slug, lang))
    for rel in out:
        print("wrote", rel)
    # per-app generators
    for script in ("blinkwords/build.py", "blinkwords/build_guides.py", "blinkwords/build_wordlists.py", "pdr/build.py", "pdr/build_guides.py", "pdr/build_tests.py", "motorproof/build.py", "chinchon/build.py", "chinchon/build_guides.py"):
        r = subprocess.run([sys.executable, os.path.join(ROOT, script)], cwd=ROOT, capture_output=True, text=True)
        if r.returncode:
            print(r.stdout, r.stderr)
            raise SystemExit(f"{script} failed")
        print(f"ran {script}: {len(r.stdout.splitlines())} lines")
    import site_files
    site_files.build(written)

if __name__ == "__main__":
    main()
