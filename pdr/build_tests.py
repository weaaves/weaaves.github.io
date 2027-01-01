# Онлайн-тести, категорії, дорожні знаки й розмітка. Запуск: python3 pdr/build_tests.py (або studio/build.py).
# Дані: pdr/data/tests.json (вибірка питань БЕЗ малюнків), signs.json, markings.json. Повна база лишається тільки в застосунку.
import json, pathlib, sys
R = pathlib.Path(__file__).parent
sys.path.insert(0, str(R.parent / 'studio'))
import core
e = core.e
APP = core.BY_SLUG['pdr']
UPDATED, UPD_TEXT = '2027-01-01', '1 січня 2027'
D = json.loads((R / 'data/tests.json').read_text())
Q = {q['id']: q for q in D['questions']}
SIGNS = json.loads((R / 'data/signs.json').read_text())
MARKS = json.loads((R / 'data/markings.json').read_text())
ORDER = 'https://hsc.gov.ua/'
NOTE = ('<p class="small muted">Питання взято з відкритої бази Головного сервісного центру МВС (наказ від 29.10.2025 № 225). На сайті лише питання без малюнків. '
        'Пояснення написали ми, це не офіційне тлумачення Правил. «Тести ПДР» неофіційний застосунок, не пов’язаний із МВС.</p>')

CSS = '''.q{border:1px solid var(--line);background:var(--card);border-radius:18px;padding:18px 20px;margin:14px 0}.q h3{margin:0 0 12px;font-size:17px;line-height:1.45}
.q .n{color:var(--muted);font-weight:500;margin-right:6px}.q button{display:block;width:100%;text-align:left;font:inherit;font-size:15.5px;color:var(--fg);background:rgba(255,255,255,.05);border:1px solid var(--line);border-radius:12px;padding:11px 14px;margin:8px 0;cursor:pointer}
.q button:hover:not(:disabled){border-color:var(--accent)}.q button:disabled{cursor:default;color:var(--fg)}.q button.ok{background:rgba(46,160,90,.25);border-color:#4fce80}.q button.no{background:rgba(226,67,59,.22);border-color:#ff8a82}
.q details{margin-top:10px;color:var(--muted);font-size:15px}.q summary{cursor:pointer;color:var(--accent)}.q details p{margin:8px 0 0}
.score{position:sticky;bottom:12px;z-index:4;background:#17142c;border:1px solid var(--line);border-radius:14px;padding:10px 16px;margin:16px 0;font-weight:600;color:var(--hi)}
.tiles{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:12px}.tile{display:block;background:var(--card);border:1px solid var(--line);border-radius:16px;padding:16px;text-decoration:none;color:var(--fg)}.tile:hover{border-color:var(--accent);color:var(--fg)}.tile b{display:block;color:var(--hi);line-height:1.3}.tile span{font-size:14px;color:var(--muted)}
.cats{display:flex;gap:8px;flex-wrap:wrap;margin:14px 0}.cats button{font:inherit;font-weight:600;color:var(--fg);background:var(--card);border:1px solid var(--line);border-radius:12px;padding:10px 18px;cursor:pointer}.cats button[aria-pressed=true]{background:var(--accent);color:var(--bg)}
.sg{display:grid;grid-template-columns:repeat(auto-fill,minmax(104px,1fr));gap:10px}.sg a{display:block;text-align:center;text-decoration:none;color:var(--muted);font-size:13px;line-height:1.3;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:12px 8px}.sg a:hover{color:var(--hi)}.sg img{width:64px;height:64px;margin:0 auto 8px;object-fit:contain}
.sign{display:flex;gap:18px;align-items:flex-start;border-bottom:1px solid var(--line);padding:18px 0;scroll-margin-top:80px}.sign img{width:84px;height:84px;flex:none;object-fit:contain}.sign h3{margin:0 0 6px}.sign p{margin:0;color:var(--muted)}
.crumbs{font-size:14px;color:var(--muted);margin-bottom:10px}button.btn{border:0;cursor:pointer;font-family:inherit}'''

JS = '''(function(){var ok=0,n=0,s=document.querySelector('.score');document.querySelectorAll('.q[data-a]').forEach(function(q){var b=q.querySelectorAll('button');b.forEach(function(x,i){x.addEventListener('click',function(){
b.forEach(function(y){y.disabled=true});var a=+q.dataset.a;b[a].classList.add('ok');n++;if(i===a)ok++;else x.classList.add('no');var d=q.querySelector('details');if(d)d.open=true;if(s){s.hidden=false;s.textContent='Правильно '+ok+' з '+n}})})})})();'''

def qhtml(q, n):
    """Питання з варіантами; відповідь є в HTML, тож сторінка корисна й без JavaScript."""
    opts = ''.join(f'<button type="button">{i}. {e(o)}</button>' for i, o in enumerate(q['o'], 1))
    ex = f'<p>{e(q["x"])}</p>' if q.get('x') else ''
    return (f'<div class="q" data-a="{q["a"]}"><h3><span class="n">{n}.</span>{e(q["t"])}</h3>{opts}'
            f'<details><summary>Правильна відповідь</summary><p><b>{q["a"] + 1}. {e(q["o"][q["a"]])}</b></p>{ex}</details></div>')

def crumbs(items):
    h = ' / '.join(f'<a href="{u}">{e(t)}</a>' for t, u in items[:-1]) + f' / {e(items[-1][0])}'
    ld = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i, 'name': t, 'item': core.BASE + u} for i, (t, u) in enumerate(items, 1)]}
    return f'<p class="crumbs">{h}</p>', ld

def cta(text):
    return f'<div class="card"><p>{text}</p>{core.store_button(APP, "uk")}</div>'

def resource_ld(title, desc, canon, kind='Quiz'):
    return {'@context': 'https://schema.org', '@type': ['LearningResource', kind] if kind == 'Quiz' else 'LearningResource', 'name': title, 'description': desc, 'inLanguage': 'uk',
            'url': core.BASE + canon, 'dateModified': UPDATED, 'isAccessibleForFree': True, 'learningResourceType': 'Practice test' if kind == 'Quiz' else 'Reference',
            'about': 'Правила дорожнього руху України', 'author': {'@type': 'Person', 'name': core.OWNER, 'url': core.BASE + '/'}}

def faq_block(faq):
    h = '<h2>Часті запитання</h2>' + ''.join(f'<h3>{e(q)}</h3><p>{e(a)}</p>' for q, a in faq)
    return h, {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq]}

def out(canon, title, desc, body, ld, script='', h1=None, head_title=None):
    core.write(canon.lstrip('/') + 'index.html', core.page(title=head_title or title, desc=desc, lang='uk', canonical=canon,
               body=body, app=APP, ld=ld, extra_css=CSS, script=script))
    print('wrote', canon)

P = 'пункт'
# Теми. key: слаг; main: головне за текстом Правил (редакція від 19.11.2026)
T = [
 dict(slug='zupynka-i-stoianka', name='Зупинка і стоянка', h1='Тести ПДР: зупинка і стоянка', rule='15',
  lead='Одна з найбільших тем іспиту. Більшість питань перевіряє дві речі: де не можна навіть зупинитися і на якій відстані від переходу, зупинки чи перехрестя можна стати.',
  main=['На пішохідному переході й ближче 10 м від нього з обох боків зупинятися не можна (пункт 15.9).', 'На перехресті й ближче 10 м від краю перехрещуваної проїзної частини, якщо там немає переходу, теж не можна. Виняток: Т-подібне перехрестя із суцільною лінією або розділювальною смугою.',
        'Від зупинки маршрутного транспорту має бути щонайменше 30 м.', 'Від суцільної лінії або протилежного краю дороги має лишатися не менше 3 м.', 'Стоянка заборонена ближче 50 м від залізничного переїзду, ближче 5 м від контейнерів для сміття й на газонах (пункт 15.10).']),
 dict(slug='obhin', name='Обгін', h1='Тести ПДР: обгін', rule='14',
  lead='У цій темі важливо пам’ятати місця, де обгін заборонено завжди, і що саме водій має перевірити перед маневром.',
  main=['Обгін заборонено на перехресті, на залізничному переїзді й ближче 100 м перед ним, у тунелі (пункт 14.6).', 'Перед пішохідним переходом: ближче 50 м у населеному пункті й 100 м поза ним.', 'Заборонено також у кінці підйому, на мостах, естакадах, крутих поворотах та в інших місцях з обмеженою оглядовістю.',
        'На дорогах, де дві й більше смуги в одному напрямку, виїжджати для обгону на зустрічну смугу не можна.', 'Водій, якого обганяють, не має права збільшувати швидкість (пункт 14.3).']),
 dict(slug='shvydkist-i-dystantsiia', name='Швидкість і дистанція', h1='Тести ПДР: швидкість руху і дистанція', rule='12',
  lead='Числа з цієї теми треба просто вивчити. Вони трапляються і в прямих питаннях, і в задачах про буксирування чи перевезення людей.',
  main=['У населеному пункті не більше 50 км/год (пункт 12.4).', 'У житловій і пішохідній зоні не більше 20 км/год.', 'Поза населеним пунктом: на автомагістралі до 130 км/год, на дорозі з розділювальною смугою до 110, на інших до 90.',
        'Водій зі стажем до двох років поза населеним пунктом їде не швидше 70 км/год.', 'Під час буксирування не більше 50 км/год (пункт 12.7).']),
 dict(slug='perekhrestia-i-svitlofor', name='Перехрестя і світлофор', h1='Тести ПДР: перехрестя і світлофор', rule='16',
  lead='Тут зібрано питання про сигнали світлофора, регулювальника й порядок проїзду, на які можна відповісти без малюнка. Ситуації зі схемами краще розбирати в застосунку, де є малюнок і пояснення.',
  main=['Регулювальник важливіший за світлофор, знаки й розмітку (пункт 8.3).', 'Жовтий сигнал забороняє рух, окрім випадку, коли зупинитися можна лише екстреним гальмуванням (пункт 8.11).', 'На нерегульованому перехресті рівнозначних доріг дорогу дають тому, хто наближається праворуч (пункт 16.12).', 'Не виїжджайте на перехрестя, за яким утворився затор (пункт 16.4).']),
 dict(slug='pochatok-rukhu-i-manevry', name='Початок руху й маневри', h1='Тести ПДР: початок руху, перестроювання, розворот', rule='10',
  lead='Хто кому дає дорогу під час перестроювання, звідки повертати й де не можна розвертатися.',
  main=['Виїжджаючи з двору, стоянки або заправки, дайте дорогу всім на дорозі та пішоходам на тротуарі (пункт 10.2).', 'Під час перестроювання дорогу має той, хто вже їде по цій смузі. Якщо перестроюються двоє, дорогу дає той, хто ліворуч (пункт 10.3).',
        'Розворот заборонено на залізничних переїздах, мостах, у тунелях, на пішохідних переходах і ближче 10 м від них, а також за видимості менше 100 м (пункт 10.7).']),
 dict(slug='poperedzhuvalni-syhnaly', name='Попереджувальні сигнали', h1='Тести ПДР: попереджувальні сигнали', rule='9',
  lead='Поворотники, аварійна сигналізація, звуковий сигнал і знак аварійної зупинки.',
  main=['Покажчик повороту вмикають за 50–100 м до маневру в населеному пункті й за 150–200 м поза ним (пункт 9.4).', 'Увімкнений поворотник не дає переваги.', 'Звуковий сигнал у населеному пункті дозволено лише для того, щоб запобігти ДТП (пункт 9.5).', 'Поза населеними пунктами мають бути ввімкнені денні ходові вогні, а якщо їх немає, ближнє світло (пункт 9.8).']),
 dict(slug='svitlo-i-tekhnichnyi-stan', name='Світло й технічний стан', h1='Тести ПДР: світлові прилади й технічний стан авто', rule='19',
  lead='Коли вмикати ближнє, дальнє й протитуманні фари та з якими несправностями їхати не можна.',
  main=['Дальнє світло перемикають на ближнє щонайменше за 250 м до зустрічного авто (пункт 19.2).', 'Якщо вас засліпило, зупиніться, не змінюючи смуги, й увімкніть аварійну сигналізацію (пункт 19.3).', 'Задній протитуманний ліхтар дозволено лише в умовах недостатньої видимості (пункт 19.9).']),
 dict(slug='zaliznychni-pereizdy', name='Залізничні переїзди', h1='Тести ПДР: рух через залізничні переїзди', rule='20',
  lead='Тема невелика, але питання в ній прямі: відстань до рейок, порядок дій у разі вимушеної зупинки, сигнали чергового.',
  main=['Якщо немає стоп-лінії, знака, шлагбаума чи світлофора, зупиніться не ближче 10 м до найближчої рейки (пункт 20.3).', 'Черговий грудьми або спиною з піднятим жезлом чи руками в сторони означає заборону руху (пункт 20.5).', 'Не виїжджайте на переїзд, якщо за ним затор.', 'Авто заглухло на переїзді: спершу негайно висадіть людей, потім звільняйте переїзд (пункт 20.8).']),
 dict(slug='bezpechne-vodinnia', name='Безпечне водіння', h1='Тести ПДР: основи безпечного водіння', rule=None,
  lead='З цієї групи на іспиті чотири питання з двадцяти. Вони про гальмування, заноси, слизьку дорогу, втому й поведінку водія.',
  main=['Зупинний шлях складається зі шляху за час реакції й гальмівного шляху.', 'На слизькій дорозі всі рухи кермом, газом і гальмом мають бути плавними.', 'Дистанцію збільшують разом зі швидкістю, а на мокрій дорозі ще більше.']),
 dict(slug='domedychna-dopomoha', name='Домедична допомога', h1='Тести ПДР: домедична допомога', rule=None,
  lead='Два питання з двадцяти на кожному іспиті. Це стільки ж, скільки дозволено помилок, тому пропускати тему не варто.',
  main=['Спершу подбайте про власну безпеку, потім про постраждалого.', 'Екстрена медична допомога: 103, єдиний номер екстреної допомоги: 112.'],
  warn='Ці питання готують до іспиту й не замінюють курсів домедичної допомоги. У реальній ситуації телефонуйте 103.'),
 dict(slug='pishokhody-i-velosypedysty', name='Пішоходи й велосипедисти', h1='Тести ПДР: пішоходи, пасажири, велосипедисти', rule='18',
  lead='Права й обов’язки тих, хто не за кермом, і що повинен робити водій біля пішохідного переходу.',
  main=['Біля нерегульованого переходу з пішоходами водій зменшує швидкість, а за потреби зупиняється (пункт 18.1).', 'Якщо авто поруч гальмує перед переходом, пригальмуйте й ви (пункт 18.4).', 'Не заїжджайте на перехід, якщо за ним затор (пункт 18.6).', 'Поза населеним пунктом пішоходи йдуть назустріч руху (пункт 4.3).', 'Їздити дорогою на велосипеді можна з 14 років (пункт 6.1).']),
 dict(slug='vantazh-pasazhyry-buksyruvannia', name='Вантаж, пасажири, буксирування', h1='Тести ПДР: вантаж, пасажири, буксирування', rule='23',
  lead='Кого й що можна везти, як закріпити вантаж і як буксирувати авто.', main=['Під час буксирування швидкість не більше 50 км/год (пункт 12.7).', 'Авто, яке буксирує, їде вдень із ближнім світлом (пункт 9.8).']),
 dict(slug='obovyazky-vodiia', name='Обов’язки водія', h1='Тести ПДР: обов’язки й права водія', rule='2',
  lead='Документи, ДТП, відповідальність і загальні терміни. Сюди ж зібрано питання про право, етику водіння та європротокол.', main=[]),
]
CAT = [
 dict(slug='katehoriia-a', c='A', name='Категорія A', who='мотоциклів (A і A1)', h1='Тести ПДР категорії A і A1: мотоцикл'),
 dict(slug='katehoriia-b', c='B', name='Категорія B', who='легкових авто (B і B1)', h1='Тести ПДР категорії B: легкове авто'),
 dict(slug='katehoriia-c', c='C', name='Категорія C', who='вантажівок (C і C1)', h1='Тести ПДР категорії C: теоретичний іспит на вантажівку'),
 dict(slug='katehoriia-d', c='D', name='Категорія D', who='автобусів (D і D1)', h1='Тести ПДР категорії D: теоретичний іспит на автобус'),
]
HOME, TESTS = ('Тести ПДР', '/pdr/'), ('Онлайн-тести', '/pdr/testy/')
fmt = lambda n: f'{n:,}'.replace(',', ' ')
def plural(n, one, few, many):
    if n % 10 == 1 and n % 100 != 11: return one
    if 2 <= n % 10 <= 4 and not 12 <= n % 100 <= 14: return few
    return many
pyt = lambda n: f'{fmt(n)} {plural(n, "питання", "питання", "питань")}'

def tiles(items):
    return '<div class="tiles">' + ''.join(f'<a class="tile" href="/pdr/testy/{x["slug"]}/"><b>{e(x["name"])}</b><span>{pyt(len(D["topics"][x["slug"]]["ids"]))} онлайн</span></a>' for x in items) + '</div>'

def topic_page(t):
    info = D['topics'][t['slug']]; qs = [Q[i] for i in info['ids']]; canon = f'/pdr/testy/{t["slug"]}/'
    c, cld = crumbs([HOME, TESTS, (t['name'], canon)])
    title = f'{t["h1"]} 2027, {pyt(len(qs))} з відповідями'
    desc = f'{pyt(len(qs)).capitalize()} з відповідями й поясненнями на тему «{t["name"].lower()}» для теоретичного іспиту в сервісному центрі МВС. Безкоштовно, без реєстрації.'
    main = ('<h2>Головне за Правилами</h2><ul>' + ''.join(f'<li>{e(x)}</li>' for x in t['main']) + '</ul>') if t['main'] else ''
    warn = f'<div class="card"><p style="margin:0">{e(t["warn"])}</p></div>' if t.get('warn') else ''
    half = len(qs) // 2
    rest = info['total'] - len(qs)
    body = (f'{c}<h1>{e(t["h1"])}</h1><p class="muted small">Оновлено: {UPD_TEXT}</p><p>{e(t["lead"])}</p>{warn}{main}'
            f'<h2>{pyt(len(qs)).capitalize()} з відповідями</h2><p>Натисніть варіант, і одразу побачите, чи правильно, та коротке пояснення.</p><p class="score" hidden aria-live="polite"></p>'
            + ''.join(qhtml(q, i) for i, q in enumerate(qs[:half], 1))
            + cta(f'У відкритій базі на цю тему {pyt(info["total"])}' + (f', з них {info["img"]} з малюнками' if info['img'] else '') + '. У застосунку «Тести ПДР» є всі, разом із планом на день і роботою над помилками.')
            + ''.join(qhtml(q, i) for i, q in enumerate(qs[half:], half + 1))
            + f'<h2>Далі</h2><p><a href="/pdr/testy/#ispyt">Скласти пробний іспит: 20 питань за 20 хвилин</a></p><h2>Інші теми</h2>{tiles([x for x in T if x is not t])}{NOTE}')
    out(canon, title, desc, body, [resource_ld(title, desc, canon), cld], JS)

def cat_page(t):
    info = D['topics'][t['slug']]; qs = [Q[i] for i in info['ids']]; canon = f'/pdr/testy/{t["slug"]}/'
    total = D['totals'][t['c']]
    c, cld = crumbs([HOME, TESTS, (t['name'], canon)])
    title = f'{t["h1"]}, 2027'
    desc = f'Питання теоретичного іспиту для категорії {t["c"]} з відповідями й поясненнями: будова, безпека, відповідальність. {pyt(len(qs)).capitalize()} онлайн безкоштовно.'
    faq = [(f'Скільки питань на теоретичному іспиті категорії {t["c"]}?', f'20 питань за 20 хвилин, дозволено не більше двох помилок. Чотири з них про будову й експлуатацію транспорту категорії {t["c"]}.'),
           (f'Скільки всього питань у базі для категорії {t["c"]}?', f'За нашим підрахунком, {fmt(total)} у відкритій базі сервісного центру МВС (наказ № 225): спільні для всіх категорій і {info["total"]} лише для категорії {t["c"]}.'),
           (f'Чи відрізняються питання {t["c"]} і {t["c"]}1?', f'Ні, для {t["c"]}1 питання ті самі, що й для {t["c"]}.')]
    fh, fld = faq_block(faq); half = len(qs) // 2
    body = (f'{c}<h1>{e(t["h1"])}</h1><p class="muted small">Оновлено: {UPD_TEXT}</p><p>Тут зібрано питання, які ставлять лише водіям {t["who"]}: будова й терміни, безпека, юридична відповідальність. Решта іспиту спільна для всіх категорій, її можна потренувати в <a href="/pdr/testy/">темах Правил</a>.</p>'
            f'<div class="tbl"><table><tr><th>На іспиті категорії {t["c"]}</th><th>Питань</th></tr><tr><td>Правила дорожнього руху</td><td>10</td></tr><tr><td>Основи безпеки руху</td><td>4</td></tr><tr><td>Будова й експлуатація транспорту категорії {t["c"]}</td><td>4</td></tr><tr><td>Домедична допомога</td><td>2</td></tr></table></div>'
            f'<h2>{pyt(len(qs)).capitalize()} категорії {t["c"]} з відповідями</h2><p class="score" hidden aria-live="polite"></p>' + ''.join(qhtml(q, i) for i, q in enumerate(qs[:half], 1))
            + cta(f'Усі {pyt(total)} категорії {t["c"]}, білети й пробний іспит є в застосунку «Тести ПДР» для iPhone. Одна покупка відкриває всі категорії.')
            + ''.join(qhtml(q, i) for i, q in enumerate(qs[half:], half + 1)) + fh + f'<h2>Інші категорії</h2>{tiles([x for x in CAT if x is not t])}<h2>Теми Правил</h2>{tiles(T)}{NOTE}')
    out(canon, title, desc, body, [resource_ld(title, desc, canon), cld, fld], JS)

EXAM_JS = '''(function(){var box=document.getElementById('exam'),pool=null,cat='B',timer=null;
function sh(a){for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1)),t=a[i];a[i]=a[j];a[j]=t}return a}
function el(t,c,x){var n=document.createElement(t);if(c)n.className=c;if(x!==undefined)n.textContent=x;return n}
document.querySelectorAll('.cats button').forEach(function(b){b.addEventListener('click',function(){cat=b.dataset.c;document.querySelectorAll('.cats button').forEach(function(x){x.setAttribute('aria-pressed',x===b)})})});
document.getElementById('start').addEventListener('click',function(){var b=this;b.disabled=true;(pool?Promise.resolve(pool):fetch('/pdr/testy/pool.json').then(function(r){if(!r.ok)throw 0;return r.json()})).then(function(p){pool=p;b.disabled=false;run()}).catch(function(){b.disabled=false;box.textContent='Не вдалося завантажити питання. Перевірте інтернет і спробуйте ще раз.'})});
function pick(g,k){return sh(pool.filter(function(q){return q.g===g&&(!q.c||q.c===cat)})).slice(0,k)}
function run(){clearInterval(timer);var qs=pick('r',10).concat(pick('s',4),pick('b',4),pick('m',2)),i=0,bad=[],end=Date.now()+1200000;
document.getElementById('ispyt').hidden=true;var top=el('p','score');
function tick(){var s=Math.max(0,Math.round((end-Date.now())/1000));top.textContent='Питання '+Math.min(i+1,qs.length)+' з '+qs.length+' · помилок '+bad.length+' · '+Math.floor(s/60)+':'+('0'+s%60).slice(-2);if(!s)done(true)}
function show(){box.textContent='';box.appendChild(top);tick();var q=qs[i],d=el('div','q');d.appendChild(el('h3','',q.t));q.o.forEach(function(o,k){var b=el('button','',(k+1)+'. '+o);b.type='button';b.addEventListener('click',function(){var all=d.querySelectorAll('button');all.forEach(function(x){x.disabled=true});all[q.a].classList.add('ok');if(k!==q.a){b.classList.add('no');bad.push([q,k])}
if(q.x)d.appendChild(el('p','muted small',q.x));var n=el('button','btn',i<qs.length-1?'Далі':'Показати результат');n.type='button';n.style.cssText='width:auto;display:inline-flex;margin-top:12px;background:#fff;color:#0d0b1f';n.addEventListener('click',function(){i++;if(i<qs.length)show();else done(false)});d.appendChild(n);n.focus();tick()});d.appendChild(b)});box.appendChild(d)}
function done(late){clearInterval(timer);box.textContent='';var left=late?qs.length-i:0,pass=!late&&bad.length<=2,d=el('div','card');d.appendChild(el('h2','',pass?'Складено':'Не складено'));d.firstChild.style.marginTop=0;
d.appendChild(el('p','',late?'Час вийшов. Без відповіді лишилося: '+left+'.':'Правильно '+(qs.length-bad.length)+' з '+qs.length+'. На іспиті дозволено не більше двох помилок.'));
var a=document.getElementById('getapp').cloneNode(true);a.hidden=false;a.removeAttribute('id');d.appendChild(a);box.appendChild(d);
if(bad.length){box.appendChild(el('h2','','Ваші помилки'));bad.forEach(function(x){var q=x[0],c=el('div','q');c.appendChild(el('h3','',q.t));c.appendChild(el('p','','Ваша відповідь: '+(x[1]+1)+'. '+q.o[x[1]]));c.appendChild(el('p','','Правильно: '+(q.a+1)+'. '+q.o[q.a]));if(q.x)c.appendChild(el('p','muted small',q.x));box.appendChild(c)})}
document.getElementById('ispyt').hidden=false;document.getElementById('start').textContent='Спробувати ще раз';box.scrollIntoView({block:'start'})}
timer=setInterval(tick,1000);show()}})();'''

def hub():
    canon = '/pdr/testy/'; n = len(Q)
    title = 'Тести ПДР онлайн 2027: пробний іспит безкоштовно'
    desc = 'Пробний теоретичний іспит з ПДР онлайн: 20 питань, 20 хвилин, категорії A, B, C і D. Тести за темами з відповідями й поясненнями. Без реєстрації.'
    c, cld = crumbs([HOME, TESTS])
    faq = [('Чи можна пройти тести ПДР онлайн безкоштовно?', f'Так. На цій сторінці є пробний іспит і {pyt(n)} за темами, без реєстрації й оплати. Сам іспит складають лише в сервісному центрі МВС.'),
           ('Чи збігаються ці питання з іспитом у сервісному центрі МВС?', 'Тексти питань і відповіді взято з відкритої бази Головного сервісного центру МВС, наказ від 29.10.2025 № 225. На сайті є лише питання без малюнків, а на справжньому іспиті приблизно половина питань бази має малюнок.'),
           ('Скільки помилок дозволено?', 'Не більше двох із 20. Третя помилка означає, що іспит не складено.'),
           ('Де пройти тести з малюнками?', 'У застосунку «Тести ПДР» для iPhone: там уся відкрита база для категорій A, B, C і D з малюнками. Один пробний іспит на день безкоштовний.')]
    fh, fld = faq_block(faq)
    cats = ''.join(f'<button type="button" data-c="{x["c"]}" aria-pressed="{"true" if x["c"] == "B" else "false"}">{x["c"]}</button>' for x in CAT)
    body = (f'{c}<h1>Тести ПДР онлайн 2027</h1><p class="sub">Пробний теоретичний іспит і тести за темами. Безкоштовно, без реєстрації.</p>'
            f'<div class="card" id="ispyt" style="scroll-margin-top:80px"><div id="intro"><h2 style="margin-top:0">Пробний іспит</h2><p>20 питань за 20 хвилин, не більше двох помилок. Розподіл такий, як на справжньому іспиті: 10 питань про Правила, 4 про безпеку, 4 про будову транспорту й 2 про домедичну допомогу.</p>'
            f'<p style="margin-bottom:0">Виберіть категорію:</p><div class="cats">{cats}</div><button type="button" class="btn" id="start">Почати іспит</button><noscript><p>Для пробного іспиту потрібен JavaScript. Тести за темами нижче працюють і без нього.</p></noscript></div></div>'
            f'<div id="exam" style="scroll-margin-top:80px"></div><div id="getapp" hidden><p>У застосунку «Тести ПДР» є вся база з малюнками, план на день і віджети на екран блокування.</p>{core.store_button(APP, "uk")}</div>'
            f'<h2>Тести за темами</h2>{tiles(T)}<h2>Тести за категоріями</h2>{tiles(CAT)}'
            f'<h2>Довідник</h2><ul><li><a href="/pdr/dorozhni-znaky/">Дорожні знаки України: {len(SIGNS)} знаки з назвами й поясненнями</a></li><li><a href="/pdr/dorozhnia-rozmitka/">Дорожня розмітка: що означає кожна лінія</a></li><li><a href="/pdr/syhnaly-rehuliuvalnyka/">Сигнали регулювальника</a></li><li><a href="/pdr/teoretychnyi-ispyt-2027/">Як проходить теоретичний іспит у 2027 році</a></li></ul>'
            f'{fh}{NOTE}')
    ldr = resource_ld(title, desc, canon)
    out(canon, title, desc, body, [ldr, cld, fld], EXAM_JS)
    core.write('pdr/testy/pool.json', json.dumps([{k: v for k, v in q.items() if k in 'toaxgc'} for q in Q.values()], ensure_ascii=False, separators=(',', ':')))

GROUPS = [
 ('Попереджувальні', 'poperedzhuvalni', 'Попереджувальні знаки', 'Більшість має форму трикутника з червоною облямівкою. Вони нічого не забороняють, а повідомляють про небезпечну ділянку попереду, щоб водій встиг зменшити швидкість.'),
 ('Пріоритету', 'priorytetu', 'Знаки пріоритету', 'Визначають, хто проїде першим: на перехресті, вузькій ділянці чи перетині доріг. Форми в них різні, тому їх легко впізнати навіть засніженими.'),
 ('Заборонні', 'zaboronni', 'Заборонні знаки', 'Здебільшого круглі з червоною облямівкою. Забороняють рух, маневри, зупинку або обмежують швидкість, масу й розміри.'),
 ('Наказові', 'nakazovi', 'Наказові знаки', 'Круглі сині. Показують, куди дозволено їхати або хто має право рухатися цією дорогою.'),
 ('Інформаційно-вказівні', 'informatsiino-vkazivni', 'Інформаційно-вказівні знаки', 'Повідомляють про режим руху, смуги, переходи, населені пункти й напрямки. Частина з них змінює дозволену швидкість.'),
 ('Сервісу', 'servisu', 'Знаки сервісу', 'Показують, де поблизу лікарня, заправка, їдальня чи інша послуга.'),
 ('Таблички', 'tablychky', 'Таблички до дорожніх знаків', 'Ставлять разом зі знаком. Вони уточнюють відстань, час, вид транспорту або зону дії.'),
]
def img(s, size): return f'<img src="/assets/pdr/signs/{s["id"].replace(".", "_")}.svg" alt="Знак {s["id"]} {e(s["name"])}" width="{size}" height="{size}" loading="lazy">'

QUIZ_JS = '''(function(){var S=JSON.parse(document.getElementById('sd').textContent),b=document.getElementById('sq'),ok=0,n=0;function r(a){return a[Math.floor(Math.random()*a.length)]}
function go(){var s=r(S),o=[s];while(o.length<3){var x=r(S);if(x[2]===s[2]&&o.every(function(y){return y[1]!==x[1]}))o.push(x)}o.sort(function(){return Math.random()-.5});b.textContent='';var i=new Image(110,110);i.src='/assets/pdr/signs/'+s[0]+'.svg';i.alt='Дорожній знак';i.style.margin='0 auto 12px';b.appendChild(i);
o.forEach(function(x){var t=document.createElement('button');t.type='button';t.textContent=x[1];t.onclick=function(){b.querySelectorAll('button').forEach(function(z){z.disabled=true;if(z.textContent===s[1])z.classList.add('ok')});n++;if(x===s)ok++;else t.classList.add('no');var g=document.createElement('button');g.type='button';g.textContent='Правильно '+ok+' з '+n+'. Наступний знак';g.onclick=go;b.appendChild(g);g.focus()};b.appendChild(t)})}go()})();'''

def signs():
    by = {g[0]: [s for s in SIGNS if s['group'] == g[0]] for g in GROUPS}
    canon = '/pdr/dorozhni-znaky/'; title = f'Дорожні знаки України 2027: {len(SIGNS)} знаки з назвами'
    desc = 'Дорожні знаки України з назвами, номерами й поясненнями: попереджувальні, заборонні, наказові, пріоритету, інформаційно-вказівні, сервісу. Вікторина для перевірки.'
    c, cld = crumbs([HOME, ('Дорожні знаки', canon)])
    body = f'{c}<h1>Дорожні знаки України</h1><p class="muted small">Оновлено: {UPD_TEXT}</p><p>Каталог із {len(SIGNS)} знаків за розділом 33 Правил дорожнього руху. Натисніть знак, щоб прочитати, що він означає. Про знаки в іспитовій базі найбільше питань: {D["signq"]}.</p>'
    body += '<h2>Вікторина: вгадайте знак</h2><div class="q" id="sq" style="max-width:520px"></div>'
    for g, slug, name, lead in GROUPS:
        body += f'<h2 id="{slug}">{name}</h2><p>{e(lead)} <a href="{canon}{slug}/">{name}: усі {len(by[g])} з поясненнями</a>.</p><div class="sg">' + ''.join(f'<a href="{canon}{slug}/#z{s["id"]}">{img(s, 64)}{s["id"]} {e(s["name"])}</a>' for s in by[g]) + '</div>'
    data = json.dumps([[s['id'].replace('.', '_'), s['name'], s['group']] for s in SIGNS if s['group'] != 'Таблички'], ensure_ascii=False)
    foot = ('<h2>Корисне</h2><ul><li><a href="/pdr/testy/">Тести ПДР онлайн</a></li><li><a href="/pdr/dorozhnia-rozmitka/">Дорожня розмітка</a></li><li><a href="/pdr/syhnaly-rehuliuvalnyka/">Сигнали регулювальника</a></li></ul>'
            '<p class="small muted">Знаки намальовано нами за описом у Правилах, тому дрібні деталі можуть відрізнятися від державного стандарту. У каталозі є не всі різновиди знаків. «Тести ПДР» неофіційний застосунок.</p>')
    app = cta('У застосунку «Тести ПДР» знаки можна вчити віджетом на екрані блокування: щогодини новий знак. Каталог, вікторина й віджети безкоштовні.')
    out(canon, title, desc, body + app + foot + f'<script type="application/json" id="sd">{data}</script>', [resource_ld(title, desc, canon, 'Ref'), cld], QUIZ_JS)
    for g, slug, name, lead in GROUPS:
        u = f'{canon}{slug}/'; ss = by[g]; t = f'{name} України: назви й значення'
        d = f'{name} з малюнками, номерами й поясненнями за Правилами дорожнього руху України. Усього {len(ss)} у каталозі.'
        c, cld = crumbs([HOME, ('Дорожні знаки', canon), (name, u)])
        b = f'{c}<h1>{name}</h1><p>{e(lead)}</p>' + ''.join(f'<div class="sign" id="z{s["id"]}">{img(s, 84)}<div><h3>{s["id"]} {e(s["name"])}</h3><p>{e(s["text"])}</p></div></div>' for s in ss)
        b += app + '<h2>Інші групи знаків</h2><ul>' + ''.join(f'<li><a href="{canon}{x[1]}/">{x[2]}</a></li>' for x in GROUPS if x[1] != slug) + '</ul>' + foot
        out(u, t, d, b, [resource_ld(t, d, u, 'Ref'), cld])

def mimg(m): return f'<img src="/assets/pdr/marks/{m["id"].replace(".", "_")}.svg" alt="Розмітка {m["id"]} {e(m["name"])}" width="64" height="64" loading="lazy">'
def marks():
    canon = '/pdr/dorozhnia-rozmitka/'; title = 'Дорожня розмітка: що означає кожна лінія'
    desc = 'Суцільна, подвійна суцільна, переривчаста, жовта лінія, стоп-лінія й «зебра»: що дозволено й заборонено. Коротко і текстом Правил дорожнього руху України.'
    c, cld = crumbs([HOME, ('Дорожня розмітка', canon)])
    faq = [(f'Що означає {m["name"][0].lower() + m["name"][1:]} ({m["id"]})?', m['short']) for m in MARKS if m['id'] in ('1.1', '1.3', '1.4', '1.5', '1.11', '1.12')]
    fh, fld = faq_block(faq)
    body = (f'{c}<h1>Дорожня розмітка: що означає кожна лінія</h1><p class="muted small">Оновлено: {UPD_TEXT}</p><p>{len(MARKS)} ліній і позначок із розділу 34 Правил. У таблиці коротко, що робити водієві, нижче повний текст Правил.</p>'
            '<div class="tbl"><table><tr><th>Номер</th><th>Розмітка</th><th>Що робити</th></tr>' + ''.join(f'<tr><td>{mimg(m)}{m["id"]}</td><td>{e(m["name"])}</td><td>{e(m["short"])}</td></tr>' for m in MARKS) + '</table></div>'
            + cta('Розмітку, знаки й регулювальника можна вивчити в безкоштовному довіднику застосунку «Тести ПДР».') + '<h2>Текст Правил</h2>'
            + ''.join(f'<h3>{m["id"]} {e(m["name"])}</h3><p>{e(m["text"])}</p>' for m in MARKS) + fh
            + '<h2>Корисне</h2><ul><li><a href="/pdr/dorozhni-znaky/">Дорожні знаки України</a></li><li><a href="/pdr/testy/">Тести ПДР онлайн</a></li></ul><p class="small muted">Стовпчик «Що робити» написали ми своїми словами. Точне формулювання дивіться в тексті Правил.</p>')
    out(canon, title, desc, body, [resource_ld(title, desc, canon, 'Ref'), cld, fld])

if __name__ == '__main__':
    hub()
    for t in T: topic_page(t)
    for t in CAT: cat_page(t)
    signs(); marks()
