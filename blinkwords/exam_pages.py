# Exam word-set landing pages (НМТ, IELTS / TOEFL, Goethe-Zertifikat). Imported by build_guides.py.
from exam_samples import SAMPLES

APPSTORE = "https://apps.apple.com/app/id6844718974"


def rows(sid, cols):
    """cols: indexes into [level, word, ipa, uk, en]."""
    out = []
    for r in SAMPLES[sid]:
        row = []
        for c in cols:
            v = r[c]
            if c == 2 and v:
                v = f"[{v}]"
            row.append(v)
        out.append(row)
    return out


def add(G):
    # ---------- НМТ (uk) ----------
    G.append(dict(
     slug="uk/slova-dlia-nmt-z-angliiskoi", lang="uk", updated="2026-12-23",
     title="Слова для НМТ з англійської: 378 слів на екрані блокування iPhone",
     desc="Набір англійських слів рівнів A2–B2 для підготовки до НМТ: з транскрипцією й перекладом українською, просто на екрані блокування iPhone. Як це працює і з чого почати.",
     blocks=[
      ("p", "Для НМТ з англійської потрібен великий словниковий запас, і набирається він не за вечір. Найпростіший спосіб додати щоденну практику без зусиль — бачити потрібні слова щоразу, коли береш телефон у руки."),
      ("p", "У Blink Words є набір «НМТ з англійської»: 378 слів рівнів A2–B2 з транскрипцією та перекладом українською. Слова з'являються на віджеті екрана блокування iPhone, а раз на день можна пройти хвилинне повторення в застосунку."),
      ("card", "Чесно: це не офіційний список УЦОЯО. Набір складено нами з найуживанішої лексики рівнів A2–B2, яка знадобиться для читання й завдань на розуміння тексту. Актуальну програму та формат НМТ дивіться на офіційному сайті УЦОЯО (testportal.gov.ua)."),
      ("h2", "Що в наборі"),
      ("ul", ["378 слів: 75 рівня A2, 204 рівня B1, 99 рівня B2.",
              "Дієслова, іменники, прикметники й прислівники, які часто трапляються в текстах.",
              "Транскрипція (IPA) і переклад українською для кожного слова; вимова — голосом iOS.",
              "Слова з набору позначені на віджеті значком 🎓 НМТ."]),
      ("h2", "Приклади слів з набору"),
      ("words", ["Рівень", "Слово", "Транскрипція", "Переклад"], rows("nmt", [0, 1, 2, 3])),
      ("h2", "Як вчити набір на екрані блокування"),
      ("ol", ["Встановіть Blink Words і оберіть: я говорю — українська, вивчаю — English.",
              "У розділі «Підготовка до іспитів» торкніться «НМТ з англійської». Тепер віджет показує лише слова з набору.",
              "Додайте віджет на екран блокування: натисніть і утримуйте екран блокування → «Налаштувати» → «Екран блокування» → область під годинником → Blink Words.",
              "Знайомі слова позначайте «Знаю» прямо на віджеті — вони більше не з'являтимуться.",
              "Щодня проходьте хвилинне повторення. Нагадування й серія днів допоможуть не пропускати."]),
      ("h2", "Скільки це коштує"),
      ("p", "Перші 20 слів набору безкоштовні — можна спробувати, як це працює. Увесь набір відкривається разом із Premium: це разова покупка, не підписка. До Premium також входять рівні B1–C1, теми й інші набори для іспитів."),
      ("h2", "Поради для підготовки"),
      ("ul", ["Почніть за 3–6 місяців до іспиту: 378 слів — це приблизно 3–4 нові слова на день.",
              "Промовляйте слово вголос, коли бачите його на екрані — так воно запам'ятовується краще.",
              "Можна увімкнути кілька наборів одночасно, наприклад НМТ і «Академічні слова B1–C1» для сильнішої підготовки.",
              "Віджет поповнює словниковий запас, але не замінює читання текстів і розв'язування тестів минулих років."]),
      ("cta", "Завантажити Blink Words в App Store"),
     ],
     faq=[("Це офіційний список слів для НМТ?", "Ні. Набір складено розробником Blink Words з поширеної лексики рівнів A2–B2. Офіційні вимоги до НМТ публікує УЦОЯО."),
          ("Скільки слів у наборі «НМТ з англійської»?", "378 слів: 75 рівня A2, 204 рівня B1 і 99 рівня B2, з транскрипцією і перекладом українською."),
          ("Чи можна вчити слова для НМТ безкоштовно?", "Перші 20 слів набору безкоштовні, як і всі слова рівнів A1–A2. Повний набір — у Premium, це разова покупка без підписки."),
          ("Які потрібні iPhone?", "iPhone з iOS 17 або новішою. Застосунок працює без інтернету.")]))

    # ---------- IELTS (uk) ----------
    G.append(dict(
     slug="uk/slova-dlia-ielts", lang="uk", alt=("ielts-toefl-vocabulary", "en"), updated="2026-12-23",
     title="Слова для IELTS і TOEFL: академічна лексика на екрані блокування iPhone",
     desc="388 англійських слів рівнів B1–C1 для підготовки до IELTS і TOEFL з транскрипцією та перекладом українською — на віджеті екрана блокування iPhone.",
     blocks=[
      ("p", "Для високого бала на IELTS чи TOEFL потрібна академічна лексика: слова, якими пишуть есе, описують графіки й аргументують думку. Такі слова найкраще запам'ятовуються через часті короткі повторення — саме це дає віджет на екрані блокування."),
      ("p", "У Blink Words є набір «IELTS / TOEFL»: 388 слів рівнів B1–C1 з транскрипцією та перекладом українською (або іншою з 8 мов)."),
      ("card", "Чесно: це не офіційний список організаторів IELTS чи TOEFL. Набір складено нами з поширеної академічної лексики рівнів B1–C1. Формат і вимоги іспитів дивіться на офіційних сайтах."),
      ("h2", "Що в наборі"),
      ("ul", ["388 слів: 54 рівня B1, 216 рівня B2, 118 рівня C1.",
              "Академічні дієслова, іменники й зв'язки на кшталт «тим самим», корисні для есе та speaking.",
              "Транскрипція (IPA) і переклад для кожного слова; на віджеті — значок 🎓 IELTS."]),
      ("h2", "Приклади слів з набору"),
      ("words", ["Рівень", "Слово", "Транскрипція", "Переклад"], rows("ielts", [0, 1, 2, 3])),
      ("h2", "Як почати"),
      ("ol", ["Встановіть Blink Words: я говорю — українська, вивчаю — English.",
              "У розділі «Підготовка до іспитів» увімкніть «IELTS / TOEFL».",
              "Додайте віджет на екран блокування й позначайте знайомі слова кнопкою «Знаю».",
              "Щодня проходьте хвилинне повторення в застосунку."]),
      ("h2", "Вартість"),
      ("p", "Перші 20 слів набору безкоштовні. Повний набір відкривається разом із Premium — це разова покупка без підписки."),
      ("cta", "Завантажити Blink Words в App Store"),
     ],
     faq=[("Скільки слів у наборі IELTS / TOEFL?", "388 слів рівнів B1–C1 з транскрипцією й перекладом."),
          ("Це офіційний словник IELTS?", "Ні. Це добірка академічної лексики від розробника Blink Words для щоденної практики."),
          ("Чи можна поєднати з іншими наборами?", "Так, можна увімкнути кілька наборів одночасно, наприклад IELTS і НМТ.")]))

    # ---------- Goethe (uk) ----------
    G.append(dict(
     slug="uk/slova-dlia-goethe-zertifikat", lang="uk", alt=("goethe-zertifikat-vocabulary", "en"), updated="2026-12-23",
     title="Німецькі слова для Goethe-Zertifikat A1–B1 на екрані блокування iPhone",
     desc="367 німецьких слів рівнів A1–B1 для підготовки до Goethe-Zertifikat з артиклями, транскрипцією й перекладом українською — на віджеті екрана блокування.",
     blocks=[
      ("p", "Для іспиту Goethe-Zertifikat A1, A2 чи B1 потрібно знати базову лексику: дієслова щоденного життя, родину, місто, роботу, покупки. Іменники в німецькій варто вчити одразу з артиклем — і бачити їх часто."),
      ("p", "У Blink Words є набір «Goethe-Zertifikat A1–B1»: 367 німецьких слів з артиклями, транскрипцією та перекладом українською, які з'являються на екрані блокування iPhone."),
      ("card", "Чесно: це не офіційний список Goethe-Institut. Інститут публікує власні офіційні списки слів для іспитів; наш набір — компактна добірка найпотрібніших слів для щоденної практики, а не їхня заміна."),
      ("h2", "Що в наборі"),
      ("ul", ["367 слів: 213 рівня A1, 117 рівня A2, 37 рівня B1.",
              "Іменники з артиклями (der, die, das), дієслова, прикметники.",
              "Транскрипція й переклад українською; на віджеті — значок 🎓 Goethe."]),
      ("h2", "Приклади слів з набору"),
      ("words", ["Рівень", "Слово", "Транскрипція", "Переклад"], rows("goethe", [0, 1, 2, 3])),
      ("h2", "Як почати"),
      ("ol", ["Встановіть Blink Words: я говорю — українська, вивчаю — Deutsch.",
              "У розділі «Підготовка до іспитів» увімкніть «Goethe-Zertifikat A1–B1».",
              "Додайте віджет на екран блокування й позначайте знайомі слова кнопкою «Знаю».",
              "Щодня проходьте хвилинне повторення."]),
      ("h2", "Вартість"),
      ("p", "Перші 20 слів набору безкоштовні, як і всі слова рівнів A1–A2. Повний набір — у Premium, разова покупка без підписки."),
      ("cta", "Завантажити Blink Words в App Store"),
     ],
     faq=[("Скільки слів у наборі Goethe?", "367 слів рівнів A1–B1, іменники з артиклями."),
          ("Чи підходить для українців у Німеччині?", "Так: переклад українською, а слова — базова лексика для побуту, роботи й іспиту."),
          ("Це офіційний список Goethe-Institut?", "Ні. Офіційні списки слів публікує Goethe-Institut; наш набір — добірка для щоденної практики.")]))

    # ---------- IELTS (en) ----------
    G.append(dict(
     slug="ielts-toefl-vocabulary", lang="en", alt=("uk/slova-dlia-ielts", "uk"), updated="2026-12-23",
     title="IELTS and TOEFL vocabulary on your iPhone Lock Screen",
     desc="388 academic English words (B1–C1) for IELTS and TOEFL preparation, with IPA and translation into 7 languages, shown on your iPhone Lock Screen.",
     blocks=[
      ("p", "A strong IELTS or TOEFL score needs academic vocabulary: the words you use to write essays, describe charts and argue a point. Words like these stick best through frequent, short encounters, and that is exactly what a Lock Screen widget gives you."),
      ("p", "Blink Words has an “IELTS / TOEFL” word set: 388 words at levels B1–C1 with IPA transcription and translation into Ukrainian, German, Spanish, French, Polish, Italian or Portuguese."),
      ("card", "To be clear: this is not an official list from the IELTS or TOEFL organisations. We put it together from common academic vocabulary at B1–C1. Check the official websites for the exam format and requirements."),
      ("h2", "What is in the set"),
      ("ul", ["388 words: 54 at B1, 216 at B2, 118 at C1.",
              "Academic verbs, nouns and linking words useful for writing and speaking tasks.",
              "IPA and translation for every word; words from the set carry a 🎓 IELTS tag on the widget."]),
      ("h2", "Sample words"),
      ("words", ["Level", "Word", "IPA", "Ukrainian"], rows("ielts", [0, 1, 2, 3])),
      ("h2", "How to start"),
      ("ol", ["Install Blink Words and choose your language and English.",
              "Under Exam prep, turn on “IELTS / TOEFL”. The widget now shows only words from the set.",
              "Add the widget to your Lock Screen and tap “I know it” for words you already know.",
              "Take a one-minute review in the app each day; the daily reminder and streak help."]),
      ("h2", "Price"),
      ("p", "The first 20 words of the set are free. The full set comes with Premium, a one-time purchase, not a subscription."),
      ("cta", "Get Blink Words on the App Store"),
     ],
     faq=[("How many words are in the IELTS / TOEFL set?", "388 words at levels B1–C1, with IPA and translation."),
          ("Is this the official IELTS word list?", "No. It is a selection of academic vocabulary made by the developer of Blink Words for daily practice."),
          ("Which translation languages are supported?", "Ukrainian, German, Spanish, French, Polish, Italian and Portuguese.")]))

    # ---------- Goethe (en) ----------
    G.append(dict(
     slug="goethe-zertifikat-vocabulary", lang="en", alt=("uk/slova-dlia-goethe-zertifikat", "uk"), updated="2026-12-23",
     title="Goethe-Zertifikat A1–B1 vocabulary on your iPhone Lock Screen",
     desc="367 German words (A1–B1) with articles, IPA and translation for Goethe-Zertifikat preparation, shown on your iPhone Lock Screen with a widget.",
     blocks=[
      ("p", "For the Goethe-Zertifikat A1, A2 or B1 you need solid everyday German: verbs for daily life, family, the city, work and shopping. German nouns are best learned together with their article, and seen often."),
      ("p", "Blink Words has a “Goethe-Zertifikat A1–B1” word set: 367 German words with articles, IPA and translation into English, Ukrainian, Spanish, French, Polish, Italian or Portuguese, shown on your iPhone Lock Screen."),
      ("card", "To be clear: this is not an official Goethe-Institut list. The Goethe-Institut publishes its own official word lists for its exams; our set is a compact selection for daily practice, not a replacement."),
      ("h2", "What is in the set"),
      ("ul", ["367 words: 213 at A1, 117 at A2, 37 at B1.",
              "Nouns with der, die, das; verbs and adjectives.",
              "IPA and translation for every word; a 🎓 Goethe tag on the widget."]),
      ("h2", "Sample words"),
      ("words", ["Level", "German", "IPA", "English"], rows("goethe", [0, 1, 2, 4])),
      ("h2", "How to start"),
      ("ol", ["Install Blink Words and choose your language and German (Deutsch).",
              "Under Exam prep, turn on “Goethe-Zertifikat A1–B1”.",
              "Add the widget to your Lock Screen and tap “I know it” for words you already know.",
              "Take a one-minute review in the app each day."]),
      ("h2", "Price"),
      ("p", "The first 20 words of the set are free, as are all A1–A2 words. The full set comes with Premium, a one-time purchase."),
      ("cta", "Get Blink Words on the App Store"),
     ],
     faq=[("How many words are in the Goethe set?", "367 words at levels A1–B1, nouns with articles."),
          ("Is this the official Goethe-Institut word list?", "No. The Goethe-Institut publishes official word lists; this set is a selection for daily practice."),
          ("Does it work offline?", "Yes. All words are stored in the app.")]))
