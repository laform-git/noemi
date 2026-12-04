#!/usr/bin/env python3
"""Convierte _fuente/lecturas/*.md en lecturas/*.html (páginas de texto para VoiceOver)."""
import re, html, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC, OUT = ROOT/'_fuente'/'lecturas', ROOT/'lecturas'
SIN_NUM = ('De dónde viene', 'Fuentes')
HEAD = '''<!doctype html>
<html lang="es-MX">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{t} · Mi librería</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&display=swap">
<link rel="stylesheet" href="lectura.css">
</head>
<body>
<nav class="top" aria-label="Navegación"><a href="../" class="b">‹ Mi librería</a></nav>
<main class="wrap" id="texto">
'''
FOOT = '''</main>
<nav class="bottom" aria-label="Más"><a href="../" class="b">‹ Volver a Mi librería</a></nav>
</body>
</html>
'''
def inline(t): return re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', html.escape(t, quote=False))
def build(md):
    out, title, n, fuentes = [], 'Lectura', 0, False
    for line in md.read_text().splitlines():
        L = line.strip()
        if not L: continue
        if L.startswith('# '): title = L[2:]; out.append(f'<h1>{inline(title)}</h1>')
        elif L.startswith('## '):
            h = L[3:]; fuentes = h.startswith(SIN_NUM)
            if not fuentes: n += 1; h = f'{n}. {h}'
            out.append(f'<h2>{inline(h)}</h2>')
        elif L.startswith('> '): out.append(f'<p class="voz">{inline(L[2:])}</p>')
        elif L.startswith('? '): out.append(f'<p class="refl"><b>Para pensar en tu corazón:</b> {inline(L[2:])}</p>')
        elif L == 'FIN': out.append('<p class="fin">Fin.</p>')
        elif L.startswith('_') and L.endswith('_'): out.append(f'<p class="sub">{inline(L[1:-1])}</p>')
        else: out.append(f'<p class="sub">{inline(L)}</p>' if fuentes else f'<p>{inline(L)}</p>')
    (OUT/f'{md.stem}.html').write_text(HEAD.format(t=html.escape(title)) + '\n'.join(out) + '\n' + FOOT)
    return md.stem, n
for f in sorted(SRC.glob('*.md')):
    if f.name == 'LEEME.md': continue
    print('ok', *build(f))
