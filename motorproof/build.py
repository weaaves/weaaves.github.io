# Builds motorproof/{index,privacy,support}/index.html (EN/UK/PL on one page, language switch).
# Run: python3 motorproof/build.py
import html, os

ROOT = os.path.dirname(os.path.abspath(__file__))
EMAIL = "lumisupport52@gmail.com"
UPDATED = {"en": "30 November 2026", "uk": "30 листопада 2026 р.", "pl": "30 listopada 2026 r."}
LANGS = [("en", "English"), ("uk", "Українська"), ("pl", "Polski")]

CSS = """
:root{color-scheme:light dark;--bg:#f6f7f9;--fg:#15202b;--muted:#5b6673;--card:#fff;--line:#e3e6ea;--accent:#1d4ed8}
@media(prefers-color-scheme:dark){:root{--bg:#0f141a;--fg:#e8ecf0;--muted:#9aa5b1;--card:#171e26;--line:#26303b;--accent:#7aa2ff}}
*{box-sizing:border-box}body{margin:0;font:16px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;background:var(--bg);color:var(--fg)}
main{max-width:760px;margin:0 auto;padding:24px 20px 64px}
header{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;margin-bottom:8px}
.brand{font-weight:700;font-size:20px;color:var(--fg);text-decoration:none}
.langs button{border:1px solid var(--line);background:var(--card);color:var(--fg);border-radius:8px;padding:4px 10px;margin-left:4px;cursor:pointer;font-size:14px}
.langs button[aria-pressed=true]{border-color:var(--accent);color:var(--accent);font-weight:600}
nav a{color:var(--accent);margin-right:16px;text-decoration:none;font-size:15px}
h1{font-size:28px;line-height:1.25;margin:28px 0 4px}h2{font-size:19px;margin:28px 0 6px}
.muted{color:var(--muted);font-size:14px}a{color:var(--accent)}
.card{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:16px 18px;margin:16px 0}
ul{padding-left:22px}li{margin:4px 0}
section[lang]{display:none}section[lang].on{display:block}
footer{margin-top:40px;color:var(--muted);font-size:13px}
"""

JS = """
(function(){var ls=['en','uk','pl'];function pick(){try{var s=localStorage.getItem('mp-lang');if(ls.indexOf(s)>=0)return s}catch(e){}
var h=(location.hash||'').slice(1);if(ls.indexOf(h)>=0)return h;var n=(navigator.languages||[navigator.language||'en']);
for(var i=0;i<n.length;i++){var c=(n[i]||'').slice(0,2).toLowerCase();if(c==='ru'||c==='be')c='uk';if(ls.indexOf(c)>=0)return c}return 'en'}
function set(l){document.querySelectorAll('section[lang]').forEach(function(s){s.classList.toggle('on',s.lang===l)});
document.querySelectorAll('.langs button').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.l===l)});
document.documentElement.lang=l;var t=document.querySelector('section[lang="'+l+'"]');if(t&&t.dataset.title)document.title=t.dataset.title;
try{localStorage.setItem('mp-lang',l)}catch(e){}}
document.querySelectorAll('.langs button').forEach(function(b){b.addEventListener('click',function(){set(b.dataset.l)})});set(pick())})();
"""

NAV = {
 "en": ("Home", "Privacy", "Support"),
 "uk": ("Головна", "Конфіденційність", "Підтримка"),
 "pl": ("Strona główna", "Prywatność", "Wsparcie"),
}
FOOT = {
 "en": "Hyundai and Kia are trademarks of their respective owners. MotorProof is an independent app and is not affiliated with or endorsed by Hyundai Motor Company or Kia Corporation.",
 "uk": "Hyundai і Kia — торговельні марки відповідних власників. MotorProof — незалежний застосунок, не пов'язаний із Hyundai Motor Company чи Kia Corporation і не схвалений ними.",
 "pl": "Hyundai i Kia są znakami towarowymi ich właścicieli. MotorProof to niezależna aplikacja, niepowiązana z Hyundai Motor Company ani Kia Corporation i nieautoryzowana przez nie.",
}

def mail():
    return f'<a href="mailto:{EMAIL}">{EMAIL}</a>'

# ---------------- Privacy
PRIVACY = {
"en": ("Privacy Policy", f"""
<p class="muted">Last updated: {UPDATED['en']}</p>
<div class="card"><strong>In short:</strong> MotorProof has no accounts, no ads, no analytics and no tracking. The developer does not run any servers and does not receive your data. Everything you enter stays on your devices and, if you use iCloud, in your private iCloud storage.</div>
<h2>Who we are</h2>
<p>MotorProof is developed by Artur Lisetskyi (“we”). Contact: {mail()}.</p>
<h2>What the app stores</h2>
<ul>
<li>Car details you add or read from the car: make, model, year, VIN, mileage.</li>
<li>Service records, notes and photos of receipts you attach.</li>
<li>Oil consumption test entries and trouble-code scan history.</li>
<li>Your settings (units, reminders).</li>
</ul>
<p>Live sensor readings are shown on screen and are not saved.</p>
<h2>Where it is stored</h2>
<p>On your iPhone or iPad. If iCloud is turned on for MotorProof, Apple syncs the data between your devices through your private iCloud database (CloudKit). That data is handled by Apple under <a href="https://www.apple.com/legal/privacy/">Apple's privacy policy</a>; we cannot access it.</p>
<h2>What we collect</h2>
<p>Nothing. The app contains no analytics, advertising or tracking SDKs and does not send your data to us or to third parties.</p>
<h2>Bluetooth and local network</h2>
<p>The app uses Bluetooth or the local Wi-Fi network only to talk to your OBD-II adapter plugged into your car. It does not scan for or connect to anything else.</p>
<h2>Notifications</h2>
<p>Oil-change reminders are scheduled on your device. No notification data is sent to us.</p>
<h2>Purchases</h2>
<p>The Pro purchase is processed by Apple. We do not receive your payment details; the app only learns whether Pro is unlocked.</p>
<h2>Files you share</h2>
<p>PDF reports and backup files are created on your device. They leave it only when you choose to share or save them, for example with a dealer.</p>
<h2>Deleting your data</h2>
<p>Delete a car or record in the app, or delete the app. To remove synced data from iCloud, open Settings → [your name] → iCloud → Manage Account Storage → MotorProof.</p>
<h2>Children</h2>
<p>The app is not directed at children and does not knowingly collect any personal data.</p>
<h2>Changes</h2>
<p>If this policy changes, we will update this page and the date above.</p>
<h2>Contact</h2>
<p>Questions about privacy: {mail()}.</p>
"""),
"uk": ("Політика конфіденційності", f"""
<p class="muted">Оновлено: {UPDATED['uk']}</p>
<div class="card"><strong>Коротко:</strong> у MotorProof немає облікових записів, реклами, аналітики й відстеження. Розробник не має серверів і не отримує ваших даних. Усе, що ви вводите, лишається на ваших пристроях і, якщо ви користуєтеся iCloud, у вашому приватному сховищі iCloud.</div>
<h2>Хто ми</h2>
<p>MotorProof розробляє Artur Lisetskyi («ми»). Контакт: {mail()}.</p>
<h2>Що зберігає застосунок</h2>
<ul>
<li>Дані авто, які ви додаєте або зчитуєте з машини: марка, модель, рік, VIN, пробіг.</li>
<li>Записи про обслуговування, нотатки й фото чеків, які ви додаєте.</li>
<li>Записи тесту витрати оливи та історію сканувань кодів помилок.</li>
<li>Ваші налаштування (одиниці, нагадування).</li>
</ul>
<p>Живі показання датчиків показуються на екрані й не зберігаються.</p>
<h2>Де це зберігається</h2>
<p>На вашому iPhone чи iPad. Якщо для MotorProof увімкнено iCloud, Apple синхронізує дані між вашими пристроями через вашу приватну базу iCloud (CloudKit). Ці дані обробляє Apple згідно з <a href="https://www.apple.com/legal/privacy/">політикою конфіденційності Apple</a>; ми не маємо до них доступу.</p>
<h2>Що ми збираємо</h2>
<p>Нічого. У застосунку немає аналітики, реклами чи SDK для відстеження, і він не надсилає ваші дані нам чи третім особам.</p>
<h2>Bluetooth і локальна мережа</h2>
<p>Застосунок використовує Bluetooth або локальну мережу Wi-Fi лише для зв'язку з вашим OBD-II адаптером, підключеним до авто. Він не шукає інших пристроїв і не підключається до них.</p>
<h2>Сповіщення</h2>
<p>Нагадування про заміну оливи плануються на вашому пристрої. Дані сповіщень нам не надсилаються.</p>
<h2>Покупки</h2>
<p>Покупку Pro обробляє Apple. Ми не отримуємо ваших платіжних даних; застосунок знає лише, чи розблоковано Pro.</p>
<h2>Файли, якими ви ділитеся</h2>
<p>PDF-звіти й файли резервної копії створюються на вашому пристрої. Вони залишають його лише тоді, коли ви самі їх надсилаєте чи зберігаєте, наприклад для дилера.</p>
<h2>Видалення даних</h2>
<p>Видаліть авто чи запис у застосунку або видаліть застосунок. Щоб прибрати синхронізовані дані з iCloud, відкрийте Параметри → [ваше ім'я] → iCloud → Керувати сховищем облікового запису → MotorProof.</p>
<h2>Діти</h2>
<p>Застосунок не призначений для дітей і свідомо не збирає жодних персональних даних.</p>
<h2>Зміни</h2>
<p>Якщо політика зміниться, ми оновимо цю сторінку й дату вгорі.</p>
<h2>Контакт</h2>
<p>Питання щодо конфіденційності: {mail()}.</p>
"""),
"pl": ("Polityka prywatności", f"""
<p class="muted">Ostatnia aktualizacja: {UPDATED['pl']}</p>
<div class="card"><strong>W skrócie:</strong> MotorProof nie ma kont, reklam, analityki ani śledzenia. Twórca nie prowadzi żadnych serwerów i nie otrzymuje Twoich danych. Wszystko, co wpiszesz, zostaje na Twoich urządzeniach oraz — jeśli korzystasz z iCloud — w Twoim prywatnym magazynie iCloud.</div>
<h2>Kim jesteśmy</h2>
<p>MotorProof tworzy Artur Lisetskyi („my”). Kontakt: {mail()}.</p>
<h2>Co przechowuje aplikacja</h2>
<ul>
<li>Dane auta dodane przez Ciebie lub odczytane z samochodu: marka, model, rok, VIN, przebieg.</li>
<li>Wpisy serwisowe, notatki i zdjęcia paragonów, które dołączysz.</li>
<li>Wpisy testu zużycia oleju i historię skanowania kodów błędów.</li>
<li>Twoje ustawienia (jednostki, przypomnienia).</li>
</ul>
<p>Odczyty czujników na żywo są wyświetlane na ekranie i nie są zapisywane.</p>
<h2>Gdzie są przechowywane</h2>
<p>Na Twoim iPhonie lub iPadzie. Jeśli iCloud jest włączony dla MotorProof, Apple synchronizuje dane między Twoimi urządzeniami przez prywatną bazę iCloud (CloudKit). Te dane przetwarza Apple zgodnie z <a href="https://www.apple.com/legal/privacy/">polityką prywatności Apple</a>; nie mamy do nich dostępu.</p>
<h2>Co zbieramy</h2>
<p>Nic. Aplikacja nie zawiera analityki, reklam ani SDK śledzących i nie wysyła Twoich danych do nas ani do podmiotów trzecich.</p>
<h2>Bluetooth i sieć lokalna</h2>
<p>Aplikacja używa Bluetooth lub lokalnej sieci Wi-Fi wyłącznie do komunikacji z adapterem OBD-II podłączonym do auta. Nie wyszukuje innych urządzeń i nie łączy się z nimi.</p>
<h2>Powiadomienia</h2>
<p>Przypomnienia o wymianie oleju są planowane na Twoim urządzeniu. Dane powiadomień nie są do nas wysyłane.</p>
<h2>Zakupy</h2>
<p>Zakup Pro obsługuje Apple. Nie otrzymujemy Twoich danych płatniczych; aplikacja wie tylko, czy Pro jest odblokowane.</p>
<h2>Udostępniane pliki</h2>
<p>Raporty PDF i pliki kopii zapasowej powstają na Twoim urządzeniu. Opuszczają je tylko wtedy, gdy sam je udostępnisz lub zapiszesz, np. dla dealera.</p>
<h2>Usuwanie danych</h2>
<p>Usuń auto lub wpis w aplikacji albo usuń aplikację. Aby usunąć zsynchronizowane dane z iCloud, otwórz Ustawienia → [Twoje imię] → iCloud → Zarządzaj pamięcią konta → MotorProof.</p>
<h2>Dzieci</h2>
<p>Aplikacja nie jest skierowana do dzieci i świadomie nie zbiera żadnych danych osobowych.</p>
<h2>Zmiany</h2>
<p>Jeśli polityka się zmieni, zaktualizujemy tę stronę i datę powyżej.</p>
<h2>Kontakt</h2>
<p>Pytania dotyczące prywatności: {mail()}.</p>
"""),
}

# ---------------- Support
SUPPORT = {
"en": ("MotorProof Support", f"""
<div class="card">Write to {mail()} — include your iPhone model, iOS version, adapter name and, if possible, a screenshot. We usually reply within a few days.</div>
<h2>Which adapter do I need?</h2>
<p>An ELM327-compatible OBD-II adapter with <strong>Bluetooth LE</strong> (Bluetooth 4.0 or newer) or <strong>Wi-Fi</strong>. iPhone cannot use “classic” Bluetooth adapters — they will not appear in the list. Very cheap clones sometimes answer incorrectly; if something doesn't work, try another adapter.</p>
<h2>How do I connect?</h2>
<ol>
<li>Plug the adapter into the OBD-II port under the dashboard.</li>
<li>Turn the ignition on (or start the engine).</li>
<li>Bluetooth LE: open MotorProof → Connect → Bluetooth and choose the adapter. Do not pair it in iOS Settings.<br>Wi-Fi: join the adapter's Wi-Fi network in iOS Settings, then choose Wi-Fi in MotorProof.</li>
</ol>
<h2>Why can't I clear a code?</h2>
<p>Some codes (for example P1326 on Hyundai/Kia engines) are evidence for a warranty claim. MotorProof blocks clearing them so the dealer can see them.</p>
<h2>Are the code explanations a diagnosis?</h2>
<p>No. They are plain-language reference descriptions. Only a diagnosis at a service centre can confirm the cause.</p>
<h2>How do I restore Pro on a new device?</h2>
<p>Settings → MotorProof Pro → Restore purchase, signed in with the same Apple Account.</p>
<h2>My data isn't syncing between devices</h2>
<p>Check that you are signed in to iCloud with the same Apple Account and that iCloud is enabled for MotorProof (Settings → [your name] → iCloud). Sync can take a few minutes.</p>
<h2>Backups</h2>
<p>Settings → Backup lets you export everything to a file and restore it later.</p>
<p>Privacy: see the <a href="../privacy/">Privacy Policy</a>.</p>
"""),
"uk": ("Підтримка MotorProof", f"""
<div class="card">Пишіть на {mail()} — вкажіть модель iPhone, версію iOS, назву адаптера і, якщо можна, додайте скриншот. Зазвичай відповідаємо протягом кількох днів.</div>
<h2>Який адаптер потрібен?</h2>
<p>OBD-II адаптер, сумісний з ELM327, з <strong>Bluetooth LE</strong> (Bluetooth 4.0 або новіший) чи <strong>Wi-Fi</strong>. iPhone не працює з адаптерами «класичного» Bluetooth — їх не буде в списку. Дуже дешеві клони інколи відповідають неправильно; якщо щось не працює, спробуйте інший адаптер.</p>
<h2>Як підключитися?</h2>
<ol>
<li>Вставте адаптер у роз'єм OBD-II під панеллю приладів.</li>
<li>Увімкніть запалювання (або заведіть двигун).</li>
<li>Bluetooth LE: відкрийте MotorProof → Підключити → Bluetooth і виберіть адаптер. Не створюйте пару в Параметрах iOS.<br>Wi-Fi: підключіться до Wi-Fi мережі адаптера в Параметрах iOS, потім виберіть Wi-Fi у MotorProof.</li>
</ol>
<h2>Чому не вдається стерти код?</h2>
<p>Деякі коди (наприклад, P1326 на двигунах Hyundai/Kia) — доказ для гарантійного звернення. MotorProof блокує їх стирання, щоб дилер їх побачив.</p>
<h2>Пояснення кодів — це діагноз?</h2>
<p>Ні. Це довідкові пояснення простою мовою. Точну причину можна встановити лише під час діагностики в сервісі.</p>
<h2>Як відновити Pro на новому пристрої?</h2>
<p>Налаштування → MotorProof Pro → Відновити покупку, увійшовши з тим самим обліковим записом Apple.</p>
<h2>Дані не синхронізуються між пристроями</h2>
<p>Перевірте, що на обох пристроях виконано вхід в iCloud з тим самим обліковим записом Apple і що iCloud увімкнено для MotorProof (Параметри → [ваше ім'я] → iCloud). Синхронізація може тривати кілька хвилин.</p>
<h2>Резервні копії</h2>
<p>Налаштування → Резервна копія: експорт усіх даних у файл і відновлення з нього.</p>
<p>Конфіденційність: див. <a href="../privacy/">Політику конфіденційності</a>.</p>
"""),
"pl": ("Wsparcie MotorProof", f"""
<div class="card">Napisz na {mail()} — podaj model iPhone'a, wersję iOS, nazwę adaptera i, jeśli możesz, dołącz zrzut ekranu. Zwykle odpowiadamy w ciągu kilku dni.</div>
<h2>Jakiego adaptera potrzebuję?</h2>
<p>Adaptera OBD-II zgodnego z ELM327 z <strong>Bluetooth LE</strong> (Bluetooth 4.0 lub nowszy) albo <strong>Wi-Fi</strong>. iPhone nie obsługuje adapterów „klasycznego” Bluetooth — nie pojawią się na liście. Bardzo tanie klony czasem odpowiadają nieprawidłowo; jeśli coś nie działa, spróbuj innego adaptera.</p>
<h2>Jak się połączyć?</h2>
<ol>
<li>Podłącz adapter do gniazda OBD-II pod deską rozdzielczą.</li>
<li>Włącz zapłon (lub uruchom silnik).</li>
<li>Bluetooth LE: otwórz MotorProof → Połącz → Bluetooth i wybierz adapter. Nie paruj go w Ustawieniach iOS.<br>Wi-Fi: połącz się z siecią Wi-Fi adaptera w Ustawieniach iOS, a potem wybierz Wi-Fi w MotorProof.</li>
</ol>
<h2>Dlaczego nie mogę skasować kodu?</h2>
<p>Niektóre kody (np. P1326 w silnikach Hyundai/Kia) są dowodem w sprawie gwarancyjnej. MotorProof blokuje ich kasowanie, aby dealer mógł je zobaczyć.</p>
<h2>Czy wyjaśnienia kodów to diagnoza?</h2>
<p>Nie. To poglądowe opisy prostym językiem. Przyczynę potwierdzi tylko diagnostyka w serwisie.</p>
<h2>Jak przywrócić Pro na nowym urządzeniu?</h2>
<p>Ustawienia → MotorProof Pro → Przywróć zakup, zalogowany tym samym kontem Apple.</p>
<h2>Dane nie synchronizują się między urządzeniami</h2>
<p>Sprawdź, czy na obu urządzeniach jesteś zalogowany do iCloud tym samym kontem Apple i czy iCloud jest włączony dla MotorProof (Ustawienia → [Twoje imię] → iCloud). Synchronizacja może potrwać kilka minut.</p>
<h2>Kopie zapasowe</h2>
<p>Ustawienia → Kopia zapasowa: eksport wszystkich danych do pliku i przywracanie z niego.</p>
<p>Prywatność: zobacz <a href="../privacy/">Politykę prywatności</a>.</p>
"""),
}

HOME = {
"en": ("MotorProof — car service log & OBD2", """
<p>A service log that proves how you looked after your car: VIN and mileage read from the car, an oil consumption test, plain-language trouble codes and a PDF report for the dealer. Works with ELM327 Bluetooth LE and Wi-Fi adapters.</p>
<p><a href="privacy/">Privacy Policy</a> · <a href="support/">Support</a></p>
"""),
"uk": ("MotorProof — журнал ТО та OBD2", """
<p>Журнал обслуговування, що доводить, як ви доглядали за авто: VIN і пробіг з машини, тест витрати оливи, коди помилок простою мовою та PDF-звіт для дилера. Працює з адаптерами ELM327 Bluetooth LE і Wi-Fi.</p>
<p><a href="privacy/">Політика конфіденційності</a> · <a href="support/">Підтримка</a></p>
"""),
"pl": ("MotorProof — historia serwisu i OBD2", """
<p>Dziennik serwisowy, który dowodzi, jak dbałeś o auto: VIN i przebieg odczytane z samochodu, test zużycia oleju, kody błędów prostym językiem i raport PDF dla dealera. Działa z adapterami ELM327 Bluetooth LE i Wi-Fi.</p>
<p><a href="privacy/">Polityka prywatności</a> · <a href="support/">Wsparcie</a></p>
"""),
}

def page(content, depth, current):
    prefix = "../" * depth
    links = [prefix or "./", prefix + "privacy/", prefix + "support/"]
    sections = []
    for code, _ in LANGS:
        title, body = content[code]
        nav = " ".join(
            f'<a href="{href}"{" aria-current=page" if i == current else ""}>{html.escape(label)}</a>'
            for i, (label, href) in enumerate(zip(NAV[code], links)))
        sections.append(
            f'<section lang="{code}" data-title="{html.escape(title)}"><nav>{nav}</nav>'
            f'<h1>{html.escape(title)}</h1>{body}<footer>{html.escape(FOOT[code])}<br>© 2026 Artur Lisetskyi</footer></section>')
    buttons = "".join(f'<button type="button" data-l="{c}">{n}</button>' for c, n in LANGS)
    first_title = content["en"][0]
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(first_title)}</title><meta name="description" content="{html.escape(first_title)}">
<style>{CSS}</style></head><body><main>
<header><a class="brand" href="{prefix or './'}">MotorProof</a><div class="langs">{buttons}</div></header>
{''.join(sections)}
</main><script>{JS}</script></body></html>
"""

def write(rel, text):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8").write(text)
    print("wrote", rel, len(text.encode()))

write("index.html", page(HOME, 0, 0))
write("privacy/index.html", page(PRIVACY, 1, 1))
write("support/index.html", page(SUPPORT, 1, 2))
