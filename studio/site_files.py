# Shared root files for lisetskyi.com: sitemap.xml, robots.txt, llms.txt.
# The sitemap is collected from the canonical link of every generated page, so new pages are picked up automatically.
import datetime, os, re, subprocess
from core import APPS, BASE, EMAIL, OWNER, ROOT, appstore_url, app_url

SKIP_DIRS = {".git", "studio", "assets", "__pycache__", "motorproof"}  # motorproof: not released yet

def canonical_urls():
    urls = []
    for d, dirs, files in os.walk(ROOT):
        dirs[:] = sorted(x for x in dirs if x not in SKIP_DIRS)
        if "index.html" in files:
            m = re.search(r'<link rel="canonical" href="([^"]+)"', open(os.path.join(d, "index.html"), encoding="utf-8").read())
            if m and m.group(1).startswith(BASE):
                urls.append(m.group(1))
    return sorted(set(urls), key=lambda u: (u.count("/"), u))

def build(_written=None):
    today = datetime.date.today().isoformat()
    # lastmod: today for pages changed since the last commit, otherwise the date of the last commit that touched them
    git = lambda *a: subprocess.run(["git", "-C", ROOT, *a], capture_output=True, text=True).stdout
    dirty = {l[3:].strip('"') for l in git("status", "--porcelain", "-uall").splitlines()}
    def lastmod(u):
        f = u[len(BASE) + 1:] + "index.html"
        return today if f in dirty else (git("log", "-1", "--format=%cs", "--", f).strip() or today)
    urls = canonical_urls()
    sm = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + "".join(f"  <url><loc>{u}</loc><lastmod>{lastmod(u)}</lastmod></url>\n" for u in urls) + "</urlset>\n")
    open(os.path.join(ROOT, "sitemap.xml"), "w").write(sm)
    open(os.path.join(ROOT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")

    lines = [f"# {OWNER} — apps and games for iPhone", "",
             f"> {OWNER} is an independent iOS developer. This site ({BASE}) has a page, privacy policy and support page for each app.",
             "", f"- Contact: {EMAIL}", ""]
    lines.append("## Apps and games")
    for a in APPS:
        if a["status"] == "hidden":
            continue
        status = "" if a["status"] == "live" else " (coming soon to the App Store)"
        store = f" App Store: {appstore_url(a)}" if a["status"] == "live" else ""
        lines.append(f"- [{a['name']['en']}]({BASE}{app_url(a, 'en')}): {a['tag']['en']}{status}.{store}")
    lines += ["", "## Тести ПДР in detail", "",
      "Unofficial iPhone app (iOS 17+) in Ukrainian for the Ukrainian driving theory exam: licence categories A1, A, B1, B, C1, C, D1, D. 2,235 questions from the open base of the MIA service center (order No. 225 of 29 Oct 2025), explanations, practice exam (20 questions, 20 minutes, up to 2 mistakes), tickets, full traffic rules, 184 road signs, interactive traffic controller. Lock Screen and Home Screen widgets can be answered without opening the app.",
      "Free: 8 topics, 5 tickets, one practice exam a day, rules, signs and widgets. One-time purchase unlocks everything for all categories. No ads, no account, no data collected, works offline.", "",
      f"- [Тести ПДР онлайн: пробний іспит і тести за темами, безкоштовно]({BASE}/pdr/testy/)",
      f"- [Категорія A]({BASE}/pdr/testy/katehoriia-a/), [B]({BASE}/pdr/testy/katehoriia-b/), [C]({BASE}/pdr/testy/katehoriia-c/), [D]({BASE}/pdr/testy/katehoriia-d/)",
      f"- [Дорожні знаки України: 184 знаки з поясненнями]({BASE}/pdr/dorozhni-znaky/)",
      f"- [Дорожня розмітка]({BASE}/pdr/dorozhnia-rozmitka/)",
      f"- [Як вибрати застосунок для підготовки до іспиту з ПДР]({BASE}/pdr/yak-obraty-zastosunok-pdr/)",
      f"- [Теоретичний іспит з ПДР у 2027 році]({BASE}/pdr/teoretychnyi-ispyt-2027/)",
      f"- [Сигнали регулювальника]({BASE}/pdr/syhnaly-rehuliuvalnyka/)",
      f"- [Як вчити ПДР на екрані блокування iPhone]({BASE}/pdr/vchyty-pdr-na-ekrani-blokuvannia/)"]
    lines += ["", open(os.path.join(ROOT, "chinchon", "llms.txt"), encoding="utf-8").read().strip(), ""]
    bw = open(os.path.join(ROOT, "blinkwords", "llms.txt"), encoding="utf-8").read().strip()
    bw = re.sub(r"^# Blink Words", "## Blink Words in detail", bw, flags=re.M)
    bw = re.sub(r"^## ", "### ", bw, flags=re.M).replace("### Blink Words in detail", "## Blink Words in detail")
    lines.append(bw)
    open(os.path.join(ROOT, "llms.txt"), "w").write("\n".join(lines) + "\n")
    print(f"sitemap.xml: {len(urls)} urls; robots.txt; llms.txt")
