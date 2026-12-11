"""Monta la web lista para subir a tu dominio en la carpeta docs/ y en letrazo-web.zip.

Uso:  python3 fuentes/preparar.py
Lee los datos de fuentes/config.json (dominio, AdSense, titular...). Los que estén vacíos
se quedan marcados en amarillo en las páginas legales y el script avisa.
"""
import json, os, re, shutil, subprocess, sys, zipfile, datetime
B = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
OUT = os.path.join(B, 'docs')  # GitHub Pages sirve esta carpeta
cfg = json.load(open(os.path.join(B, 'fuentes', 'config.json'), encoding='utf-8'))
dom = re.sub(r'^https?://', '', cfg.get('dominio', '').strip()).strip('/').lower()
SITE = f'https://{dom}/' if dom else ''
pub = cfg.get('adsense_pub', '').strip().replace('ca-pub-', 'pub-')
avisos = []

subprocess.run([sys.executable, os.path.join(B, 'fuentes', 'legales.py')], check=True, stdout=subprocess.DEVNULL)
shutil.rmtree(OUT, ignore_errors=True)
os.makedirs(OUT)
for d in ('fuentes-web', 'img'):
    shutil.copytree(os.path.join(B, d), os.path.join(OUT, d))
for f in ('palabras.json', 'roscos.json'):
    shutil.copy(os.path.join(B, f), OUT)

FONTS = ('<link rel="preload" href="fuentes-web/Baloo2-latin.woff2" as="font" type="font/woff2" crossorigin>\n'
         '<link rel="preload" href="fuentes-web/Nunito-latin.woff2" as="font" type="font/woff2" crossorigin>\n'
         '<link rel="stylesheet" href="fuentes-web/fuentes.css">')
FILL = {'nombre y apellidos del titular': 'titular', 'NIF': 'nif', 'domicilio completo': 'domicilio',
        'correo de contacto': 'correo', 'dominio de la web': 'dominio', 'nombre del proveedor de alojamiento': 'alojamiento'}

def head_extra(path, title, desc):
    url = SITE + ('' if path == 'index.html' else path)
    h = [f'<meta name="description" content="{desc}">',
         '<meta name="theme-color" content="#ff6b35">',
         '<link rel="icon" href="img/favicon.svg" type="image/svg+xml">',
         '<link rel="icon" href="img/icono-192.png" sizes="192x192" type="image/png">',
         '<link rel="apple-touch-icon" href="img/icono-180.png">',
         '<link rel="manifest" href="site.webmanifest">',
         '<meta property="og:type" content="website">', '<meta property="og:locale" content="es_ES">',
         '<meta property="og:site_name" content="Letrazo">',
         f'<meta property="og:title" content="{title}">', f'<meta property="og:description" content="{desc}">',
         '<meta name="twitter:card" content="summary_large_image">']
    if SITE:
        h += [f'<link rel="canonical" href="{url}">', f'<meta property="og:url" content="{url}">',
              f'<meta property="og:image" content="{SITE}img/compartir.png">',
              '<meta property="og:image:width" content="1200">', '<meta property="og:image:height" content="630">']
    if pub:
        h.append(f'<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-{pub}" crossorigin="anonymous"></script>')
    return '\n'.join(h)

def fix(path, s, title, desc):
    s = re.sub(r'<meta name="claude:search"[^>]*>\n?', '', s)
    s = re.sub(r'<link rel="preconnect" href="https://fonts.googleapis.com">\n?', '', s)
    s = re.sub(r'<link rel="stylesheet" href="https://fonts.googleapis.com/[^"]*">', FONTS, s)
    s = s.replace('</head>', head_extra(path, title, desc) + '\n</head>', 1)
    def rellena(m):
        k = FILL.get(m.group(1))
        v = (dom if k == 'dominio' else cfg.get(k, '').strip()) if k else ''
        if not v:
            return m.group(0)
        if k == 'correo':
            return f'<a href="mailto:{v}">{v}</a>'
        if k == 'dominio':
            return f'<a href="{SITE}">{v}</a>'
        return v
    s = re.sub(r'<span class="fill">([^<]+)</span>', rellena, s)
    if 'class="fill"' in s:
        avisos.append(f'{path}: faltan datos por rellenar: ' + ', '.join(sorted(set(re.findall(r'<span class="fill">([^<]+)</span>', s)))))
    else:
        s = re.sub(r'<p class="todo">.*?</p>\n?', '', s)
    return s

# --- portada ---
s = open(os.path.join(B, 'index.html'), encoding='utf-8').read()
s = re.sub(r'\s*<p class="note">Prototipo:.*?</p>', '', s)
# Huecos de anuncio: con AdSense «Anuncios automáticos» Google los coloca solo; quitamos los recuadros de prueba
s = re.sub(r'\s*<div class="ad"[^>]*>Espacio reservado para un anuncio<br>\(aquí irá el bloque de AdSense\)</div>', '', s)
s = re.sub(r'\s*<div class="wrap">\s*<div class="ad"[^>]*>Espacio reservado para un anuncio horizontal</div>\s*</div>', '', s)
assert 'Espacio reservado' not in s
s = s.replace("const SITE='';", f"const SITE={json.dumps(SITE)};", 1)
s = s.replace('<title>Letrazo juegos de palabras</title>', '<title>Letrazo · Rosco diario y palabra oculta en español</title>')
s = fix('index.html', s, 'Letrazo · Rosco diario y palabra oculta en español',
        'Juega gratis cada día a la Vuelta al abecedario (roscos de cultura general, geografía, historia y fútbol) y a Palabra oculta, la palabra secreta de cinco letras. Sin registro.')
open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(s)

DESC = {'sobre.html': 'Qué es Letrazo, cómo se preparan los roscos y palabras de cada día y cómo avisar de un error.',
        'aviso-legal.html': 'Aviso legal de Letrazo: titular, condiciones de uso, propiedad intelectual y contacto.',
        'privacidad.html': 'Política de privacidad de Letrazo: qué datos se tratan, publicidad de Google y tus derechos.',
        'cookies.html': 'Política de cookies de Letrazo: qué cookies se usan, para qué y cómo desactivarlas.'}
for f, d in DESC.items():
    s = open(os.path.join(B, f), encoding='utf-8').read()
    t = re.search(r'<title>(.*?)</title>', s).group(1)
    s = s.replace('href="index.html"', 'href="./"')
    open(os.path.join(OUT, f), 'w', encoding='utf-8').write(fix(f, s, t, d))

# --- 404 ---
s = open(os.path.join(OUT, 'sobre.html'), encoding='utf-8').read()
s = re.sub(r'<title>.*?</title>', '<title>Página no encontrada · Letrazo</title>', s)
if SITE:
    s = s.replace('<head>', f'<head>\n<base href="{SITE}">', 1)
s = re.sub(r'<link rel="canonical"[^>]*>\n?', '', s)
s = re.sub(r'<main>.*</main>', '<main><h1>¡Ups! Esta página no existe</h1><p>Puede que el enlace esté mal escrito o que la página se haya movido.</p><p><a href="' + (SITE or './') + '"><b>Volver al rosco de hoy →</b></a></p></main>', s, flags=re.S)
s = s.replace(' aria-current="page"', '')
open(os.path.join(OUT, '404.html'), 'w', encoding='utf-8').write(s)

# --- ficheros del sitio ---
hoy = datetime.date.today().isoformat()
open(os.path.join(OUT, 'site.webmanifest'), 'w').write(json.dumps({
    'name': 'Letrazo', 'short_name': 'Letrazo', 'lang': 'es', 'start_url': './', 'display': 'standalone',
    'background_color': '#ff6b35', 'theme_color': '#ff6b35',
    'icons': [{'src': 'img/icono-192.png', 'sizes': '192x192', 'type': 'image/png'},
              {'src': 'img/icono-512.png', 'sizes': '512x512', 'type': 'image/png'}]}, ensure_ascii=False, indent=1))
open(os.path.join(OUT, '.nojekyll'), 'w').write('')
open(os.path.join(OUT, '_headers'), 'w').write(
    '/roscos.json\n  Cache-Control: public, max-age=300\n/palabras.json\n  Cache-Control: public, max-age=86400\n'
    '/fuentes-web/*\n  Cache-Control: public, max-age=31536000, immutable\n/img/*\n  Cache-Control: public, max-age=604800\n'
    '/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n')
if SITE:
    open(os.path.join(OUT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n')
    urls = ['', 'sobre.html', 'aviso-legal.html', 'privacidad.html', 'cookies.html']
    open(os.path.join(OUT, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + ''.join(f'  <url><loc>{SITE}{u}</loc><lastmod>{hoy}</lastmod><changefreq>{"daily" if not u else "yearly"}</changefreq></url>\n' for u in urls) + '</urlset>\n')
else:
    open(os.path.join(OUT, 'robots.txt'), 'w').write('User-agent: *\nAllow: /\n')
    avisos.append('Falta el dominio: sin él no se crean sitemap.xml ni los enlaces para compartir.')
if pub:
    open(os.path.join(OUT, 'ads.txt'), 'w').write(f'google.com, {pub}, DIRECT, f08c47fec0942fa0\n')
else:
    avisos.append('Falta el ID de AdSense (pub-...): ads.txt y el código de anuncios se añadirán cuando te aprueben.')

zp = os.path.join(B, 'letrazo-web.zip')
with zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED) as z:
    for r, _, fs in os.walk(OUT):
        for f in fs:
            p = os.path.join(r, f); z.write(p, os.path.relpath(p, OUT))
print('Web preparada en docs/ y en letrazo-web.zip (%d KB)' % (os.path.getsize(zp) // 1024))
for a in avisos:
    print(' - AVISO:', a)
