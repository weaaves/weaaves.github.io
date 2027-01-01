# Word list pages (level A1/A2 and topics). Run: python3 blinkwords/build_wordlists.py (or studio/build.py)
# Data: blinkwords/data/words.json, exported from the app: [level, topic, {lang: [word, ipa]}]
import json, pathlib, sys
R = pathlib.Path(__file__).parent
sys.path.insert(0, str(R.parent / 'studio'))
import core
e = core.e
APP = core.BY_SLUG['blinkwords']
W = json.loads((R / 'data/words.json').read_text())
UPDATED = '2027-01-01'
TOPICS = json.loads((R / 'data/topics.json').read_text())
# per UI language: labels; {n} words, {l} target language
U = {
 'uk': dict(word='Слово', ipa='Транскрипція', tr='Переклад', hide='Сховати переклад', show='Показати переклад', tip='Торкніться рядка, щоб побачити переклад.', topics='Теми', how='Як вчити цей список', q='Часті запитання', more='Ще списки слів', upd='Оновлено: 1 січня 2027', level='Рівень', lists='Списки слів',
  note='Це добірка розробника Blink Words, а не офіційний список CEFR чи іспиту.', btn='Завантажити Blink Words',
  cta='Ці самі слова можна бачити на екрані блокування iPhone: віджет Blink Words показує слово, транскрипцію й переклад щоразу, як ви берете телефон.',
  steps=['Візьміть одну тему, 10–15 слів, і прочитайте їх уголос.', 'Сховайте переклад кнопкою вгорі й спробуйте пригадати кожне слово.', 'Повторіть ту саму тему завтра й через кілька днів. Коротке повторення дає більше, ніж один довгий вечір.', 'Складіть із новими словами по одному реченню про себе.']),
 'en': dict(word='Word', ipa='Pronunciation', tr='English', hide='Hide translations', show='Show translations', tip='Tap a row to reveal its translation.', topics='Topics', how='How to learn this list', q='Common questions', more='More word lists', upd='Updated 1 January 2027', level='Level', lists='Word lists',
  note='This is a selection by the developer of Blink Words, not an official CEFR or exam list.', btn='Get Blink Words',
  cta='You can see these same words on your iPhone Lock Screen: the Blink Words widget shows a word, its pronunciation and translation every time you pick up your phone.',
  steps=['Take one topic, 10–15 words, and read them aloud.', 'Hide the translations with the button above and try to recall each word.', 'Repeat the same topic tomorrow and again a few days later. Short repeats beat one long evening.', 'Write one sentence about yourself with each new word.']),
 'de': dict(word='Wort', ipa='Lautschrift', tr='Übersetzung', hide='Übersetzung ausblenden', show='Übersetzung einblenden', tip='Tippe auf eine Zeile, um die Übersetzung zu sehen.', topics='Themen', how='So lernst du die Liste', q='Häufige Fragen', more='Weitere Wortlisten', upd='Aktualisiert am 1. Januar 2027', level='Niveau', lists='Wortlisten',
  note='Das ist eine Auswahl des Entwicklers von Blink Words, keine offizielle GER- oder Prüfungsliste.', btn='Blink Words laden',
  cta='Dieselben Wörter kannst du auf dem iPhone-Sperrbildschirm sehen: Das Widget von Blink Words zeigt bei jedem Blick ein Wort mit Lautschrift und Übersetzung.',
  steps=['Nimm ein Thema mit 10–15 Wörtern und lies sie laut vor.', 'Blende die Übersetzungen aus und versuche, dich an jedes Wort zu erinnern.', 'Wiederhole dasselbe Thema morgen und noch einmal nach ein paar Tagen.', 'Schreib mit jedem neuen Wort einen Satz über dich.']),
 'pl': dict(word='Słowo', ipa='Wymowa', tr='Tłumaczenie', hide='Ukryj tłumaczenia', show='Pokaż tłumaczenia', tip='Dotknij wiersza, aby zobaczyć tłumaczenie.', topics='Tematy', how='Jak uczyć się z tej listy', q='Częste pytania', more='Więcej list słówek', upd='Zaktualizowano 1 stycznia 2027', level='Poziom', lists='Listy słówek',
  note='To wybór twórcy Blink Words, a nie oficjalna lista CEFR ani egzaminacyjna.', btn='Pobierz Blink Words',
  cta='Te same słówka możesz widzieć na ekranie blokady iPhone’a: widżet Blink Words pokazuje słowo, wymowę i tłumaczenie za każdym razem, gdy sięgasz po telefon.',
  steps=['Wybierz jeden temat, 10–15 słówek, i przeczytaj je na głos.', 'Ukryj tłumaczenia przyciskiem u góry i spróbuj przypomnieć sobie każde słowo.', 'Powtórz ten sam temat jutro i jeszcze raz po kilku dniach.', 'Ułóż z każdym nowym słowem jedno zdanie o sobie.']),
 'es': dict(word='Palabra', ipa='Pronunciación', tr='Traducción', hide='Ocultar traducción', show='Mostrar traducción', tip='Toca una fila para ver su traducción.', topics='Temas', how='Cómo aprender esta lista', q='Preguntas frecuentes', more='Más listas de palabras', upd='Actualizado el 1 de enero de 2027', level='Nivel', lists='Listas de palabras',
  note='Es una selección del desarrollador de Blink Words, no una lista oficial del MCER ni de un examen.', btn='Descargar Blink Words',
  cta='Puedes ver estas mismas palabras en la pantalla de bloqueo del iPhone: el widget de Blink Words muestra la palabra, su pronunciación y la traducción cada vez que coges el móvil.',
  steps=['Elige un tema, de 10 a 15 palabras, y léelas en voz alta.', 'Oculta la traducción con el botón de arriba e intenta recordar cada palabra.', 'Repite el mismo tema mañana y otra vez a los pocos días.', 'Escribe una frase sobre ti con cada palabra nueva.']),
 'fr': dict(word='Mot', ipa='Prononciation', tr='Traduction', hide='Masquer la traduction', show='Afficher la traduction', tip='Touchez une ligne pour voir la traduction.', topics='Thèmes', how='Comment apprendre cette liste', q='Questions fréquentes', more='Autres listes de mots', upd='Mis à jour le 1er janvier 2027', level='Niveau', lists='Listes de mots',
  note='C’est une sélection du développeur de Blink Words, pas une liste officielle du CECR ou d’un examen.', btn='Télécharger Blink Words',
  cta='Vous pouvez voir ces mêmes mots sur l’écran verrouillé de l’iPhone : le widget Blink Words affiche un mot, sa prononciation et sa traduction chaque fois que vous prenez votre téléphone.',
  steps=['Choisissez un thème, 10 à 15 mots, et lisez-les à voix haute.', 'Masquez la traduction avec le bouton ci-dessus et essayez de retrouver chaque mot.', 'Reprenez le même thème demain, puis quelques jours plus tard.', 'Écrivez une phrase sur vous avec chaque nouveau mot.']),
 'it': dict(word='Parola', ipa='Pronuncia', tr='Traduzione', hide='Nascondi traduzione', show='Mostra traduzione', tip='Tocca una riga per vedere la traduzione.', topics='Argomenti', how='Come imparare questa lista', q='Domande frequenti', more='Altre liste di parole', upd='Aggiornato il 1º gennaio 2027', level='Livello', lists='Liste di parole',
  note='È una selezione dello sviluppatore di Blink Words, non una lista ufficiale del QCER o di un esame.', btn='Scarica Blink Words',
  cta='Puoi vedere le stesse parole sulla schermata di blocco dell’iPhone: il widget di Blink Words mostra una parola, la pronuncia e la traduzione ogni volta che prendi il telefono.',
  steps=['Scegli un argomento, 10–15 parole, e leggile ad alta voce.', 'Nascondi la traduzione con il pulsante in alto e prova a ricordare ogni parola.', 'Ripeti lo stesso argomento domani e di nuovo dopo qualche giorno.', 'Scrivi una frase su di te con ogni parola nuova.']),
 'pt': dict(word='Palavra', ipa='Pronúncia', tr='Tradução', hide='Ocultar tradução', show='Mostrar tradução', tip='Toque em uma linha para ver a tradução.', topics='Temas', how='Como aprender esta lista', q='Perguntas frequentes', more='Mais listas de palavras', upd='Atualizado em 1º de janeiro de 2027', level='Nível', lists='Listas de palavras',
  note='É uma seleção do desenvolvedor do Blink Words, não uma lista oficial do CEFR ou de um exame.', btn='Baixar o Blink Words',
  cta='Você pode ver essas mesmas palavras na tela de bloqueio do iPhone: o widget do Blink Words mostra a palavra, a pronúncia e a tradução sempre que você pega o celular.',
  steps=['Escolha um tema, de 10 a 15 palavras, e leia em voz alta.', 'Oculte a tradução com o botão acima e tente lembrar cada palavra.', 'Repita o mesmo tema amanhã e de novo alguns dias depois.', 'Escreva uma frase sobre você com cada palavra nova.']),
}
P = []
def add(slug, ui, tgt, sel, title, lead, faq, desc=None, group=None):
    P.append(dict(slug=slug, ui=ui, tgt=tgt, sel=sel, title=title, lead=lead, faq=faq, desc=desc or lead, group=group))
A1 = lambda r: r[0] == 'A1'
TOP = lambda t: (lambda r: r[1] == t)
nA1, nA2 = sum(r[0] == 'A1' for r in W), sum(r[0] == 'A2' for r in W)
cnt = lambda t: sum(r[1] == t for r in W)
FREE_UK = ('Чи можна вчити ці слова безкоштовно в застосунку?', 'Так. У Blink Words рівні A1 і A2 безкоштовні для всіх мов. Рівні B1–C1 і тематичні набори відкриває разова покупка, без підписки.')
TOPIC_UK = ('Чи є цей набір у застосунку?', 'Так, у Blink Words для iPhone і Mac. Тематичні набори входять до Premium, це разова покупка без підписки. Рівні A1 і A2 безкоштовні.')
add('uk/anhliiski-slova-a1', 'uk', 'en', A1, f'Англійські слова A1: {nA1} слів із транскрипцією і перекладом',
    f'{nA1} найпотрібніших англійських слів рівня A1 за темами: привітання, родина, їжа, дім, час, дієслова. Кожне слово має транскрипцію й переклад українською.',
    [('Скільки слів потрібно для рівня A1?', 'Єдиної офіційної кількості немає, у різних джерелах орієнтир близько 500 слів. Цей список охоплює основу, з якої зручно починати.'), ('Яка транскрипція в списку?', 'Міжнародна фонетична (IPA), американський варіант вимови.'), FREE_UK], group='en-a1')
add('uk/anhliiski-slova-a2', 'uk', 'en', lambda r: r[0] == 'A2', f'Англійські слова A2: {nA2} слів із транскрипцією і перекладом',
    f'{nA2} англійських слів рівня A2 за темами: подорожі, робота, здоров’я, місто, покупки, техніка. З транскрипцією й перекладом українською.',
    [('Чим A2 відрізняється від A1?', 'На A1 вистачає слів для знайомства й простих фраз. На A2 додаються побутові теми: транспорт, лікар, робота, покупки, плани.'), ('Скільки слів вчити на день?', 'Почніть із 10–15 нових і щодня повертайтеся до вчорашніх. Більше слів без повторення швидко забуваються.'), FREE_UK])
add('uk/anhliiski-slova-podorozhi', 'uk', 'en', TOP('travel'), f'Англійські слова для подорожей: {cnt("travel")} слова з перекладом',
    'Аеропорт, готель, квитки, дорога, кордон: англійські слова, які знадобляться в поїздці, з транскрипцією й перекладом українською.',
    [('З чого почати перед поїздкою?', 'Зі слів рівнів A1 і A2 про аеропорт, готель і дорогу. Слова вищих рівнів можна лишити на потім.'), TOPIC_UK])
add('uk/anhliiski-slova-it', 'uk', 'en', TOP('tech'), f'Англійські слова для IT: {cnt("tech")} слова з перекладом',
    'Базова англійська лексика про техніку, інтернет і розробку: від password і folder до algorithm і encryption. З транскрипцією й перекладом.',
    [('Чи вистачить цих слів для роботи в IT?', 'Це загальна основа, а не професійний словник. Терміни вашої спеціальності краще добирати з документації, з якою ви працюєте.'), TOPIC_UK],
    desc=f'{cnt("tech")} англійських слова про техніку, інтернет і розробку з транскрипцією й перекладом українською. Від рівня A2 до C1.')
add('uk/anhliiski-slova-spivbesida', 'uk', 'en', TOP('career'), f'Англійські слова для співбесіди: {cnt("career")} слова з перекладом',
    'Резюме, досвід, зарплатні очікування, умови роботи: англійська лексика для співбесіди й пошуку роботи з транскрипцією та перекладом.',
    [('Як підготуватися до співбесіди англійською?', 'Виберіть 20–30 слів зі списку, які стосуються вас, і складіть із ними відповіді на типові запитання: про досвід, сильні сторони й причину зміни роботи.'), TOPIC_UK])
add('uk/anhliiski-slova-yizha', 'uk', 'en', TOP('food'), f'Їжа англійською: {cnt("food")} слів із транскрипцією і перекладом',
    'Продукти, страви, напої й посуд англійською. Стане в пригоді в магазині, кафе й на кухні.', [('Які слова про їжу вчити першими?', 'Рівень A1: хліб, вода, молоко, сніданок, обід. Вони трапляються найчастіше й потрібні в кафе та магазині.'), TOPIC_UK])
add('uk/nimetski-slova-a1', 'uk', 'de', A1, f'Німецькі слова A1: {nA1} слів з артиклями і перекладом',
    f'{nA1} німецьких слів рівня A1 за темами, іменники одразу з артиклями der, die, das. З транскрипцією й перекладом українською.',
    [('Чому вчити німецькі слова разом з артиклем?', 'Артикль показує рід, а від нього залежать відмінювання й закінчення прикметників. Вивчити одразу легше, ніж пригадувати потім.'), ('Чи підійде список для Goethe-Zertifikat A1?', 'Як додаткова практика так, але офіційний список слів публікує Goethe-Institut, звіряйтеся з ним.'), FREE_UK])
add('uk/polski-slova-a1', 'uk', 'pl', A1, f'Польські слова A1: {nA1} слів з вимовою і перекладом',
    f'{nA1} польських слів рівня A1 для початківців: привітання, місто, робота, їжа, час. З транскрипцією й перекладом українською.',
    [('Чи легко українцям вивчити польську?', 'Багато слів схожі, тому розуміти польську українці починають швидко. Обережно з оманливо схожими словами: вони звучать знайомо, але означають інше.'), FREE_UK])
EN_A1 = {
 'de': ('de/englisch-vokabeln-a1', f'Englisch Vokabeln A1: {nA1} Wörter mit Lautschrift und Übersetzung', f'{nA1} englische Wörter für Anfänger (Niveau A1), nach Themen geordnet: Familie, Essen, Zuhause, Zeit, Verben. Mit Lautschrift und deutscher Übersetzung.',
   [('Wie viele Wörter pro Tag sind sinnvoll?', 'Für den Anfang reichen 10 bis 15 neue Wörter am Tag, wenn du die vom Vortag wiederholst.'), ('Gibt es die Liste in der App kostenlos?', 'Ja. In Blink Words sind die Niveaus A1 und A2 kostenlos. B1–C1 und Themen schaltet ein Einmalkauf frei, kein Abo.')]),
 'pl': ('pl/angielskie-slowka-a1', f'Angielskie słówka A1: {nA1} słów z wymową i tłumaczeniem', f'{nA1} angielskich słówek dla początkujących (poziom A1) według tematów: rodzina, jedzenie, dom, czas, czasowniki. Z wymową IPA i polskim tłumaczeniem.',
   [('Ile słówek dziennie warto się uczyć?', 'Na początek wystarczy 10–15 nowych dziennie, pod warunkiem że powtarzasz te z poprzednich dni.'), ('Czy ta lista jest w aplikacji za darmo?', 'Tak. W Blink Words poziomy A1 i A2 są bezpłatne. B1–C1 i tematy odblokowuje jednorazowy zakup, bez abonamentu.')]),
 'es': ('es/palabras-en-ingles-a1', f'Palabras en inglés A1: {nA1} palabras con pronunciación y traducción', f'{nA1} palabras básicas en inglés (nivel A1) por temas: familia, comida, casa, tiempo, verbos. Con pronunciación IPA y traducción al español.',
   [('¿Cuántas palabras aprender al día?', 'Para empezar bastan 10 o 15 nuevas al día, siempre que repases las de los días anteriores.'), ('¿Está esta lista gratis en la app?', 'Sí. En Blink Words los niveles A1 y A2 son gratis. B1–C1 y los temas se desbloquean con una compra única, sin suscripción.')]),
 'fr': ('fr/vocabulaire-anglais-a1', f'Vocabulaire anglais A1 : {nA1} mots avec prononciation et traduction', f'{nA1} mots d’anglais pour débutants (niveau A1), classés par thème : famille, nourriture, maison, temps, verbes. Avec prononciation API et traduction française.',
   [('Combien de mots apprendre par jour ?', 'Pour commencer, 10 à 15 nouveaux mots par jour suffisent, à condition de revoir ceux des jours précédents.'), ('Cette liste est-elle gratuite dans l’app ?', 'Oui. Dans Blink Words, les niveaux A1 et A2 sont gratuits. B1–C1 et les thèmes se débloquent par un achat unique, sans abonnement.')]),
 'it': ('it/vocaboli-inglesi-a1', f'Vocaboli inglesi A1: {nA1} parole con pronuncia e traduzione', f'{nA1} parole inglesi per principianti (livello A1) divise per argomento: famiglia, cibo, casa, tempo, verbi. Con pronuncia IPA e traduzione italiana.',
   [('Quante parole imparare al giorno?', 'Per iniziare bastano 10–15 parole nuove al giorno, a patto di ripassare quelle dei giorni precedenti.'), ('La lista è gratis nell’app?', 'Sì. In Blink Words i livelli A1 e A2 sono gratuiti. B1–C1 e gli argomenti si sbloccano con un acquisto unico, senza abbonamento.')]),
 'pt': ('pt/palavras-em-ingles-a1', f'Palavras em inglês A1: {nA1} palavras com pronúncia e tradução', f'{nA1} palavras em inglês para iniciantes (nível A1) por tema: família, comida, casa, tempo, verbos. Com pronúncia IPA e tradução em português.',
   [('Quantas palavras aprender por dia?', 'Para começar, 10 a 15 palavras novas por dia bastam, desde que você revise as dos dias anteriores.'), ('A lista é grátis no app?', 'Sim. No Blink Words os níveis A1 e A2 são gratuitos. B1–C1 e os temas são liberados com uma compra única, sem assinatura.')]),
}
for ui, (slug, title, lead, faq) in EN_A1.items():
    add(slug, ui, 'en', A1, title, lead, faq, group='en-a1')
FREE_EN = ('Are these words free in the app?', 'Yes. In Blink Words levels A1 and A2 are free in every language. B1–C1 and topics are unlocked by a one-time purchase, not a subscription.')
for tgt, name, extra, q in [
  ('de', 'German', 'Nouns come with their article: der, die or das.', ('Why learn German nouns with the article?', 'The article shows the gender, which affects cases and adjective endings. Learning both at once is easier than adding the gender later.')),
  ('es', 'Spanish', 'Nouns come with el or la.', ('Is this Spanish from Spain or Latin America?', 'Most A1 words are the same everywhere. A few everyday words differ by country, such as gafas (Spain) and lentes or anteojos (parts of Latin America).')),
  ('fr', 'French', 'Nouns come with le, la or l’.', ('Why is French pronunciation shown in IPA?', 'French spelling keeps many silent letters, so the phonetic line shows what you actually say.')),
  ('it', 'Italian', 'Nouns come with their article: il, lo, la or l’.', ('Is Italian pronunciation hard?', 'It is mostly regular: once you know the rules for c, g and double consonants, you can read new words aloud.')),
  ('pl', 'Polish', 'The phonetic line helps with sz, cz, ś and ł.', ('Is Polish spelling consistent?', 'Yes, mostly. Combinations like sz, cz and rz look unusual, but each is read the same way almost every time, and the stress usually falls on the second-to-last syllable.')),
  ('pt', 'Portuguese', 'The list uses Brazilian Portuguese.', ('Is this Brazilian or European Portuguese?', 'Brazilian. Most A1 words are the same in Portugal, but pronunciation and some everyday words differ.')),
  ('uk', 'Ukrainian', 'The phonetic line shows the stress, which Ukrainian spelling does not mark.', ('Do I need to know Cyrillic first?', 'It helps a lot, and the alphabet has 33 letters, so many people learn it in a few days. Until then you can use the phonetic line.')),
]:
    add(f'{name.lower()}-words-a1', 'en', tgt, A1, f'{name} A1 vocabulary: {nA1} words with pronunciation',
        f'{nA1} basic {name} words for beginners, sorted by topic: greetings, family, food, home, time and common verbs. {extra} Each word has IPA pronunciation and an English translation.', [q, FREE_EN])

CSS = '''.wl td:nth-child(1){font-weight:600;color:var(--hi);width:36%}.wl td:nth-child(2){color:var(--muted);width:30%}.wl.hid tr:not(.on) td:nth-child(3){color:transparent;background:rgba(255,255,255,.05)}.wl tr{cursor:default}.wl.hid tr{cursor:pointer}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0}.chips a{border:1px solid var(--line);border-radius:999px;padding:5px 13px;font-size:14px;text-decoration:none}.bar2{position:sticky;top:62px;z-index:3;padding:10px 0;background:var(--bg)}.bar2 button{font:inherit;font-size:14px;font-weight:600;border:1px solid var(--line);background:#17142c;color:var(--hi);border-radius:12px;padding:9px 16px;cursor:pointer}h2[id]{scroll-margin-top:130px}@media(max-width:640px){.wl td,.wl th{padding:7px 7px;font-size:14px}}'''
JS = '''(function(){var b=document.getElementById('tg'),w=document.getElementById('wl');b.addEventListener('click',function(){var h=w.classList.toggle('hid');b.textContent=h?b.dataset.s:b.dataset.h;document.getElementById('tip').hidden=!h;w.querySelectorAll('tr.on').forEach(function(r){r.classList.remove('on')})});
w.addEventListener('click',function(ev){var r=ev.target.closest('tr');if(r&&w.classList.contains('hid'))r.classList.toggle('on')})})();'''

def render(p):
    u, ui, tgt = U[p['ui']], p['ui'], p['tgt']
    rows = [r for r in W if p['sel'](r)]
    by_topic = len({r[1] for r in rows}) > 1
    groups = {}
    for r in rows: groups.setdefault(r[1] if by_topic else r[0], []).append(r)
    order = sorted(groups) if not by_topic else sorted(groups, key=lambda t: -len(groups[t]))
    if by_topic:   # a group of one or two words does not deserve its own table
        small = [t for t in order if len(groups[t]) < 4]
        for t in small: groups.setdefault('basics', []).extend(groups.pop(t))
        order = [t for t in order if t in groups]
    name = lambda g: TOPICS[ui][g] if by_topic else f'{u["level"]} {g}'
    tables = ''.join(f'<h2 id="{g}">{e(name(g))}</h2><table><tr><th>{e(u["word"])}</th><th>{e(u["ipa"])}</th><th>{e(u["tr"])}</th></tr>'
        + ''.join(f'<tr><td lang="{tgt}">{e(r[2][tgt][0])}</td><td>[{e(r[2][tgt][1])}]</td><td>{e(r[2][ui][0])}</td></tr>' for r in groups[g]) + '</table>' for g in order)
    canon = f'/blinkwords/{p["slug"]}/'
    alts = [(x['ui'], f'/blinkwords/{x["slug"]}/') for x in P if p['group'] and x['group'] == p['group']] or [(ui, canon)]
    chips = '<div class="chips">' + ''.join(f'<a href="#{g}">{e(name(g))} · {len(groups[g])}</a>' for g in order) + '</div>'
    more = [x for x in P if x['ui'] == ui and x is not p]
    landing = core.app_url(APP, ui)
    body = (f'<h1>{e(p["title"])}</h1><p class="muted small">{e(u["upd"])}</p><p>{e(p["lead"])}</p>{chips}'
            f'<div class="card"><p>{e(u["cta"])}</p>{core.store_button(APP, ui) if ui in ("en", "uk") else store(u["btn"])}</div>'
            f'<div class="bar2"><button type="button" id="tg" data-h="{e(u["hide"])}" data-s="{e(u["show"])}">{e(u["hide"])}</button> <span id="tip" class="small muted" hidden>{e(u["tip"])}</span></div><div id="wl" class="wl">{tables}</div>'
            f'<h2>{e(u["how"])}</h2><ol>' + ''.join(f'<li>{e(s)}</li>' for s in u['steps']) + '</ol>'
            f'<h2>{e(u["q"])}</h2>' + ''.join(f'<h3>{e(q)}</h3><p>{e(a)}</p>' for q, a in p['faq'])
            + (f'<h2>{e(u["more"])}</h2><ul>' + ''.join(f'<li><a href="/blinkwords/{x["slug"]}/">{e(x["title"])}</a></li>' for x in more) + '</ul>' if more else '')
            + f'<p><a href="{landing}">Blink Words</a></p><p class="small muted">{e(u["note"])}</p>')
    ld = [{'@context': 'https://schema.org', '@type': 'LearningResource', 'name': p['title'], 'description': p['desc'], 'inLanguage': ui, 'url': core.BASE + canon, 'dateModified': UPDATED,
           'isAccessibleForFree': True, 'learningResourceType': 'Vocabulary list', 'teaches': core.LANG_NAMES[tgt], 'author': {'@type': 'Person', 'name': core.OWNER, 'url': core.BASE + '/'}},
          {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in p['faq']]}]
    core.write(canon.lstrip('/') + 'index.html', core.page(title=p['title'], desc=p['desc'], lang=ui, canonical=canon, body=body, app=APP, alternates=alts, ld=ld, lang_links=alts, extra_css=CSS, script=JS))
    print('wrote', canon, len(rows))

def store(text): return f'<a class="btn" href="{core.appstore_url(APP)}">{core.APPLE_SVG}{e(text)}</a>'

if __name__ == '__main__':
    for p in P: render(p)
