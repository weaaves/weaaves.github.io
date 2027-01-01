# Shared design and page shell for lisetskyi.com (all apps).
# Used by studio/build.py and by the per-app generators (blinkwords/, pdr/, motorproof/).
import html, json, os

BASE = "https://lisetskyi.com"
# Bing Webmaster Tools verification for the site root (do not remove)
VERIFY = '<meta name="msvalidate.01" content="0533B8584046E1943962180743E3EFC0">'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EMAIL = "lumisupport52@gmail.com"
OWNER = "Artur Lisetskyi"
YEAR = "2027"
# Blink Words for Mac: set True once the Mac version is live in the App Store
MAC_LIVE = True
e = html.escape

# ---------------------------------------------------------------- apps registry
# status: "live" (in the App Store), "soon" (submitted / in review), "hidden" (pages only, not listed)
APPS = [
    {"slug": "blinkwords", "kind": "app", "status": "live", "appstore": "6844718974", "accent": "#6d4aff", "accent_dark": "#a996ff",
     "name": {"en": "Blink Words", "uk": "Blink Words"},
     "tag": {"en": "Learn words from your Lock Screen", "uk": "Слова на екрані блокування"},
     "langs": ["en", "uk", "de", "es", "fr", "pl", "it", "pt"],
     "privacy": "/blinkwords/privacy/", "support": "/blinkwords/support/"},
    {"slug": "pdr", "kind": "app", "status": "live", "appstore": "6851882053", "accent": "#1f56a8", "accent_dark": "#8db8f5",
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
    {"slug": "chinchon", "kind": "game", "status": "live", "appstore": "6852856260", "accent": "#1e7a4c", "accent_dark": "#6fd39b",
     "name": {"en": "Chinchón", "uk": "Chinchón", "es": "Chinchón"},
     "tag": {"en": "The Spanish card game", "uk": "Карткова гра з іспанською колодою", "es": "El juego de cartas con baraja española"},
     "langs": ["es", "en"], "privacy": "/chinchon/privacy/", "support": "/chinchon/support/"},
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
# Spanish UI strings for pages of Spanish-first apps (no Spanish studio home, so not in T).
T_ES = {"home": "Inicio", "apps": "Apps", "games": "Juegos", "privacy": "Privacidad", "support": "Soporte",
        "appstore": "Descargar en el App Store", "soon": "Muy pronto en el App Store", "soon_short": "Muy pronto",
        "website": "Detalles", "contact": "Contacto", "made": "Apps y juegos para iPhone, hechos por un desarrollador independiente.",
        "write": "Dudas, ideas o errores: escribe a", "all_apps": "Todas las apps",
        "iphone": "iPhone", "free": "Gratis", "lang_n": "idiomas", "lang_1": "idioma"}

def t(lang, key):
    if lang == "es":
        return T_ES.get(key, T["en"][key])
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
@font-face{font-family:Onest;font-style:normal;font-display:swap;font-weight:100 900;src:url(/assets/fonts/onest-cyrillic-wght-normal.woff2) format("woff2");unicode-range:U+0301,U+0400-045F,U+0490-0491,U+04B0-04B1,U+2116}
@font-face{font-family:Onest;font-style:normal;font-display:swap;font-weight:100 900;src:url(/assets/fonts/onest-latin-ext-wght-normal.woff2) format("woff2");unicode-range:U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF}
@font-face{font-family:Onest;font-style:normal;font-display:swap;font-weight:100 900;src:url(/assets/fonts/onest-latin-wght-normal.woff2) format("woff2");unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
:root{color-scheme:dark;--bg:#0d0b1f;--fg:#ecebf5;--hi:#fff;--muted:#a9a5c4;--card:rgba(255,255,255,.05);--card-solid:#17142c;--line:rgba(255,255,255,.1);--accent:#a996ff;--accent-fg:#0d0b1f;--radius:22px}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%;background:var(--bg)}
body{margin:0;font:16px/1.65 Onest,-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;color:var(--fg);background:radial-gradient(900px 620px at 88% -8%,rgba(109,74,255,.42),transparent 70%),radial-gradient(760px 520px at -12% 34%,rgba(62,123,250,.2),transparent 70%),var(--bg);background-repeat:no-repeat;min-height:100vh}
a{color:var(--accent)}a:hover{color:var(--hi)}img{max-width:100%;display:block;height:auto}
.wrap{max-width:880px;margin:0 auto;padding:0 22px}.wide{max-width:1180px}
.top{border-bottom:1px solid var(--line);background:rgba(13,11,31,.72);position:sticky;top:0;backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);z-index:5}
.top .wrap{max-width:1180px;display:flex;align-items:center;justify-content:space-between;gap:12px;min-height:62px;flex-wrap:wrap}
.studio{display:flex;align-items:center;gap:10px;font-weight:700;letter-spacing:-.01em;color:var(--hi);text-decoration:none;font-size:18px}
.studio:before{content:"";width:26px;height:26px;border-radius:8px;background:linear-gradient(135deg,#8b6bff,#3e7bfa);flex:none}
.crumb{color:var(--muted);text-decoration:none;font-size:15px}.crumb:before{content:"/";margin:0 10px;color:rgba(255,255,255,.25)}
.top .left{display:flex;align-items:center;flex-wrap:wrap}
.langs{display:flex;flex-wrap:wrap;gap:4px}
.langs a,.langs button{font:inherit;font-size:13px;border:1px solid var(--line);background:transparent;color:var(--muted);border-radius:999px;padding:3px 11px;text-decoration:none;cursor:pointer}
.langs a:hover,.langs button:hover{color:var(--hi)}
.langs a[aria-current],.langs button[aria-pressed=true]{border-color:var(--accent);color:var(--hi);background:rgba(169,150,255,.16);font-weight:600}
main.wrap{padding-top:36px;padding-bottom:72px}
h1,h2,h3{color:var(--hi)}
h1{font-size:44px;line-height:1.08;letter-spacing:-.03em;margin:0 0 8px;font-weight:700}
h2{font-size:26px;line-height:1.2;letter-spacing:-.02em;margin:48px 0 14px;font-weight:700}h3{font-size:17px;margin:22px 0 6px;font-weight:600}
p{margin:0 0 12px}.muted{color:var(--muted)}.small{font-size:14px}
ul,ol{padding-left:22px}li{margin:6px 0}li::marker{color:var(--accent)}
.card{background:var(--card);border:1px solid var(--line);border-radius:var(--radius);padding:22px 24px;margin:16px 0}
.btn{display:inline-flex;align-items:center;gap:9px;background:var(--hi);color:var(--bg);text-decoration:none;font-weight:600;padding:13px 22px;border-radius:14px;font-size:15px}
.btn:hover{color:var(--bg);background:#e6e1ff}
.btn.ghost{background:rgba(255,255,255,.07);color:var(--hi);border:1px solid rgba(255,255,255,.16)}.btn.ghost:hover{background:rgba(255,255,255,.12);color:var(--hi)}
.btn svg{width:18px;height:18px;fill:currentColor}
.pill{display:inline-block;font-size:12px;font-weight:600;padding:3px 10px;border-radius:999px;background:rgba(169,150,255,.18);color:var(--hi);border:1px solid rgba(169,150,255,.3)}
.badge{display:inline-block;font-size:13px;font-weight:600;color:var(--hi);background:rgba(139,107,255,.22);border:1px solid rgba(185,168,255,.35);border-radius:999px;padding:5px 12px;margin-bottom:18px}
/* studio home */
.intro{padding:20px 0 6px}.intro h1{font-size:52px}.intro p{font-size:19px;color:var(--muted);max-width:620px}
.split{display:flex;flex-wrap:wrap;gap:44px;align-items:center;padding:24px 0 8px}
.split>div{flex:1 1 440px;min-width:0}
.split h1{font-size:60px;line-height:1.02}
.lead{font-size:19px;line-height:1.6;color:var(--muted);max-width:540px;margin-top:18px}
.ctas{display:flex;gap:12px;flex-wrap:wrap;margin-top:28px}
.stats{display:flex;gap:34px;flex-wrap:wrap;margin-top:36px}
.stats b{display:block;font-size:32px;line-height:1.1;color:var(--hi);letter-spacing:-.02em}.stats span{font-size:13px;color:var(--muted)}
.art{position:relative;display:flex;justify-content:center;align-items:center;min-height:460px}
.art .phone{width:300px;border-radius:40px;box-shadow:0 30px 70px rgba(0,0,0,.55)}
.art .mac{width:min(100%,400px)}
.art .bar{position:absolute;left:0;bottom:6px;width:min(62%,300px);border-radius:18px;box-shadow:0 24px 60px rgba(0,0,0,.5)}
.feats{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:14px;margin-top:40px}
.feat{background:var(--card);border:1px solid var(--line);border-radius:var(--radius);padding:24px}
.feat svg{width:28px;height:28px;stroke:var(--accent);fill:none;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.feat h3{margin:12px 0 6px}.feat p{margin:0;color:var(--muted);font-size:15px;line-height:1.55}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:14px}
.app{display:flex;gap:14px;align-items:flex-start;background:var(--card);border:1px solid var(--line);border-radius:var(--radius);padding:18px;text-decoration:none;color:var(--fg);transition:transform .15s,border-color .15s,background .15s}
.app:hover{transform:translateY(-2px);border-color:rgba(185,168,255,.45);background:rgba(255,255,255,.08);color:var(--fg)}
.app img{width:60px;height:60px;border-radius:14px;flex:none}
.app b{display:block;font-size:16px;line-height:1.3;color:var(--hi)}.app span{display:block;color:var(--muted);font-size:14px;line-height:1.45;margin-top:3px}
.app span.pill{display:inline-block;margin-top:8px;color:var(--hi);font-size:12px}
.faq{border-top:1px solid var(--line);max-width:820px}
.faq details{border-bottom:1px solid var(--line);padding:4px 0}
.faq summary{cursor:pointer;list-style:none;font-weight:600;color:var(--hi);padding:14px 30px 14px 0;position:relative;font-size:17px}
.faq summary::-webkit-details-marker{display:none}
.faq summary:after{content:"+";position:absolute;right:4px;top:10px;font-size:22px;color:var(--accent);font-weight:400}
.faq details[open] summary:after{content:"–"}
.faq details p{color:var(--muted);margin:0 0 14px;line-height:1.6}
/* app page */
.hero{display:flex;gap:22px;align-items:center;flex-wrap:wrap;margin-bottom:8px}
.hero img.icon{width:112px;height:112px;border-radius:25px;box-shadow:0 10px 30px rgba(0,0,0,.45)}
.hero .meta{color:var(--muted);font-size:14px;margin:6px 0 16px}
.sub{font-size:19px;color:var(--muted);margin:0}
.banner{border-radius:var(--radius);overflow:hidden;margin:24px 0 4px;border:1px solid var(--line)}
.shots{display:flex;gap:14px;overflow-x:auto;padding:6px 2px 16px;scroll-snap-type:x mandatory;margin:22px -2px 0}
.shots img{width:210px;flex:none;border-radius:20px;border:1px solid var(--line);scroll-snap-align:start}
.links{display:flex;gap:18px;flex-wrap:wrap;margin-top:32px;font-size:15px}
.tbl{overflow-x:auto}table{border-collapse:collapse;width:100%;font-size:15px;margin:12px 0}th,td{border:1px solid var(--line);padding:8px 10px;text-align:left;vertical-align:top}th{background:var(--card-solid);color:var(--hi)}
section[lang]{display:none}section[lang].on{display:block}
footer.foot{border-top:1px solid var(--line);color:var(--muted);font-size:14px;padding:30px 0 44px}
footer.foot .wrap{max-width:1180px}
footer.foot .cols{display:flex;gap:40px;flex-wrap:wrap;justify-content:space-between}
footer.foot a{color:var(--muted);text-decoration:none}footer.foot a:hover{color:var(--hi)}
footer.foot ul{list-style:none;padding:0;margin:6px 0 0}footer.foot li{margin:3px 0}
footer.foot .h{color:var(--hi);font-weight:600}
@media(max-width:640px){h1{font-size:32px}.intro h1,.split h1{font-size:38px}h2{font-size:22px}.hero img.icon{width:88px;height:88px;border-radius:20px}.shots img{width:170px}.art{min-height:0}.art .phone{width:230px}.stats{gap:22px}.stats b{font-size:26px}}
@media(prefers-reduced-motion:reduce){.app{transition:none}.app:hover{transform:none}}
"""

APPLE_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M16.37 12.6c-.02-2.2 1.8-3.26 1.88-3.31-1.03-1.5-2.62-1.7-3.18-1.73-1.35-.14-2.64.8-3.33.8-.69 0-1.74-.78-2.87-.76-1.47.02-2.83.86-3.59 2.18-1.53 2.66-.39 6.6 1.1 8.75.73 1.06 1.6 2.24 2.73 2.2 1.1-.04 1.51-.71 2.84-.71 1.32 0 1.7.71 2.86.69 1.18-.02 1.93-1.07 2.65-2.13.84-1.22 1.18-2.41 1.2-2.47-.03-.01-2.3-.88-2.32-3.5zM14.2 6.13c.6-.73 1.01-1.75.9-2.76-.87.04-1.92.58-2.54 1.31-.56.65-1.05 1.69-.92 2.68.97.08 1.96-.49 2.56-1.23z"/></svg>'

def accent_style(app):
    if not app:
        return ""
    return f'<style>:root{{--accent:{app["accent_dark"]}}}</style>'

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
    if L == "uk":   # free tools, linked from every Ukrainian page
        extra = [("/pdr/testy/", "Тести ПДР онлайн"), ("/pdr/dorozhni-znaky/", "Дорожні знаки"), ("/blinkwords/uk/anhliiski-slova-a1/", "Англійські слова A1"), ("/blinkwords/uk/anhliiski-slova-a2/", "Англійські слова A2")]
        tools = '<div><div class="h">Безкоштовно онлайн</div><ul>' + "".join(f'<li><a href="{h}">{x}</a></li>' for h, x in extra) + "</ul></div>"
    else:
        tools = ""
    return (f'<footer class="foot"><div class="wrap"><div class="cols">'
            f'<div><div class="h">{OWNER}</div><p class="small" style="max-width:300px;margin-top:6px">{e(t(L, "made"))}</p>'
            f'<p class="small">{e(t(L, "contact"))}: <a href="mailto:{EMAIL}">{EMAIL}</a></p></div>'
            f'<div><div class="h">{e(t(L, "all_apps"))}</div><ul>{"".join(items)}</ul></div>{tools}'
            f'</div><p class="small" style="margin-top:20px">© {YEAR} {OWNER}</p></div></footer>')

def banner(app):
    """Safari on iPhone shows a native "Open / Get" bar for the app on its pages."""
    return f'<meta name="apple-itunes-app" content="app-id={app["appstore"]}">' if app and app["status"] == "live" else ""

def head(title, desc, lang, canonical, alternates=None, ld=None, app=None, extra_css="", og_image=None):
    alt = ""
    if alternates:
        alt = "".join(f'<link rel="alternate" hreflang="{c}" href="{BASE}{h}">' for c, h in alternates)
        # x-default must be the same page in every language version of a group (English when it exists)
        xd = next((h for c, h in alternates if c == "en"), alternates[0][1])
        alt += f'<link rel="alternate" hreflang="x-default" href="{BASE}{xd}">'
    ldj = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>' if ld else ""
    img = og_image or (f"/assets/apps/{app['slug']}/icon.png" if app else "/assets/apps/blinkwords/icon.png")
    return f"""<!DOCTYPE html>
<html lang="{lang}"><head><meta charset="utf-8">{VERIFY if canonical == "/" else ""}<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">
<link rel="canonical" href="{BASE}{canonical}">{alt}
<link rel="icon" href="{img}"><meta name="theme-color" content="#0d0b1f">{banner(app)}
<link rel="preload" href="/assets/fonts/onest-{"cyrillic" if lang in ("uk",) else "latin"}-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<meta property="og:type" content="website"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{BASE}{canonical}"><meta property="og:image" content="{BASE}{img}">{ldj}
<style>{CSS}{extra_css}</style>{accent_style(app)}</head>"""

def page(*, title, desc, lang, canonical, body, app=None, alternates=None, ld=None, lang_links=None,
         lang_buttons=None, extra_css="", script="", og_image=None, wide=False):
    return (head(title, desc, lang, canonical, alternates, ld, app, extra_css, og_image)
            + "<body>" + topbar(lang, app, lang_links, lang_buttons)
            + f'<main class="wrap{" wide" if wide else ""}">{body}</main>' + footer(lang)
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
    if app["slug"] == "blinkwords" and MAC_LIVE:
        ld["operatingSystem"] = "iOS 17+, macOS 15+"
    return ld
