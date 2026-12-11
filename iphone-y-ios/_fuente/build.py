# Arma las páginas de «iPhone y iOS».
#   python3 iphone-y-ios/_fuente/build.py iphone-y-ios
# Los PDF para leer sin internet se generan aparte con pdf.js (Playwright).
import sys, os, html, re
from html.parser import HTMLParser
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from contenido import LECCIONES as PARTE_A
from parte3 import LECCIONES3
from nuevas import NUEVAS

TODAS = PARTE_A + LECCIONES3 + NUEVAS
POR_NUM = {}
for L in TODAS:
    if L['num'] in POR_NUM:
        raise SystemExit('número repetido: %s' % L['num'])
    POR_NUM[L['num']] = L

# Orden para mamá: de lo más fácil a lo más difícil.
# El archivo leccion-N.html de las lecciones 1 a 29 no cambia de contenido.
# El número de paso es el lugar en esta lista.
GRUPOS = [
 ("Parte 1. Empieza por aquí", "Tres lecciones cortas para moverte en estas páginas.", [30, 31, 32]),
 ("Parte 2. Tu iPhone", "El teléfono, de lo más simple a las llamadas, la emergencia y la ficha médica.", [1, 2, 3, 4, 5, 6, 33, 34, 7, 8, 9, 10, 11, 12, 13]),
 ("Parte 3. Su iPhone y cómo enseñarle", "La cuenta de ella, el primer día, y cómo practicar juntas.", [35, 36, 14, 15, 16, 17, 18]),
 ("Parte 4. Ajustes, seguridad y si algo falla", "Cuando ya te sientas cómoda. Horarios, contactos y Acceso guiado están aquí.", [19, 20, 21, 22, 23, 24, 25, 26, 27, 37, 38, 28, 29]),
]
ORDEN = [n for _, _, nums in GRUPOS for n in nums]
if sorted(ORDEN) != sorted(POR_NUM):
    raise SystemExit('el orden no incluye todas las lecciones')

OUT = sys.argv[1]
SERIE = "iPhone y iOS"
N = len(ORDEN)
FONT = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&display=swap">'
HEAD = '<!doctype html><html lang="es-MX"><head><meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'
THEME = '<script src="../lib/tech-theme.js" data-toggle="top" data-lang="es"></script>'
VOICE = '''  <button type="button" class="all" id="all"><span id="all-i" aria-hidden="true">▶</span><span id="all-t">Escuchar todo</span></button>
  <div class="voice">
    <label for="voz">Voz</label>
    <select id="voz"><option value="">Automática</option></select>
    <button type="button" id="probar">Probar</button>
    <p class="hint">Esto no empieza solo. Si VoiceOver está hablando, puede mezclarse con esta voz. Para oír la lección con VoiceOver, toca cada párrafo.</p>
  </div>
'''

EN_HOSTS = ('perkins.org', 'hadleyhelps.org', 'applevis.com', 'nfb.org', 'pathstoliteracy.org',
            'aphconnectcenter.org', 'loc.gov', 'rnib.org.uk', 'afb.org', 'cnib.ca', 'youtube.com',
            'commonsensemedia.org', 'brailleliteracycanada.ca', 'alphapointe.org', 'saavi.us',
            'lighthouseguild.org', 'nopbc.org', 'aira.io', 'bemyeyes.com', 'adaptations.org')

def es_ingles(url):
    u = url.lower()
    if '/es-' in u or '/es/' in u:
        return False
    if 'support.apple.com' in u or 'apple.com' in u:
        return '/en-us/' in u or '/en/' in u
    return any(h in u for h in EN_HOSTS)

class Plano(HTMLParser):
    """Cada párrafo sale como un solo elemento, sin negritas, spans ni enlaces adentro."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.blocks = []
        self.buf = []
        self.skip = 0
        self.href = None
        self.link_buf = []
        self.in_link = False
        self.pending = []
        self.ol = None
        self.prefix = ''

    def handle_starttag(self, tag, attrs):
        tag = tag.lower()
        if tag == 'svg':
            self.skip += 1
            return
        if self.skip:
            return
        if tag == 'ol':
            self.flush()
            self.ol = 0
            return
        if tag == 'ul':
            self.flush()
            self.ol = None
            return
        if tag == 'li':
            self.flush()
            if self.ol is not None:
                self.ol += 1
                self.prefix = f'{self.ol}. '
            return
        if tag in ('p', 'div', 'h3', 'dt', 'dd', 'tr'):
            self.flush()
        if tag == 'a':
            self.in_link = True
            self.href = dict(attrs).get('href', '')
            self.link_buf = []
        if tag == 'br':
            self.buf.append(' ')

    def handle_endtag(self, tag):
        tag = tag.lower()
        if tag == 'svg':
            if self.skip:
                self.skip -= 1
            return
        if self.skip:
            return
        if tag == 'a' and self.in_link:
            text = re.sub(r'\s+', ' ', ''.join(self.link_buf)).strip()
            self.in_link = False
            if text:
                self.buf.append(text)
                if self.href:
                    self.pending.append((text, self.href))
            return
        if tag in ('p', 'li', 'div', 'h3', 'dt', 'dd', 'tr', 'ol', 'ul'):
            self.flush()
            if tag == 'ol':
                self.ol = None

    def handle_data(self, data):
        if self.skip:
            return
        if self.in_link:
            self.link_buf.append(data)
        else:
            self.buf.append(data)

    def flush(self):
        text = re.sub(r'\s+', ' ', ''.join(self.buf)).strip()
        self.buf = []
        links = self.pending
        self.pending = []
        if self.prefix:
            if text:
                text = self.prefix + text
            self.prefix = ''
        if text and not (len(links) == 1 and text == links[0][0]):
            self.blocks.append(('p', text))
        for t, h in links:
            self.blocks.append(('a', t, h))

def plano(fragmento):
    if not fragmento or '<' not in fragmento:
        t = re.sub(r'\s+', ' ', fragmento or '').strip()
        return [('p', t)] if t else []
    p = Plano()
    p.feed(fragmento)
    p.flush()
    return p.blocks

def emit(blocks):
    out = []
    for b in blocks:
        if b[0] == 'p':
            out.append(f'<p>{html.escape(b[1])}</p>')
        else:
            href, texto = b[2], b[1]
            lang = ' lang="en"' if es_ingles(href) else ''
            ext = href.startswith('http')
            extra = ' target="_blank" rel="noopener"' if ext else ''
            out.append(f'<p><a href="{html.escape(href, quote=True)}"{lang}{extra}>{html.escape(texto)}</a></p>')
    return out

def bloques(fragmento):
    return '\n    '.join(emit(plano(fragmento)))

def sec(h, partes, k, cls=''):
    cuerpo = []
    for parte in partes:
        cuerpo.extend(emit(plano(parte)))
    if not cuerpo:
        return ''
    return f'  <section class="sec say{cls}" style="--k:var(--c{k%6+1})">\n    <h2>{html.escape(h)}</h2>\n    ' + '\n    '.join(cuerpo) + '\n  </section>\n'

def archivo(num):
    return f'leccion-{num}.html'

def trio(paso):
    if paso > 1:
        ant = f'<a class="ant" href="{archivo(ORDEN[paso-2])}">Anterior<span class="sr">: la lección anterior</span></a>'
    else:
        ant = '<a class="ant" href="./">Anterior<span class="sr">: la lista de lecciones</span></a>'
    ini = '<a class="ini" href="../index.html">Inicio<span class="sr">: inicio de Noemi</span></a>'
    if paso < N:
        sig = f'<a class="sig" href="{archivo(ORDEN[paso])}">Siguiente<span class="sr">: la lección siguiente</span></a>'
    else:
        sig = '<a class="sig" href="./">Siguiente<span class="sr">: la lista de lecciones</span></a>'
    return f'<nav class="trio" aria-label="Lección">{ant}{ini}{sig}</nav>\n'

ATORA = '''  <section class="sec say atora" style="--k:var(--c5)">
    <h2>Si te atoras</h2>
    <p>Aprieta tres veces el botón lateral. Si el atajo es solo VoiceOver, se apaga.</p>
    <p>O di: Oye Siri, desactiva VoiceOver.</p>
    <p>Si la voz se calló y VoiceOver sigue activo, toca dos veces con tres dedos.</p>
    <p><a href="../toca-escucha-y-aprende/voiceover.html">Abrir Encender y apagar VoiceOver</a></p>
    <p><a href="https://support.apple.com/es-us/guide/iphone/iph3e2e415f/ios">Guía de Apple: activar y practicar con VoiceOver</a></p>
  </section>
'''

def areas(actual):
    items = [('iphone', '../iphone-y-ios/', 'iPhone y iOS'),
             ('toca', '../toca-escucha-y-aprende/', 'Toca, escucha y aprende'),
             ('lib', '../libreria.html', 'Mi librería')]
    bits = []
    for k, href, label in items:
        cur = ' aria-current="page"' if k == actual else ''
        bits.append(f'<a href="{href}"{cur}>{label}</a>')
    return '<nav class="areas" aria-label="Secciones">' + ''.join(bits) + '</nav>\n'

def leccion(num, paso):
    L = POR_NUM[num]
    secs = []
    for k, (h, p) in enumerate(L['secciones']):
        secs.append(sec(h, p, k))
    secs.append(sec('Practica', [f'<p>{L["practica"]}</p>'], 1, ' practica'))
    if L.get('problemas'):
        probs = L['problemas'] if isinstance(L['problemas'], str) else '\n'.join(L['problemas'])
        secs.append(sec('Si algo sale mal', [probs], 4))
    if L.get('hija'):
        secs.append(sec('Con tu hija', [f'<p>{L["hija"]}</p>'], 3, ' hija'))
    if L.get('apple'):
        links = ''.join(
            f'<p><a href="{html.escape(u, quote=True)}"' +
            (' lang="en"' if es_ingles(u) else '') +
            (' target="_blank" rel="noopener"' if u.startswith('http') else '') +
            f'>{html.escape(t)}</a></p>'
            for t, u in L['apple'])
        secs.append(f'  <section class="sec say apple" style="--k:var(--sky)">\n    <h2>Aprende más con Apple</h2>\n    {links}\n  </section>\n')
    secs.append(ATORA)
    # Los PDF de leccion-1.pdf a leccion-29.pdf son la edición anterior.
    # No se enlazan hasta regenerarlos con node iphone-y-ios/_fuente/pdf.js
    # (hace falta Playwright y un servidor en el puerto 8766).
    pdf_html = ''
    intro = html.escape(L['intro'])
    return (HEAD + f'<title>Paso {paso}. {html.escape(L["titulo"])}. {SERIE}</title>\n{FONT}\n<link rel="stylesheet" href="estilo.css">\n{THEME}\n</head><body>\n<main id="contenido" class="wrap">\n'
            f'  <p class="kicker">{SERIE}. Paso {paso} de {N}.</p>\n  <h1>{html.escape(L["titulo"])}</h1>\n'
            f'  <p>{intro}</p>\n{pdf_html}{trio(paso)}\n'
            + ''.join(secs) + '\n' + VOICE + '\n' + trio(paso) +
            '</main>\n<script src="mama.js"></script>\n</body></html>\n')

def index():
    partes = ''
    paso = 0
    for nombre, sub, nums in GRUPOS:
        items = ''
        for num in nums:
            paso += 1
            L = POR_NUM[num]
            texto = html.escape(L['titulo'] + '. ' + L['intro'])
            items += (f'      <li><a class="l" href="{archivo(num)}"><span class="n" aria-hidden="true">{paso}</span>'
                      f'<span>Paso {paso}. {texto}</span></a></li>\n')
        partes += (f'  <section class="lvl">\n    <h2>{html.escape(nombre)}</h2>\n'
                   f'    <p>{html.escape(sub)}</p>\n    <ol>\n{items}    </ol>\n  </section>\n')
    return (HEAD + f'<title>{SERIE}</title>\n{FONT}\n<link rel="stylesheet" href="estilo.css">\n{THEME}\n</head><body>\n<main id="contenido" class="wrap home">\n'
            + areas('iphone') +
            f'  <h1>{SERIE}</h1>\n'
            '  <p>Esto es para ti, mamá. Puedes hacerlo sola, en tu iPhone, un paso por día. No hace falta saber nada antes.</p>\n'
            '  <a class="empieza" href="leccion-30.html">Empieza aquí: paso 1<small>Cómo usar estas páginas. Tocar, bajar, Siguiente, Anterior e Inicio.</small></a>\n'
            '  <section class="how">\n    <h2>Si te atoras</h2>\n'
            '    <p>Tres clics al botón lateral, o di: Oye Siri, desactiva VoiceOver.</p>\n'
            '    <p><a href="../toca-escucha-y-aprende/voiceover.html">Abrir Encender y apagar VoiceOver</a></p>\n'
            '  </section>\n'
            '  <section class="how">\n    <h2>Cómo seguir</h2>\n'
            '    <p>1. Abre el paso 1 y recorre la página con un dedo.</p>\n'
            '    <p>2. Sigue con Siguiente. No te saltes pasos al principio.</p>\n'
            '    <p>3. Cuando llegues a El primer día con su iPhone, prepárenlo juntas.</p>\n'
            '    <p>4. Después abran Toca, escucha y aprende, lección 1.</p>\n'
            '    <p>Un enlace viejo, como leccion-1, sigue siendo Conoce tu iPhone. El orden de esta lista es el nuevo.</p>\n'
            '  </section>\n'
            + partes +
            '  <p><a href="../toca-escucha-y-aprende/">Toca, escucha y aprende. Las lecciones de ella.</a></p>\n'
            '  <p><a href="../libreria.html">Mi librería. Cuentos, libros y podcasts.</a></p>\n'
            '</main>\n</body></html>\n')

BAR = ('<a class="skip" href="#contenido">Saltar al contenido</a>\n'
       '<nav class="atras" aria-label="Regresar" style="max-width:760px;margin:0 auto;padding:max(12px,env(safe-area-inset-top,0px)) 16px 4px">'
       '<a href="../index.html" style="display:inline-flex;align-items:center;min-height:56px;padding:8px 22px;border-radius:999px;'
       'border:3px solid #cbd5e1;background:#fff;color:#14213d;font:700 22px/1.1 \'Atkinson Hyperlegible\',Verdana,system-ui,sans-serif;text-decoration:none">'
       '‹ Atrás<span style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)">: inicio de Noemi</span></a></nav>\n')

def atras(s):
    return s.replace('<body>\n', '<body>\n' + BAR, 1)

for paso, num in enumerate(ORDEN, 1):
    open(f'{OUT}/{archivo(num)}', 'w').write(atras(leccion(num, paso)))
open(f'{OUT}/index.html', 'w').write(atras(index()))
print('ok', N, 'pasos')
