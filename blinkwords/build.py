# Builds blinkwords/{index,privacy,support}/index.html (8 languages on one page, language switch).
# Run: python3 blinkwords/build.py
import html, os

ROOT = os.path.dirname(os.path.abspath(__file__))
EMAIL = "lumisupport52@gmail.com"
LANGS = [("en", "English"), ("uk", "Українська"), ("de", "Deutsch"), ("es", "Español"),
         ("fr", "Français"), ("pl", "Polski"), ("it", "Italiano"), ("pt", "Português")]
UPDATED = {"en": "8 December 2026", "uk": "8 грудня 2026 р.", "de": "8. Dezember 2026", "es": "8 de diciembre de 2026",
           "fr": "8 décembre 2026", "pl": "8 grudnia 2026 r.", "it": "8 dicembre 2026", "pt": "8 de dezembro de 2026"}

CSS = """
:root{color-scheme:light dark;--bg:#f6f5fb;--fg:#1b1830;--muted:#625e78;--card:#fff;--line:#e4e1ef;--accent:#6d4aff}
@media(prefers-color-scheme:dark){:root{--bg:#0f0d1a;--fg:#ecebf5;--muted:#a19cb8;--card:#1a1729;--line:#2c2842;--accent:#a996ff}}
*{box-sizing:border-box}body{margin:0;font:16px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;background:var(--bg);color:var(--fg)}
main{max-width:760px;margin:0 auto;padding:24px 20px 64px}
header{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;margin-bottom:8px}
.brand{font-weight:800;font-size:20px;color:var(--fg);text-decoration:none}
.langs{display:flex;flex-wrap:wrap;gap:4px}
.langs button{border:1px solid var(--line);background:var(--card);color:var(--fg);border-radius:8px;padding:3px 9px;cursor:pointer;font-size:13px}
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
(function(){var ls=['en','uk','de','es','fr','pl','it','pt'];function pick(){try{var s=localStorage.getItem('bw-lang');if(ls.indexOf(s)>=0)return s}catch(e){}
var h=(location.hash||'').slice(1);if(ls.indexOf(h)>=0)return h;var n=(navigator.languages||[navigator.language||'en']);
for(var i=0;i<n.length;i++){var c=(n[i]||'').slice(0,2).toLowerCase();if(ls.indexOf(c)>=0)return c}return 'en'}
function set(l){document.querySelectorAll('section[lang]').forEach(function(s){s.classList.toggle('on',s.lang===l)});
document.querySelectorAll('.langs button').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.l===l)});
document.documentElement.lang=l;var t=document.querySelector('section[lang="'+l+'"]');if(t&&t.dataset.title)document.title=t.dataset.title;
try{localStorage.setItem('bw-lang',l)}catch(e){}}
document.querySelectorAll('.langs button').forEach(function(b){b.addEventListener('click',function(){set(b.dataset.l)})});set(pick())})();
"""

NAV = {
 "en": ("Home", "Privacy", "Support"), "uk": ("Головна", "Конфіденційність", "Підтримка"),
 "de": ("Start", "Datenschutz", "Support"), "es": ("Inicio", "Privacidad", "Soporte"),
 "fr": ("Accueil", "Confidentialité", "Assistance"), "pl": ("Start", "Prywatność", "Wsparcie"),
 "it": ("Home", "Privacy", "Supporto"), "pt": ("Início", "Privacidade", "Suporte"),
}

def mail():
    return f'<a href="mailto:{EMAIL}">{EMAIL}</a>'

APPLE = '<a href="https://www.apple.com/legal/privacy/">Apple</a>'

# Privacy: (title, short, sections[(h2, p)])
P = {
"en": ("Privacy Policy",
  "Blink Words has no accounts, no ads, no analytics and no tracking. The developer runs no servers and does not receive any of your data.",
  [("Who we are", f"Blink Words is developed by Artur Lisetskyi (“we”). Contact: {mail()}."),
   ("Data we collect", "None. The app does not collect, send or sell any personal data."),
   ("What stays on your device", "Your settings (languages, level, interval, pause hours), the words you marked as known, your review progress and, if you choose one, a widget background photo. They are stored only on your iPhone, in a storage area shared with the app's own widget. Deleting the app deletes them."),
   ("Photos", "If you pick a photo for the widget background, the app gets only that one photo through the system photo picker. It is downscaled and kept on your device. The app has no access to the rest of your library."),
   ("Pronunciation", "Words are spoken by the speech engine built into iOS. The app itself does not record or send audio."),
   ("Purchases", f"The one-time Premium purchase is handled by Apple through the App Store. We do not see your payment details. See {APPLE}'s privacy policy."),
   ("Children", "The app is suitable for all ages and collects no data from anyone, including children."),
   ("Changes", "If this policy changes, we will update this page and the date above."),
   ("Contact", f"Questions: {mail()}.")]),
"uk": ("Політика конфіденційності",
  "Blink Words не має акаунтів, реклами, аналітики й трекінгу. Розробник не має серверів і не отримує жодних ваших даних.",
  [("Хто ми", f"Blink Words розробляє Артур Лісецький («ми»). Контакт: {mail()}."),
   ("Які дані ми збираємо", "Жодних. Застосунок не збирає, не надсилає й не продає персональні дані."),
   ("Що зберігається на пристрої", "Ваші налаштування (мови, рівень, інтервал, години паузи), слова, позначені як відомі, прогрес повторення і, якщо ви його оберете, фото для фону віджета. Усе це зберігається лише на вашому iPhone, у сховищі, спільному з віджетом застосунку. Видалення застосунку видаляє ці дані."),
   ("Фото", "Якщо ви обираєте фото для фону віджета, застосунок отримує лише це одне фото через системний вибір фото. Воно зменшується й зберігається на пристрої. Доступу до решти медіатеки застосунок не має."),
   ("Вимова", "Слова озвучує вбудований у iOS синтезатор мовлення. Сам застосунок не записує й не надсилає звук."),
   ("Покупки", f"Разову покупку Premium обробляє Apple через App Store. Ми не бачимо ваших платіжних даних. Див. політику конфіденційності {APPLE}."),
   ("Діти", "Застосунок підходить для будь-якого віку й не збирає даних ні від кого, зокрема від дітей."),
   ("Зміни", "Якщо політика зміниться, ми оновимо цю сторінку й дату вище."),
   ("Контакт", f"Питання: {mail()}.")]),
"de": ("Datenschutzerklärung",
  "Blink Words hat keine Konten, keine Werbung, keine Analyse und kein Tracking. Der Entwickler betreibt keine Server und erhält keine deiner Daten.",
  [("Wer wir sind", f"Blink Words wird von Artur Lisetskyi („wir“) entwickelt. Kontakt: {mail()}."),
   ("Welche Daten wir erheben", "Keine. Die App erhebt, sendet oder verkauft keine personenbezogenen Daten."),
   ("Was auf deinem Gerät bleibt", "Deine Einstellungen (Sprachen, Niveau, Intervall, Pausenzeiten), als bekannt markierte Wörter, dein Wiederholungsfortschritt und, falls gewählt, ein Hintergrundfoto für das Widget. Sie werden nur auf deinem iPhone gespeichert, in einem mit dem eigenen Widget der App geteilten Bereich. Beim Löschen der App werden sie gelöscht."),
   ("Fotos", "Wählst du ein Foto für den Widget-Hintergrund, erhält die App über die Systemauswahl nur dieses eine Foto. Es wird verkleinert und auf dem Gerät gespeichert. Auf deine übrige Mediathek hat die App keinen Zugriff."),
   ("Aussprache", "Wörter werden von der in iOS integrierten Sprachausgabe gesprochen. Die App selbst nimmt keinen Ton auf und sendet keinen."),
   ("Käufe", f"Der einmalige Premium-Kauf wird von Apple über den App Store abgewickelt. Wir sehen keine Zahlungsdaten. Siehe die Datenschutzrichtlinie von {APPLE}."),
   ("Kinder", "Die App ist für alle Altersgruppen geeignet und erhebt von niemandem Daten, auch nicht von Kindern."),
   ("Änderungen", "Ändert sich diese Erklärung, aktualisieren wir diese Seite und das Datum oben."),
   ("Kontakt", f"Fragen: {mail()}.")]),
"es": ("Política de privacidad",
  "Blink Words no tiene cuentas, anuncios, analíticas ni seguimiento. El desarrollador no tiene servidores y no recibe ninguno de tus datos.",
  [("Quiénes somos", f"Blink Words es desarrollada por Artur Lisetskyi («nosotros»). Contacto: {mail()}."),
   ("Datos que recopilamos", "Ninguno. La app no recopila, envía ni vende datos personales."),
   ("Qué queda en tu dispositivo", "Tus ajustes (idiomas, nivel, intervalo, horas de pausa), las palabras marcadas como sabidas, tu progreso de repaso y, si la eliges, una foto de fondo para el widget. Se guardan solo en tu iPhone, en un espacio compartido con el widget de la propia app. Al borrar la app se borran."),
   ("Fotos", "Si eliges una foto para el fondo del widget, la app recibe solo esa foto mediante el selector del sistema. Se reduce y se guarda en el dispositivo. La app no tiene acceso al resto de tu fototeca."),
   ("Pronunciación", "Las palabras las pronuncia el motor de voz integrado en iOS. La app no graba ni envía audio."),
   ("Compras", f"La compra única de Premium la gestiona Apple a través del App Store. No vemos tus datos de pago. Consulta la política de privacidad de {APPLE}."),
   ("Menores", "La app es apta para todas las edades y no recopila datos de nadie, incluidos los menores."),
   ("Cambios", "Si esta política cambia, actualizaremos esta página y la fecha de arriba."),
   ("Contacto", f"Preguntas: {mail()}.")]),
"fr": ("Politique de confidentialité",
  "Blink Words n'a ni compte, ni publicité, ni statistiques, ni suivi. Le développeur n'exploite aucun serveur et ne reçoit aucune de tes données.",
  [("Qui sommes-nous", f"Blink Words est développée par Artur Lisetskyi (« nous »). Contact : {mail()}."),
   ("Données collectées", "Aucune. L'app ne collecte, n'envoie ni ne vend de données personnelles."),
   ("Ce qui reste sur ton appareil", "Tes réglages (langues, niveau, intervalle, heures de pause), les mots marqués comme connus, ta progression de révision et, si tu en choisis une, une photo de fond pour le widget. Ils sont stockés uniquement sur ton iPhone, dans un espace partagé avec le widget de l'app. Supprimer l'app les supprime."),
   ("Photos", "Si tu choisis une photo pour le fond du widget, l'app ne reçoit que cette photo via le sélecteur du système. Elle est réduite et conservée sur l'appareil. L'app n'a pas accès au reste de ta photothèque."),
   ("Prononciation", "Les mots sont prononcés par le moteur vocal intégré à iOS. L'app n'enregistre ni n'envoie aucun son."),
   ("Achats", f"L'achat unique Premium est géré par Apple via l'App Store. Nous ne voyons pas tes données de paiement. Voir la politique de confidentialité d'{APPLE}."),
   ("Enfants", "L'app convient à tous les âges et ne collecte aucune donnée, y compris auprès des enfants."),
   ("Modifications", "Si cette politique change, nous mettrons à jour cette page et la date ci-dessus."),
   ("Contact", f"Questions : {mail()}.")]),
"pl": ("Polityka prywatności",
  "Blink Words nie ma kont, reklam, analityki ani śledzenia. Twórca nie prowadzi serwerów i nie otrzymuje żadnych twoich danych.",
  [("Kim jesteśmy", f"Blink Words tworzy Artur Lisetskyi („my”). Kontakt: {mail()}."),
   ("Jakie dane zbieramy", "Żadnych. Aplikacja nie zbiera, nie wysyła ani nie sprzedaje danych osobowych."),
   ("Co zostaje na urządzeniu", "Twoje ustawienia (języki, poziom, interwał, godziny przerwy), słowa oznaczone jako znane, postęp powtórek i, jeśli je wybierzesz, zdjęcie tła widżetu. Są przechowywane tylko na twoim iPhonie, w obszarze wspólnym z widżetem aplikacji. Usunięcie aplikacji je usuwa."),
   ("Zdjęcia", "Jeśli wybierzesz zdjęcie na tło widżetu, aplikacja dostaje przez systemowy wybór zdjęć tylko to jedno zdjęcie. Jest pomniejszane i zapisywane na urządzeniu. Aplikacja nie ma dostępu do reszty biblioteki."),
   ("Wymowa", "Słowa wymawia syntezator mowy wbudowany w iOS. Sama aplikacja nie nagrywa ani nie wysyła dźwięku."),
   ("Zakupy", f"Jednorazowy zakup Premium obsługuje Apple przez App Store. Nie widzimy danych płatniczych. Zobacz politykę prywatności {APPLE}."),
   ("Dzieci", "Aplikacja jest odpowiednia dla każdego wieku i nie zbiera danych od nikogo, także od dzieci."),
   ("Zmiany", "Jeśli polityka się zmieni, zaktualizujemy tę stronę i datę powyżej."),
   ("Kontakt", f"Pytania: {mail()}.")]),
"it": ("Informativa sulla privacy",
  "Blink Words non ha account, pubblicità, analisi né tracciamento. Lo sviluppatore non gestisce server e non riceve nessuno dei tuoi dati.",
  [("Chi siamo", f"Blink Words è sviluppata da Artur Lisetskyi («noi»). Contatto: {mail()}."),
   ("Dati raccolti", "Nessuno. L'app non raccoglie, invia né vende dati personali."),
   ("Cosa resta sul dispositivo", "Le tue impostazioni (lingue, livello, intervallo, ore di pausa), le parole segnate come note, i progressi del ripasso e, se la scegli, una foto di sfondo per il widget. Sono salvati solo sul tuo iPhone, in uno spazio condiviso con il widget dell'app. Eliminando l'app vengono eliminati."),
   ("Foto", "Se scegli una foto per lo sfondo del widget, l'app riceve solo quella foto tramite il selettore di sistema. Viene ridotta e salvata sul dispositivo. L'app non ha accesso al resto della libreria."),
   ("Pronuncia", "Le parole sono pronunciate dal motore vocale integrato in iOS. L'app non registra né invia audio."),
   ("Acquisti", f"L'acquisto una tantum di Premium è gestito da Apple tramite l'App Store. Non vediamo i tuoi dati di pagamento. Vedi l'informativa sulla privacy di {APPLE}."),
   ("Minori", "L'app è adatta a tutte le età e non raccoglie dati da nessuno, inclusi i minori."),
   ("Modifiche", "Se questa informativa cambia, aggiorneremo questa pagina e la data sopra."),
   ("Contatto", f"Domande: {mail()}.")]),
"pt": ("Política de Privacidade",
  "O Blink Words não tem contas, anúncios, análises nem rastreamento. O desenvolvedor não mantém servidores e não recebe nenhum dado seu.",
  [("Quem somos", f"O Blink Words é desenvolvido por Artur Lisetskyi (“nós”). Contato: {mail()}."),
   ("Dados que coletamos", "Nenhum. O app não coleta, envia nem vende dados pessoais."),
   ("O que fica no seu dispositivo", "Suas configurações (idiomas, nível, intervalo, horário de pausa), as palavras marcadas como sabidas, seu progresso de revisão e, se você escolher, uma foto de fundo para o widget. Ficam apenas no seu iPhone, em um espaço compartilhado com o widget do próprio app. Apagar o app apaga esses dados."),
   ("Fotos", "Se você escolher uma foto para o fundo do widget, o app recebe só essa foto pelo seletor do sistema. Ela é reduzida e guardada no dispositivo. O app não tem acesso ao resto da sua fototeca."),
   ("Pronúncia", "As palavras são faladas pelo mecanismo de voz integrado ao iOS. O app não grava nem envia áudio."),
   ("Compras", f"A compra única do Premium é processada pela Apple na App Store. Não vemos seus dados de pagamento. Veja a política de privacidade da {APPLE}."),
   ("Crianças", "O app é adequado para todas as idades e não coleta dados de ninguém, incluindo crianças."),
   ("Alterações", "Se esta política mudar, atualizaremos esta página e a data acima."),
   ("Contato", f"Dúvidas: {mail()}.")]),
}
UPD_LABEL = {"en": "Last updated", "uk": "Оновлено", "de": "Zuletzt aktualisiert", "es": "Última actualización",
             "fr": "Dernière mise à jour", "pl": "Ostatnia aktualizacja", "it": "Ultimo aggiornamento", "pt": "Última atualização"}

# Support: (title, intro, faq[(q, a)])
S = {
"en": ("Support", f"Write to {mail()} — we usually reply within two days.", [
  ("How do I add the widget?", "Lock your iPhone, long-press the Lock Screen, tap Customize → Lock Screen, tap the widget area and choose Blink Words."),
  ("The word doesn't change", "iOS updates widgets on its own schedule; the app pre-plans words so this usually works. Open Blink Words once, check the interval and pause hours, or remove and re-add the widget. Low Power Mode can slow widget updates."),
  ("The widget buttons don't react", "Remove the widget and add it again after updating the app."),
  ("How do I restore Premium?", "Home screen of the app → Restore purchase, signed in with the same Apple Account."),
  ("Is it a subscription?", "No. Premium is a one-time purchase.")]),
"uk": ("Підтримка", f"Пишіть на {mail()} — зазвичай відповідаємо протягом двох днів.", [
  ("Як додати віджет?", "Заблокуйте iPhone, довго натисніть на екран блокування, торкніться «Налаштувати» → «Екран блокування», торкніться області віджетів і оберіть Blink Words."),
  ("Слово не змінюється", "iOS оновлює віджети за власним розкладом; застосунок наперед планує слова, тому зазвичай усе працює. Відкрийте Blink Words, перевірте інтервал і години паузи або приберіть і знову додайте віджет. Режим енергозбереження може сповільнювати оновлення."),
  ("Кнопки на віджеті не реагують", "Після оновлення застосунку приберіть віджет і додайте знову."),
  ("Як відновити Premium?", "Головний екран застосунку → «Відновити покупку», з тим самим акаунтом Apple."),
  ("Це підписка?", "Ні. Premium — разова покупка.")]),
"de": ("Support", f"Schreib an {mail()} — wir antworten meist innerhalb von zwei Tagen.", [
  ("Wie füge ich das Widget hinzu?", "Sperre dein iPhone, drücke lange auf den Sperrbildschirm, tippe auf „Anpassen“ → „Sperrbildschirm“, tippe auf den Widget-Bereich und wähle Blink Words."),
  ("Das Wort ändert sich nicht", "iOS aktualisiert Widgets nach eigenem Zeitplan; die App plant die Wörter im Voraus. Öffne Blink Words einmal, prüfe Intervall und Pausenzeiten oder entferne das Widget und füge es neu hinzu. Der Stromsparmodus kann Updates verlangsamen."),
  ("Die Widget-Tasten reagieren nicht", "Entferne das Widget nach dem App-Update und füge es erneut hinzu."),
  ("Wie stelle ich Premium wieder her?", "Startbildschirm der App → Kauf wiederherstellen, mit demselben Apple Account."),
  ("Ist das ein Abo?", "Nein. Premium ist ein einmaliger Kauf.")]),
"es": ("Soporte", f"Escribe a {mail()}: solemos responder en dos días.", [
  ("¿Cómo añado el widget?", "Bloquea el iPhone, mantén pulsada la pantalla de bloqueo, toca Personalizar → Pantalla de bloqueo, toca la zona de widgets y elige Blink Words."),
  ("La palabra no cambia", "iOS actualiza los widgets según su propio calendario; la app planifica las palabras de antemano. Abre Blink Words, revisa el intervalo y las horas de pausa o quita y vuelve a añadir el widget. El modo de bajo consumo puede ralentizar las actualizaciones."),
  ("Los botones del widget no responden", "Tras actualizar la app, quita el widget y añádelo de nuevo."),
  ("¿Cómo restauro Premium?", "Pantalla principal de la app → Restaurar compra, con la misma cuenta de Apple."),
  ("¿Es una suscripción?", "No. Premium es una compra única.")]),
"fr": ("Assistance", f"Écris à {mail()} — nous répondons généralement sous deux jours.", [
  ("Comment ajouter le widget ?", "Verrouille ton iPhone, appuie longuement sur l'écran verrouillé, touche Personnaliser → Écran verrouillé, touche la zone des widgets et choisis Blink Words."),
  ("Le mot ne change pas", "iOS met à jour les widgets selon son propre calendrier ; l'app planifie les mots à l'avance. Ouvre Blink Words, vérifie l'intervalle et les heures de pause, ou retire puis rajoute le widget. Le mode économie d'énergie peut ralentir les mises à jour."),
  ("Les boutons du widget ne réagissent pas", "Après la mise à jour de l'app, retire le widget et ajoute-le à nouveau."),
  ("Comment restaurer Premium ?", "Écran principal de l'app → Restaurer l'achat, avec le même compte Apple."),
  ("Est-ce un abonnement ?", "Non. Premium est un achat unique.")]),
"pl": ("Wsparcie", f"Napisz na {mail()} — zwykle odpowiadamy w ciągu dwóch dni.", [
  ("Jak dodać widżet?", "Zablokuj iPhone'a, przytrzymaj ekran blokady, stuknij Dostosuj → Ekran blokady, stuknij obszar widżetów i wybierz Blink Words."),
  ("Słowo się nie zmienia", "iOS odświeża widżety według własnego harmonogramu; aplikacja planuje słowa z wyprzedzeniem. Otwórz Blink Words, sprawdź interwał i godziny przerwy albo usuń i dodaj widżet ponownie. Tryb niskiego zużycia energii może spowalniać odświeżanie."),
  ("Przyciski widżetu nie reagują", "Po aktualizacji aplikacji usuń widżet i dodaj go ponownie."),
  ("Jak przywrócić Premium?", "Ekran główny aplikacji → Przywróć zakup, z tym samym kontem Apple."),
  ("Czy to subskrypcja?", "Nie. Premium to zakup jednorazowy.")]),
"it": ("Supporto", f"Scrivi a {mail()}: di solito rispondiamo entro due giorni.", [
  ("Come aggiungo il widget?", "Blocca l'iPhone, tieni premuto sulla schermata di blocco, tocca Personalizza → Schermata di blocco, tocca l'area dei widget e scegli Blink Words."),
  ("La parola non cambia", "iOS aggiorna i widget secondo un proprio calendario; l'app pianifica le parole in anticipo. Apri Blink Words, controlla intervallo e ore di pausa oppure rimuovi e aggiungi di nuovo il widget. La modalità risparmio energetico può rallentare gli aggiornamenti."),
  ("I pulsanti del widget non rispondono", "Dopo l'aggiornamento dell'app, rimuovi il widget e aggiungilo di nuovo."),
  ("Come ripristino Premium?", "Schermata principale dell'app → Ripristina acquisto, con lo stesso Account Apple."),
  ("È un abbonamento?", "No. Premium è un acquisto una tantum.")]),
"pt": ("Suporte", f"Escreva para {mail()} — costumamos responder em até dois dias.", [
  ("Como adiciono o widget?", "Bloqueie o iPhone, toque e segure a tela de bloqueio, toque em Personalizar → Tela Bloqueada, toque na área de widgets e escolha Blink Words."),
  ("A palavra não muda", "O iOS atualiza widgets no próprio ritmo; o app planeja as palavras com antecedência. Abra o Blink Words, confira o intervalo e o horário de pausa ou remova e adicione o widget de novo. O Modo de Pouca Energia pode atrasar as atualizações."),
  ("Os botões do widget não respondem", "Depois de atualizar o app, remova o widget e adicione de novo."),
  ("Como restauro o Premium?", "Tela principal do app → Restaurar compra, com a mesma Conta Apple."),
  ("É assinatura?", "Não. O Premium é uma compra única.")]),
}

H = {
"en": ("Blink Words — learn words on your Lock Screen", "A new word with transcription and translation every time you look at your phone. 8 languages, any pair, levels A1–C1, guess mode and quick reviews. No account, no ads, one-time purchase."),
"uk": ("Blink Words — слова на екрані блокування", "Нове слово з транскрипцією й перекладом щоразу, коли дивишся на телефон. 8 мов, будь-яка пара, рівні A1–C1, режим «вгадай» і швидкі повторення. Без акаунта, без реклами, разова покупка."),
"de": ("Blink Words — Wörter auf dem Sperrbildschirm", "Bei jedem Blick aufs Handy ein neues Wort mit Lautschrift und Übersetzung. 8 Sprachen, jedes Paar, Niveaus A1–C1, Ratemodus und schnelle Wiederholungen. Kein Konto, keine Werbung, einmaliger Kauf."),
"es": ("Blink Words — palabras en tu pantalla de bloqueo", "Una palabra nueva con transcripción y traducción cada vez que miras el móvil. 8 idiomas, cualquier par, niveles A1–C1, modo adivinar y repasos rápidos. Sin cuenta, sin anuncios, pago único."),
"fr": ("Blink Words — des mots sur ton écran verrouillé", "Un nouveau mot avec transcription et traduction à chaque coup d'œil. 8 langues, toute combinaison, niveaux A1–C1, mode devinette et révisions rapides. Sans compte, sans pub, achat unique."),
"pl": ("Blink Words — słowa na ekranie blokady", "Nowe słowo z transkrypcją i tłumaczeniem za każdym spojrzeniem na telefon. 8 języków, dowolna para, poziomy A1–C1, tryb zgadywania i szybkie powtórki. Bez konta, bez reklam, jednorazowy zakup."),
"it": ("Blink Words — parole sulla schermata di blocco", "Una parola nuova con trascrizione e traduzione ogni volta che guardi il telefono. 8 lingue, qualsiasi coppia, livelli A1–C1, modalità indovina e ripassi veloci. Nessun account, nessuna pubblicità, acquisto una tantum."),
"pt": ("Blink Words — palavras na tela de bloqueio", "Uma palavra nova com transcrição e tradução sempre que você olha o celular. 8 idiomas, qualquer par, níveis A1–C1, modo adivinhar e revisões rápidas. Sem conta, sem anúncios, compra única."),
}

def privacy(code):
    title, short, secs = P[code]
    body = f'<p class="muted">{UPD_LABEL[code]}: {UPDATED[code]}</p><div class="card">{short}</div>'
    body += "".join(f"<h2>{html.escape(h)}</h2><p>{p}</p>" for h, p in secs)
    return title, body

def support(code):
    title, intro, faq = S[code]
    body = f'<div class="card">{intro}</div>' + "".join(f"<h2>{html.escape(q)}</h2><p>{html.escape(a)}</p>" for q, a in faq)
    return title, body

def home(code):
    title, text = H[code]
    n = NAV[code]
    return title, f'<p>{html.escape(text)}</p><p><a href="privacy/">{n[1]}</a> · <a href="support/">{n[2]}</a></p>'

def page(builder, depth, current):
    prefix = "../" * depth
    links = [prefix or "./", prefix + "privacy/", prefix + "support/"]
    sections = []
    for code, _ in LANGS:
        title, body = builder(code)
        nav = " ".join(
            f'<a href="{href}"{" aria-current=page" if i == current else ""}>{html.escape(label)}</a>'
            for i, (label, href) in enumerate(zip(NAV[code], links)))
        sections.append(
            f'<section lang="{code}" data-title="{html.escape(title)}"><nav>{nav}</nav>'
            f'<h1>{html.escape(title)}</h1>{body}<footer>© 2026 Artur Lisetskyi</footer></section>')
    buttons = "".join(f'<button type="button" data-l="{c}">{n}</button>' for c, n in LANGS)
    first_title = builder("en")[0]
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(first_title)}</title><meta name="description" content="{html.escape(first_title)}">
<style>{CSS}</style></head><body><main>
<header><a class="brand" href="{prefix or './'}">Blink Words</a><div class="langs">{buttons}</div></header>
{''.join(sections)}
</main><script>{JS}</script></body></html>
"""

def write(rel, text):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8").write(text)
    print("wrote", rel, len(text.encode()))

write("index.html", page(home, 0, 0))
write("privacy/index.html", page(privacy, 1, 1))
write("support/index.html", page(support, 1, 2))
