# Chinchón pages: privacy policy and support (Spanish and English). Run: python3 chinchon/build.py
import pathlib, sys
R = pathlib.Path(__file__).parent
sys.path.insert(0, str(R.parent / 'studio'))
import core
APP = core.BY_SLUG['chinchon']
M = '<a href="mailto:lumisupport52@gmail.com">lumisupport52@gmail.com</a>'
GP = '<a href="https://policies.google.com/technologies/partner-sites">Google</a>'
AP = '<a href="https://www.apple.com/legal/privacy/">Apple</a>'
P = {
'privacy': {
 'es': ('Política de privacidad', f'''<p class="muted">Actualizada: 27 de diciembre de 2026</p>
<div class="card">Chinchón no tiene cuentas de usuario. El desarrollador no tiene servidores para el juego y no recibe tus partidas ni tus datos.</div>
<h2>Quién somos</h2><p>El juego lo desarrolla Artur Lisetskyi. Contacto: {M}.</p>
<h2>Qué se guarda en tu dispositivo</h2><p>La partida en curso, las estadísticas, los ajustes y la compra «Quitar anuncios». Todo se queda en tu iPhone y puede incluirse en tu copia de seguridad. Al borrar el juego, se borra del dispositivo.</p>
<h2>Anuncios</h2><p>Los anuncios los sirve Google AdMob. Google puede tratar datos del dispositivo, como la dirección IP, identificadores del dispositivo y de la app e interacciones con los anuncios, para mostrarlos, medirlos y evitar fraudes. Consulta cómo lo hace {GP}. El juego no usa el identificador publicitario de Apple (IDFA) y solo pide anuncios aptos para todos los públicos.</p>
<h2>Consentimiento</h2><p>En el Espacio Económico Europeo, el Reino Unido y Suiza, el formulario de consentimiento de Google pregunta si los anuncios pueden ser personalizados. Puedes cambiar tu elección en Ajustes → Privacidad de anuncios.</p>
<h2>Compras</h2><p>La compra única la procesa Apple a través del App Store. No vemos tus datos de pago. Consulta la política de privacidad de {AP}.</p>
<h2>Correos al soporte</h2><p>Si nos escribes, veremos tu dirección y tu mensaje y los usaremos para responderte.</p>
<h2>Menores</h2><p>No recogemos a sabiendas datos personales de menores, y el juego no recoge datos personales de nadie.</p>
<h2>Cambios</h2><p>Si esta política cambia, actualizaremos esta página y la fecha de arriba.</p>'''),
 'en': ('Privacy Policy', f'''<p class="muted">Last updated: 27 December 2026</p>
<div class="card">Chinchón has no user accounts. The developer runs no servers for the game and does not receive your games or your data.</div>
<h2>Who we are</h2><p>The game is developed by Artur Lisetskyi. Contact: {M}.</p>
<h2>What stays on your device</h2><p>The game in progress, statistics, settings and the "Remove ads" purchase. Everything stays on your iPhone and may be included in your backup. Deleting the game removes it from the device.</p>
<h2>Ads</h2><p>Ads are served by Google AdMob. Google may process device information such as the IP address, device and app identifiers and ad interactions to show and measure ads and prevent fraud. See how {GP} uses this information. The game does not use Apple's advertising identifier (IDFA) and requests only ads suitable for all ages.</p>
<h2>Consent</h2><p>In the EEA, the UK and Switzerland, Google's consent form asks whether ads may be personalised. You can change your choice in Settings → Ad privacy.</p>
<h2>Purchases</h2><p>The one-time purchase is handled by Apple through the App Store. We do not see your payment details. See the privacy policy of {AP}.</p>
<h2>Support emails</h2><p>If you write to us, we see your address and message and use them to reply.</p>
<h2>Children</h2><p>We do not knowingly collect personal information from children, and the game collects no personal information from anyone.</p>
<h2>Changes</h2><p>If this policy changes, we will update this page and the date above.</p>''')},
'support': {
 'es': ('Soporte', f'''<p>¿Una duda, un error o una idea? Escríbenos a {M}. Si es sobre una mano concreta, añade una captura de pantalla.</p>
<h2>Preguntas frecuentes</h2>
<h3>¿Puedo jugar con mis reglas?</h3><p>Sí. En Ajustes eliges baraja de 40 o 48 cartas, comodines o el as de oros, el valor de las figuras, con cuántos puntos se puede cerrar, el límite de la partida y el reenganche. Los cambios se aplican a la siguiente partida.</p>
<h3>¿La máquina hace trampas?</h3><p>No. El reparto es aleatorio y la máquina solo ve lo que hay en la mesa, igual que tú.</p>
<h3>¿Hay anuncios en mitad de la partida?</h3><p>No. Solo pueden salir entre manos, y nunca en las primeras manos que juegas. Las pistas y deshacer se abren con un vídeo solo si tú lo pides; si no hay anuncio disponible, son gratis.</p>
<h3>¿Cómo recupero la compra «Quitar anuncios»?</h3><p>En Ajustes → «Restaurar compras», con la misma cuenta de Apple con la que compraste.</p>
<h3>¿Cómo pido un reembolso?</h3><p>Los reembolsos los gestiona Apple: <a href="https://reportaproblem.apple.com/">reportaproblem.apple.com</a>.</p>
<h3>¿Funciona sin internet?</h3><p>Sí. Internet solo hace falta para los anuncios y la compra.</p>'''),
 'en': ('Support', f'''<p>A question, a bug or an idea? Write to {M}. If it is about a particular hand, add a screenshot.</p>
<h2>Common questions</h2>
<h3>Can I play with my own rules?</h3><p>Yes. In Settings choose a 40 or 48-card deck, jokers or the ace of coins as wild, the value of face cards, how many points you may close with, the game limit and rejoin. Changes apply to the next game.</p>
<h3>Does the computer cheat?</h3><p>No. Shuffling is random and the computer only sees what is on the table, just like you.</p>
<h3>Are there ads in the middle of a game?</h3><p>No. Ads can appear only between hands, and never during your first hands. Hints and undo open with a video only if you ask for them; when no ad is available, they are free.</p>
<h3>How do I restore "Remove ads"?</h3><p>Settings → "Restore purchases", with the same Apple Account you bought it with.</p>
<h3>How do I get a refund?</h3><p>Refunds are handled by Apple: <a href="https://reportaproblem.apple.com/">reportaproblem.apple.com</a>.</p>
<h3>Does it work offline?</h3><p>Yes. The internet is only needed for ads and the purchase.</p>''')}}
JS = '''(function(){var ls=['es','en'];function set(l){document.querySelectorAll('section[lang]').forEach(function(s){s.classList.toggle('on',s.lang===l)});
document.querySelectorAll('.langs button').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.l===l)});document.documentElement.lang=l;
document.title=document.querySelector('section[lang="'+l+'"]').dataset.title}
document.querySelectorAll('.langs button').forEach(function(b){b.addEventListener('click',function(){set(b.dataset.l)})});
var h=location.hash.slice(1);set(ls.indexOf(h)>=0?h:'es')})();'''
NAV = {'es': ('Privacidad', 'Soporte'), 'en': ('Privacy', 'Support')}
for page, langs in P.items():
    secs = ''
    for l, (t, body) in langs.items():
        cur = [' aria-current="page"' if page == p else '' for p in ('privacy', 'support')]
        secs += (f'<section lang="{l}"{" class=on" if l == "es" else ""} data-title="{t} · Chinchón"><p class="small"><a href="/chinchon/privacy/#{l}"{cur[0]}>{NAV[l][0]}</a> · '
                 f'<a href="/chinchon/support/#{l}"{cur[1]}>{NAV[l][1]}</a></p><h1>{t}</h1>{body}</section>\n')
    t = langs['es'][0] + ' · Chinchón'
    buttons = '<button type="button" data-l="es">Español</button><button type="button" data-l="en">English</button>'
    (R / page).mkdir(exist_ok=True)
    (R / page / 'index.html').write_text(core.page(title=t, desc=t, lang='es', canonical=f'/chinchon/{page}/', body=secs,
                                                   app=APP, lang_buttons=buttons, script=JS))
    print('wrote chinchon/' + page)
