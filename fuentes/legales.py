"""Genera aviso-legal.html, privacidad.html y cookies.html con el mismo diseño."""
import os
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
F=lambda t:f'<span class="fill">{t}</span>'
NOMBRE=F('nombre y apellidos del titular');NIF=F('NIF');DOM=F('domicilio completo');MAIL=F('correo de contacto');WEB=F('dominio de la web')
FECHA='10 de diciembre de 2026'
CSS='''
:root{color-scheme:light dark;--bg:light-dark(#ff6b35,#1b1424);--ink:light-dark(#1f1430,#f7effc);--card:light-dark(#ffffff,#2b2238);--line:light-dark(#eadfe6,#43385a);--mut:light-dark(#6b5f78,#bfb2cf);--fill:light-dark(#fff1a8,#5a4a10)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
html,body{margin:0}
body{background:var(--card);color:var(--ink);font:16px/1.6 Nunito,system-ui,sans-serif;overflow-x:clip}
h1,h2{font-family:"Baloo 2",Nunito,sans-serif;line-height:1.1;letter-spacing:-.02em;text-wrap:balance}
.top{background:linear-gradient(135deg,light-dark(#ff6b35,#3a1350),light-dark(#ff3d7f,#4a1252) 55%,light-dark(#9b7bff,#1c1d4a));padding:16px max(5vw,16px);position:relative;overflow:hidden}
.top>div{position:relative}
.top i{position:absolute;top:50%;font:800 28px 'Baloo 2',sans-serif;font-style:normal;color:color-mix(in srgb,var(--ink) 22%,transparent);animation:drift 6s ease-in-out infinite}
@keyframes drift{50%{transform:translateY(-60%) rotate(14deg)}}
.logo span{animation:bob 2.6s ease-in-out infinite}
@keyframes bob{50%{transform:translateY(-4px) rotate(-7deg)}}
nav a{transition:transform .15s}nav a:hover{transform:translateY(-2px)}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
.top div{max-width:860px;margin:auto;display:flex;flex-wrap:wrap;gap:8px 20px;align-items:center;justify-content:space-between}
.logo{font:800 34px "Baloo 2",sans-serif;color:var(--ink);text-decoration:none}
.logo span{display:inline-block;background:var(--card);border-radius:9px;padding:0 .18em;margin-right:2px}
nav{display:flex;flex-wrap:wrap;gap:6px}
nav a{color:var(--ink);font-weight:800;text-decoration:none;border:2px solid var(--ink);border-radius:999px;padding:7px 14px;min-height:40px;display:inline-flex;align-items:center}
nav a[aria-current]{background:var(--ink);color:var(--bg)}
main{max-width:860px;margin:auto;padding:28px max(5vw,16px) 56px}
h1{font-size:clamp(32px,5vw,44px);margin:0 0 6px}
h2{font-size:24px;margin:32px 0 8px}
.upd{color:var(--mut);margin:0 0 20px}
p,li{max-width:70ch}
a{color:inherit}
.fill{background:var(--fill);border-radius:4px;padding:0 4px;font-weight:700}
.todo{border:2px dashed var(--line);border-radius:14px;padding:12px 16px;color:var(--mut);font-size:15px}
.scroll{overflow-x:auto}
table{border-collapse:collapse;width:100%;font-size:15px}
th,td{border-bottom:1px solid var(--line);padding:8px 6px;text-align:left;vertical-align:top}
footer{background:linear-gradient(135deg,#1f1430,#3b1f6b);color:#fff;padding:22px max(5vw,16px)}
footer div{max-width:860px;margin:auto;display:flex;flex-wrap:wrap;gap:8px 20px;justify-content:space-between}
footer a{color:#fff}
h2{color:light-dark(#6a42ff,#b9a6ff)}
'''
LETRAS=''.join(f'<i aria-hidden="true" style="left:{x}%;animation-delay:-{d}s">{c}</i>' for x,d,c in [(38,0,'Ñ'),(52,2,'A'),(66,4,'Z'),(84,1,'O'),(94,3,'L')])
PAGES=[('sobre.html','Sobre Letrazo'),('aviso-legal.html','Aviso legal'),('privacidad.html','Política de privacidad'),('cookies.html','Política de cookies')]
def page(fname,title,desc,body):
    nav=''.join(f'<a href="{f}"'+(' aria-current="page"' if f==fname else '')+f'>{t}</a>' for f,t in PAGES)
    html=f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title if 'Letrazo' in title else title+' de Letrazo'}</title>
<meta name="claude:search" content="{desc}">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@800&family=Nunito:wght@400;700;800&display=swap">
<style>{CSS}</style>
</head>
<body>
<header class="top">{LETRAS}<div><a class="logo" href="index.html"><span>L</span>etrazo</a><nav aria-label="Información">{nav}</nav></div></header>
<main>
<h1>{title}</h1>
{"" if fname=="sobre.html" else f'<p class="upd">Última actualización: {FECHA}</p>'}
<p class="todo">Antes de publicar la web, sustituye los datos resaltados en amarillo por los tuyos.</p>
{body}
</main>
<footer><div><span>Letrazo · <a href="index.html">Volver a jugar</a></span><span>{' · '.join(f'<a href="{f}">{t}</a>' for f,t in PAGES)}</span></div></footer>
</body>
</html>
'''
    open(os.path.join(OUT,fname),'w',encoding='utf-8').write(html)

page('aviso-legal.html','Aviso legal','Aviso legal del sitio de juegos de palabras Letrazo: datos del titular, condiciones de uso, propiedad intelectual, responsabilidad, contacto y legislación aplicable. Página de texto con cabecera naranja.',f'''
<h2>1. Datos del titular</h2>
<p>En cumplimiento del artículo 10 de la Ley 34/2002, de Servicios de la Sociedad de la Información y de Comercio Electrónico (LSSI-CE), se informa de que el sitio web {WEB} (en adelante, «Letrazo» o «el sitio») es titularidad de:</p>
<ul>
<li>Titular: {NOMBRE}</li>
<li>NIF: {NIF}</li>
<li>Domicilio: {DOM}</li>
<li>Correo electrónico: {MAIL}</li>
</ul>
<h2>2. Objeto</h2>
<p>Letrazo es un sitio de entretenimiento gratuito con juegos de palabras y preguntas, como la Vuelta al abecedario y Palabra oculta, junto con contenidos explicativos sobre cómo jugar. El sitio se financia mediante publicidad.</p>
<h2>3. Condiciones de uso</h2>
<p>El acceso al sitio es gratuito y no requiere registro. Al usarlo, te comprometes a hacerlo de forma lícita y a no:</p>
<ul>
<li>Dañar, sobrecargar o impedir el funcionamiento normal del sitio.</li>
<li>Usar sistemas automatizados para extraer su contenido de forma masiva.</li>
<li>Generar clics o visitas artificiales en los anuncios.</li>
</ul>
<h2>4. Propiedad intelectual e industrial</h2>
<p>Los textos, pistas, diseño, código y nombre de Letrazo pertenecen a su titular o se usan con autorización. Queda prohibida su reproducción, distribución o transformación con fines comerciales sin permiso expreso. Puedes compartir libremente tus resultados con los botones del juego.</p>
<p>Las marcas, nombres de clubes, competiciones y deportistas que aparecen en las preguntas pertenecen a sus respectivos titulares y se mencionan únicamente con fines informativos y de entretenimiento.</p>
<h2>5. Responsabilidad</h2>
<p>El titular procura que las preguntas y respuestas sean correctas, pero no garantiza la ausencia de errores ni la disponibilidad ininterrumpida del sitio. No se hace responsable de los daños derivados del uso del sitio ni del contenido de los sitios de terceros a los que pueda enlazar, incluidos los anuncios, que son gestionados por terceros.</p>
<p>Si detectas un error en una pregunta, puedes comunicarlo en {MAIL}.</p>
<h2 id="contacto">6. Contacto</h2>
<p>Para cualquier consulta, sugerencia o comunicación relacionada con el sitio, escribe a {MAIL}.</p>
<h2>7. Legislación aplicable y jurisdicción</h2>
<p>Este aviso legal se rige por la legislación española. Para cualquier controversia, las partes se someten a los juzgados y tribunales que correspondan conforme a la normativa vigente; si eres consumidor, los de tu domicilio.</p>
''')

page('privacidad.html','Política de privacidad','Política de privacidad del sitio de juegos Letrazo: qué datos se tratan, publicidad de Google AdSense, almacenamiento local del progreso, derechos del RGPD y cómo ejercerlos. Página de texto con cabecera naranja.',f'''
<p>En Letrazo nos tomamos en serio tu privacidad. Esta política explica qué datos se tratan cuando visitas el sitio, con qué fin y qué derechos tienes, conforme al Reglamento (UE) 2016/679 (RGPD) y a la Ley Orgánica 3/2018 (LOPDGDD).</p>
<h2>1. Responsable del tratamiento</h2>
<ul>
<li>Responsable: {NOMBRE}</li>
<li>NIF: {NIF}</li>
<li>Domicilio: {DOM}</li>
<li>Correo electrónico: {MAIL}</li>
</ul>
<h2>2. Qué datos tratamos</h2>
<p><b>No tienes que registrarte ni darnos tu nombre o tu correo para jugar.</b> Los datos que se tratan son:</p>
<ul>
<li><b>Progreso del juego.</b> Tus partidas y estadísticas se guardan en el almacenamiento local de tu propio navegador. No se envían a ningún servidor y puedes borrarlos en cualquier momento desde la configuración del navegador.</li>
<li><b>Datos técnicos de navegación.</b> El proveedor de alojamiento registra de forma automática datos como la dirección IP, el navegador y la fecha de acceso, con el fin de servir la web y protegerla frente a abusos.</li>
<li><b>Datos de publicidad.</b> Usamos Google AdSense para mostrar anuncios. Google y sus socios pueden usar cookies e identificadores del dispositivo para mostrar anuncios, limitar cuántas veces ves uno y medir su rendimiento. Si das tu consentimiento, también para mostrar anuncios personalizados según tus intereses.</li>
<li><b>Comunicaciones.</b> Si nos escribes por correo electrónico, trataremos tu dirección y el contenido del mensaje para responderte.</li>
</ul>
<h2>3. Finalidades y bases legales</h2>
<div class="scroll"><table>
<thead><tr><th>Finalidad</th><th>Base legal</th></tr></thead>
<tbody>
<tr><td>Guardar tu progreso en tu navegador</td><td>Necesario para prestar el servicio que solicitas al jugar</td></tr>
<tr><td>Funcionamiento y seguridad del sitio</td><td>Interés legítimo en mantener la web disponible y segura</td></tr>
<tr><td>Anuncios personalizados y medición publicitaria</td><td>Tu consentimiento, que puedes retirar en cualquier momento</td></tr>
<tr><td>Anuncios no personalizados</td><td>Interés legítimo en financiar el sitio, con las cookies estrictamente necesarias o con tu consentimiento cuando la ley lo exige</td></tr>
<tr><td>Responder a tus mensajes</td><td>Tu consentimiento al escribirnos</td></tr>
</tbody></table></div>
<h2>4. Publicidad de Google</h2>
<ul>
<li>Proveedores externos, incluido Google, usan cookies para mostrar anuncios basados en las visitas anteriores del usuario a este sitio o a otros sitios web.</li>
<li>Las cookies de publicidad permiten a Google y a sus socios mostrar anuncios a los usuarios en función de sus visitas a este sitio o a otros sitios de internet.</li>
<li>Puedes desactivar la publicidad personalizada en la <a href="https://adssettings.google.com" rel="noopener">configuración de anuncios de Google</a>, o la de otros proveedores en <a href="https://www.youronlinechoices.com/es/" rel="noopener">youronlinechoices.com</a>.</li>
<li>Más información en <a href="https://policies.google.com/technologies/partner-sites" rel="noopener">cómo usa Google la información de los sitios que usan sus servicios</a>.</li>
</ul>
<p>Al entrar por primera vez verás un aviso de consentimiento, gestionado mediante la plataforma certificada de Google, en el que puedes aceptar, rechazar o configurar estos usos. Consulta también la <a href="cookies.html">política de cookies</a>.</p>
<h2>5. Destinatarios y transferencias internacionales</h2>
<p>No vendemos tus datos. Pueden acceder a ellos, como encargados o responsables independientes:</p>
<ul>
<li>Google Ireland Limited, para la publicidad. Google puede transferir datos a Estados Unidos al amparo del Marco de Privacidad de Datos UE-EE. UU. y de las cláusulas contractuales tipo de la Comisión Europea.</li>
<li>{F('nombre del proveedor de alojamiento')}, que aloja la web.</li>
<li>Las autoridades, cuando exista una obligación legal.</li>
</ul>
<h2>6. Conservación</h2>
<p>El progreso del juego permanece en tu navegador hasta que lo borres. Los registros técnicos se conservan el tiempo que fija el proveedor de alojamiento por motivos de seguridad. Los correos se conservan mientras dure la conversación y, después, durante los plazos legales. Los plazos de las cookies se indican en la <a href="cookies.html">política de cookies</a>.</p>
<h2>7. Tus derechos</h2>
<p>Puedes ejercer tus derechos de acceso, rectificación, supresión, oposición, limitación del tratamiento y portabilidad, así como retirar tu consentimiento en cualquier momento, escribiendo a {MAIL} e indicando el derecho que quieres ejercer.</p>
<p>Si consideras que no hemos atendido correctamente tu solicitud, puedes reclamar ante la Agencia Española de Protección de Datos en <a href="https://www.aepd.es" rel="noopener">www.aepd.es</a>.</p>
<h2>8. Menores de edad</h2>
<p>El sitio es apto para todos los públicos, pero los menores de 14 años no pueden prestar consentimiento para el tratamiento de sus datos con fines publicitarios; en su caso, debe hacerlo su madre, padre o tutor.</p>
<h2>9. Cambios en esta política</h2>
<p>Podemos actualizar esta política, por ejemplo si añadimos nuevas herramientas. La fecha de la última actualización aparece al principio de la página.</p>
''')

page('cookies.html','Política de cookies','Política de cookies del sitio de juegos Letrazo: qué cookies y almacenamiento local usa, cookies de publicidad de Google AdSense, cuánto duran y cómo configurarlas o desactivarlas en el navegador. Página de texto con tablas y cabecera naranja.',f'''
<p>Esta política explica qué son las cookies, cuáles usa Letrazo y cómo puedes gestionarlas, conforme al artículo 22.2 de la LSSI-CE y a la guía sobre el uso de las cookies de la Agencia Española de Protección de Datos.</p>
<h2>1. Qué son las cookies</h2>
<p>Las cookies son pequeños archivos que un sitio web guarda en tu dispositivo para recordar información sobre tu visita. Hay tecnologías parecidas, como el almacenamiento local del navegador, a las que también se aplica esta política.</p>
<h2>2. Qué cookies y tecnologías usamos</h2>
<h3>Técnicas o necesarias (no requieren consentimiento)</h3>
<div class="scroll"><table>
<thead><tr><th>Nombre</th><th>Titular</th><th>Finalidad</th><th>Duración</th></tr></thead>
<tbody>
<tr><td>lz-a-*, lz-w-*, lz-stats-*</td><td>Letrazo (almacenamiento local)</td><td>Guardar tus partidas del día y tus estadísticas en tu navegador</td><td>Hasta que borres los datos del navegador</td></tr>
<tr><td>Cookies de consentimiento de Google (como FCCDCF o FCNEC)</td><td>Google</td><td>Recordar tus preferencias sobre cookies</td><td>Hasta 13 meses</td></tr>
</tbody></table></div>
<h3>Publicitarias (solo con tu consentimiento cuando la ley lo exige)</h3>
<div class="scroll"><table>
<thead><tr><th>Nombre</th><th>Titular</th><th>Finalidad</th><th>Duración</th></tr></thead>
<tbody>
<tr><td>__gads, __gpi, __eoi</td><td>Google</td><td>Mostrar anuncios, limitar su repetición y medir su rendimiento</td><td>Hasta 13 meses</td></tr>
<tr><td>IDE, DSID, test_cookie</td><td>Google (doubleclick.net)</td><td>Publicidad personalizada y comprobación de que el navegador admite cookies</td><td>De unos minutos a 13 meses</td></tr>
</tbody></table></div>
<p>La lista de cookies de Google puede variar. Puedes consultar la información actualizada en <a href="https://policies.google.com/technologies/ads" rel="noopener">la página de Google sobre publicidad</a>.</p>
<p>Por ahora Letrazo no usa cookies de analítica. Si se añaden, se actualizará esta tabla y se pedirá tu consentimiento.</p>
<h2>3. Cómo dar, rechazar o retirar el consentimiento</h2>
<p>Al entrar por primera vez verás un aviso con los botones para aceptar, rechazar o configurar las cookies no necesarias. Rechazar es igual de fácil que aceptar y puedes seguir jugando en cualquier caso. Para cambiar tu elección más adelante, usa el enlace «Privacidad y cookies» del aviso de Google o borra las cookies del sitio en tu navegador.</p>
<h2>4. Cómo desactivar las cookies en tu navegador</h2>
<ul>
<li><a href="https://support.google.com/chrome/answer/95647?hl=es" rel="noopener">Google Chrome</a></li>
<li><a href="https://support.mozilla.org/es/kb/Borrar%20cookies" rel="noopener">Mozilla Firefox</a></li>
<li><a href="https://support.apple.com/es-es/guide/safari/sfri11471/mac" rel="noopener">Safari</a></li>
<li><a href="https://support.microsoft.com/es-es/microsoft-edge" rel="noopener">Microsoft Edge</a></li>
</ul>
<p>Si bloqueas todo el almacenamiento del sitio, el juego funcionará, pero no recordará tu progreso ni tus estadísticas.</p>
<h2>5. Más información</h2>
<p>Para cualquier duda sobre esta política, escribe a {MAIL}. Consulta también la <a href="privacidad.html">política de privacidad</a> y el <a href="aviso-legal.html">aviso legal</a>.</p>
''')
page('sobre.html','Sobre Letrazo','Página «Sobre Letrazo»: qué es el juego, cómo se preparan los roscos y las palabras de cada día, a quién va dirigido y cómo contactar o avisar de un error. Página de texto con cabecera naranja.',f'''
<p><b>Letrazo</b> es un rincón de internet para los que disfrutan pensando con las palabras. Cada día publicamos retos nuevos y gratuitos en español, pensados para jugar en un par de minutos desde el móvil, con un café o en el autobús.</p>
<h2>Los juegos</h2>
<ul>
<li><b>Vuelta al abecedario:</b> una pista por cada letra, de la A a la Z con la Ñ incluida, y cuatro minutos de reloj. Hay cuatro roscos nuevos cada día: Cultura general, Geografía, Historia y Fútbol.</li>
<li><b>Palabra oculta:</b> una palabra secreta de cinco letras y seis intentos para dar con ella, en tres categorías: General, Deporte y Futbolistas de las cinco grandes ligas.</li>
</ul>
<h2>Cómo preparamos los retos</h2>
<p>Las pistas de los roscos se escriben y revisan a mano para cada día, con una dificultad pensada para que un adulto medio acierte la mayoría pero tenga que pensar en unas cuantas. Evitamos los datos que caducan, como el club actual de un jugador, y preferimos hechos que no cambian.</p>
<p>En Palabra oculta solo se aceptan palabras que existen en el diccionario, con sus plurales y formas verbales, a partir de un diccionario ortográfico basado en las normas de la Real Academia Española.</p>
<h2>¿Has visto un error?</h2>
<p>Con cientos de pistas nuevas cada mes, alguna se nos puede escapar. Si ves una pista incorrecta o una palabra válida que el juego no acepta, escríbenos a {MAIL} y la corregiremos.</p>
<h2>Gratis gracias a la publicidad</h2>
<p>Letrazo es gratuito y no necesita registro. Se mantiene gracias a los anuncios que ves en la página. Tu progreso se guarda solo en tu navegador: consulta la <a href="privacidad.html">política de privacidad</a> para saber más.</p>
''')
print('ok')
