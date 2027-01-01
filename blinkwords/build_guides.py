# Builds standalone guide pages (one language per page, own URL) + llms.txt + sitemap/robots.
# Run: python3 blinkwords/build_guides.py
import html, json, os

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(ROOT)
BASE = "https://lisetskyi.com/blinkwords/"
APPSTORE = "https://apps.apple.com/app/id6844718974"
UPDATED = "2026-12-13"
TODAY = "2026-12-23"

CSS = """
:root{color-scheme:light dark;--bg:#f6f5fb;--fg:#1b1830;--muted:#625e78;--card:#fff;--line:#e4e1ef;--accent:#6d4aff}
@media(prefers-color-scheme:dark){:root{--bg:#0f0d1a;--fg:#ecebf5;--muted:#a19cb8;--card:#1a1729;--line:#2c2842;--accent:#a996ff}}
*{box-sizing:border-box}body{margin:0;font:16px/1.65 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;background:var(--bg);color:var(--fg)}
main{max-width:760px;margin:0 auto;padding:24px 20px 64px}
.brand{font-weight:800;font-size:20px;color:var(--fg);text-decoration:none}
h1{font-size:30px;line-height:1.25;margin:28px 0 6px}h2{font-size:21px;margin:32px 0 6px}h3{font-size:17px;margin:20px 0 2px}
.muted{color:var(--muted);font-size:14px}a{color:var(--accent)}
.card{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:16px 18px;margin:16px 0}
ul,ol{padding-left:22px}li{margin:5px 0}
table{border-collapse:collapse;width:100%;font-size:15px;margin:12px 0}th,td{border:1px solid var(--line);padding:7px 9px;text-align:left;vertical-align:top}
th{background:var(--card)}
.cta{display:inline-block;background:var(--accent);color:#fff;text-decoration:none;font-weight:600;padding:10px 18px;border-radius:12px}
footer{margin-top:40px;color:var(--muted);font-size:13px}
"""

def e(s): return html.escape(s)

LBL = {
 "en": dict(q="Questions", more="More guides", upd="Updated", support="Support",
            dates={"2026-12-13": "13 December 2026", "2026-12-21": "21 December 2026", "2026-12-23": "23 December 2026", "2026-12-30": "30 December 2026"}),
 "uk": dict(q="Питання", more="Ще інструкції", upd="Оновлено", support="Підтримка",
            dates={"2026-12-13": "13 грудня 2026", "2026-12-21": "21 грудня 2026", "2026-12-23": "23 грудня 2026", "2026-12-30": "30 грудня 2026"}),
 "de": dict(q="Fragen", more="Weitere Anleitungen", upd="Aktualisiert", support="Support",
            dates={"2026-12-21": "21. Dezember 2026"}),
 "es": dict(q="Preguntas", more="Más guías", upd="Actualizado", support="Soporte", dates={"2027-01-01": "1 de enero de 2027"}),
 "fr": dict(q="Questions", more="Autres guides", upd="Mis à jour", support="Assistance", dates={"2027-01-01": "1er janvier 2027"}),
 "it": dict(q="Domande", more="Altre guide", upd="Aggiornato", support="Assistenza", dates={"2027-01-01": "1º gennaio 2027"}),
 "pt": dict(q="Perguntas", more="Mais guias", upd="Atualizado", support="Suporte", dates={"2027-01-01": "1º de janeiro de 2027"}),
 "pl": dict(q="Pytania", more="Więcej poradników", upd="Zaktualizowano", support="Pomoc",
            dates={"2026-12-21": "21 grudnia 2026"}),
}

# Each guide: slug, lang, alt (slug of the same guide in the other language), title, description, blocks, faq
# blocks: list of ("p", text) | ("h2", text) | ("ul", [..]) | ("ol", [..]) | ("table", header, rows) | ("card", text) | ("cta", text) | ("html", raw)
G = []

G.append(dict(
 slug="learn-words-on-lock-screen", lang="en", alt=("uk/slova-na-ekrani-blokuvannia","uk"),
 title="How to learn vocabulary on your iPhone Lock Screen",
 desc="A step-by-step guide to learning foreign words passively from the iPhone Lock Screen with a vocabulary widget: setup, settings and tips that actually help words stick.",
 blocks=[
  ("p", "You look at your phone many times a day: to check the time, a message or a notification. Each of those glances can show you one foreign word with its pronunciation and translation. That is the whole idea of learning vocabulary from the Lock Screen: no lessons to schedule, no app to open, just short repeated encounters with new words."),
  ("p", "Short, repeated contact with a word over several days is what helps it move into long-term memory, the same principle behind spaced repetition. A Lock Screen widget gives you that contact for free, as part of something you already do."),
  ("h2", "What you need"),
  ("ul", ["An iPhone with iOS 17 or later (interactive Lock Screen widgets need it).",
          "A vocabulary app with a Lock Screen widget. In this guide we use Blink Words, which we make; the steps are similar in other widget apps."]),
  ("h2", "Step by step"),
  ("ol", ["Install the app and choose two languages: the one you speak and the one you learn. In Blink Words any pair of 8 languages works: English, Ukrainian, German, Spanish, French, Polish, Italian and Portuguese.",
          "Pick your level. Start one level below where you feel comfortable (for example A2 if you think you are B1). Easy words at first keep the habit going.",
          "Add the widget: lock your iPhone, touch and hold the Lock Screen, tap Customize → Lock Screen, tap the widget area under the clock and choose the vocabulary widget.",
          "Set how often the word changes. Every 15–30 minutes is a good start; you can also pause words at night.",
          "Use the buttons on the widget. Tap “I know it” for a word you already know so it stops coming back, and “next” to see another one.",
          "Once a day, take a one-minute review in the app. A short quiz on the words you saw on the widget is what turns “seen it” into “remember it”."]),
  ("h2", "Tips that make it work"),
  ("ul", ["Read the word out loud, or tap to hear it. Saying a word is a stronger memory trace than only seeing it.",
          "Try guess mode: the word appears first and the translation a little later, so you test yourself every time.",
          "Learn by topic when you have a goal: travel before a trip, business or job-interview words before a new job.",
          "Hide known words without guilt. The fewer easy words you see, the more time goes to new ones.",
          "Keep one language pair at a time. Switching between several languages slows all of them down."]),
  ("h2", "Limits worth knowing"),
  ("ul", ["iOS decides exactly when widgets refresh. Good apps plan words in advance so the word still changes, but Low Power Mode can make updates slower.",
          "A widget builds vocabulary; it does not teach grammar or speaking. It works best alongside reading, listening or a course."]),
  ("cta", "Get Blink Words on the App Store"),
 ],
 faq=[("Can I learn words without opening an app?", "Yes. A Lock Screen widget shows a new word with its transcription and translation whenever you look at your phone, and buttons on the widget let you mark it as known or skip it."),
      ("Which iPhones support Lock Screen vocabulary widgets?", "Lock Screen widgets work on iPhones with iOS 16 or later; interactive widgets with buttons need iOS 17 or later. Blink Words requires iOS 17."),
      ("Does it work offline?", "In Blink Words, yes: all words are inside the app, so the widget works without internet."),
      ("Is Blink Words free?", "Levels A1 and A2 (about 1,000 words) are free in all languages. Premium is a one-time purchase, not a subscription, and adds levels B1–C1, topics, guess mode and all widget styles.")]))

G.append(dict(
 slug="uk/slova-na-ekrani-blokuvannia", lang="uk", alt=("learn-words-on-lock-screen","en"),
 title="Як вчити англійські слова з екрана блокування iPhone",
 desc="Покрокова інструкція: як вивчати іноземні слова з екрана блокування iPhone за допомогою віджета. Налаштування, поради й обмеження.",
 blocks=[
  ("p", "Ми дивимося на телефон десятки разів на день: щоб глянути на годинник, повідомлення чи сповіщення. Кожен такий погляд може показати одне іноземне слово з вимовою та перекладом. У цьому вся ідея вивчення слів з екрана блокування: не треба планувати уроки чи відкривати застосунок, просто короткі повторні зустрічі з новими словами."),
  ("p", "Саме короткий повторний контакт зі словом протягом кількох днів допомагає йому перейти в довготривалу пам'ять. На цьому принципі побудоване інтервальне повторення. Віджет на екрані блокування дає такий контакт без зусиль, у межах того, що ви й так робите."),
  ("h2", "Що потрібно"),
  ("ul", ["iPhone з iOS 17 або новішою (інтерактивні віджети на екрані блокування працюють з неї).",
          "Застосунок для слів із віджетом для екрана блокування. У цій інструкції приклад на Blink Words, який робимо ми; в інших застосунках кроки схожі."]),
  ("h2", "Крок за кроком"),
  ("ol", ["Встановіть застосунок і оберіть дві мови: якою говорите і яку вчите. У Blink Words працює будь-яка пара з 8 мов: англійська, українська, німецька, іспанська, французька, польська, італійська й португальська.",
          "Оберіть рівень. Почніть на рівень нижче, ніж здається (наприклад A2, якщо думаєте, що у вас B1). Легші слова на старті допомагають не кинути.",
          "Додайте віджет: заблокуйте iPhone, натисніть і утримуйте екран блокування, торкніться «Налаштувати» → «Екран блокування», торкніться області віджетів під годинником і оберіть віджет зі словами.",
          "Налаштуйте, як часто змінюється слово. Для початку добре підходить кожні 15–30 хвилин; на ніч слова можна поставити на паузу.",
          "Користуйтеся кнопками на віджеті: «знаю», щоб знайоме слово більше не з'являлося, і «далі», щоб побачити наступне.",
          "Раз на день пройдіть хвилинне повторення в застосунку. Короткий тест на слова з віджета перетворює «бачив» на «пам'ятаю»."]),
  ("h2", "Поради, які справді допомагають"),
  ("ul", ["Промовляйте слово вголос або слухайте вимову. Сказане слово запам'ятовується краще, ніж просто побачене.",
          "Спробуйте режим «вгадай»: спершу слово, переклад трохи пізніше. Так ви щоразу перевіряєте себе.",
          "Вчіть за темами, коли є мета: подорожі перед поїздкою, бізнес і співбесіди перед новою роботою.",
          "Сміливо прибирайте знайомі слова. Що менше легких слів, то більше часу на нові.",
          "Тримайте одну мовну пару. Коли перемикаєтеся між кількома мовами, повільніше йдуть усі."]),
  ("h2", "Обмеження, про які варто знати"),
  ("ul", ["Коли саме оновлюється віджет, вирішує iOS. Хороші застосунки планують слова наперед, тож вони все одно змінюються, але режим енергозбереження може сповільнювати оновлення.",
          "Віджет поповнює словниковий запас, але не вчить граматики й розмови. Найкраще працює разом із читанням, слуханням чи курсом."]),
  ("cta", "Завантажити Blink Words в App Store"),
 ],
 faq=[("Чи можна вчити слова, не відкриваючи застосунок?", "Так. Віджет на екрані блокування показує нове слово з транскрипцією й перекладом щоразу, коли ви дивитеся на телефон, а кнопки на віджеті дозволяють позначити слово як знайоме або пропустити."),
      ("Які iPhone підтримують віджети зі словами на екрані блокування?", "Віджети на екрані блокування працюють з iOS 16, а інтерактивні віджети з кнопками — з iOS 17. Blink Words потребує iOS 17."),
      ("Чи працює без інтернету?", "У Blink Words так: усі слова вже в застосунку, тож віджет працює офлайн."),
      ("Blink Words безкоштовний?", "Рівні A1 і A2 (близько 1000 слів) безкоштовні всіма мовами. Premium — разова покупка, а не підписка: рівні B1–C1, теми, режим «вгадай» і всі стилі віджета.")]))

CMP_EN = [
 ("Blink Words (ours)", "Lock Screen + Home Screen, buttons on the widget", "8, any pair", "A1–A2 free; one-time Premium", APPSTORE),
 ("Lingo Widget: Daily Vocabulary", "Home Screen + Lock Screen flashcards", "30 (per its App Store page)", "Free with in-app purchases", "https://apps.apple.com/app/id6740177041"),
 ("Lock Learn", "Lock Screen, word changes every 10 minutes", "Your own word lists", "Up to 20 words free", "https://apps.apple.com/app/id6778682190"),
 ("Vocab Vault Pro", "Lock Screen with spaced repetition", "5", "Free, no ads (per its App Store page)", "https://apps.apple.com/us/app/id6759111391"),
 ("Vocabulary – Learn words daily", "Word of the day on the Lock Screen, games", "English vocabulary", "Free with in-app purchases", "https://apps.apple.com/app/1084540807"),
]

def cmp_rows(rows):
    return [[f'<a href="{u}">{e(n)}</a>', e(w), e(l), e(p)] for n, w, l, p, u in rows]

G.append(dict(
 slug="vocabulary-widget-apps", lang="en", alt=("uk/vidzhety-dlia-vyvchennia-sliv","uk"),
 title="Vocabulary widget apps for iPhone: how to choose",
 desc="What to look for in a Lock Screen vocabulary widget app for iPhone, and a short overview of popular options as listed on the App Store in December 2026.",
 blocks=[
  ("card", "Disclosure: this page is written by the developer of Blink Words, one of the apps below. Details about other apps are taken from their App Store pages in December 2026 and may have changed; check the App Store before you decide."),
  ("h2", "What to look for"),
  ("ul", ["<b>Lock Screen, not only Home Screen.</b> You see the Lock Screen far more often, and that is where passive learning happens.",
          "<b>Buttons on the widget.</b> Marking a word as known or skipping it without opening the app saves a lot of taps.",
          "<b>Pronunciation.</b> A transcription (IPA) or audio matters more than it seems, especially for English.",
          "<b>Your language pair.</b> Many apps only teach English. Check that your own language is supported as the translation language.",
          "<b>A way to review.</b> Seeing a word is not the same as remembering it. Short quizzes or spaced repetition close that gap.",
          "<b>Price model.</b> Some apps use subscriptions, others a one-time purchase. Over a year the difference can be large.",
          "<b>Privacy and offline use.</b> A widget that works offline and needs no account is simpler and keeps your data on the phone."]),
  ("h2", "Popular options (December 2026)"),
  ("table", ["App", "Widget", "Languages", "Price model"], "CMP"),
  ("h2", "Which one to pick"),
  ("ul", ["If you want to learn from your own language (for example Ukrainian, Polish or German) into another one, choose an app that supports your pair.",
          "If you are building your own word lists, an app focused on custom lists may suit you better.",
          "If you prefer to pay once, look for apps without a subscription."]),
  ("cta", "Try Blink Words on the App Store"),
 ],
 faq=[("What is a vocabulary widget?", "A widget on the iPhone Lock Screen or Home Screen that shows a foreign word with its translation and changes it during the day, so you learn new words every time you look at your phone."),
      ("Is there a vocabulary widget without a subscription?", "Yes. For example, Blink Words is free for levels A1–A2 and offers Premium as a one-time purchase.")]))

CMP_UK = [
 ("Blink Words (наш)", "Екран блокування + домашній, кнопки на віджеті", "8, будь-яка пара, зокрема українська", "A1–A2 безкоштовно; Premium разово", APPSTORE),
 ("Lingo Widget: Daily Vocabulary", "Картки на домашньому екрані та екрані блокування", "30 (за сторінкою в App Store)", "Безкоштовно з покупками", "https://apps.apple.com/app/id6740177041"),
 ("Lock Learn", "Екран блокування, слово змінюється кожні 10 хвилин", "Власні списки слів", "До 20 слів безкоштовно", "https://apps.apple.com/app/id6778682190"),
 ("Vocab Vault Pro", "Екран блокування з інтервальним повторенням", "5", "Безкоштовно, без реклами (за сторінкою в App Store)", "https://apps.apple.com/us/app/id6759111391"),
 ("Vocabulary – Learn words daily", "Слово дня на екрані блокування, ігри", "Англійські слова", "Безкоштовно з покупками", "https://apps.apple.com/app/1084540807"),
]

G.append(dict(
 slug="uk/vidzhety-dlia-vyvchennia-sliv", lang="uk", alt=("vocabulary-widget-apps","en"),
 title="Віджети для вивчення слів на iPhone: як обрати",
 desc="На що звертати увагу, обираючи застосунок із віджетом для вивчення слів на екрані блокування iPhone, і короткий огляд популярних варіантів станом на грудень 2026.",
 blocks=[
  ("card", "Чесно попереджаємо: цю сторінку написав розробник Blink Words, одного із застосунків у списку. Дані про інші застосунки взято з їхніх сторінок в App Store у грудні 2026 і вони могли змінитися; перевірте в App Store перед вибором."),
  ("h2", "На що звертати увагу"),
  ("ul", ["<b>Екран блокування, а не лише домашній.</b> Екран блокування ви бачите значно частіше, і саме там відбувається «пасивне» навчання.",
          "<b>Кнопки на віджеті.</b> Позначити слово як знайоме чи пропустити, не відкриваючи застосунок, економить багато дотиків.",
          "<b>Вимова.</b> Транскрипція (IPA) або озвучка важливіші, ніж здається, особливо для англійської.",
          "<b>Ваша мовна пара.</b> Багато застосунків перекладають лише з англійської на англійську або не підтримують українську. Перевірте, що переклад буде вашою мовою.",
          "<b>Повторення.</b> Побачити слово ще не означає запам'ятати. Короткі тести чи інтервальне повторення закривають цю прогалину.",
          "<b>Модель оплати.</b> Одні застосунки працюють за підпискою, інші — разова покупка. За рік різниця може бути відчутною.",
          "<b>Приватність і офлайн.</b> Віджет, який працює без інтернету й без акаунта, простіший і тримає ваші дані на телефоні."]),
  ("h2", "Популярні варіанти (грудень 2026)"),
  ("table", ["Застосунок", "Віджет", "Мови", "Оплата"], "CMP"),
  ("h2", "Що обрати"),
  ("ul", ["Якщо хочете вчити англійську (чи іншу мову) з української, обирайте застосунок, де українська підтримується як мова перекладу.",
          "Якщо складаєте власні списки слів, вам може більше підійти застосунок саме для власних списків.",
          "Якщо не хочете підписок, шукайте застосунки з разовою покупкою."]),
  ("cta", "Спробувати Blink Words в App Store"),
 ],
 faq=[("Що таке віджет для вивчення слів?", "Віджет на екрані блокування або домашньому екрані iPhone, який показує іноземне слово з перекладом і змінює його протягом дня, тож ви вчите нові слова щоразу, коли дивитеся на телефон."),
      ("Чи є віджет для слів з українською без підписки?", "Так. Наприклад, Blink Words безкоштовний для рівнів A1–A2, а Premium — разова покупка.")]))

ANKI_ROWS = [
 ["What it is", "Lock Screen vocabulary widget with built-in word lists", "Flashcard app with a spaced-repetition scheduler"],
 ["Where you learn", "On the Lock Screen and Home Screen, every time you look at the phone", "Mostly in review sessions inside the app"],
 ["Content", "2,800+ ready, checked words, levels A1–C1, 31 topics, 8 languages", "Your own cards or shared decks you download"],
 ["Setup", "Choose two languages and a level, add the widget", "Find or build a deck, adjust settings"],
 ["Pronunciation", "IPA transcription on the widget, audio via iOS", "Depends on the deck"],
 ["Price on iPhone", "A1–A2 free; Premium is a one-time purchase", "AnkiMobile is a paid app on iOS; Anki is free on desktop and Android (check current prices)"],
 ["Best for", "Passive daily exposure to new words with almost no effort", "Serious, structured memorisation of anything, including your own material"],
]

G.append(dict(
 slug="anki-alternative-lock-screen", lang="en", updated="2026-12-21",
 title="An Anki alternative for the iPhone Lock Screen",
 desc="Looking for something like Anki that works from the iPhone Lock Screen? How a vocabulary widget compares with Anki, when to use which, and how to combine them.",
 blocks=[
  ("card", "Disclosure: this page is written by the developer of Blink Words. Anki is a great tool, and we describe it as fairly as we can; details about Anki may change, so check its official site and the App Store."),
  ("p", "Anki is one of the best-known flashcard apps: you review cards in sessions, and its scheduler decides when each card comes back. It works extremely well, but it asks for discipline. You have to open the app, sit through a review session, and often build or find a deck first."),
  ("p", "Many people searching for an “Anki alternative” on iPhone want something different: words that come to them, without opening an app. That is what a Lock Screen vocabulary widget does."),
  ("h2", "Blink Words and Anki side by side"),
  ("table", ["", "Blink Words", "Anki"], ANKI_ROWS),
  ("h2", "When a Lock Screen widget is the better choice"),
  ("ul", ["You keep downloading Anki and then stop doing the reviews.",
          "You want everyday vocabulary at your level, not your own custom material.",
          "You learn a language pair that shared decks cover poorly, for example English from Ukrainian or Polish, or Spanish from German.",
          "You prefer a few seconds many times a day to one longer session."]),
  ("h2", "When Anki is the better choice"),
  ("ul", ["You study for an exam with specific material (medicine, law, a textbook).",
          "You want full control over cards, images, audio and scheduling.",
          "You already have the habit of daily review sessions."]),
  ("h2", "Using both"),
  ("p", "They work well together: the widget keeps new everyday words in front of you all day, while Anki handles material you must know precisely. Words that keep coming back on the widget are good candidates for your own Anki cards."),
  ("cta", "Get Blink Words on the App Store"),
 ],
 faq=[("Is there an app like Anki that shows words on the iPhone Lock Screen?", "Yes. Blink Words shows a new word with IPA transcription and translation on the Lock Screen every time you look at your phone, with buttons to mark it as known or skip it. It also has short spaced-repetition quizzes inside the app."),
      ("Can Blink Words import Anki decks?", "No. Blink Words comes with its own 2,800+ checked words in 8 languages (A1–C1) and does not import decks."),
      ("Which languages does Blink Words support?", "English, Ukrainian, German, Spanish, French, Polish, Italian and Portuguese, in any pair."),
      ("Is it a subscription?", "No. Levels A1–A2 are free; Premium is a one-time purchase.")]))

G.append(dict(
 slug="de/vokabeln-sperrbildschirm", lang="de", updated="2026-12-21",
 title="Vokabeln auf dem iPhone-Sperrbildschirm lernen",
 desc="Schritt für Schritt: Wie du mit einem Widget Vokabeln direkt auf dem iPhone-Sperrbildschirm lernst – Einrichtung, Tipps und Grenzen.",
 blocks=[
  ("p", "Du schaust jeden Tag dutzende Male auf dein iPhone: für die Uhrzeit, eine Nachricht oder eine Mitteilung. Jeder dieser Blicke kann dir ein Wort in einer Fremdsprache mit Aussprache und Übersetzung zeigen. Genau das ist die Idee hinter dem Vokabellernen auf dem Sperrbildschirm: keine Lerneinheiten planen, keine App öffnen, nur kurze, wiederholte Begegnungen mit neuen Wörtern."),
  ("p", "Kurzer, wiederholter Kontakt mit einem Wort über mehrere Tage hilft, es ins Langzeitgedächtnis zu bringen – das gleiche Prinzip wie bei verteilter Wiederholung (Spaced Repetition), etwa in Karteikarten-Apps wie Anki."),
  ("h2", "Was du brauchst"),
  ("ul", ["Ein iPhone mit iOS 17 oder neuer (interaktive Sperrbildschirm-Widgets brauchen es).",
          "Eine Vokabel-App mit Sperrbildschirm-Widget. In dieser Anleitung nutzen wir Blink Words, das wir selbst entwickeln; in anderen Widget-Apps sind die Schritte ähnlich."]),
  ("h2", "Schritt für Schritt"),
  ("ol", ["Installiere die App und wähle zwei Sprachen: die du sprichst und die du lernst. In Blink Words funktioniert jedes Paar aus 8 Sprachen: Deutsch, Englisch, Spanisch, Französisch, Italienisch, Polnisch, Portugiesisch und Ukrainisch.",
          "Wähle dein Niveau (A1–C1). Fang lieber eine Stufe tiefer an – leichte Wörter am Anfang helfen, dranzubleiben.",
          "Füge das Widget hinzu: iPhone sperren, Sperrbildschirm gedrückt halten, „Anpassen“ → „Sperrbildschirm“, auf den Widget-Bereich unter der Uhr tippen und das Vokabel-Widget wählen.",
          "Stell ein, wie oft das Wort wechselt. Alle 15–30 Minuten ist ein guter Start; nachts kannst du pausieren.",
          "Nutze die Tasten auf dem Widget: „Kenne ich“ blendet ein bekanntes Wort aus, „Weiter“ zeigt das nächste.",
          "Mach einmal am Tag eine Minute Wiederholung in der App. Ein kurzes Quiz macht aus „gesehen“ ein „gemerkt“."]),
  ("h2", "Tipps"),
  ("ul", ["Sprich das Wort laut aus oder hör dir die Aussprache an.",
          "Probier den Ratemodus: erst das Wort, die Übersetzung etwas später.",
          "Lerne nach Themen, wenn du ein Ziel hast: Reisen, Beruf, Bewerbungsgespräch.",
          "Bleib bei einem Sprachpaar – mehrere gleichzeitig bremsen alle."]),
  ("h2", "Grenzen"),
  ("ul", ["Wann genau Widgets aktualisiert werden, entscheidet iOS; im Stromsparmodus kann es langsamer gehen.",
          "Ein Widget baut Wortschatz auf, ersetzt aber keine Grammatik- oder Sprechübungen."]),
  ("cta", "Blink Words im App Store laden"),
 ],
 faq=[("Kann ich Vokabeln lernen, ohne eine App zu öffnen?", "Ja. Ein Sperrbildschirm-Widget zeigt bei jedem Blick aufs iPhone ein neues Wort mit Lautschrift (IPA) und Übersetzung; mit Tasten auf dem Widget markierst du es als bekannt oder springst weiter."),
      ("Gibt es ein Vokabel-Widget für Englisch mit deutscher Übersetzung?", "Ja. Blink Words unterstützt Deutsch als Ausgangs- und Zielsprache, zum Beispiel Englisch, Spanisch oder Französisch mit deutscher Übersetzung."),
      ("Funktioniert es offline?", "Bei Blink Words ja: Alle Wörter sind in der App gespeichert."),
      ("Ist Blink Words kostenlos?", "Die Niveaus A1 und A2 (rund 1.000 Wörter) sind in allen Sprachen kostenlos. Premium ist ein Einmalkauf, kein Abo, und schaltet B1–C1, Themen, Ratemodus und alle Widget-Stile frei.")]))

G.append(dict(
 slug="pl/slowka-na-ekranie-blokady", lang="pl", updated="2026-12-21",
 title="Jak uczyć się słówek z ekranu blokady iPhone’a",
 desc="Poradnik krok po kroku: nauka słówek z ekranu blokady iPhone’a za pomocą widżetu – konfiguracja, wskazówki i ograniczenia.",
 blocks=[
  ("p", "Patrzysz na telefon dziesiątki razy dziennie: żeby sprawdzić godzinę, wiadomość czy powiadomienie. Każde takie spojrzenie może pokazać ci jedno obce słowo z wymową i tłumaczeniem. Na tym polega nauka słówek z ekranu blokady: bez planowania lekcji i bez otwierania aplikacji, tylko krótkie, powtarzane spotkania z nowymi słowami."),
  ("p", "Krótki, powtarzany kontakt ze słowem przez kilka dni pomaga mu trafić do pamięci długotrwałej – to ta sama zasada, na której opiera się powtarzanie w odstępach (np. w fiszkach Anki)."),
  ("h2", "Czego potrzebujesz"),
  ("ul", ["iPhone’a z iOS 17 lub nowszym (interaktywne widżety na ekranie blokady wymagają tej wersji).",
          "Aplikacji do słówek z widżetem na ekran blokady. W tym poradniku używamy Blink Words, które tworzymy; w innych aplikacjach kroki są podobne."]),
  ("h2", "Krok po kroku"),
  ("ol", ["Zainstaluj aplikację i wybierz dwa języki: ten, którym mówisz, i ten, którego się uczysz. W Blink Words działa każda para z 8 języków: polski, angielski, niemiecki, hiszpański, francuski, włoski, portugalski i ukraiński.",
          "Wybierz poziom (A1–C1). Zacznij o stopień niżej – łatwiejsze słowa na początku pomagają wytrwać.",
          "Dodaj widżet: zablokuj iPhone’a, przytrzymaj ekran blokady, stuknij „Dostosuj” → „Ekran blokady”, stuknij obszar widżetów pod zegarem i wybierz widżet ze słówkami.",
          "Ustaw, jak często zmienia się słowo. Co 15–30 minut to dobry początek; na noc możesz wstrzymać.",
          "Korzystaj z przycisków na widżecie: „Znam” ukrywa znane słowo, „Dalej” pokazuje następne.",
          "Raz dziennie zrób minutową powtórkę w aplikacji. Krótki quiz zamienia „widziałem” w „pamiętam”."]),
  ("h2", "Wskazówki"),
  ("ul", ["Wypowiadaj słowo na głos albo odsłuchaj wymowę.",
          "Wypróbuj tryb zgadywania: najpierw słowo, tłumaczenie chwilę później.",
          "Ucz się tematami, gdy masz cel: podróże, praca, rozmowa kwalifikacyjna.",
          "Trzymaj się jednej pary języków – kilka naraz spowalnia wszystkie."]),
  ("h2", "Ograniczenia"),
  ("ul", ["O tym, kiedy dokładnie odświeża się widżet, decyduje iOS; w trybie oszczędzania energii może to trwać dłużej.",
          "Widżet buduje słownictwo, ale nie zastąpi gramatyki ani mówienia."]),
  ("cta", "Pobierz Blink Words z App Store"),
 ],
 faq=[("Czy mogę uczyć się słówek bez otwierania aplikacji?", "Tak. Widżet na ekranie blokady pokazuje nowe słowo z transkrypcją (IPA) i tłumaczeniem za każdym razem, gdy patrzysz na telefon; przyciski na widżecie pozwalają oznaczyć je jako znane albo przejść dalej."),
      ("Czy jest widżet do angielskiego z polskim tłumaczeniem?", "Tak. Blink Words obsługuje polski jako język tłumaczenia, np. angielski, niemiecki czy hiszpański z tłumaczeniem na polski."),
      ("Czy działa offline?", "W Blink Words tak: wszystkie słowa są zapisane w aplikacji."),
      ("Czy Blink Words jest darmowe?", "Poziomy A1 i A2 (ok. 1000 słów) są darmowe we wszystkich językach. Premium to jednorazowy zakup, nie subskrypcja: poziomy B1–C1, tematy, tryb zgadywania i wszystkie style widżetu.")]))

import sys
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(SITE, "studio"))
import core

G.append(dict(
 slug="learn-words-on-mac-desktop", lang="en", alt=("uk/slova-na-robochomu-stoli-mac","uk"), updated="2026-12-30",
 title="How to learn vocabulary on your Mac desktop and menu bar",
 desc="Learn foreign words while you work on a Mac: a vocabulary widget on the desktop and the current word in the menu bar. Setup on macOS 15, settings and tips.",
 blocks=[
  ("p", "On a Mac you look at the desktop and the menu bar all day: between windows, while a file copies, when you check the time. A vocabulary widget turns those moments into short encounters with a foreign word, the same idea as learning from the iPhone Lock Screen, but at your desk."),
  ("p", "This guide uses Blink Words, which we make. It runs on iPhone and Mac; on Mac it shows words in desktop widgets and in the menu bar."),
  ("h2", "What you need"),
  ("ul", ["A Mac with macOS 15 (Sequoia) or later.",
          "Blink Words from the App Store. It is one app for iPhone and Mac, so if you already bought Premium on iPhone, use “Restore purchase” on the Mac with the same Apple Account."]),
  ("h2", "Step by step"),
  ("ol", ["Open Blink Words and choose two languages: the one you speak and the one you learn (any pair of 8: English, Ukrainian, German, Spanish, French, Polish, Italian, Portuguese).",
          "Pick a level, A1 to C1. Starting a little below your real level keeps the habit easy.",
          "Add the desktop widget: Control-click the desktop, choose Edit Widgets, find Blink Words and drag a small or medium widget onto the desktop.",
          "Look at the menu bar: the current word appears there. Click it to open a panel with the word, its translation and buttons. In the panel you can also show the translation right in the menu bar, or hide the word from the menu bar.",
          "Use the buttons on the widget: “Show” reveals the translation in guess mode, “Know” hides a word you already know.",
          "Once a day, take a short review in the app window. A quick quiz on the words you saw is what makes them stick."]),
  ("h2", "Tips for learning at the computer"),
  ("ul", ["Keep the translation out of the menu bar at first: see the word, try to recall it, then click to check.",
          "Put the widget where your eyes land often, for example next to the Dock or in a corner you use for files.",
          "Pick topics that match your work: IT, business, career and job interviews.",
          "Set pause hours for the evening if you do not want words outside work time."]),
  ("h2", "Good to know"),
  ("ul", ["macOS decides exactly when desktop widgets refresh; the menu bar word follows the same schedule and updates every half a minute.",
          "Words and settings are stored on each device separately; they are not synced between iPhone and Mac.",
          "Everything works offline. No account, no ads, no data collected."]),
  ("cta", "Get Blink Words on the App Store"),
 ],
 faq=[("Is there a vocabulary widget for the Mac desktop?", "Yes. Blink Words has small and medium desktop widgets for macOS 15 or later that show a new word with transcription and translation, with buttons to reveal the translation or hide a known word."),
      ("Can I see a foreign word in the Mac menu bar?", "Yes. Blink Words shows the current word in the menu bar; clicking it opens a panel with the translation. You can also show the translation in the menu bar itself."),
      ("Do I have to pay again for the Mac version?", "No. Blink Words is one app for iPhone and Mac. Premium is a one-time purchase that works on both with the same Apple Account."),
      ("Which languages does it support?", "English, Ukrainian, German, Spanish, French, Polish, Italian and Portuguese, in any pair, levels A1–C1.")]))

G.append(dict(
 slug="uk/slova-na-robochomu-stoli-mac", lang="uk", alt=("learn-words-on-mac-desktop","en"), updated="2026-12-30",
 title="Як вчити іноземні слова на робочому столі й у рядку меню Mac",
 desc="Вчіть іноземні слова, поки працюєте на Mac: віджет зі словами на робочому столі й поточне слово в рядку меню. Налаштування на macOS 15 і поради.",
 blocks=[
  ("p", "На Mac ми цілий день бачимо робочий стіл і рядок меню: між вікнами, поки копіюється файл, коли дивимося на годинник. Віджет зі словами перетворює ці моменти на короткі зустрічі з іноземним словом. Ідея та сама, що й з екраном блокування iPhone, тільки за робочим столом."),
  ("p", "У цій інструкції приклад на Blink Words, який робимо ми. Він працює на iPhone і Mac; на Mac показує слова у віджетах на робочому столі й у рядку меню."),
  ("h2", "Що потрібно"),
  ("ul", ["Mac з macOS 15 (Sequoia) або новішою.",
          "Blink Words з App Store. Це один застосунок для iPhone і Mac, тож якщо ви вже купили Premium на iPhone, на Mac натисніть «Відновити покупку» з тим самим Apple Account."]),
  ("h2", "Крок за кроком"),
  ("ol", ["Відкрийте Blink Words і оберіть дві мови: якою говорите і яку вчите (будь-яка пара з 8: англійська, українська, німецька, іспанська, французька, польська, італійська, португальська).",
          "Оберіть рівень від A1 до C1. Якщо почати трохи нижче за свій рівень, звичка тримається легше.",
          "Додайте віджет: клацніть по робочому столу з Control, оберіть «Редагувати віджети», знайдіть Blink Words і перетягніть малий або середній віджет на робочий стіл.",
          "Гляньте на рядок меню: там з'явиться поточне слово. Клацніть по ньому, щоб відкрити панель зі словом, перекладом і кнопками. У панелі можна також показувати переклад просто в рядку меню або прибрати слово з рядка меню.",
          "Користуйтеся кнопками на віджеті: «Показати» відкриває переклад у режимі «вгадай», «Знаю» прибирає слово, яке ви вже знаєте.",
          "Раз на день пройдіть коротке повторення у вікні застосунку. Швидкий тест на побачені слова допомагає їх запам'ятати."]),
  ("h2", "Поради для навчання за комп'ютером"),
  ("ul", ["Спершу не показуйте переклад у рядку меню: побачили слово, спробували згадати, клацнули й перевірили.",
          "Поставте віджет туди, куди часто падає погляд, наприклад біля Dock або в кутку, де лежать файли.",
          "Обирайте теми під свою роботу: IT, бізнес, кар'єра та співбесіди.",
          "Налаштуйте години паузи на вечір, якщо не хочете бачити слова після роботи."]),
  ("h2", "Варто знати"),
  ("ul", ["Коли саме оновлюються віджети на робочому столі, вирішує macOS; слово в рядку меню йде за тим самим розкладом і оновлюється кожні пів хвилини.",
          "Слова й налаштування зберігаються на кожному пристрої окремо, між iPhone і Mac вони не синхронізуються.",
          "Усе працює офлайн. Без акаунта, реклами і збору даних."]),
  ("cta", "Завантажити Blink Words в App Store"),
 ],
 faq=[("Чи є віджет зі словами для робочого столу Mac?", "Так. У Blink Words є малий і середній віджети для робочого столу на macOS 15 або новішій: нове слово з транскрипцією й перекладом і кнопки, щоб відкрити переклад або прибрати знайоме слово."),
      ("Чи можна бачити іноземне слово в рядку меню Mac?", "Так. Blink Words показує поточне слово в рядку меню, а клік по ньому відкриває панель з перекладом. Переклад можна показувати й просто в рядку меню."),
      ("Чи треба платити ще раз за версію для Mac?", "Ні. Blink Words — один застосунок для iPhone і Mac. Premium — разова покупка, яка працює на обох пристроях з тим самим Apple Account."),
      ("Які мови підтримуються?", "Англійська, українська, німецька, іспанська, французька, польська, італійська й португальська в будь-якій парі, рівні A1–C1.")]))

APP = core.BY_SLUG["blinkwords"]
import exam_pages
exam_pages.add(G)
import lock_guides
lock_guides.add(G)

import build_wordlists
WL, WL_T = {}, {k: v["lists"] for k, v in build_wordlists.U.items()}
for _p in build_wordlists.P: WL.setdefault(_p["ui"], []).append(_p)

def render(g):
    lang, slug = g["lang"], g["slug"]
    depth = slug.count("/") + 1
    prefix = "../" * depth
    url = BASE + slug + "/"
    alt = g.get("alt")
    L = LBL[lang]
    body = ""
    for b in g["blocks"]:
        k = b[0]
        if k == "p": body += f"<p>{e(b[1])}</p>"
        elif k == "h2": body += f"<h2>{e(b[1])}</h2>"
        elif k in ("ul", "ol"): body += f"<{k}>" + "".join(f"<li>{x}</li>" for x in b[1]) + f"</{k}>"
        elif k == "card": body += f'<div class="card">{e(b[1])}</div>'
        elif k == "cta": body += f'<p><a class="btn" href="{APPSTORE}">{core.APPLE_SVG}{e(b[1])}</a></p>'
        elif k == "table":
            rows = cmp_rows(CMP_EN if lang == "en" else CMP_UK) if b[2] == "CMP" else b[2]
            body += "<table><tr>" + "".join(f"<th>{e(h)}</th>" for h in b[1]) + "</tr>" + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</table>"
        elif k == "words":
            body += "<table><tr>" + "".join(f"<th>{e(h)}</th>" for h in b[1]) + "</tr>" + "".join("<tr>" + "".join(f"<td>{e(c)}</td>" for c in r) + "</tr>" for r in b[2]) + "</table>"
    if lang in WL: body += f"<h2>{WL_T[lang]}</h2><ul>" + "".join(f'<li><a href="/blinkwords/{p["slug"]}/">{e(p["title"])}</a></li>' for p in WL[lang]) + "</ul>"
    body += f"<h2>{L['q']}</h2>" + "".join(f"<h3>{e(q)}</h3><p>{e(a)}</p>" for q, a in g["faq"])
    more = [x for x in G if x["lang"] == lang and x["slug"] != slug]
    if more:
        body += f"<h2>{L['more']}</h2><ul>" + "".join(f'<li><a href="/blinkwords/{x["slug"]}/">{e(x["title"])}</a></li>' for x in more) + "</ul>"
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": g["title"], "description": g["desc"],
           "inLanguage": lang, "dateModified": g.get("updated", UPDATED), "url": url,
           "author": {"@type": "Person", "name": "Artur Lisetskyi"},
           "about": {"@type": "MobileApplication", "name": "Blink Words", "operatingSystem": "iOS 17+, macOS 15+", "url": BASE, "downloadUrl": APPSTORE}},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
              {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in g["faq"]]}]
    upd = L["upd"] + ": " + L["dates"][g.get("updated", UPDATED)]
    canon = "/blinkwords/" + slug + "/"
    alts = [(lang, canon)] + ([(alt[1], "/blinkwords/" + alt[0] + "/")] if alt else [])
    return core.page(title=f'{g["title"]} | Blink Words', desc=g["desc"], lang=lang, canonical=canon,
                     body=f'<h1>{e(g["title"])}</h1><p class="muted small">{upd}</p>{body}', app=APP,
                     alternates=alts, ld=ld, lang_links=alts)

def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8").write(text)
    print("wrote", os.path.relpath(path, SITE), len(text.encode()))

for g in G:
    write(os.path.join(ROOT, g["slug"], "index.html"), render(g))

LLMS = f"""# Blink Words

> Blink Words is an app for iPhone (iOS 17+) and Mac (macOS 15+) for learning foreign vocabulary from the Lock Screen, the Mac desktop and the menu bar. A widget shows a new word with IPA transcription and translation every time you look at your screen. Made by indie developer Artur Lisetskyi.

- App Store: {APPSTORE}
- Website: {BASE}

## Key facts
- Lock Screen and Home Screen widgets; buttons on the widget: "I know it" hides a word, "next" shows another.
- On Mac: desktop widgets and the current word in the menu bar. One purchase unlocks Premium on both iPhone and Mac (universal purchase).
- 8 languages in any pair: English, Ukrainian, German, Spanish, French, Polish, Italian, Portuguese (for example English from Ukrainian, Spanish from German).
- 2,800+ hand-checked words, CEFR levels A1–C1, 31 topics (travel, IT, business, career and job interviews, food, health and more).
- Exam word sets (since version 1.0.3, December 2026): НМТ English for Ukraine (378 words, A2–B2), IELTS / TOEFL (388 words, B1–C1), Goethe-Zertifikat A1–B1 (367 German words); for other languages the same lists appear as level sets. Several sets can be on at once; first 20 words of each set free. These are the developer's own selections, not official exam lists.
- Guess mode (word first, translation later), short quizzes with spaced repetition, daily reminder with day streak, progress stats, tap a word on the widget to open its card, pronunciation via iOS speech.
- 15 widget styles or your own photo as background.
- Works offline. No account, no ads, no analytics, no data collected.
- Price: levels A1–A2 (about 1,000 words) are free in all languages. Premium is a one-time purchase (not a subscription) unlocking B1–C1, topics, guess mode and all widget styles.

## Good fit for
- People who want to learn words passively without daily lessons.
- Ukrainian speakers learning English (or other languages) who want translations into Ukrainian.
- Learners who prefer a one-time purchase over a subscription.
- People who tried Anki but did not keep up with review sessions and want words to come to them on the Lock Screen (Blink Words does not import Anki decks; it has its own word lists).
- German and Polish speakers learning English or another language with translations into their own language.

## Common questions it answers
- "App to learn words on the iPhone Lock Screen" / "vocabulary widget for iPhone".
- "Anki alternative with a Lock Screen widget".
- "Vocabulary widget for Mac desktop" / "learn words in the Mac menu bar" / "віджет зі словами для Mac".
- "Words for NMT English" / "слова для НМТ з англійської", "IELTS vocabulary app", "Goethe A1 Wortschatz app".
- "Vokabel-Widget Sperrbildschirm" (German), "widżet ze słówkami na ekran blokady" (Polish), "віджет зі словами на екран блокування" (Ukrainian).

## Pages
- [Home (8 languages)]({BASE})
- [How to learn vocabulary on your iPhone Lock Screen]({BASE}learn-words-on-lock-screen/)
- [Vocabulary widget apps for iPhone: how to choose]({BASE}vocabulary-widget-apps/)
- [How to learn vocabulary on your Mac desktop and menu bar]({BASE}learn-words-on-mac-desktop/)
- [Як вчити іноземні слова на робочому столі й у рядку меню Mac]({BASE}uk/slova-na-robochomu-stoli-mac/)
- [Як вчити англійські слова з екрана блокування iPhone]({BASE}uk/slova-na-ekrani-blokuvannia/)
- [Віджети для вивчення слів на iPhone: як обрати]({BASE}uk/vidzhety-dlia-vyvchennia-sliv/)
- [An Anki alternative for the iPhone Lock Screen]({BASE}anki-alternative-lock-screen/)
- [Vokabeln auf dem iPhone-Sperrbildschirm lernen (Deutsch)]({BASE}de/vokabeln-sperrbildschirm/)
- [Jak uczyć się słówek z ekranu blokady iPhone’a (polski)]({BASE}pl/slowka-na-ekranie-blokady/)
- [IELTS and TOEFL vocabulary on your iPhone Lock Screen]({BASE}ielts-toefl-vocabulary/)
- [Goethe-Zertifikat A1–B1 vocabulary on your iPhone Lock Screen]({BASE}goethe-zertifikat-vocabulary/)
- [Слова для НМТ з англійської (українською)]({BASE}uk/slova-dlia-nmt-z-angliiskoi/)
- [Слова для IELTS і TOEFL (українською)]({BASE}uk/slova-dlia-ielts/)
- [Німецькі слова для Goethe-Zertifikat A1–B1 (українською)]({BASE}uk/slova-dlia-goethe-zertifikat/)
{"".join(f"- [{p['title']}]({BASE}{p['slug']}/){chr(10)}" for p in build_wordlists.P)}- [Cómo aprender vocabulario en la pantalla de bloqueo del iPhone (español)]({BASE}es/vocabulario-pantalla-de-bloqueo/)
- [Apprendre du vocabulaire sur l’écran verrouillé de l’iPhone (français)]({BASE}fr/vocabulaire-ecran-verrouille/)
- [Imparare vocaboli dalla schermata di blocco dell’iPhone (italiano)]({BASE}it/vocaboli-schermata-di-blocco/)
- [Como aprender vocabulário na tela de bloqueio do iPhone (português)]({BASE}pt/vocabulario-tela-de-bloqueio/)
- [Privacy policy]({BASE}privacy/)
- [Support]({BASE}support/)
"""
write(os.path.join(ROOT, "llms.txt"), LLMS)
