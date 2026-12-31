# Chinchón guides (Spanish and English). Run: python3 chinchon/build_guides.py (or studio/build.py).
# Rules here must match scripts/rules.gd in the game.
import pathlib, sys
R = pathlib.Path(__file__).parent
sys.path.insert(0, str(R.parent / 'studio'))
import core
e = core.e
APP = core.BY_SLUG['chinchon']
STORE = core.appstore_url(APP)
UPDATED = '2026-12-31'
UI = {'es': dict(upd='Actualizado: 31 de diciembre de 2026', faq='Preguntas frecuentes', more='Más sobre el juego', app='Chinchón para iPhone, la app',
                 home='/chinchon/', note='Escribe esta página Artur Lisetskyi, desarrollador de la app Chinchón. Las reglas cambian de una casa a otra: acordadlas antes de repartir.'),
      'en': dict(upd='Updated: 31 December 2026', faq='Common questions', more='More about the game', app='Chinchón for iPhone, the app',
                 home='/chinchon/en/', note='Written by Artur Lisetskyi, who develops the Chinchón app. Rules differ from house to house, so agree on them before you deal.')}
G = [
dict(lang='es', url='/chinchon/reglas-del-chinchon/', pair='rules', title='Reglas del chinchón: cómo se juega, cómo se cierra y cómo se cuentan los puntos',
 desc='Reglas del chinchón con baraja española, con ejemplos: combinaciones, cuándo se puede cerrar, menos diez, valor de las cartas, comodines y reenganche.',
 body='''<div class="card"><p style="margin:0"><b>En resumen:</b> cada jugador tiene 7 cartas. En tu turno robas una y descartas otra hasta ligar la mano en tríos, cuartetos o escaleras. Quien cierra termina la mano, y los demás suman los puntos de sus cartas sueltas. Quien pasa del límite, normalmente 100, queda eliminado.</p></div>
<h2>Qué se necesita</h2>
<ul><li>Baraja española de 40 cartas (sin ochos ni nueves) o de 48.</li><li>De 2 a 4 jugadores.</li><li>Papel para apuntar los puntos.</li></ul>
<p>Se reparten 7 cartas a cada jugador. La siguiente se pone boca arriba y empieza el montón de descartes. El resto queda boca abajo como mazo.</p>
<h2>Las combinaciones</h2>
<ul><li><b>Trío o cuarteto:</b> tres o cuatro cartas del mismo número, por ejemplo tres sietes.</li>
<li><b>Escalera:</b> tres o más cartas seguidas del mismo palo, por ejemplo 4, 5 y 6 de copas. Con 40 cartas, después del 7 va la sota. El rey no enlaza con el as.</li></ul>
<h2>El turno</h2>
<ol><li>Roba la carta de arriba del mazo o la última del descarte.</li><li>Descarta una carta para volver a tener siete.</li></ol>
<h2>Cuándo se puede cerrar</h2>
<p>Cierras al descartar, cuando tienes las siete cartas ligadas o te queda una sola carta suelta y baja. El máximo de esa carta es lo que más cambia entre casas: hay quien juega a 3, a 4 o a 5.</p>
<div class="tbl"><table><tr><th>Cómo cierras</th><th>Qué pasa</th></tr>
<tr><td>Con una carta suelta</td><td>Sumas el valor de esa carta</td></tr>
<tr><td>Con todo ligado, por ejemplo un trío y un cuarteto</td><td>Menos diez: restas 10 puntos</td></tr>
<tr><td>Chinchón: escalera de 7 cartas del mismo palo, sin comodines</td><td>Ganas la partida al momento</td></tr></table></div>
<h2>Cuánto vale cada carta</h2>
<ul><li>Del 1 al 9: su número.</li><li>Sota, caballo y rey: 10 puntos cada una. En algunas casas valen 10, 11 y 12.</li><li>Comodín suelto: muchos puntos. En nuestra app son 25; en otras mesas, 50.</li></ul>
<p>Cuando alguien cierra, los demás enseñan sus combinaciones y pueden colocar cartas sueltas en las de quien ha cerrado. Lo que no se coloca, suma.</p>
<h2>Ejemplo de recuento</h2>
<p>Ana cierra con 4, 5 y 6 de copas, tres sietes (oros, espadas y bastos) y el 2 de oros suelto. Suma 2 puntos.</p>
<p>Luis tiene sota, caballo y rey de bastos ligados. Le quedan sueltos el 7 de copas, el 5 de oros, el as de espadas y la sota de oros. El 7 de copas lo coloca en la escalera de Ana. Suma 5 + 1 + 10 = 16 puntos.</p>
<h2>Comodines</h2>
<p>Se puede jugar sin comodines, con dos, o con el as de oros como comodín. Sustituyen a cualquier carta en un trío o una escalera, pero una escalera de siete con comodín no es chinchón.</p>
<h2>Qué es el reenganche</h2>
<p>Un jugador que pasa del límite puede volver a entrar con los puntos de quien va peor entre los que siguen. Lo habitual es permitirlo una sola vez por jugador o no jugar con reenganche.</p>
<h2>Tres consejos</h2>
<ul><li><b>Suelta pronto las figuras</b> que no ligan: son las que más puntos dejan si otro cierra.</li><li><b>Guarda cartas que sirvan para dos cosas.</b> El 5 de copas junto al 6 de copas y al 5 de bastos tiene cuatro cartas que lo ligan: el 4 y el 7 de copas y los otros dos cincos.</li><li><b>Fíjate en lo que coge el rival</b> del descarte y no le des la carta de al lado.</li></ul>
<p>En la app Chinchón para iPhone puedes practicar estas reglas contra la máquina, sin conexión, y cambiar la baraja, los comodines, el cierre y el límite.</p>''',
 faq=[('¿Con cuántos puntos se puede cerrar en el chinchón?', 'Depende de la casa. Suele permitirse una sola carta suelta de hasta 3, 4 o 5 puntos. Con las siete cartas ligadas siempre se puede cerrar y se restan 10 puntos.'),
      ('¿Qué es hacer chinchón?', 'Ligar una escalera de siete cartas seguidas del mismo palo sin comodines. Gana la partida al momento.'),
      ('¿Cuántas cartas se reparten?', 'Siete a cada jugador.'),
      ('¿Se puede unir el rey con el as?', 'No. La escalera va del as al rey y no da la vuelta.'),
      ('¿Cuánto valen la sota, el caballo y el rey?', 'Normalmente 10 puntos cada una. En algunas casas valen 10, 11 y 12.')]),
dict(lang='es', url='/chinchon/jugar-sin-internet/', pair=None, title='Jugar al chinchón sin internet en el iPhone',
 desc='Cómo jugar al chinchón contra la máquina en el iPhone sin conexión ni registro: qué mirar al elegir una app y qué ofrece Chinchón - Baraja Española.',
 body='''<div class="card"><p style="margin:0"><b>En resumen:</b> con Chinchón - Baraja Española juegas en el iPhone o el iPad contra uno, dos o tres rivales de la máquina, sin conexión y sin crear una cuenta. Es gratis, con anuncios solo entre manos.</p></div>
<h2>Qué mirar al elegir una app de chinchón</h2>
<ul><li><b>Que funcione en modo avión.</b> Algunas apps están pensadas para jugar en línea. Si viajas o tienes mala cobertura, prueba primero sin conexión.</li>
<li><b>Que tenga tus reglas.</b> 40 o 48 cartas, comodines, puntos para cerrar, límite y reenganche.</li>
<li><b>Cuándo salen los anuncios.</b> Entre manos se llevan bien; en mitad de una jugada, no.</li>
<li><b>Que guarde la partida</b> si te llaman o cierras la app.</li></ul>
<h2>Qué ofrece nuestra app</h2>
<div class="tbl"><table><tr><th>Opción</th><th>Chinchón - Baraja Española</th></tr>
<tr><td>Rivales</td><td>1, 2 o 3, controlados por la máquina</td></tr><tr><td>Niveles</td><td>Fácil, Normal y Difícil</td></tr>
<tr><td>Baraja</td><td>40 o 48 cartas</td></tr><tr><td>Comodines</td><td>Ninguno, 2 comodines o el as de oros</td></tr>
<tr><td>Cierre</td><td>Carta suelta de hasta 1, 3 o 5 puntos</td></tr><tr><td>Límite</td><td>50, 70, 100 o 200 puntos</td></tr>
<tr><td>Reenganche</td><td>Sí o no</td></tr><tr><td>Sin conexión</td><td>Sí. Internet solo hace falta para los anuncios y la compra</td></tr>
<tr><td>Cuenta</td><td>No hace falta</td></tr><tr><td>Precio</td><td>Gratis; una compra única opcional quita los anuncios</td></tr></table></div>
<h2>Lo que no tiene</h2>
<p>De momento no hay partidas en línea ni con amigos, y no hay versión para Android. Si buscas jugar con otras personas, necesitas otra app.</p>
<h2>¿La máquina hace trampas?</h2>
<p>No. El reparto es aleatorio y la máquina decide solo con sus cartas y con lo que se ve en la mesa. No conoce tu mano ni el orden del mazo.</p>
<h2>Cómo empezar</h2>
<ol><li>Descarga la app en el App Store.</li><li>Elige rivales y dificultad en el menú.</li><li>Ajusta las reglas en Ajustes. Se aplican a la partida siguiente.</li></ol>''',
 faq=[('¿Hay una app de chinchón para iPhone que funcione sin internet?', 'Sí. Chinchón - Baraja Española permite jugar contra la máquina sin conexión. Internet solo hace falta para los anuncios y la compra.'),
      ('¿Hay que registrarse?', 'No. No hay cuentas de usuario.'),
      ('¿Es gratis?', 'Sí, con anuncios entre manos. Una compra única opcional los quita.'),
      ('¿Se puede jugar con amigos?', 'Todavía no. Los rivales los controla la máquina.')]),
dict(lang='en', url='/chinchon/en/how-to-play-chinchon/', pair='rules', title='How to play Chinchón: rules, closing and scoring',
 desc='Chinchón rules with examples: the Spanish deck, sets and runs, when you can close, minus ten, card values, jokers and rejoining.',
 body='''<div class="card"><p style="margin:0"><b>In short:</b> everyone holds 7 cards. On your turn you draw one and discard one, trying to group your hand into sets and runs. When someone closes, the hand ends and the others score their loose cards. Go over the limit, usually 100, and you are out.</p></div>
<p>Chinchón is a Spanish relative of gin rummy. In Uruguay a version of it is called Conga.</p>
<h2>What you need</h2>
<ul><li>A Spanish deck of 40 cards (no eights or nines) or 48. The suits are coins, cups, swords and clubs, and the face cards are the jack (10), knight (11) and king (12).</li><li>2 to 4 players.</li><li>Paper for the score.</li></ul>
<p>No Spanish deck? Take a standard pack, remove the eights, nines and tens, and treat the queen as the knight.</p>
<p>Deal 7 cards to each player. Turn the next one face up to start the discard pile. The rest is the stock.</p>
<h2>Combinations</h2>
<ul><li><b>Set:</b> three or four cards of the same number, such as three sevens.</li><li><b>Run:</b> three or more consecutive cards of one suit, such as the 4, 5 and 6 of cups. With 40 cards the jack follows the 7. The king does not connect to the ace.</li></ul>
<h2>Your turn</h2>
<ol><li>Draw the top card of the stock or the last discard.</li><li>Discard one card, so you hold seven again.</li></ol>
<h2>When you can close</h2>
<p>You close as you discard, if all seven cards are grouped or only one low card is loose. How low is the rule that varies most: many tables allow up to 3, 4 or 5.</p>
<div class="tbl"><table><tr><th>How you close</th><th>Result</th></tr><tr><td>One loose card</td><td>You score the value of that card</td></tr>
<tr><td>Everything grouped, such as a set of three and a run of four</td><td>Minus ten: 10 points off your score</td></tr>
<tr><td>Chinchón: a run of 7 cards in one suit, no jokers</td><td>You win the whole game at once</td></tr></table></div>
<h2>Card values</h2>
<ul><li>1 to 9: their number.</li><li>Jack, knight and king: 10 each. Some houses count 10, 11 and 12.</li><li>A loose joker: a lot. Our app uses 25; some tables use 50.</li></ul>
<p>After someone closes, the others show their combinations and may add loose cards to the closer's. Whatever is left counts.</p>
<h2>A scoring example</h2>
<p>Ana closes with the 4, 5 and 6 of cups, three sevens (coins, swords and clubs) and a loose 2 of coins. She scores 2.</p>
<p>Luis has the jack, knight and king of clubs as a run. His loose cards are the 7 of cups, 5 of coins, ace of swords and jack of coins. He adds the 7 of cups to Ana's run and scores 5 + 1 + 10 = 16.</p>
<h2>Jokers and rejoining</h2>
<p>You can play without jokers, with two, or with the ace of coins as a wild card. A wild card replaces any card in a set or run, but a seven-card run with a joker is not a chinchón.</p>
<p>With <i>reenganche</i>, a player who goes over the limit may come back with the score of the worst player still in. It is usually allowed once per player, or not at all.</p>
<p>In the Chinchón app for iPhone you can practise against the computer offline and change the deck, jokers, closing limit and target score.</p>''',
 faq=[('Is Chinchón the same as gin rummy?', 'They are related, but Chinchón uses a Spanish deck and 7 cards, scores loose cards against you, and a seven-card run wins the game outright.'),
      ('How many points can you close with?', 'It depends on the house. Usually one loose card worth up to 3, 4 or 5. You can always close with all seven cards grouped, which takes 10 points off your score.'),
      ('What is a chinchón?', 'Seven consecutive cards of one suit without jokers. It wins the game immediately.'),
      ('Can I play Chinchón on an iPhone offline?', 'Yes. Chinchón - Spanish Card Game works offline against one to three computer opponents. It is free with ads between hands.')]),
]
CSS = 'ol,ul{padding-left:22px}li{margin:6px 0}'
for g in G:
    L, u = g['lang'], UI[g['lang']]
    alts = [(x['lang'], x['url']) for x in G if g['pair'] and x['pair'] == g['pair']] or None
    body = f'<h1>{e(g["title"])}</h1><p class="muted small">{u["upd"]}</p>{g["body"]}<p>{core.store_button(APP, L)}</p>'
    body += f'<h2>{u["faq"]}</h2>' + ''.join(f'<h3>{e(q)}</h3><p>{e(x)}</p>' for q, x in g['faq'])
    body += f'<h2>{u["more"]}</h2><ul>' + ''.join(f'<li><a href="{x["url"]}">{e(x["title"])}</a></li>' for x in G if x is not g and x['lang'] == L) + f'<li><a href="{u["home"]}">{u["app"]}</a></li></ul>'
    body += f'<p class="small muted">{u["note"]}</p>'
    ld = [{'@context': 'https://schema.org', '@type': 'Article', 'headline': g['title'], 'description': g['desc'], 'inLanguage': L,
           'datePublished': UPDATED, 'dateModified': UPDATED, 'url': core.BASE + g['url'], 'author': {'@type': 'Person', 'name': core.OWNER, 'url': core.BASE + '/'},
           'about': {'@type': 'MobileApplication', 'name': 'Chinchón', 'operatingSystem': 'iOS', 'applicationCategory': 'GameApplication', 'url': core.BASE + u['home'], 'downloadUrl': STORE}},
          {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': x}} for q, x in g['faq']]}]
    core.write(g['url'].lstrip('/') + 'index.html', core.page(title=g['title'] + ' | Chinchón', desc=g['desc'], lang=L, canonical=g['url'], body=body, app=APP, alternates=alts, lang_links=alts, ld=ld, extra_css=CSS))
    print('wrote', g['url'])
