# Builds blinkwords/{index,privacy,support}/index.html (8 languages on one page, language switch).
# Run: python3 blinkwords/build.py
import html, json, os

ROOT = os.path.dirname(os.path.abspath(__file__))
EMAIL = "lumisupport52@gmail.com"
LANGS = [("en", "English"), ("uk", "Українська"), ("de", "Deutsch"), ("es", "Español"),
         ("fr", "Français"), ("pl", "Polski"), ("it", "Italiano"), ("pt", "Português")]
UPDATED = {"en": "30 December 2026", "uk": "30 грудня 2026 р.", "de": "30. Dezember 2026", "es": "30 de diciembre de 2026",
           "fr": "30 décembre 2026", "pl": "30 grudnia 2026 r.", "it": "30 dicembre 2026", "pt": "30 de dezembro de 2026"}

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
h3{font-size:16px;margin:18px 0 2px}ol{padding-left:22px}
.cta{display:inline-block;background:var(--accent);color:#fff;text-decoration:none;font-weight:600;padding:10px 18px;border-radius:12px}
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
   ("What stays on your device", "Your settings (languages, level, interval, pause hours), the words you marked as known, your review progress and, if you choose one, a widget background photo. They are stored only on your iPhone or Mac, in a storage area shared with the app's own widget. Deleting the app deletes them."),
   ("Photos", "If you pick a photo for the widget background, the app gets only that one photo through the system photo picker. It is downscaled and kept on your device. The app has no access to the rest of your library."),
   ("Pronunciation", "Words are spoken by the speech engine built into iOS and macOS. The app itself does not record or send audio."),
   ("Purchases", f"The one-time Premium purchase is handled by Apple through the App Store. We do not see your payment details. See {APPLE}'s privacy policy."),
   ("Children", "The app is suitable for all ages and collects no data from anyone, including children."),
   ("Changes", "If this policy changes, we will update this page and the date above."),
   ("Contact", f"Questions: {mail()}.")]),
"uk": ("Політика конфіденційності",
  "Blink Words не має акаунтів, реклами, аналітики й трекінгу. Розробник не має серверів і не отримує жодних ваших даних.",
  [("Хто ми", f"Blink Words розробляє Артур Лісецький («ми»). Контакт: {mail()}."),
   ("Які дані ми збираємо", "Жодних. Застосунок не збирає, не надсилає й не продає персональні дані."),
   ("Що зберігається на пристрої", "Ваші налаштування (мови, рівень, інтервал, години паузи), слова, позначені як відомі, прогрес повторення і, якщо ви його оберете, фото для фону віджета. Усе це зберігається лише на вашому iPhone або Mac, у сховищі, спільному з віджетом застосунку. Видалення застосунку видаляє ці дані."),
   ("Фото", "Якщо ви обираєте фото для фону віджета, застосунок отримує лише це одне фото через системний вибір фото. Воно зменшується й зберігається на пристрої. Доступу до решти медіатеки застосунок не має."),
   ("Вимова", "Слова озвучує вбудований у iOS і macOS синтезатор мовлення. Сам застосунок не записує й не надсилає звук."),
   ("Покупки", f"Разову покупку Premium обробляє Apple через App Store. Ми не бачимо ваших платіжних даних. Див. політику конфіденційності {APPLE}."),
   ("Діти", "Застосунок підходить для будь-якого віку й не збирає даних ні від кого, зокрема від дітей."),
   ("Зміни", "Якщо політика зміниться, ми оновимо цю сторінку й дату вище."),
   ("Контакт", f"Питання: {mail()}.")]),
"de": ("Datenschutzerklärung",
  "Blink Words hat keine Konten, keine Werbung, keine Analyse und kein Tracking. Der Entwickler betreibt keine Server und erhält keine deiner Daten.",
  [("Wer wir sind", f"Blink Words wird von Artur Lisetskyi („wir“) entwickelt. Kontakt: {mail()}."),
   ("Welche Daten wir erheben", "Keine. Die App erhebt, sendet oder verkauft keine personenbezogenen Daten."),
   ("Was auf deinem Gerät bleibt", "Deine Einstellungen (Sprachen, Niveau, Intervall, Pausenzeiten), als bekannt markierte Wörter, dein Wiederholungsfortschritt und, falls gewählt, ein Hintergrundfoto für das Widget. Sie werden nur auf deinem iPhone oder Mac gespeichert, in einem mit dem eigenen Widget der App geteilten Bereich. Beim Löschen der App werden sie gelöscht."),
   ("Fotos", "Wählst du ein Foto für den Widget-Hintergrund, erhält die App über die Systemauswahl nur dieses eine Foto. Es wird verkleinert und auf dem Gerät gespeichert. Auf deine übrige Mediathek hat die App keinen Zugriff."),
   ("Aussprache", "Wörter werden von der in iOS und macOS integrierten Sprachausgabe gesprochen. Die App selbst nimmt keinen Ton auf und sendet keinen."),
   ("Käufe", f"Der einmalige Premium-Kauf wird von Apple über den App Store abgewickelt. Wir sehen keine Zahlungsdaten. Siehe die Datenschutzrichtlinie von {APPLE}."),
   ("Kinder", "Die App ist für alle Altersgruppen geeignet und erhebt von niemandem Daten, auch nicht von Kindern."),
   ("Änderungen", "Ändert sich diese Erklärung, aktualisieren wir diese Seite und das Datum oben."),
   ("Kontakt", f"Fragen: {mail()}.")]),
"es": ("Política de privacidad",
  "Blink Words no tiene cuentas, anuncios, analíticas ni seguimiento. El desarrollador no tiene servidores y no recibe ninguno de tus datos.",
  [("Quiénes somos", f"Blink Words es desarrollada por Artur Lisetskyi («nosotros»). Contacto: {mail()}."),
   ("Datos que recopilamos", "Ninguno. La app no recopila, envía ni vende datos personales."),
   ("Qué queda en tu dispositivo", "Tus ajustes (idiomas, nivel, intervalo, horas de pausa), las palabras marcadas como sabidas, tu progreso de repaso y, si la eliges, una foto de fondo para el widget. Se guardan solo en tu iPhone o Mac, en un espacio compartido con el widget de la propia app. Al borrar la app se borran."),
   ("Fotos", "Si eliges una foto para el fondo del widget, la app recibe solo esa foto mediante el selector del sistema. Se reduce y se guarda en el dispositivo. La app no tiene acceso al resto de tu fototeca."),
   ("Pronunciación", "Las palabras las pronuncia el motor de voz integrado en iOS y macOS. La app no graba ni envía audio."),
   ("Compras", f"La compra única de Premium la gestiona Apple a través del App Store. No vemos tus datos de pago. Consulta la política de privacidad de {APPLE}."),
   ("Menores", "La app es apta para todas las edades y no recopila datos de nadie, incluidos los menores."),
   ("Cambios", "Si esta política cambia, actualizaremos esta página y la fecha de arriba."),
   ("Contacto", f"Preguntas: {mail()}.")]),
"fr": ("Politique de confidentialité",
  "Blink Words n'a ni compte, ni publicité, ni statistiques, ni suivi. Le développeur n'exploite aucun serveur et ne reçoit aucune de tes données.",
  [("Qui sommes-nous", f"Blink Words est développée par Artur Lisetskyi (« nous »). Contact : {mail()}."),
   ("Données collectées", "Aucune. L'app ne collecte, n'envoie ni ne vend de données personnelles."),
   ("Ce qui reste sur ton appareil", "Tes réglages (langues, niveau, intervalle, heures de pause), les mots marqués comme connus, ta progression de révision et, si tu en choisis une, une photo de fond pour le widget. Ils sont stockés uniquement sur ton iPhone ou ton Mac, dans un espace partagé avec le widget de l'app. Supprimer l'app les supprime."),
   ("Photos", "Si tu choisis une photo pour le fond du widget, l'app ne reçoit que cette photo via le sélecteur du système. Elle est réduite et conservée sur l'appareil. L'app n'a pas accès au reste de ta photothèque."),
   ("Prononciation", "Les mots sont prononcés par le moteur vocal intégré à iOS et macOS. L'app n'enregistre ni n'envoie aucun son."),
   ("Achats", f"L'achat unique Premium est géré par Apple via l'App Store. Nous ne voyons pas tes données de paiement. Voir la politique de confidentialité d'{APPLE}."),
   ("Enfants", "L'app convient à tous les âges et ne collecte aucune donnée, y compris auprès des enfants."),
   ("Modifications", "Si cette politique change, nous mettrons à jour cette page et la date ci-dessus."),
   ("Contact", f"Questions : {mail()}.")]),
"pl": ("Polityka prywatności",
  "Blink Words nie ma kont, reklam, analityki ani śledzenia. Twórca nie prowadzi serwerów i nie otrzymuje żadnych twoich danych.",
  [("Kim jesteśmy", f"Blink Words tworzy Artur Lisetskyi („my”). Kontakt: {mail()}."),
   ("Jakie dane zbieramy", "Żadnych. Aplikacja nie zbiera, nie wysyła ani nie sprzedaje danych osobowych."),
   ("Co zostaje na urządzeniu", "Twoje ustawienia (języki, poziom, interwał, godziny przerwy), słowa oznaczone jako znane, postęp powtórek i, jeśli je wybierzesz, zdjęcie tła widżetu. Są przechowywane tylko na twoim iPhonie lub Macu, w obszarze wspólnym z widżetem aplikacji. Usunięcie aplikacji je usuwa."),
   ("Zdjęcia", "Jeśli wybierzesz zdjęcie na tło widżetu, aplikacja dostaje przez systemowy wybór zdjęć tylko to jedno zdjęcie. Jest pomniejszane i zapisywane na urządzeniu. Aplikacja nie ma dostępu do reszty biblioteki."),
   ("Wymowa", "Słowa wymawia syntezator mowy wbudowany w iOS i macOS. Sama aplikacja nie nagrywa ani nie wysyła dźwięku."),
   ("Zakupy", f"Jednorazowy zakup Premium obsługuje Apple przez App Store. Nie widzimy danych płatniczych. Zobacz politykę prywatności {APPLE}."),
   ("Dzieci", "Aplikacja jest odpowiednia dla każdego wieku i nie zbiera danych od nikogo, także od dzieci."),
   ("Zmiany", "Jeśli polityka się zmieni, zaktualizujemy tę stronę i datę powyżej."),
   ("Kontakt", f"Pytania: {mail()}.")]),
"it": ("Informativa sulla privacy",
  "Blink Words non ha account, pubblicità, analisi né tracciamento. Lo sviluppatore non gestisce server e non riceve nessuno dei tuoi dati.",
  [("Chi siamo", f"Blink Words è sviluppata da Artur Lisetskyi («noi»). Contatto: {mail()}."),
   ("Dati raccolti", "Nessuno. L'app non raccoglie, invia né vende dati personali."),
   ("Cosa resta sul dispositivo", "Le tue impostazioni (lingue, livello, intervallo, ore di pausa), le parole segnate come note, i progressi del ripasso e, se la scegli, una foto di sfondo per il widget. Sono salvati solo sul tuo iPhone o Mac, in uno spazio condiviso con il widget dell'app. Eliminando l'app vengono eliminati."),
   ("Foto", "Se scegli una foto per lo sfondo del widget, l'app riceve solo quella foto tramite il selettore di sistema. Viene ridotta e salvata sul dispositivo. L'app non ha accesso al resto della libreria."),
   ("Pronuncia", "Le parole sono pronunciate dal motore vocale integrato in iOS e macOS. L'app non registra né invia audio."),
   ("Acquisti", f"L'acquisto una tantum di Premium è gestito da Apple tramite l'App Store. Non vediamo i tuoi dati di pagamento. Vedi l'informativa sulla privacy di {APPLE}."),
   ("Minori", "L'app è adatta a tutte le età e non raccoglie dati da nessuno, inclusi i minori."),
   ("Modifiche", "Se questa informativa cambia, aggiorneremo questa pagina e la data sopra."),
   ("Contatto", f"Domande: {mail()}.")]),
"pt": ("Política de Privacidade",
  "O Blink Words não tem contas, anúncios, análises nem rastreamento. O desenvolvedor não mantém servidores e não recebe nenhum dado seu.",
  [("Quem somos", f"O Blink Words é desenvolvido por Artur Lisetskyi (“nós”). Contato: {mail()}."),
   ("Dados que coletamos", "Nenhum. O app não coleta, envia nem vende dados pessoais."),
   ("O que fica no seu dispositivo", "Suas configurações (idiomas, nível, intervalo, horário de pausa), as palavras marcadas como sabidas, seu progresso de revisão e, se você escolher, uma foto de fundo para o widget. Ficam apenas no seu iPhone ou Mac, em um espaço compartilhado com o widget do próprio app. Apagar o app apaga esses dados."),
   ("Fotos", "Se você escolher uma foto para o fundo do widget, o app recebe só essa foto pelo seletor do sistema. Ela é reduzida e guardada no dispositivo. O app não tem acesso ao resto da sua fototeca."),
   ("Pronúncia", "As palavras são faladas pelo mecanismo de voz integrado ao iOS e ao macOS. O app não grava nem envia áudio."),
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
  ("How do I add the widget on Mac?", "Control-click the desktop, choose Edit Widgets, find Blink Words and drag the widget onto the desktop. The current word is also in the menu bar."),
  ("The word doesn't change", "iOS updates widgets on its own schedule; the app pre-plans words so this usually works. Open Blink Words once, check the interval and pause hours, or remove and re-add the widget. Low Power Mode can slow widget updates."),
  ("The widget buttons don't react", "Remove the widget and add it again after updating the app."),
  ("How do I restore Premium?", "Home screen of the app → Restore purchase, signed in with the same Apple Account."),
  ("Is it a subscription?", "No. Premium is a one-time purchase.")]),
"uk": ("Підтримка", f"Пишіть на {mail()} — зазвичай відповідаємо протягом двох днів.", [
  ("Як додати віджет?", "Заблокуйте iPhone, довго натисніть на екран блокування, торкніться «Налаштувати» → «Екран блокування», торкніться області віджетів і оберіть Blink Words."),
  ("Як додати віджет на Mac?", "Клацніть по робочому столу з Control, оберіть «Редагувати віджети», знайдіть Blink Words і перетягніть віджет на робочий стіл. Поточне слово також є в рядку меню."),
  ("Слово не змінюється", "iOS оновлює віджети за власним розкладом; застосунок наперед планує слова, тому зазвичай усе працює. Відкрийте Blink Words, перевірте інтервал і години паузи або приберіть і знову додайте віджет. Режим енергозбереження може сповільнювати оновлення."),
  ("Кнопки на віджеті не реагують", "Після оновлення застосунку приберіть віджет і додайте знову."),
  ("Як відновити Premium?", "Головний екран застосунку → «Відновити покупку», з тим самим акаунтом Apple."),
  ("Це підписка?", "Ні. Premium — разова покупка.")]),
"de": ("Support", f"Schreib an {mail()} — wir antworten meist innerhalb von zwei Tagen.", [
  ("Wie füge ich das Widget hinzu?", "Sperre dein iPhone, drücke lange auf den Sperrbildschirm, tippe auf „Anpassen“ → „Sperrbildschirm“, tippe auf den Widget-Bereich und wähle Blink Words."),
  ("Wie füge ich das Widget auf dem Mac hinzu?", "Klicke mit gedrückter Ctrl-Taste auf den Schreibtisch, wähle „Widgets bearbeiten“, suche Blink Words und ziehe das Widget auf den Schreibtisch. Das aktuelle Wort steht auch in der Menüleiste."),
  ("Das Wort ändert sich nicht", "iOS aktualisiert Widgets nach eigenem Zeitplan; die App plant die Wörter im Voraus. Öffne Blink Words einmal, prüfe Intervall und Pausenzeiten oder entferne das Widget und füge es neu hinzu. Der Stromsparmodus kann Updates verlangsamen."),
  ("Die Widget-Tasten reagieren nicht", "Entferne das Widget nach dem App-Update und füge es erneut hinzu."),
  ("Wie stelle ich Premium wieder her?", "Startbildschirm der App → Kauf wiederherstellen, mit demselben Apple Account."),
  ("Ist das ein Abo?", "Nein. Premium ist ein einmaliger Kauf.")]),
"es": ("Soporte", f"Escribe a {mail()}: solemos responder en dos días.", [
  ("¿Cómo añado el widget?", "Bloquea el iPhone, mantén pulsada la pantalla de bloqueo, toca Personalizar → Pantalla de bloqueo, toca la zona de widgets y elige Blink Words."),
  ("¿Cómo añado el widget en Mac?", "Haz clic con Control en el escritorio, elige Editar widgets, busca Blink Words y arrastra el widget al escritorio. La palabra actual también está en la barra de menús."),
  ("La palabra no cambia", "iOS actualiza los widgets según su propio calendario; la app planifica las palabras de antemano. Abre Blink Words, revisa el intervalo y las horas de pausa o quita y vuelve a añadir el widget. El modo de bajo consumo puede ralentizar las actualizaciones."),
  ("Los botones del widget no responden", "Tras actualizar la app, quita el widget y añádelo de nuevo."),
  ("¿Cómo restauro Premium?", "Pantalla principal de la app → Restaurar compra, con la misma cuenta de Apple."),
  ("¿Es una suscripción?", "No. Premium es una compra única.")]),
"fr": ("Assistance", f"Écris à {mail()} — nous répondons généralement sous deux jours.", [
  ("Comment ajouter le widget ?", "Verrouille ton iPhone, appuie longuement sur l'écran verrouillé, touche Personnaliser → Écran verrouillé, touche la zone des widgets et choisis Blink Words."),
  ("Comment ajouter le widget sur Mac ?", "Clique sur le bureau en maintenant Contrôle, choisis Modifier les widgets, cherche Blink Words et fais glisser le widget sur le bureau. Le mot actuel est aussi dans la barre des menus."),
  ("Le mot ne change pas", "iOS met à jour les widgets selon son propre calendrier ; l'app planifie les mots à l'avance. Ouvre Blink Words, vérifie l'intervalle et les heures de pause, ou retire puis rajoute le widget. Le mode économie d'énergie peut ralentir les mises à jour."),
  ("Les boutons du widget ne réagissent pas", "Après la mise à jour de l'app, retire le widget et ajoute-le à nouveau."),
  ("Comment restaurer Premium ?", "Écran principal de l'app → Restaurer l'achat, avec le même compte Apple."),
  ("Est-ce un abonnement ?", "Non. Premium est un achat unique.")]),
"pl": ("Wsparcie", f"Napisz na {mail()} — zwykle odpowiadamy w ciągu dwóch dni.", [
  ("Jak dodać widżet?", "Zablokuj iPhone'a, przytrzymaj ekran blokady, stuknij Dostosuj → Ekran blokady, stuknij obszar widżetów i wybierz Blink Words."),
  ("Jak dodać widżet na Macu?", "Kliknij biurko z klawiszem Control, wybierz Edytuj widżety, znajdź Blink Words i przeciągnij widżet na biurko. Bieżące słowo jest też na pasku menu."),
  ("Słowo się nie zmienia", "iOS odświeża widżety według własnego harmonogramu; aplikacja planuje słowa z wyprzedzeniem. Otwórz Blink Words, sprawdź interwał i godziny przerwy albo usuń i dodaj widżet ponownie. Tryb niskiego zużycia energii może spowalniać odświeżanie."),
  ("Przyciski widżetu nie reagują", "Po aktualizacji aplikacji usuń widżet i dodaj go ponownie."),
  ("Jak przywrócić Premium?", "Ekran główny aplikacji → Przywróć zakup, z tym samym kontem Apple."),
  ("Czy to subskrypcja?", "Nie. Premium to zakup jednorazowy.")]),
"it": ("Supporto", f"Scrivi a {mail()}: di solito rispondiamo entro due giorni.", [
  ("Come aggiungo il widget?", "Blocca l'iPhone, tieni premuto sulla schermata di blocco, tocca Personalizza → Schermata di blocco, tocca l'area dei widget e scegli Blink Words."),
  ("Come aggiungo il widget su Mac?", "Fai clic sulla scrivania tenendo premuto Control, scegli Modifica widget, cerca Blink Words e trascina il widget sulla scrivania. La parola attuale è anche nella barra dei menu."),
  ("La parola non cambia", "iOS aggiorna i widget secondo un proprio calendario; l'app pianifica le parole in anticipo. Apri Blink Words, controlla intervallo e ore di pausa oppure rimuovi e aggiungi di nuovo il widget. La modalità risparmio energetico può rallentare gli aggiornamenti."),
  ("I pulsanti del widget non rispondono", "Dopo l'aggiornamento dell'app, rimuovi il widget e aggiungilo di nuovo."),
  ("Come ripristino Premium?", "Schermata principale dell'app → Ripristina acquisto, con lo stesso Account Apple."),
  ("È un abbonamento?", "No. Premium è un acquisto una tantum.")]),
"pt": ("Suporte", f"Escreva para {mail()} — costumamos responder em até dois dias.", [
  ("Como adiciono o widget?", "Bloqueie o iPhone, toque e segure a tela de bloqueio, toque em Personalizar → Tela Bloqueada, toque na área de widgets e escolha Blink Words."),
  ("Como adiciono o widget no Mac?", "Clique na mesa com a tecla Control, escolha Editar Widgets, procure o Blink Words e arraste o widget para a mesa. A palavra atual também fica na barra de menus."),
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

APPSTORE = "https://apps.apple.com/app/id6844718974"

# Home page content: (cta, features title, features, how title, steps, plans title, free, premium, faq title, faq)
HX = {
"en": ("Download on the App Store", "What you get", [
   "Lock Screen and Home Screen widgets with a new word, its transcription (IPA) and translation",
   "Buttons right on the widget: “I know it” hides the word, “next” shows another",
   "Guess mode: the word comes first, the translation a little later",
   "Quick quizzes with spaced repetition for the words you saw on the widget",
   "8 languages in any pair: English, Ukrainian, German, Spanish, French, Polish, Italian, Portuguese",
   "2,800+ hand-checked words, levels A1–C1, 31 topics: travel, IT, business, career and job interviews, food, health and more",
   "Exam word sets: НМТ English for Ukraine, IELTS / TOEFL and Goethe-Zertifikat A1–B1; several sets can be on at once",
   "Daily review reminder, natural pronunciation, 15 widget styles or your own photo",
   "Works offline. No account, no ads, no data collected",
   "On Mac: desktop widgets and the current word in the menu bar. One purchase unlocks Premium on both iPhone and Mac"],
  "How it works", ["Pick the language you speak and the one you learn.", "Add the Blink Words widget to your Lock Screen.", "Every time you look at your phone, you see a new word. Tap “I know it” for words you already know."],
  "Free and Premium", "Free: levels A1 and A2 (about 1,000 words) in all languages, widgets and reviews.",
  "Premium, a one-time purchase with no subscription: levels B1–C1, topics, guess mode, all widget styles and your own photo.",
  "Questions", [
   ("Which iPhones are supported?", "Any iPhone with iOS 17 or later."),
   ("Does it work on Mac?", "Yes, on macOS 15 or later: desktop widgets, the word in the menu bar and reviews in the app window. Premium bought once works on iPhone and Mac."),
   ("Is it a subscription?", "No. Premium is paid once and stays yours."),
   ("Does it need the internet?", "No. All words are inside the app, so it works offline."),
   ("Can I learn English from Ukrainian, or Spanish from German?", "Yes. Any of the 8 languages can be your own language or the one you learn.")]),
"uk": ("Завантажити в App Store", "Що вміє застосунок", [
   "Віджети для екрана блокування й домашнього екрана: нове слово, транскрипція (IPA) і переклад",
   "Кнопки прямо на віджеті: «знаю» прибирає слово, «далі» показує наступне",
   "Режим «вгадай»: спершу слово, переклад трохи пізніше",
   "Короткі тести з інтервальним повторенням для слів, які ви бачили на віджеті",
   "8 мов у будь-якій парі: англійська, українська, німецька, іспанська, французька, польська, італійська, португальська",
   "Понад 2800 перевірених слів, рівні A1–C1, 31 тема: подорожі, IT, бізнес, кар'єра та співбесіди, їжа, здоров'я та інші",
   "Набори слів для іспитів: НМТ з англійської, IELTS / TOEFL і Goethe-Zertifikat A1–B1; можна вмикати кілька одночасно",
   "Щоденне нагадування, природна вимова, 15 стилів віджета або власне фото",
   "Працює офлайн. Без акаунта, реклами і збору даних",
   "На Mac: віджети на робочому столі й поточне слово в рядку меню. Одна покупка відкриває Premium і на iPhone, і на Mac"],
  "Як це працює", ["Оберіть мову, якою говорите, і мову, яку вчите.", "Додайте віджет Blink Words на екран блокування.", "Щоразу, коли дивитеся на телефон, бачите нове слово. Знайомі слова прибирайте кнопкою «знаю»."],
  "Безкоштовно і Premium", "Безкоштовно: рівні A1 і A2 (близько 1000 слів) усіма мовами, віджети й повторення.",
  "Premium — разова покупка без підписки: рівні B1–C1, теми, режим «вгадай», усі стилі віджета і власне фото.",
  "Питання", [
   ("Які iPhone підтримуються?", "Будь-який iPhone з iOS 17 або новішою."),
   ("Чи працює на Mac?", "Так, на macOS 15 або новішій: віджети на робочому столі, слово в рядку меню і повторення у вікні застосунку. Premium, купений один раз, працює і на iPhone, і на Mac."),
   ("Це підписка?", "Ні. Premium оплачується один раз і лишається назавжди."),
   ("Чи потрібен інтернет?", "Ні. Усі слова вже в застосунку, він працює офлайн."),
   ("Можна вчити англійську з української чи іспанську з німецької?", "Так. Будь-яка з 8 мов може бути і вашою, і тією, яку ви вчите.")]),
"de": ("Im App Store laden", "Das bietet die App", [
   "Widgets für Sperr- und Home-Bildschirm mit neuem Wort, Lautschrift (IPA) und Übersetzung",
   "Tasten direkt im Widget: „Kenne ich“ blendet das Wort aus, „weiter“ zeigt das nächste",
   "Ratemodus: erst das Wort, die Übersetzung etwas später",
   "Kurze Quizze mit verteilter Wiederholung für Wörter aus dem Widget",
   "8 Sprachen in jeder Kombination: Englisch, Ukrainisch, Deutsch, Spanisch, Französisch, Polnisch, Italienisch, Portugiesisch",
   "Über 2.800 geprüfte Wörter, Niveaus A1–C1, 31 Themen: Reisen, IT, Business, Karriere und Vorstellungsgespräch, Essen, Gesundheit und mehr",
   "Wortschatz für Prüfungen: Goethe-Zertifikat A1–B1, IELTS / TOEFL und mehr; mehrere Sets gleichzeitig",
   "Tägliche Erinnerung, natürliche Aussprache, 15 Widget-Stile oder eigenes Foto",
   "Funktioniert offline. Kein Konto, keine Werbung, keine Datenerhebung",
   "Auf dem Mac: Schreibtisch-Widgets und das aktuelle Wort in der Menüleiste. Ein Kauf schaltet Premium auf iPhone und Mac frei"],
  "So funktioniert's", ["Wähle deine Sprache und die Sprache, die du lernst.", "Füge das Blink-Words-Widget zum Sperrbildschirm hinzu.", "Bei jedem Blick aufs Handy siehst du ein neues Wort. Bekannte Wörter blendest du mit „Kenne ich“ aus."],
  "Gratis und Premium", "Gratis: Niveaus A1 und A2 (ca. 1.000 Wörter) in allen Sprachen, Widgets und Wiederholungen.",
  "Premium, einmaliger Kauf ohne Abo: Niveaus B1–C1, Themen, Ratemodus, alle Widget-Stile und eigenes Foto.",
  "Fragen", [
   ("Welche iPhones werden unterstützt?", "Jedes iPhone mit iOS 17 oder neuer."),
   ("Funktioniert es auf dem Mac?", "Ja, ab macOS 15: Widgets auf dem Schreibtisch, das Wort in der Menüleiste und Wiederholungen im App-Fenster. Einmal gekauftes Premium gilt auf iPhone und Mac."),
   ("Ist das ein Abo?", "Nein. Premium zahlst du einmal und behältst es."),
   ("Brauche ich Internet?", "Nein. Alle Wörter sind in der App, sie funktioniert offline."),
   ("Kann ich Spanisch aus dem Deutschen lernen?", "Ja. Jede der 8 Sprachen kann deine Sprache oder die Lernsprache sein.")]),
"es": ("Descargar en el App Store", "Qué incluye", [
   "Widgets de pantalla de bloqueo y de inicio con una palabra nueva, su transcripción (AFI) y traducción",
   "Botones en el propio widget: «me la sé» la oculta y «siguiente» muestra otra",
   "Modo adivinar: primero la palabra, la traducción un poco después",
   "Pruebas rápidas con repetición espaciada para las palabras del widget",
   "8 idiomas en cualquier combinación: inglés, ucraniano, alemán, español, francés, polaco, italiano, portugués",
   "Más de 2800 palabras revisadas, niveles A1–C1, 31 temas: viajes, IT, negocios, carrera y entrevistas, comida, salud y más",
   "Listas de palabras para exámenes, por ejemplo IELTS / TOEFL; puedes activar varias a la vez",
   "Recordatorio diario, pronunciación natural, 15 estilos de widget o tu propia foto",
   "Funciona sin conexión. Sin cuenta, sin anuncios, sin recopilar datos",
   "En Mac: widgets en el escritorio y la palabra actual en la barra de menús. Una sola compra desbloquea Premium en iPhone y Mac"],
  "Cómo funciona", ["Elige tu idioma y el idioma que aprendes.", "Añade el widget de Blink Words a tu pantalla de bloqueo.", "Cada vez que miras el móvil, ves una palabra nueva. Oculta las que ya sabes con «me la sé»."],
  "Gratis y Premium", "Gratis: niveles A1 y A2 (unas 1000 palabras) en todos los idiomas, widgets y repasos.",
  "Premium, pago único sin suscripción: niveles B1–C1, temas, modo adivinar, todos los estilos y tu propia foto.",
  "Preguntas", [
   ("¿Qué iPhone es compatible?", "Cualquier iPhone con iOS 17 o posterior."),
   ("¿Funciona en Mac?", "Sí, con macOS 15 o posterior: widgets en el escritorio, la palabra en la barra de menús y repasos en la ventana de la app. Premium, comprado una vez, funciona en iPhone y Mac."),
   ("¿Es una suscripción?", "No. Premium se paga una vez y es tuyo para siempre."),
   ("¿Necesita internet?", "No. Todas las palabras están en la app y funciona sin conexión."),
   ("¿Puedo aprender inglés desde el español?", "Sí. Cualquiera de los 8 idiomas puede ser el tuyo o el que aprendes.")]),
"fr": ("Télécharger dans l'App Store", "Ce que propose l'app", [
   "Widgets pour l'écran verrouillé et l'écran d'accueil avec un mot, sa transcription (API) et sa traduction",
   "Boutons sur le widget : « je connais » masque le mot, « suivant » en affiche un autre",
   "Mode devinette : d'abord le mot, la traduction un peu plus tard",
   "Quiz rapides avec répétition espacée pour les mots vus sur le widget",
   "8 langues dans toutes les combinaisons : anglais, ukrainien, allemand, espagnol, français, polonais, italien, portugais",
   "Plus de 2 800 mots vérifiés, niveaux A1–C1, 31 thèmes : voyage, informatique, affaires, carrière et entretiens, cuisine, santé…",
   "Listes de mots pour les examens, par exemple IELTS / TOEFL ; plusieurs à la fois",
   "Rappel quotidien, prononciation naturelle, 15 styles de widget ou ta propre photo",
   "Fonctionne hors ligne. Sans compte, sans pub, sans collecte de données",
   "Sur Mac : widgets sur le bureau et le mot actuel dans la barre des menus. Un seul achat débloque Premium sur iPhone et Mac"],
  "Comment ça marche", ["Choisis ta langue et celle que tu apprends.", "Ajoute le widget Blink Words à ton écran verrouillé.", "À chaque coup d'œil, un nouveau mot. Masque ceux que tu connais avec « je connais »."],
  "Gratuit et Premium", "Gratuit : niveaux A1 et A2 (environ 1 000 mots) dans toutes les langues, widgets et révisions.",
  "Premium, achat unique sans abonnement : niveaux B1–C1, thèmes, mode devinette, tous les styles et ta propre photo.",
  "Questions", [
   ("Quels iPhone sont compatibles ?", "Tout iPhone sous iOS 17 ou plus récent."),
   ("Ça marche sur Mac ?", "Oui, avec macOS 15 ou plus récent : widgets sur le bureau, le mot dans la barre des menus et les révisions dans la fenêtre de l'app. Premium acheté une fois fonctionne sur iPhone et Mac."),
   ("Est-ce un abonnement ?", "Non. Premium se paie une seule fois."),
   ("Faut-il internet ?", "Non. Tous les mots sont dans l'app, elle fonctionne hors ligne."),
   ("Puis-je apprendre l'anglais depuis le français ?", "Oui. Chacune des 8 langues peut être la tienne ou celle que tu apprends.")]),
"pl": ("Pobierz z App Store", "Co oferuje aplikacja", [
   "Widżety na ekran blokady i ekran główny z nowym słowem, transkrypcją (IPA) i tłumaczeniem",
   "Przyciski na widżecie: „znam” ukrywa słowo, „dalej” pokazuje kolejne",
   "Tryb zgadywania: najpierw słowo, tłumaczenie trochę później",
   "Szybkie quizy z powtórkami w odstępach dla słów z widżetu",
   "8 języków w dowolnej parze: angielski, ukraiński, niemiecki, hiszpański, francuski, polski, włoski, portugalski",
   "Ponad 2800 sprawdzonych słów, poziomy A1–C1, 31 tematów: podróże, IT, biznes, kariera i rozmowy o pracę, jedzenie, zdrowie i inne",
   "Zestawy słów do egzaminów, np. IELTS / TOEFL; kilka naraz",
   "Codzienne przypomnienie, naturalna wymowa, 15 stylów widżetu lub własne zdjęcie",
   "Działa offline. Bez konta, bez reklam, bez zbierania danych",
   "Na Macu: widżety na biurku i bieżące słowo na pasku menu. Jeden zakup odblokowuje Premium na iPhonie i Macu"],
  "Jak to działa", ["Wybierz swój język i język, którego się uczysz.", "Dodaj widżet Blink Words do ekranu blokady.", "Za każdym spojrzeniem na telefon widzisz nowe słowo. Znane słowa ukryj przyciskiem „znam”."],
  "Za darmo i Premium", "Za darmo: poziomy A1 i A2 (ok. 1000 słów) we wszystkich językach, widżety i powtórki.",
  "Premium, jednorazowy zakup bez subskrypcji: poziomy B1–C1, tematy, tryb zgadywania, wszystkie style i własne zdjęcie.",
  "Pytania", [
   ("Jakie iPhone'y są obsługiwane?", "Każdy iPhone z iOS 17 lub nowszym."),
   ("Czy działa na Macu?", "Tak, na macOS 15 lub nowszym: widżety na biurku, słowo na pasku menu i powtórki w oknie aplikacji. Premium kupione raz działa na iPhonie i Macu."),
   ("Czy to subskrypcja?", "Nie. Premium płacisz raz i zostaje na zawsze."),
   ("Czy potrzebny jest internet?", "Nie. Wszystkie słowa są w aplikacji, działa offline."),
   ("Czy mogę uczyć się angielskiego z polskiego?", "Tak. Każdy z 8 języków może być Twoim językiem lub tym, którego się uczysz.")]),
"it": ("Scarica sull'App Store", "Cosa offre l'app", [
   "Widget per schermata di blocco e Home con una parola, trascrizione (IPA) e traduzione",
   "Pulsanti sul widget: «la so» nasconde la parola, «avanti» ne mostra un'altra",
   "Modalità indovina: prima la parola, la traduzione poco dopo",
   "Quiz veloci con ripetizione dilazionata per le parole viste sul widget",
   "8 lingue in qualsiasi coppia: inglese, ucraino, tedesco, spagnolo, francese, polacco, italiano, portoghese",
   "Oltre 2800 parole verificate, livelli A1–C1, 31 argomenti: viaggi, IT, affari, carriera e colloqui, cibo, salute e altro",
   "Liste di parole per gli esami, per esempio IELTS / TOEFL; più liste insieme",
   "Promemoria giornaliero, pronuncia naturale, 15 stili del widget o la tua foto",
   "Funziona offline. Nessun account, nessuna pubblicità, nessun dato raccolto",
   "Su Mac: widget sulla scrivania e la parola attuale nella barra dei menu. Un solo acquisto sblocca Premium su iPhone e Mac"],
  "Come funziona", ["Scegli la tua lingua e quella che impari.", "Aggiungi il widget Blink Words alla schermata di blocco.", "Ogni volta che guardi il telefono vedi una parola nuova. Nascondi quelle che sai con «la so»."],
  "Gratis e Premium", "Gratis: livelli A1 e A2 (circa 1000 parole) in tutte le lingue, widget e ripassi.",
  "Premium, acquisto una tantum senza abbonamento: livelli B1–C1, argomenti, modalità indovina, tutti gli stili e la tua foto.",
  "Domande", [
   ("Quali iPhone sono supportati?", "Qualsiasi iPhone con iOS 17 o successivo."),
   ("Funziona su Mac?", "Sì, con macOS 15 o successivo: widget sulla scrivania, la parola nella barra dei menu e i ripassi nella finestra dell'app. Premium acquistato una volta funziona su iPhone e Mac."),
   ("È un abbonamento?", "No. Premium si paga una volta sola."),
   ("Serve internet?", "No. Tutte le parole sono nell'app, funziona offline."),
   ("Posso imparare l'inglese partendo dall'italiano?", "Sì. Ognuna delle 8 lingue può essere la tua o quella che impari.")]),
"pt": ("Baixar na App Store", "O que o app oferece", [
   "Widgets para a tela de bloqueio e de início com uma palavra nova, transcrição (IPA) e tradução",
   "Botões no próprio widget: “já sei” esconde a palavra, “próxima” mostra outra",
   "Modo adivinhar: primeiro a palavra, a tradução um pouco depois",
   "Quizzes rápidos com repetição espaçada para as palavras do widget",
   "8 idiomas em qualquer par: inglês, ucraniano, alemão, espanhol, francês, polonês, italiano, português",
   "Mais de 2.800 palavras revisadas, níveis A1–C1, 31 temas: viagem, TI, negócios, carreira e entrevistas, comida, saúde e mais",
   "Listas de palavras para provas, por exemplo IELTS / TOEFL; várias ao mesmo tempo",
   "Lembrete diário, pronúncia natural, 15 estilos de widget ou sua própria foto",
   "Funciona offline. Sem conta, sem anúncios, sem coleta de dados",
   "No Mac: widgets na mesa e a palavra atual na barra de menus. Uma única compra desbloqueia o Premium no iPhone e no Mac"],
  "Como funciona", ["Escolha o seu idioma e o idioma que você aprende.", "Adicione o widget do Blink Words à tela de bloqueio.", "Sempre que olhar o celular, verá uma palavra nova. Esconda as que já sabe com “já sei”."],
  "Grátis e Premium", "Grátis: níveis A1 e A2 (cerca de 1.000 palavras) em todos os idiomas, widgets e revisões.",
  "Premium, compra única sem assinatura: níveis B1–C1, temas, modo adivinhar, todos os estilos e sua própria foto.",
  "Perguntas", [
   ("Quais iPhones são compatíveis?", "Qualquer iPhone com iOS 17 ou posterior."),
   ("Funciona no Mac?", "Sim, no macOS 15 ou posterior: widgets na mesa, a palavra na barra de menus e revisões na janela do app. O Premium comprado uma vez funciona no iPhone e no Mac."),
   ("É assinatura?", "Não. O Premium é pago uma única vez."),
   ("Precisa de internet?", "Não. Todas as palavras estão no app, que funciona offline."),
   ("Posso aprender inglês a partir do português?", "Sim. Qualquer um dos 8 idiomas pode ser o seu ou o que você aprende.")]),
}

GUIDES = {
 "en": [("learn-words-on-lock-screen", "How to learn vocabulary on your iPhone Lock Screen"),
        ("learn-words-on-mac-desktop", "How to learn vocabulary on your Mac desktop and menu bar"),
        ("ielts-toefl-vocabulary", "IELTS and TOEFL vocabulary on your iPhone Lock Screen"),
        ("goethe-zertifikat-vocabulary", "Goethe-Zertifikat A1–B1 vocabulary on your iPhone Lock Screen"),
        ("vocabulary-widget-apps", "Vocabulary widget apps for iPhone: how to choose"),
        ("anki-alternative-lock-screen", "An Anki alternative for the iPhone Lock Screen")],
 "es": [("es/vocabulario-pantalla-de-bloqueo", "Cómo aprender vocabulario en la pantalla de bloqueo del iPhone")],
 "fr": [("fr/vocabulaire-ecran-verrouille", "Apprendre du vocabulaire sur l’écran verrouillé de l’iPhone")],
 "it": [("it/vocaboli-schermata-di-blocco", "Imparare vocaboli dalla schermata di blocco dell’iPhone")],
 "pt": [("pt/vocabulario-tela-de-bloqueio", "Como aprender vocabulário na tela de bloqueio do iPhone")],
 "de": [("de/vokabeln-sperrbildschirm", "Vokabeln auf dem iPhone-Sperrbildschirm lernen"),
        ("ielts-toefl-vocabulary", "IELTS and TOEFL vocabulary (English)"),
        ("anki-alternative-lock-screen", "An Anki alternative for the iPhone Lock Screen (English)"),
        ("vocabulary-widget-apps", "Vocabulary widget apps for iPhone (English)")],
 "pl": [("pl/slowka-na-ekranie-blokady", "Jak uczyć się słówek z ekranu blokady iPhone’a"),
        ("anki-alternative-lock-screen", "An Anki alternative for the iPhone Lock Screen (English)"),
        ("vocabulary-widget-apps", "Vocabulary widget apps for iPhone (English)")],
 "uk": [("uk/slova-dlia-nmt-z-angliiskoi", "Слова для НМТ з англійської на екрані блокування"),
        ("uk/slova-dlia-ielts", "Слова для IELTS і TOEFL"),
        ("uk/slova-dlia-goethe-zertifikat", "Німецькі слова для Goethe-Zertifikat A1–B1"),
        ("uk/slova-na-ekrani-blokuvannia", "Як вчити англійські слова з екрана блокування iPhone"),
        ("uk/vidzhety-dlia-vyvchennia-sliv", "Віджети для вивчення слів на iPhone: як обрати"),
        ("uk/slova-na-robochomu-stoli-mac", "Як вчити слова на робочому столі й у рядку меню Mac")],
}
GUIDES_T = {"en": "Guides", "uk": "Інструкції", "de": "Anleitungen", "es": "Guías",
            "fr": "Guides", "pl": "Poradniki", "it": "Guide", "pt": "Guias"}

def home(code):
    title, text = H[code]
    cta, ft, feats, ht, steps, pt, free, prem, qt, faq = HX[code]
    e = html.escape
    b = f'<p>{e(text)}</p><p><a class="cta" href="{APPSTORE}">{e(cta)}</a></p>'
    b += f'<h2>{e(ft)}</h2><ul>' + "".join(f"<li>{e(x)}</li>" for x in feats) + "</ul>"
    b += f'<h2>{e(ht)}</h2><ol>' + "".join(f"<li>{e(x)}</li>" for x in steps) + "</ol>"
    b += f'<h2>{e(pt)}</h2><div class="card"><p>{e(free)}</p><p>{e(prem)}</p></div>'
    b += f'<h2>{e(qt)}</h2>' + "".join(f"<h3>{e(q)}</h3><p>{e(a)}</p>" for q, a in faq)
    gl = GUIDES.get(code, GUIDES["en"])
    b += f'<h2>{e(GUIDES_T.get(code, "Guides"))}</h2><ul>' + "".join(f'<li><a href="{s}/">{e(t)}</a></li>' for s, t in gl) + "</ul>"
    import build_wordlists
    b += f'<h2>{e(build_wordlists.U[code]["lists"])}</h2><ul>' + "".join(f'<li><a href="/blinkwords/{p["slug"]}/">{e(p["title"])}</a></li>' for p in build_wordlists.P if p["ui"] == code) + "</ul>"
    n = NAV[code]
    b += f'<p><a href="privacy/">{n[1]}</a> · <a href="support/">{n[2]}</a></p>'
    return title, b

import sys
sys.path.insert(0, os.path.join(os.path.dirname(ROOT), "studio"))
import core

APP = core.BY_SLUG["blinkwords"]
SHOTS = {"en": ["The widget on the Lock Screen", "Guess mode", "Home Screen widget", "8 languages in any pair"],
         "uk": ["Віджет на екрані блокування", "Режим «вгадай»", "Віджет на головному екрані", "8 мов у будь-якій парі"]}

LANGW = {"en": "languages", "uk": "мов", "de": "Sprachen", "es": "idiomas", "fr": "langues", "pl": "języków", "it": "lingue", "pt": "idiomas"}

def lang_url(code):
    return "/blinkwords/" if code == "en" else f"/blinkwords/{code}/"

def home_body(code):
    title, text = H[code]
    cta, ft, feats, ht, steps, pt, free, prem, qt, faq = HX[code]
    e = html.escape
    b = (f'<div class="hero"><img class="icon" src="/assets/apps/blinkwords/icon.png" alt="" width="112" height="112">'
         f'<div><h1>Blink Words</h1><p class="sub">{e(title.split(" — ", 1)[1][:1].upper() + title.split(" — ", 1)[1][1:])}</p>'
         f'<p class="meta">iPhone · Mac · iOS 17+ · macOS 15+ · 8 {LANGW[code]}</p>'
         f'<a class="btn" href="{APPSTORE}">{core.APPLE_SVG}{e(cta)}</a></div></div>'
         f'<p style="font-size:18px;margin-top:22px">{e(text)}</p>')
    sl = "uk" if code == "uk" else "en"
    b += '<div class="shots">' + "".join(
        f'<img src="/assets/apps/blinkwords/{sl}-{i}.jpg" alt="{e(alt)}" width="210" loading="lazy">'
        for i, alt in enumerate(SHOTS[sl], 1)) + "</div>"
    b += f'<h2>{e(ft)}</h2><ul>' + "".join(f"<li>{e(x)}</li>" for x in feats) + "</ul>"
    b += f'<h2>{e(ht)}</h2><ol>' + "".join(f"<li>{e(x)}</li>" for x in steps) + "</ol>"
    b += f'<h2>{e(pt)}</h2><div class="card"><p>{e(free)}</p><p style="margin:0">{e(prem)}</p></div>'
    b += f'<h2>{e(qt)}</h2>' + "".join(f"<h3>{e(q)}</h3><p>{e(a)}</p>" for q, a in faq)
    gl = GUIDES.get(code, GUIDES["en"])
    b += f'<h2>{e(GUIDES_T.get(code, "Guides"))}</h2><ul>' + "".join(f'<li><a href="/blinkwords/{s}/">{e(t)}</a></li>' for s, t in gl) + "</ul>"
    n = NAV[code]
    b += f'<div class="links"><a href="/blinkwords/privacy/">{n[1]}</a><a href="/blinkwords/support/">{n[2]}</a></div>'
    return title, text, b

def home_page(code):
    title, text, body = home_body(code)
    alts = [(c, lang_url(c)) for c, _ in LANGS]
    ld = core.app_ld(APP, code, text, lang_url(code))
    ld["inLanguage"] = [c for c, _ in LANGS]
    return core.page(title=title, desc=text, lang=code, canonical=lang_url(code), body=body, app=APP,
                     alternates=alts, ld=ld, lang_links=alts)

def multi_page(builder, url):
    """Privacy and support: one URL, all 8 languages, switched with buttons."""
    sections = []
    for code, _ in LANGS:
        title, body = builder(code)
        sections.append(f'<section lang="{code}" data-title="{html.escape(title)} · Blink Words"><h1>{html.escape(title)}</h1>{body}</section>')
    buttons = "".join(f'<button type="button" data-l="{c}">{n}</button>' for c, n in LANGS)
    t0 = builder("en")[0]
    return core.page(title=f"{t0} · Blink Words", desc=f"Blink Words — {t0}", lang="en", canonical=url,
                     body="".join(sections), app=APP, lang_buttons=buttons, script=JS)

def write(rel, text):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8").write(text)
    print("wrote", rel, len(text.encode()))

for code, _ in LANGS:
    write(("" if code == "en" else code + "/") + "index.html", home_page(code))
write("privacy/index.html", multi_page(privacy, "/blinkwords/privacy/"))
write("support/index.html", multi_page(support, "/blinkwords/support/"))
