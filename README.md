# Letrazo

Juego diario en español: **Vuelta al abecedario** (rosco de cultura general, deporte y fútbol) y **Palabra oculta** (palabra de cinco letras).

- `docs/`: la web lista, servida por GitHub Pages. No se edita a mano: se genera.
- `index.html`, `*.html`: código fuente de la portada; las páginas legales las genera `fuentes/legales.py`.
- `fuentes/*.txt`: roscos de cada día. `python3 fuentes/compilar.py` los valida y crea `roscos.json`.
- `fuentes/config.json`: dominio, ID de AdSense y datos del titular.
- `python3 fuentes/preparar.py`: monta `docs/` (y `letrazo-web.zip`).
