# Сторінки застосунку «Тести ПДР»: політика приватності та підтримка. Запуск: python3 pdr/build.py
import re, pathlib
R = pathlib.Path(__file__).parent
css = re.search(r'<style>(.*?)</style>', (R.parent / 'blinkwords/privacy/index.html').read_text(), re.S).group(1)
css = css.replace('--accent:#6d4aff', '--accent:#1f56a8').replace('--accent:#a996ff', '--accent:#8db8f5')
css = css.replace('--bg:#f6f5fb', '--bg:#eef2f7').replace('--bg:#0f0d1a', '--bg:#0d1117').replace('--card:#1a1729', '--card:#18202a').replace('--line:#2c2842', '--line:#2a3542')
M = '<a href="mailto:lumisupport52@gmail.com">lumisupport52@gmail.com</a>'
AP = '<a href="https://www.apple.com/legal/privacy/">Apple</a>'
NAME = {'uk': 'Тести ПДР', 'en': 'Тести ПДР (Ukrainian driving theory tests)'}
P = {
'privacy': {
 'uk': ('Політика приватності', f'''<p class="muted">Оновлено: 24 грудня 2026 р.</p>
<div class="card">«Тести ПДР» не має акаунтів, реклами, аналітики й відстеження. Розробник не має серверів для застосунку й не отримує даних про ваше навчання.</div>
<h2>Хто ми</h2><p>Застосунок розробляє Artur Lisetskyi. Контакт: {M}.</p>
<h2>Які дані ми збираємо</h2><p>Застосунок не збирає, не надсилає й не продає персональні дані.</p>
<h2>Що зберігається на пристрої</h2><p>Ваші відповіді, помилки, обрані питання, результати білетів та іспитів, серія днів, план, дата іспиту й налаштування. Усе це лежить на вашому iPhone, у сховищі, спільному з віджетами застосунку. Ці дані можуть потрапити до резервної копії iPhone, якщо ви її робите. Після видалення застосунку вони зникають з пристрою.</p>
<h2>Сповіщення</h2><p>Щоденне нагадування створює сам iPhone, без нашого сервера. Його можна вимкнути в налаштуваннях застосунку або iPhone.</p>
<h2>Озвучення</h2><p>Пояснення читає вбудований в iOS синтезатор мовлення. Застосунок не записує звук.</p>
<h2>Покупки</h2><p>Разову покупку обробляє Apple через App Store. Ми не бачимо ваших платіжних даних. Див. політику приватності {AP}.</p>
<h2>Посилання</h2><p>У застосунку є посилання на сайти ГСЦ МВС, Верховної Ради й на ці сторінки. Вони відкриваються в браузері, і там діють правила відповідних сайтів.</p>
<h2>Листи до підтримки</h2><p>Якщо ви напишете нам, ми побачимо вашу адресу й текст листа та використаємо їх, щоб відповісти.</p>
<h2>Діти</h2><p>Застосунок не збирає даних ні від кого, зокрема від дітей.</p>
<h2>Зміни</h2><p>Якщо політика зміниться, ми оновимо цю сторінку й дату вгорі.</p>'''),
 'en': ('Privacy Policy', f'''<p class="muted">Last updated: 24 December 2026</p>
<div class="card">The app has no accounts, no ads, no analytics and no tracking. The developer runs no servers for it and does not receive any data about your studies.</div>
<h2>Who we are</h2><p>The app is developed by Artur Lisetskyi. Contact: {M}.</p>
<h2>Data we collect</h2><p>The app does not collect, send or sell personal data.</p>
<h2>What stays on your device</h2><p>Your answers, mistakes, saved questions, ticket and exam results, day streak, plan, exam date and settings. They are kept on your iPhone, in a storage area shared with the app's own widgets. They may be included in your iPhone backup if you make one. Deleting the app removes them from the device.</p>
<h2>Notifications</h2><p>The daily reminder is scheduled by the iPhone itself, without any server of ours. You can turn it off in the app or in iPhone settings.</p>
<h2>Speech</h2><p>Explanations are read by the speech engine built into iOS. The app does not record audio.</p>
<h2>Purchases</h2><p>The one-time purchase is handled by Apple through the App Store. We do not see your payment details. See the privacy policy of {AP}.</p>
<h2>Links</h2><p>The app links to the websites of the Main Service Center of the MIA, the Verkhovna Rada and these pages. They open in the browser, where the rules of those sites apply.</p>
<h2>Support emails</h2><p>If you write to us, we see your address and message and use them to reply.</p>
<h2>Children</h2><p>The app collects no data from anyone, including children.</p>
<h2>Changes</h2><p>If this policy changes, we will update this page and the date above.</p>''')},
'support': {
 'uk': ('Підтримка', f'''<p>Питання, помилка в поясненні чи ідея? Пишіть на {M}. Якщо йдеться про конкретне питання, додайте його номер або знімок екрана.</p>
<h2>Часті питання</h2>
<h3>Це офіційний застосунок МВС?</h3><p>Ні. Питання й малюнки взято з відкритих матеріалів Головного сервісного центру МВС, наказ від 29.10.2025 № 225. Пояснення написали ми, вони не є офіційним тлумаченням Правил.</p>
<h3>Для яких категорій питання?</h3><p>Для A, B, C і D, разом із A1, B1, C1 і D1. Категорію можна змінити в налаштуваннях.</p>
<h3>Як додати віджет на екран блокування?</h3><p>Утримуйте екран блокування, натисніть «Налаштувати», виберіть місце під годинником і знайдіть «Тести ПДР». Для головного екрана: утримуйте порожнє місце, натисніть «Редагувати», потім «Додати віджет».</p>
<h3>Нагадування не приходить</h3><p>Перевірте, чи дозволено сповіщення: Параметри iPhone → Сповіщення → Тести ПДР. Потім увімкніть нагадування в застосунку.</p>
<h3>Як відновити покупку?</h3><p>У застосунку: Прогрес → Налаштування → «Відновити покупку». Потрібен той самий обліковий запис Apple, з якого купували.</p>
<h3>Як повернути гроші?</h3><p>Повернення розглядає Apple: <a href="https://reportaproblem.apple.com/">reportaproblem.apple.com</a>.</p>
<h3>Чи працює без інтернету?</h3><p>Так. Інтернет потрібен лише для покупки й зовнішніх посилань.</p>'''),
 'en': ('Support', f'''<p>A question, a mistake in an explanation or an idea? Write to {M}. If it is about a particular question, add its number or a screenshot.</p>
<h2>Common questions</h2>
<h3>Is this an official app of the Ministry of Internal Affairs?</h3><p>No. Questions and pictures come from open materials of the Main Service Center of the MIA of Ukraine, order No. 225 of 29 October 2025. The explanations are ours and are not an official interpretation of the traffic rules.</p>
<h3>Which licence categories are covered?</h3><p>A, B, C and D, including A1, B1, C1 and D1. You can switch in Settings. The app is in Ukrainian.</p>
<h3>How do I restore my purchase?</h3><p>In the app: Прогрес → Налаштування → «Відновити покупку». Use the same Apple Account you bought it with.</p>
<h3>How do I get a refund?</h3><p>Refunds are handled by Apple: <a href="https://reportaproblem.apple.com/">reportaproblem.apple.com</a>.</p>
<h3>Does it work offline?</h3><p>Yes. The internet is needed only for the purchase and external links.</p>''')}}
JS = '''(function(){var ls=['uk','en'];function set(l){document.querySelectorAll('section[lang]').forEach(function(s){s.classList.toggle('on',s.lang===l)});
document.querySelectorAll('.langs button').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.l===l)});document.documentElement.lang=l;
document.title=document.querySelector('section[lang="'+l+'"]').dataset.title}
document.querySelectorAll('.langs button').forEach(function(b){b.addEventListener('click',function(){set(b.dataset.l)})});
var h=location.hash.slice(1);set(ls.indexOf(h)>=0?h:'uk')})();'''
NAV = {'uk': ('Приватність', 'Підтримка'), 'en': ('Privacy', 'Support')}
for page, langs in P.items():
    secs = ''
    for l, (t, body) in langs.items():
        cur = [' aria-current="page"' if page == p else '' for p in ('privacy', 'support')]
        secs += (f'<section lang="{l}"{" class=on" if l == "uk" else ""} data-title="{t} · Тести ПДР"><nav><a href="../privacy/#{l}"{cur[0]}>{NAV[l][0]}</a> '
                 f'<a href="../support/#{l}"{cur[1]}>{NAV[l][1]}</a></nav><h1>{t}</h1>{body}<footer>© 2026 Artur Lisetskyi</footer></section>\n')
    t = langs['uk'][0] + ' · Тести ПДР'
    (R / page).mkdir(exist_ok=True)
    (R / page / 'index.html').write_text(f'''<!DOCTYPE html>
<html lang="uk"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t}</title><meta name="description" content="{t}">
<style>{css}</style></head><body><main>
<header><span class="brand">Тести ПДР</span><div class="langs"><button type="button" data-l="uk">Українська</button><button type="button" data-l="en">English</button></div></header>
{secs}</main><script>{JS}</script></body></html>
''')
