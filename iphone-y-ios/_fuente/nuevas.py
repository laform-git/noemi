# Lecciones nuevas de «iPhone y iOS». Español de México, para mamá.
# Hechos solo de las guías de Apple (es-us) y de la revisión del 10 de diciembre de 2026.
# Lo que no está confirmado se dice en la propia lección.

def P(*lineas):
    return [f"<p>{t}</p>" for t in lineas]

def A(href, texto):
    return f'<p><a href="{href}">{texto}</a></p>'

NUEVAS = [
dict(num=30, titulo="Cómo usar estas páginas",
 intro="Aprendes a moverte en estas páginas con un dedo, antes de aprender el iPhone.",
 secciones=[
  ("Toca un párrafo", P(
    "Esta lección es para ti. No necesitas saber de iPhone todavía.",
    "Toca una vez un párrafo.",
    "Si VoiceOver está apagado, lo lees con los ojos.",
    "Si VoiceOver está encendido, un toque debe leer todo el párrafo, de principio a fin.",
  )),
  ("Baja hasta el final", P(
    "Pon un dedo en la página.",
    "Deslízalo hacia arriba, despacio, hasta el final.",
    "Así llegas a lo que está abajo. No hace falta un botón de bajar.",
  )),
  ("Tres botones", P(
    "En cada lección hay tres botones grandes. Están arriba del texto y también al final.",
    "Siguiente abre la lección que sigue.",
    "Anterior regresa a la lección de antes.",
    "En esta primera lección, Anterior te lleva a la lista.",
    "Inicio te lleva a la página de inicio de Noemi.",
  )),
 ],
 practica="Toca Siguiente. En la otra página, toca Anterior para volver aquí. Después toca Inicio.",
 problemas=P("Si no encuentras los botones, desliza hasta el final de la página. Ahí están otra vez."),
 hija="Ella todavía no necesita esta lección. Es para que tú te muevas sola por el curso.",
 apple=[]),

dict(num=31, titulo="Lee una página completa",
 intro="Practica oír un párrafo entero con un solo toque.",
 secciones=[
  ("Antes de practicar", P(
    "Esta práctica es para cuando VoiceOver está encendido.",
    "Si tocas y no oyes nada, VoiceOver está apagado.",
    "La siguiente lección te enseña a encenderlo. Puedes volver aquí después.",
    "Toca el párrafo de abajo una sola vez. Debes oír la frase completa, no una palabra y luego otra.",
  )),
  ("Practica con estos párrafos", P(
    "Un párrafo es un pedazo corto. Esta página tiene varios.",
    "Con VoiceOver, desliza un dedo a la derecha para pasar al párrafo siguiente.",
    "Desliza un dedo a la izquierda para volver al párrafo anterior.",
    "Si VoiceOver está apagado, desliza hacia arriba para bajar por la página, como en el paso anterior.",
    "Lee este párrafo de un toque: el iPhone cabe en una mano.",
    "Lee este otro: el botón largo del lado derecho se llama botón lateral.",
    "Lee este: los botones de volumen están del lado izquierdo.",
    "No hay prisa. Puedes repetir un párrafo las veces que quieras.",
  )),
 ],
 practica="Recorre todos los párrafos. Si alguno se oye partido en palabras sueltas, díselo a quien te ayuda. Esta página está hecha para que cada párrafo sea un solo toque.",
 problemas=P("Si solo oyes una palabra, toca otra vez el mismo párrafo, sin deslizar."),
 hija="Cuando ella use estas páginas con VoiceOver, también oye cada párrafo completo.",
 apple=[]),

dict(num=32, titulo="Prueba VoiceOver tú misma",
 intro="Enciende la voz del iPhone en tu teléfono y prueba los gestos sin miedo.",
 secciones=[
  ("Prepara el atajo, una sola vez", P(
    "VoiceOver es la voz del iPhone. Dice lo que hay en la pantalla.",
    "Abre Configuración.",
    "Toca Accesibilidad.",
    "Toca Atajo de accesibilidad.",
    "Marca solo VoiceOver.",
    "Desde entonces, tres clics rápidos al botón lateral encienden VoiceOver.",
    "Otros tres clics lo apagan.",
  )),
  ("Con la voz", P(
    "También puedes decir: Oye Siri, activa VoiceOver.",
    "Para apagarlo: Oye Siri, desactiva VoiceOver.",
    "Eso sirve cuando Siri ya está configurado.",
  )),
  ("Tres gestos", P(
    "Con VoiceOver, un toque solo lee. No abre nada.",
    "Desliza un dedo a la derecha para ir al siguiente elemento.",
    "Toca dos veces rápido para abrirlo.",
  )),
  ("Practica sin romper nada", P(
    "Abre Configuración, Accesibilidad, VoiceOver.",
    "Toca Práctica de VoiceOver.",
    "Toca dos veces para entrar.",
    "Haz un gesto. El iPhone te dice cuál fue. Nada se abre.",
    "En el mismo lugar está Tutorial de VoiceOver. Pruébalo después.",
    "Para salir de la práctica, busca OK y toca dos veces.",
  )),
  ("Si la voz se calla", P(
    "Un toque doble con tres dedos apaga el habla de VoiceOver.",
    "El mismo gesto la vuelve a encender.",
  )),
 ],
 practica="Enciende VoiceOver con tres clics. Entra a Práctica de VoiceOver. Desliza a la derecha y escucha qué te dice. Luego apaga VoiceOver con tres clics.",
 problemas=P(
    "Si no puedes salir, di: Oye Siri, desactiva VoiceOver.",
    "O aprieta tres veces el botón lateral.",
 ),
 hija="Ella aprende estos gestos en su curso. Tú pruébalos primero en tu iPhone.",
 apple=[
    ("Activar y practicar con VoiceOver", "https://support.apple.com/es-us/guide/iphone/iph3e2e415f/ios"),
    ("Usar gestos de VoiceOver", "https://support.apple.com/es-us/guide/iphone/iph3e2e2281/ios"),
    ("Activar y desactivar rápido las funciones de accesibilidad", "https://support.apple.com/es-us/guide/iphone/iph3e2e31a5/ios"),
 ]),

dict(num=33, titulo="Emergencia SOS",
 intro="Cómo se llama al 911 y a quién le avisa el iPhone después.",
 secciones=[
  ("El número", P(
    "Esta lección sirve para tu iPhone y para el de ella.",
    "El número de emergencias en Estados Unidos es 911.",
    "Que ella se lo sepa de memoria.",
  )),
  ("Cómo se llama", P(
    "Abre Configuración.",
    "Toca Emergencia SOS.",
    "Verás Llamar al presionar y soltar, y Llamar al presionar 5 veces.",
    "Decidan cuáles dejar encendidos.",
    "No pude confirmar cuál viene encendido de fábrica.",
    "Con Llamar al presionar y soltar, si se aprietan el botón lateral y un botón de volumen y se sueltan, empieza una cuenta regresiva.",
    "Para practicar sin llamar, suelten los botones antes de que termine la cuenta.",
  )),
  ("A quién le avisa", P(
    "En Emergencia SOS, toca Administrar contactos de emergencia. Te lleva a la app Salud.",
    "Agrégate tú y a otra persona de confianza.",
    "Al terminar una llamada de emergencia, el iPhone les manda un mensaje con la ubicación, a menos que ella lo cancele.",
    "El mensaje a mamá solo sale si mamá es contacto de emergencia.",
  )),
  ("Dónde está", P(
    "Abre Configuración, Familia, Compartir ubicación.",
    "Activa Compartir ubicación automáticamente para ella.",
    "Solo los padres o tutores pueden ver dónde está, en la app Encontrar, pestaña Personas.",
    "Los niños con controles de Tiempo en pantalla quizá no puedan cambiar esa opción solos.",
  )),
 ],
 practica="Abre Emergencia SOS. Revisa las dos formas de llamar. Agrega tu contacto de emergencia. No hagas la llamada.",
 problemas=P("Si la cuenta regresiva empezó sin querer, suelta los botones enseguida."),
 hija="Ella practica el lugar de los botones en su lección de seguridad, sin llamar.",
 apple=[
    ("Usar Emergencia SOS", "https://support.apple.com/es-us/guide/iphone/iph3c99374c/ios"),
    ("Compartir ubicaciones con familiares", "https://support.apple.com/es-us/guide/iphone/iph6231f621a/ios"),
 ]),

dict(num=34, titulo="Ficha médica",
 intro="Datos de salud que otra persona puede ver si ella no puede hablar.",
 secciones=[
  ("Dónde está", P(
    "Abre la app Salud.",
    "Toca la pestaña Resumen.",
    "Toca la foto, y luego Ficha médica.",
  )),
  ("Qué anotar", P(
    "Agrega alergias, medicinas y condiciones, si las hay.",
    "Puedes anotar que es ciega y usa VoiceOver, para que quien la ayude lo sepa.",
    "Esa frase es una sugerencia nuestra, no de Apple.",
  )),
  ("En una emergencia", P(
    "Compartir la ficha médica de forma automática durante una llamada de emergencia solo funciona en Estados Unidos y Canadá, según la guía de Apple en español.",
  )),
 ],
 practica="Abre la ficha médica de ella y revisa que tu número esté ahí.",
 problemas=P("Si no ves Ficha médica, en Salud toca Resumen y luego la foto de arriba."),
 hija="En su lección ella sabe que la ficha existe. Los datos los escribes tú.",
 apple=[("Configurar y ver tu ficha médica", "https://support.apple.com/es-us/guide/iphone/iph08022b192/ios")]),

dict(num=35, titulo="Compartir en familia paso a paso",
 intro="La cuenta de ella, Pedir la compra, y dónde están los controles.",
 secciones=[
  ("La cuenta de ella", P(
    "Ella tiene 9 años.",
    "Apple pide que una persona menor de 13 años tenga una Cuenta para niños, creada por su mamá, dentro de Compartir en familia.",
    "En algunos países la edad cambia.",
    "Cada niño debe tener su cuenta. No compartan una sola entre varias personas.",
  )),
  ("Crearla", P(
    "En tu iPhone, abre Configuración.",
    "Toca Familia.",
    "Toca Agregar miembro.",
    "Toca Crear una cuenta para niños.",
    "Escribe su fecha de nacimiento real.",
    "Apunta el correo y la contraseña en papel y guárdalos en casa.",
    "No pude confirmar en qué momento conviene iniciar sesión con esa cuenta en el iPhone de ella.",
    "Lo más seguro: crea la cuenta antes de iniciar sesión en su iPhone.",
  )),
  ("Pedir la compra", P(
    "Cuando ella quiera bajar una app, te llega una solicitud y tú decides.",
    "Para menores de 13 años, Apple deja Pedir la compra encendida.",
    "En algunos países no se puede apagar.",
    "Para revisarla: Configuración, Familia, su nombre, Apps y sitios web, Restricciones, Pedir la compra.",
    "Elige Requerir aprobación para compras.",
    "Para recibir las solicitudes, tu número o tu correo tiene que estar en los contactos de ella.",
  )),
  ("Lo que sigue", P(
    "Los horarios y los límites están en Tiempo en pantalla para ella.",
    "Con quién puede hablar, y qué puede ver, está en la lección que sigue a Tiempo en pantalla.",
  )),
 ],
 practica="Si aún no tiene cuenta de niña, créala hoy. Revisa que Pedir la compra pida tu aprobación.",
 problemas=P("Si no ves Familia, en Configuración busca «Familia» en la barra de búsqueda."),
 hija="Las apps de su curso se bajan con tu permiso, no solas.",
 apple=[
    ("Crear una cuenta de Apple para tu hijo", "https://support.apple.com/es-us/102617"),
    ("Configurar los controles parentales", "https://support.apple.com/es-us/105121"),
    ("Pedir la compra", "https://support.apple.com/es-us/105055"),
    ("Usar Tiempo en pantalla", "https://support.apple.com/es-us/108806"),
 ]),

dict(num=36, titulo="El primer día con su iPhone",
 intro="El primer día con el iPhone de ella: VoiceOver, su cuenta, el código y la práctica.",
 secciones=[
  ("Antes de empezar", P(
    "Carga el iPhone de ella.",
    "Ten lista tu propia Cuenta de Apple. Si no tienes, créala primero en tu iPhone.",
    "Busca un lugar tranquilo, sin televisión.",
    "Calcula unos 30 minutos.",
  )),
  ("Enciende VoiceOver desde el principio", P(
    "Enciende el iPhone.",
    "En la primera pantalla, la de idioma y país, presiona tres veces el botón lateral.",
    "Espera a oír VoiceOver activado.",
    "También se puede decir Oye Siri, activa VoiceOver, pero solo cuando Siri ya está configurado.",
    "No encontré que Apple explique ese truco de Siri para la pantalla de inicio. No está confirmado.",
  )),
  ("Muévete", P(
    "Desliza un dedo a la derecha para ir al siguiente elemento.",
    "Toca dos veces para elegirlo.",
    "Desliza dos dedos hacia arriba para que lea toda la pantalla.",
    "En la pantalla de Inicio rápido hay un botón de accesibilidad para encender otras opciones.",
  )),
  ("Su cuenta", P(
    "Crea antes la Cuenta para niños, como en Compartir en familia paso a paso.",
    "Lo más seguro es crearla en tu iPhone antes de iniciar sesión en el de ella.",
  )),
  ("Código y Face ID", P(
    "Empiecen con un código que ella pueda recordar.",
    "Con VoiceOver, ella toca cada número para oírlo y toca dos veces para escribirlo.",
    "Apple dice que Face ID es menos preciso en menores de 13 años.",
    "Si te preocupa, usen el código. Face ID se puede agregar más adelante.",
    "Si encendiste VoiceOver al configurar, Apple deja apagada Requerir atención para usar Face ID.",
    "Revísala en Configuración, Accesibilidad, Face ID y atención.",
    "Es una revisión. No hace falta apagarla otra vez si ya está apagada.",
  )),
  ("Tres clics y cortina", P(
    "Configuración, Accesibilidad, Atajo de accesibilidad. Marca solo VoiceOver.",
    "Con una sola función, los tres clics la encienden y la apagan al instante.",
    "Con dos o más, sale un menú.",
    "Cortina de pantalla: toca tres veces con tres dedos. La pantalla se pone negra y VoiceOver sigue.",
    "Nadie ve lo que ella hace. El mismo gesto quita la cortina.",
  )),
  ("Practiquen", P(
    "Configuración, Accesibilidad, VoiceOver, Práctica de VoiceOver.",
    "Toca dos veces para entrar.",
    "Prueben tocar, tocar dos veces, y deslizar.",
    "Para salir: OK, y toca dos veces.",
    "Después prueben el Tutorial de VoiceOver, en el mismo menú.",
    "Tu iPhone tiene el mismo atajo. Aprendan juntas, una al lado de la otra.",
  )),
 ],
 practica="Hagan el paso 1 juntas: tres clics en la pantalla de idioma, o en un iPhone que ya esté encendido. Luego entren a Práctica de VoiceOver.",
 problemas=P("Si se pierden, tres clics al botón lateral, o di: Oye Siri, desactiva VoiceOver."),
 hija="Después de este día, abran juntas la lección 1 de Toca, escucha y aprende.",
 apple=[
    ("Usar funciones de accesibilidad durante la configuración", "https://support.apple.com/es-us/guide/iphone/iph2f623a095/ios"),
    ("Activar y practicar con VoiceOver", "https://support.apple.com/es-us/guide/iphone/iph3e2e415f/ios"),
    ("Face ID y atención", "https://support.apple.com/es-us/guide/iphone/iph646624222/ios"),
    ("Atajo de accesibilidad", "https://support.apple.com/es-us/guide/iphone/iph3e2e31a5/ios"),
    ("Crear una cuenta de Apple para tu hijo", "https://support.apple.com/es-us/102617"),
 ]),

dict(num=37, titulo="Con quién habla y qué puede ver",
 intro="Contactos, fotos, y sitios. Menús de iOS 27.",
 secciones=[
  ("Antes", P(
    "Estos menús son de iOS 27.",
    "Si el iPhone tiene iOS 26 o más viejo, los nombres pueden ser otros.",
    "Míralo en Configuración, General, Actualización de software.",
    "Para menores de 13 años, Apple deja encendidos Pedir la compra y Pedir navegar.",
    "Para menores de 18, Limitar sitios web para adultos.",
    "En algunos países no se pueden apagar.",
  )),
  ("Contactos permitidos", P(
    "Configuración, Familia, su nombre, Contactos permitidos.",
    "En Durante el tiempo en pantalla, elige Solo contactos.",
    "Para escoger quién: activa Administrar contactos y marca a las personas que apruebas.",
    "Si alguien nuevo le escribe, ella no ve el mensaje hasta que tú, u otro tutor, lo aprueben.",
    "Deja apagado Permitir editar contactos si quieres que ella te pida permiso para agregar a alguien.",
  )),
  ("Seguridad en la comunicación", P(
    "Configuración, Familia, su nombre, Seguridad en la comunicación, y enciéndela.",
    "Si llega o va a enviar una foto o un video con desnudez o violencia, el iPhone lo difumina y le avisa.",
    "Funciona en Mensajes, AirDrop, videos de FaceTime y otros lugares.",
    "Con un código de Tiempo en pantalla, una niña menor de 13 años no puede ver ese contenido sin que tú pongas el código.",
    "Cómo lo describe VoiceOver a una persona ciega: no lo pude confirmar.",
    "Pruébenlo con una foto normal antes de necesitarlo.",
  )),
  ("Qué puede ver y qué sitios", P(
    "Configuración, Familia, su nombre, Restricciones de contenido y privacidad.",
    "Elige una clasificación por edad para apps, música, libros, películas y programas.",
    "Si te pide el código de Tiempo en pantalla, escríbelo.",
    "Para los sitios: Familia, su nombre, Apps y sitios web, Restricciones, Filtrado, en Sitios web.",
    "Elige Solo sitios web aprobados.",
    "Si ella quiere entrar a un sitio nuevo, te manda una solicitud.",
    "Puedes permitir sitios antes, como el de su escuela.",
  )),
 ],
 practica="Enciende Seguridad en la comunicación. Revisa Contactos permitidos y deja Solo contactos si quieres que solo hable con quien tú apruebas.",
 problemas=P("Si no ves estos nombres, revisa la versión de iOS. En versiones viejas el menú se llama de otra forma."),
 hija="Explícale, con calma, que algunas fotos el iPhone las tapa y te avisa a ti.",
 apple=[
    ("Configurar los controles parentales", "https://support.apple.com/es-us/105121"),
    ("Seguridad en la comunicación", "https://support.apple.com/es-us/105069"),
 ]),

dict(num=38, titulo="Acceso guiado",
 intro="Dejar el iPhone en una sola app, y el cuidado con las emergencias.",
 secciones=[
  ("Cuidado", P(
    "Con Acceso guiado encendido no se puede hacer una llamada de emergencia ni funciona la detección de choques.",
    "Para llamar, primero hay que salir de Acceso guiado.",
    "No lo uses cuando ella salga sola.",
  )),
  ("Para qué sirve", P(
    "Deja el iPhone en una sola app, por ejemplo una lección o un juego.",
    "Puedes bloquear los botones, el teclado, el movimiento o el toque, y poner un límite de tiempo.",
  )),
  ("Prepararlo, una sola vez", P(
    "Configuración, Accesibilidad, Acceso guiado, y enciéndelo.",
    "Toca Configuración de código.",
    "Elige un Código para Acceso guiado.",
  )),
  ("Empezar y terminar", P(
    "Abre la app.",
    "Pídele a Siri: Activa Acceso guiado.",
    "O usa el botón en el Centro de control, si lo agregaste.",
    "Toca Iniciar.",
    "Marcar zonas de la pantalla para bloquearlas es visual: lo haces tú.",
    "Para terminar: tres clics al botón lateral y el código, si Acceso guiado está en el atajo.",
    "Si no está en el atajo, se sale con Siri o con el Centro de control.",
  )),
  ("El atajo", P(
    "Si VoiceOver y Acceso guiado están los dos en el Atajo de accesibilidad, los tres clics muestran un menú.",
    "Ya no encienden VoiceOver al instante.",
    "Deja solo VoiceOver en el atajo.",
    "Usa Siri o el Centro de control para Acceso guiado.",
    "No he probado cómo se lleva Acceso guiado con VoiceOver en su iPhone. Pruébenlo juntas antes de usarlo de verdad.",
  )),
 ],
 practica="Enciende Acceso guiado en una app de prueba, sal con el código, y comprueba que el atajo de tres clics sigue siendo solo VoiceOver.",
 problemas=P("Si no pueden salir, usa el código de Acceso guiado con tres clics al botón lateral. Si tampoco, apaga y enciende el iPhone."),
 hija="No lo dejes puesto cuando ella necesite llamar.",
 apple=[("Usar Acceso guiado", "https://support.apple.com/es-us/guide/iphone/iph7fad0d10/ios")]),
]
