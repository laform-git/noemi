# Páginas extra de Toca, escucha y aprende. Párrafos cortos, un enlace por línea.
# Fuentes: guías de Apple en es-us y la revisión del 10 de diciembre de 2026.

def A(href, texto, en=False):
    lang = ' lang="en"' if en else ''
    ext = ' target="_blank" rel="noopener"' if href.startswith('http') else ''
    return f'<p><a href="{href}"{lang}{ext}>{texto}</a></p>'

def P(*xs):
    return [f'<p>{x}</p>' for x in xs]

GUIAS = [
dict(archivo='aprende-mas.html', titulo='Aprende más', kicker='Toca, escucha y aprende. Mamá la abre contigo.',
 sumario='Tu iPhone sabe hacer muchas cosas. Aquí hay una guía para cada una.',
 secciones=[
  ('VoiceOver', P(
    'Practica sin miedo a equivocarte.',
    'Abre Configuración, Accesibilidad, VoiceOver, y toca Práctica de VoiceOver.',
    'Toca dos veces para entrar.',
    'Haz un gesto y el iPhone te dice cuál fue.',
    'Nada se abre y nada se rompe.',
    'Después prueba el Tutorial de VoiceOver, en el mismo lugar.',
  ) + [
    A('https://support.apple.com/es-us/guide/iphone/iph3e2e415f/ios', 'Guía de Apple: activar y practicar con VoiceOver'),
    A('https://support.apple.com/es-us/guide/iphone/iph3e2e2281/ios', 'Guía de Apple: usar gestos de VoiceOver'),
    A('https://educacion.once.es/tiflotecnologia/3-ayudas-tecnicas-acceso-a-la-informacion/3-2-ordenador/3-2-1-accesibilidad-sin-vision-a-los-sistemas/3-2-1-a-lectores-de-pantalla/voiceover-2', 'Guía de la ONCE, España: VoiceOver'),
  ]),
  ('Braille', P(
    'Si lees braille, puedes escribirlo en la pantalla. Eso es la lección 18.',
    'También puedes conectar una pantalla Braille: un aparato con puntos que suben y bajan.',
    'Te muestra lo que dice VoiceOver.',
  ) + [
    A('leccion-18.html', 'Abrir la lección 18: Escribe en braille'),
    A('pantalla-braille.html', 'Abrir Pantalla Braille'),
    A('https://support.apple.com/es-us/guide/iphone/iph10366cc30/ios', 'Guía de Apple: escribir braille en la pantalla'),
    A('https://support.apple.com/es-us/guide/iphone/iph73b8c43/ios', 'Guía de Apple: usar una pantalla Braille'),
  ]),
  ('Ballyland Mágico', P(
    'Ballyland Mágico es un juego en español para practicar gestos de VoiceOver.',
    'Lo hace Sonokids.',
    'Su página lo presenta como juego de iPad y no lo actualizan desde 2020.',
    'No es el primer paso. Primero usa la Práctica de VoiceOver, que ya viene en el iPhone.',
    'Si quieres probar el juego, revisa en la App Store si abre en tu iPhone.',
  ) + [
    A('https://www.sonokids.org/ballyland-early-learning/ballyland-game-apps/ballyland-magico/', 'Página de Sonokids: Ballyland Mágico'),
    A('https://apps.apple.com/la/app/ballyland-m%C3%A1gico/id1464505914', 'Ballyland Mágico en la App Store'),
    A('https://www.pathstoliteracy.org/resource/ballyland-magico-spanish-version-app/', 'Paths to Literacy: Ballyland Mágico', en=True),
  ]),
  ('Control por botón', P(
    'Es otra manera de usar el iPhone: con un botón especial, en lugar de tocar la pantalla.',
    'Tú usas VoiceOver. Esta página es para entender a un amigo que usa botón.',
  ) + [A('control-por-boton.html', 'Abrir Control por botón')]),
  ('La Lupa', P(
    'La Lupa usa la cámara para leer letreros y encontrar puertas.',
    'Ya tienes una página: Cómo usar la Lupa.',
  ) + [
    A('lupa.html', 'Abrir Cómo usar la Lupa'),
    A('https://support.apple.com/es-us/guide/iphone/iph35c335575/ios', 'Guía de Apple: detectar puertas, personas y muebles'),
  ]),
  ('Siri', P(
    'Siri puede esperarte más tiempo mientras piensas qué decir.',
    'Abre Configuración, Accesibilidad, Siri.',
    'Toca Duración de pausa de Siri.',
    'Elige Larga.',
    'Prueba: di Oye Siri y espera tres segundos antes de decir lo que quieres.',
    'Para mamá: si la voz de VoiceOver interrumpe a Siri, en el mismo menú enciende Interrumpir diciendo Siri.',
    'Así solo la palabra Siri interrumpe. Mira también la lección 5.',
  ) + [
    A('leccion-5.html', 'Abrir la lección 5: Conoce a Siri'),
    A('https://support.apple.com/es-us/guide/iphone/iphaff1d606/ios', 'Guía de Apple: accesibilidad de Siri'),
  ]),
  ('Leer en voz alta', P(
    'Con VoiceOver encendido, desliza dos dedos hacia arriba.',
    'El iPhone lee la pantalla desde arriba.',
    'En Configuración, Accesibilidad, Lectura y voz, hay más opciones para que mamá también escuche los textos.',
    'En iOS más viejo ese menú se llamaba de otra forma. Si no lo ves, busca Lectura en Configuración.',
  ) + [A('https://support.apple.com/es-us/guide/iphone/iph96b214f0/ios', 'Guía de Apple: escuchar al iPhone leer la pantalla')]),
  ('Si te atoras', P(
    'Tres clics al botón lateral, o di: Oye Siri, desactiva VoiceOver.',
    'Si la voz se calló, toca dos veces con tres dedos.',
  ) + [A('voiceover.html', 'Abrir Encender y apagar VoiceOver')]),
 ],
 nav=[('Todas las lecciones', './'), ('Notas para mamá', 'para-mama.html')]),

dict(archivo='pantalla-braille.html', titulo='Pantalla Braille', kicker='Después de la lección 18. Con mamá.',
 sumario='Una pantalla Braille es un aparato con puntos que suben y bajan. Muestra en braille lo que dice VoiceOver.',
 secciones=[
  ('Qué es', P(
    'También tiene teclas para escribir y para mover el iPhone.',
    'No hace falta comprar una ahora.',
    'Pregunten en la escuela, o con su maestra de estudiantes con discapacidad visual, qué opciones hay.',
    'Precios y ayudas: no los pude confirmar.',
  )),
  ('Para conectarla', P(
    'Mamá te ayuda.',
    '1. Enciende la pantalla Braille.',
    '2. En el iPhone: Configuración, Bluetooth, y toca el nombre de la pantalla.',
    '3. Luego: Configuración, Accesibilidad, VoiceOver, Braille, y elige tu pantalla.',
    '4. Para ver sus comandos: toca Más información y luego Comandos Braille.',
    'VoiceOver tiene que estar encendido.',
  )),
  ('Si te atoras', P(
    'Tres clics al botón lateral, o di: Oye Siri, desactiva VoiceOver.',
  ) + [A('voiceover.html', 'Abrir Encender y apagar VoiceOver')]),
 ],
 nav=[
    ('La lección 18: Escribe en braille', 'leccion-18.html'),
    ('Aprende más', 'aprende-mas.html'),
 ]) ,
# apple links belong in a section. I'll add them in the last content section by editing... 
# I'll put guides in the connect section via a second dict key. Let me add them in the file after write if I forgot.
# I'll include them now by rewriting the connect section... the file is being written with the sections above.
# I'll append guide links in a dedicated section. I already closed secciones. Let me fix by including guides in the write.
]

# The third page and the Apple links for braille are added below by extending the list
# before the module is imported. Fix the braille page links here.
GUIAS[1]['secciones'].insert(2, ('Guías de Apple', [
    A('https://support.apple.com/es-us/guide/iphone/iph73b8c43/ios', 'Apple: usar una pantalla Braille con VoiceOver'),
    A('https://support.apple.com/en-us/103246', 'Apple: pantallas Braille compatibles. En inglés.', en=True),
    A('https://support.apple.com/en-us/118665', 'Apple: comandos comunes de braille. En inglés.', en=True),
]))

GUIAS.append(dict(
 archivo='control-por-boton.html', titulo='Control por botón', kicker='Para ella y para mamá. No es la lección de todos los días.',
 sumario='Algunas personas no pueden tocar la pantalla con los dedos. Usan un botón especial.',
 secciones=[
  ('Qué es', P(
    'El botón puede ser un interruptor, un toque en la espalda del iPhone, un sonido o un gesto de los AirPods.',
    'El iPhone va marcando cada cosa de la pantalla, una por una.',
    'Cuando marca la que quieres, usas tu botón para elegirla.',
    'Tú usas VoiceOver, y es lo correcto para ti.',
    'Esto lo aprendes para entender a un amigo que usa otra manera.',
  )),
  ('Para mamá', P(
    'Solo hace falta si ella también tiene dificultad para tocar la pantalla.',
    'No sé si es el caso.',
    'Configuración, Accesibilidad, Control por botón, Botones, Agregar nuevo botón.',
  ) + [
    A('https://support.apple.com/es-us/guide/iphone/iph400b2f114/ios', 'Apple: configurar y activar Control por botón'),
    A('https://www.perkins.org/resource/getting-started-bluetooth-switches-ipad/', 'Perkins, en inglés: interruptores Bluetooth en el iPad', en=True),
  ]),
  ('Si te atoras', P('Tres clics al botón lateral, o di: Oye Siri, desactiva VoiceOver.') + [
    A('voiceover.html', 'Abrir Encender y apagar VoiceOver'),
  ]),
 ],
 nav=[('Aprende más', 'aprende-mas.html'), ('Todas las lecciones', './')],
))
