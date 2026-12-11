# Cómo publicar Letrazo con tu dominio

Todo lo que hay que subir está en el archivo **letrazo-web.zip** (y en la carpeta `docs/`).
Coste total: el dominio, unos 10 € al año. El alojamiento es gratis.

## 1. Elige y compra el dominio (10 minutos)

1. Comprueba que el nombre está libre: busca "Letrazo" (o el que elijas) en Google, en las tiendas de apps y en la Oficina Española de Patentes y Marcas (consultas.oepm.es). Si ya lo usa otro juego, cambia de nombre.
2. Compra el dominio en un registrador: DonDominio, Dinahosting o Namecheap, por ejemplo.
   - `.es` si tu público es España; `.com` si quieres llegar también a Latinoamérica.
   - **No contrates "hosting" ni extras**: solo el dominio.

## 2. Crea el correo de contacto

Mejor un correo solo para la web, no el personal. Opciones gratis:
- Activar el **reenvío de correo** del registrador o de Cloudflare (Email Routing): `contacto@tudominio.es` llega a tu Gmail.
- O crear un Gmail nuevo solo para la web.

## 3. Pásame tus datos

Dime el dominio, el correo de contacto y los datos del titular (nombre y apellidos, NIF y domicilio). La ley española (LSSI) obliga a mostrarlos en el aviso legal. Yo los pongo en `fuentes/config.json`, vuelvo a montar el zip y desaparecen los avisos amarillos.

## 4. Sube la web a Cloudflare Pages (gratis, 10 minutos)

1. Crea una cuenta gratuita en **dash.cloudflare.com**.
2. Ve a **Workers y Pages → Crear → Pages → Subir recursos** (Upload assets).
3. Ponle de nombre `letrazo` y **arrastra el archivo letrazo-web.zip**. Pulsa **Implementar**.
4. En un minuto la web funcionará en una dirección del tipo `letrazo.pages.dev`. Pruébala en el móvil.

## 5. Conecta tu dominio (10 minutos + espera)

1. En tu proyecto de Pages: **Dominios personalizados → Configurar un dominio** y escribe tu dominio.
2. Cloudflare te dirá qué cambiar. Lo más sencillo es **añadir el dominio a Cloudflare** y cambiar los **servidores DNS** en el panel de tu registrador por los dos que te dé Cloudflare.
3. La propagación tarda entre unos minutos y 24 horas. El candado HTTPS se activa solo.

## 6. Avisa a Google de que existes

1. Entra en **Google Search Console** (search.google.com/search-console) y añade tu dominio. Verifícalo con el registro DNS que te pide (en Cloudflare: DNS → Añadir registro TXT).
2. En **Sitemaps**, envía `sitemap.xml`.
3. Así Google empezará a mostrar la web en sus resultados.

## 7. Solicita AdSense (cuando la web lleve 2–4 semanas en línea)

1. Regístrate en **adsense.google.com** con tu dominio.
2. Te darán un ID del tipo `ca-pub-1234567890123456`. **Pásamelo**: lo añado, el script crea el `ads.txt` y vuelves a subir el zip.
3. En AdSense:
   - **Anuncios → Anuncios automáticos**: actívalos. Google coloca los anuncios solo; no hay que tocar el código.
   - **Privacidad y mensajes → RGPD**: crea y publica el aviso de cookies. Es obligatorio en Europa y es el que mencionan las páginas legales.
4. Espera la revisión (de días a algunas semanas). Si te rechazan, dime el motivo y lo arreglamos.

## 8. Mientras esperas: consigue tus primeros jugadores

- Juega cada día y comparte tu resultado: el texto copiado ya incluye el enlace de la web.
- Al compartir el enlace en WhatsApp o redes aparece una imagen con el rosco.
- Grupos de amigos, familia, foros de fútbol, TikTok/Instagram con vídeos cortos del rosco del día.
- **Nunca** hagas clic en tus propios anuncios ni pidas a nadie que lo haga.

## Actualizar la web

Cada vez que cambie algo (por ejemplo, los roscos del mes nuevo), en Cloudflare Pages: **Crear una nueva implementación → arrastra el zip nuevo**.

Mejor todavía: si conectas la web a un repositorio de **GitHub**, Cloudflare la actualiza sola y la tarea mensual de los roscos puede publicarlos directamente, sin que tengas que hacer nada.

## Para quien mantenga el código

- `python3 fuentes/preparar.py` monta `docs/` y `letrazo-web.zip` a partir de `fuentes/config.json`.
- `python3 fuentes/compilar.py` valida los roscos de `fuentes/*.txt` y genera `roscos.json`.
- `python3 fuentes/legales.py` genera las páginas legales y «Sobre Letrazo».
