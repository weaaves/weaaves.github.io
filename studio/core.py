# Shared design and page shell for lisetskyi.com (all apps).
# Used by studio/build.py and by the per-app generators (blinkwords/, pdr/, motorproof/).
import html, json, os

BASE = "https://lisetskyi.com"
# Bing Webmaster Tools verification for the site root (do not remove)
VERIFY = '<meta name="msvalidate.01" content="0533B8584046E1943962180743E3EFC0">'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EMAIL = "lumisupport52@gmail.com"
OWNER = "Artur Lisetskyi"
YEAR = "2026"
e = html.escape

# ---------------------------------------------------------------- apps registry
# status: "live" (in the App Store), "soon" (submitted / in review), "hidden" (pages only, not listed)
APPS = [
    {"slug": "blinkwords", "kind": "app", "status": "live", "appstore": "6844718974", "accent": "#6d4aff", "accent_dark": "#a996ff",
     "name": {"en": "Blink Words", "uk": "Blink Words"},
     "tag": {"en": "Learn words from your Lock Screen", "uk": "Слова на екрані блокування"},
     "langs": ["en", "uk", "de", "es", "fr", "pl", "it", "pt"],
     "privacy": "/blinkwords/privacy/", "support": "/blinkwords/support/"},
    {"slug": "pdr", "kind": "app", "status": "soon", "appstore": "6851882053", "accent": "#1f56a8", "accent_dark": "#8db8f5",
     "name": {"en": "Тести ПДР", "uk": "Тести ПДР"},
     "tag": {"en": "Ukrainian driving theory tests with widgets", "uk": "Підготовка до теоретичного іспиту з водіння"},
     "langs": ["uk"], "privacy": "/pdr/privacy/", "support": "/pdr/support/"},
    {"slug": "lumi", "kind": "game", "status": "live", "appstore": "6835460816", "accent": "#e8962a", "accent_dark": "#ffc266",
     "name": {"en": "Lumi: Lantern Quest", "uk": "Lumi: Пригода ліхтарика"},
     "tag": {"en": "A platformer about light", "uk": "Платформер про світло"},
     "langs": ["en", "uk"], "privacy": "/lumi-site/privacy/", "support": "/lumi-site/support/"},
    {"slug": "lumi-light", "kind": "game", "status": "live", "appstore": "6836274251", "accent": "#1aa6b7", "accent_dark": "#6fe0ee",
     "name": {"en": "Lumi Light: Laser Puzzle", "uk": "Lumi Light: Laser Puzzle"},
     "tag": {"en": "Bend beams, light crystals", "uk": "Скеровуй промені до кристалів"},
     "langs": ["en", "uk"], "privacy": "/lumi-site/lumi-light/privacy/", "support": "/lumi-site/lumi-light/support/"},
    {"slug": "lumi-garage", "kind": "game", "status": "live", "appstore": "6838491198", "accent": "#e2433b", "accent_dark": "#ff8a82",
     "name": {"en": "Car Match 3: Lumi Garage", "uk": "Машини 3 в ряд: Lumi Garage"},
     "tag": {"en": "Racing puzzle & car tuning", "uk": "Перегони, тюнінг і пазл"},
     "langs": ["en", "uk"], "privacy": "/lumi-site/lumi-garage/privacy/", "support": "/lumi-site/lumi-garage/support/"},
    {"slug": "motorproof", "kind": "app", "status": "hidden", "appstore": None, "accent": "#0e8f65", "accent_dark": "#5fd3a6",
     "name": {"en": "MotorProof", "uk": "MotorProof"},
     "tag": {"en": "Car service log & OBD2", "uk": "Журнал ТО та OBD2"},
     "langs": ["en", "uk", "pl"], "privacy": "/motorproof/privacy/", "support": "/motorproof/support/"},
]
BY_SLUG = {a["slug"]: a for a in APPS}

def appstore_url(app):
    return f"https://apps.apple.com/app/id{app['appstore']}" if app.get("appstore") else None

# ---------------------------------------------------------------- strings
T = {
    "en": {"home": "Home", "apps": "Apps", "games": "Games", "privacy": "Privacy", "support": "Support",
           "appstore": "Download on the App Store", "soon": "Coming soon to the App Store", "soon_short": "Coming soon", "website": "Details",
           "contact": "Contact", "made": "Apps and games for iPhone, made by one independent developer.",
           "write": "Questions, ideas or bug reports: write to", "all_apps": "All apps",
           "iphone": "iPhone", "free": "Free", "lang_n": "languages", "lang_1": "language"},
    "uk": {"home": "Головна", "apps": "Застосунки", "games": "Ігри", "privacy": "Конфіденційність", "support": "Підтримка",
           "appstore": "Завантажити в App Store", "soon": "Незабаром в App Store", "soon_short": "Незабаром", "website": "Детальніше",
           "contact": "Контакт", "made": "Застосунки та ігри для iPhone від незалежного розробника.",
           "write": "Питання, ідеї чи помилки — пишіть на", "all_apps": "Усі застосунки",
           "iphone": "iPhone", "free": "Безкоштовно", "lang_n": "мов", "lang_1": "мова"},
}
def t(lang, key):
    return T.get(lang, T["en"])[key]

LANG_NAMES = {"en": "English", "uk": "Українська", "de": "Deutsch", "es": "Español", "fr": "Français",
              "pl": "Polski", "it": "Italiano", "pt": "Português"}

def app_url(app, lang):
    """Landing page URL of an app in a language (falls back to the app's first language)."""
    if lang not in app["langs"] or lang == app["langs"][0]:
        return f"/{app['slug']}/"
    return f"/{app['slug']}/{lang}/"

def home_url(lang):
    return "/" if lang == "en" else f"/{lang}/" if lang in T else "/"

# ---------------------------------------------------------------- CSS
CSS = """
:root{color-scheme:light dark;--bg:#f7f6f3;--fg:#17161c;--muted:#66636f;--card:#fff;--line:#e6e3dc;--accent:#6d4aff;--accent-fg:#fff;--radius:18px}
@media(prefers-color-scheme:dark){:root{--bg:#111014;--fg:#efedf3;--muted:#a29fad;--card:#1b1a20;--line:#2c2a33}}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;font:16px/1.6 -apple-system,BlinkMacSystemFont,"SF Pro Text","Segoe UI",Roboto,sans-serif;background:var(--bg);color:var(--fg)}
a{color:var(--accent)}img{max-width:100%;display:block}
.wrap{max-width:880px;margin:0 auto;padding:0 20px}
.top{border-bottom:1px solid var(--line);background:color-mix(in srgb,var(--bg) 88%,transparent);position:sticky;top:0;backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);z-index:5}
.top .wrap{display:flex;align-items:center;justify-content:space-between;gap:12px;min-height:56px;flex-wrap:wrap}
.studio{font-weight:700;letter-spacing:-.01em;color:var(--fg);text-decoration:none;font-size:17px}
.crumb{color:var(--muted);text-decoration:none;font-size:15px}.crumb:before{content:"/";margin:0 8px;color:var(--line)}
.top .left{display:flex;align-items:center;flex-wrap:wrap}
.langs{display:flex;flex-wrap:wrap;gap:4px}
.langs a,.langs button{font:inherit;font-size:13px;border:1px solid var(--line);background:var(--card);color:var(--fg);border-radius:999px;padding:2px 10px;text-decoration:none;cursor:pointer}
.langs a[aria-current],.langs button[aria-pressed=true]{border-color:var(--accent);color:var(--accent);font-weight:600}
main.wrap{padding-top:28px;padding-bottom:56px}
h1{font-size:34px;line-height:1.15;letter-spacing:-.02em;margin:0 0 6px}
h2{font-size:21px;letter-spacing:-.01em;margin:36px 0 10px}h3{font-size:16px;margin:20px 0 4px}
p{margin:0 0 12px}.muted{color:var(--muted)}.small{font-size:14px}
ul,ol{padding-left:22px}li{margin:5px 0}
.card{background:var(--card);border:1px solid var(--line);border-radius:var(--radius);padding:18px 20px;margin:16px 0}
.btn{display:inline-flex;align-items:center;gap:8px;background:var(--accent);color:var(--accent-fg);text-decoration:none;font-weight:600;padding:11px 20px;border-radius:14px}
.btn.ghost{background:transparent;color:var(--accent);border:1px solid var(--accent)}
.btn svg{width:18px;height:18px;fill:currentColor}
.pill{display:inline-block;font-size:12px;font-weight:600;padding:2px 9px;border-radius:999px;background:color-mix(in srgb,var(--accent) 14%,transparent);color:var(--accent)}
/* studio home */
.intro{padding:20px 0 6px}.intro h1{font-size:40px}.intro p{font-size:18px;color:var(--muted);max-width:620px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:14px}
.app{display:flex;gap:14px;align-items:flex-start;background:var(--card);border:1px solid var(--line);border-radius:var(--radius);padding:16px;text-decoration:none;color:var(--fg);transition:transform .15s,border-color .15s}
.app:hover{transform:translateY(-2px);border-color:var(--a,var(--accent))}
.app img{width:64px;height:64px;border-radius:15px;flex:none;box-shadow:0 1px 3px rgba(0,0,0,.15)}
.app b{display:block;font-size:16px;line-height:1.3}.app span{display:block;color:var(--muted);font-size:14px;line-height:1.4;margin-top:2px}
.app .pill{margin-top:8px;background:color-mix(in srgb,var(--a) 14%,transparent);color:var(--a)}
/* app page */
.hero{display:flex;gap:20px;align-items:center;flex-wrap:wrap;margin-bottom:8px}
.hero img.icon{width:112px;height:112px;border-radius:25px;box-shadow:0 2px 10px rgba(0,0,0,.18)}
.hero .meta{color:var(--muted);font-size:14px;margin:6px 0 14px}
.sub{font-size:19px;color:var(--muted);margin:0}
.banner{border-radius:var(--radius);overflow:hidden;margin:22px 0 4px;border:1px solid var(--line)}
.shots{display:flex;gap:12px;overflow-x:auto;padding:6px 2px 14px;scroll-snap-type:x mandatory;margin:18px -2px 0}
.shots img{width:210px;flex:none;border-radius:16px;border:1px solid var(--line);scroll-snap-align:start}
.links{display:flex;gap:16px;flex-wrap:wrap;margin-top:28px;font-size:15px}
.tbl{overflow-x:auto}table{border-collapse:collapse;width:100%;font-size:15px;margin:12px 0}th,td{border:1px solid var(--line);padding:7px 9px;text-align:left;vertical-align:top}th{background:var(--card)}
section[lang]{display:none}section[lang].on{display:block}
footer.foot{border-top:1px solid var(--line);color:var(--muted);font-size:14px;padding:26px 0 40px}
footer.foot .cols{display:flex;gap:40px;flex-wrap:wrap;justify-content:space-between}
footer.foot a{color:var(--muted);text-decoration:none}footer.foot a:hover{color:var(--fg)}
footer.foot ul{list-style:none;padding:0;margin:6px 0 0}footer.foot li{margin:3px 0}
footer.foot .h{color:var(--fg);font-weight:600}
@media(max-width:560px){h1{font-size:28px}.intro h1{font-size:32px}.hero img.icon{width:88px;height:88px;border-radius:20px}.shots img{width:170px}}
"""

APPLE_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M16.37 12.6c-.02-2.2 1.8-3.26 1.88-3.31-1.03-1.5-2.62-1.7-3.18-1.73-1.35-.14-2.64.8-3.33.8-.69 0-1.74-.78-2.87-.76-1.47.02-2.83.86-3.59 2.18-1.53 2.66-.39 6.6 1.1 8.75.73 1.06 1.6 2.24 2.73 2.2 1.1-.04 1.51-.71 2.84-.71 1.32 0 1.7.71 2.86.69 1.18-.02 1.93-1.07 2.65-2.13.84-1.22 1.18-2.41 1.2-2.47-.03-.01-2.3-.88-2.32-3.5zM14.2 6.13c.6-.73 1.01-1.75.9-2.76-.87.04-1.92.58-2.54 1.31-.56.65-1.05 1.69-.92 2.68.97.08 1.96-.49 2.56-1.23z"/></svg>'

def accent_style(app):
    if not app:
        return ""
    return (f'<style>:root{{--accent:{app["accent"]}}}'
            f'@media(prefers-color-scheme:dark){{:root{{--accent:{app["accent_dark"]};--accent-fg:#111}}}}</style>')

def topbar(lang, app=None, lang_links=None, lang_buttons=None):
    left = f'<a class="studio" href="{home_url(lang)}">{OWNER}</a>'
    if app:
        left += f'<a class="crumb" href="{app_url(app, lang)}">{e(app["name"].get(lang, app["name"]["en"]))}</a>'
    right = ""
    if lang_links and len(lang_links) > 1:
        right = '<nav class="langs" aria-label="Language">' + "".join(
            f'<a href="{href}" hreflang="{code}"{" aria-current=page" if code == lang else ""}>{LANG_NAMES[code]}</a>'
            for code, href in lang_links) + "</nav>"
    elif lang_buttons:
        right = '<div class="langs">' + lang_buttons + "</div>"
    return f'<header class="top"><div class="wrap"><div class="left">{left}</div>{right}</div></header>'

def footer(lang):
    L = lang if lang in T else "en"
    items = []
    for a in APPS:
        if a["status"] == "hidden":
            continue
        href = app_url(a, L)
        items.append(f'<li><a href="{href}">{e(a["name"].get(L, a["name"]["en"]))}</a></li>')
    return (f'<footer class="foot"><div class="wrap"><div class="cols">'
            f'<div><div class="h">{OWNER}</div><p class="small" style="max-width:300px;margin-top:6px">{e(t(L, "made"))}</p>'
            f'<p class="small">{e(t(L, "contact"))}: <a href="mailto:{EMAIL}">{EMAIL}</a></p></div>'
            f'<div><div class="h">{e(t(L, "all_apps"))}</div><ul>{"".join(items)}</ul></div>'
            f'</div><p class="small" style="margin-top:20px">© {YEAR} {OWNER}</p></div></footer>')

def head(title, desc, lang, canonical, alternates=None, ld=None, app=None, extra_css="", og_image=None):
    alt = ""
    if alternates:
        alt = "".join(f'<link rel="alternate" hreflang="{c}" href="{BASE}{h}">' for c, h in alternates)
        alt += f'<link rel="alternate" hreflang="x-default" href="{BASE}{alternates[0][1]}">'
    ldj = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>' if ld else ""
    img = og_image or (f"/assets/apps/{app['slug']}/icon.png" if app else "/assets/apps/blinkwords/icon.png")
    return f"""<!DOCTYPE html>
<html lang="{lang}"><head><meta charset="utf-8">{VERIFY if canonical == "/" else ""}<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">
<link rel="canonical" href="{BASE}{canonical}">{alt}
<link rel="icon" href="{img}">
<meta property="og:type" content="website"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{BASE}{canonical}"><meta property="og:image" content="{BASE}{img}">{ldj}
<style>{CSS}{extra_css}</style>{accent_style(app)}</head>"""

def page(*, title, desc, lang, canonical, body, app=None, alternates=None, ld=None, lang_links=None,
         lang_buttons=None, extra_css="", script="", og_image=None):
    return (head(title, desc, lang, canonical, alternates, ld, app, extra_css, og_image)
            + "<body>" + topbar(lang, app, lang_links, lang_buttons)
            + f'<main class="wrap">{body}</main>' + footer(lang)
            + (f"<script>{script}</script>" if script else "") + "</body></html>\n")

def write(rel, text):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return rel

def store_button(app, lang):
    url = appstore_url(app)
    if app["status"] == "live" and url:
        return f'<a class="btn" href="{url}">{APPLE_SVG}{e(t(lang, "appstore"))}</a>'
    return f'<span class="pill">{e(t(lang, "soon"))}</span>'

def app_ld(app, lang, desc, url):
    cat = "GameApplication" if app["kind"] == "game" else "EducationalApplication"
    ld = {"@context": "https://schema.org", "@type": "MobileApplication",
          "name": app["name"].get(lang, app["name"]["en"]), "operatingSystem": "iOS",
          "applicationCategory": cat, "description": desc, "url": BASE + url,
          "inLanguage": app["langs"], "author": {"@type": "Person", "name": OWNER, "url": BASE + "/"},
          "image": f"{BASE}/assets/apps/{app['slug']}/icon.png",
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}
    if app.get("appstore") and app["status"] == "live":
        ld["downloadUrl"] = appstore_url(app)
    return ld
