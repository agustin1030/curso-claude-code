# Guion del curso · niveles 1 a 6 y proyecto final

**Borrador 1, de P.** Sigue `PLAN.md`. Falta: la ronda 2 de E, el visto bueno del autor y el ensayo en la app (ver «Por comprobar», al final). El tráiler va aparte, en [`intro.md`](intro.md), y acaba en «Empezamos instalando la app»: el nivel 1 arranca ahí.

**Cómo leerlo.** Cada fila es un plano.
- **Se dice:** lo que lee el autor, tal cual. Los nombres de archivo se leen como salgan naturales («leads punto ce ese uve»).
- **Se ve:** lo que hay en pantalla. `APP` es grabación real de la app de escritorio; `WEB`, una página oficial; `CARPETA`, el explorador de archivos; `CARA`, el autor a pantalla completa; `RÓTULO`, texto sobre fondo oscuro, como en el tráiler. Fuera de `CARA`, el autor va en un círculo abajo a la derecha.
- **Escribe:** el encargo exacto que se teclea. Son los mismos de `PLAN.md`.

**La agencia.** Se dice siempre «mi agencia», sin nombre, hasta que el autor elija uno de los que proponga el kit (encargo E1). Las cifras que se nombran (51 empresas, 4 sin correo, 4 seguimientos) salen de ese kit: si el kit cambia, cambian aquí.

---

## Nivel 1 · Empieza bien

**Enseña:** qué plan hace falta, instalar, la pestaña Code, la carpeta, el modo Manual y el permiso. **Deja:** `leads.csv`. **Dura:** 5:15.

| # | Se dice | Se ve |
|---|---|---|
| N1-01 | Nivel uno. Vamos a instalar la app y a darle a Claude su primer trabajo de verdad: una lista de sesenta empresas, hecha un desastre, que tiene que salir limpia. | `CARA`. Chip «Nivel 1 · Empieza bien». |
| N1-02 | Antes, lo que necesitas. Claude Code no viene en el plan gratis. Hace falta el Pro, que son veinte dólares al mes, o uno superior. | `WEB` · Precios. Plan Pro, «Claude Code» subrayado. |
| N1-03 | Entras en claude punto com, barra, download. Pulsas Descargar y la instalas como cualquier programa. Hay versión para Windows y para Mac. La abres y entras con tu cuenta. | `WEB` · Descargar → el instalador → la app recién abierta. |
| N1-04 | Arriba a la izquierda están las pestañas. La del chat de siempre, y la que nos interesa: Code. Si no ves la palabra, es el icono de los dos picos. | `APP` · clic en la pestaña Code. |
| N1-05 | Y lo primero que pide es una carpeta. Esta es la diferencia con el chat: Claude Code trabaja dentro de una carpeta de tu ordenador. Lo que hay dentro, lo lee. Lo que hace, lo deja ahí. Y fuera de ahí no toca nada sin pedírtelo. | `CARPETA` · Documentos. Se crea la carpeta `agencia` y se mete dentro `leads-sucios.csv`. |
| N1-06 | Yo he creado una que se llama agencia, con un solo archivo dentro: la lista sucia. La tienes en la descripción, para que hagas lo mismo que yo. En la app pulso Elegir carpeta, Abrir una carpeta, la marco, y me pregunta si confío en ella. Es mía, así que sí. | `APP` · Elegir carpeta → Abrir una carpeta → `agencia` → Seleccionar → «¿Confiar en este espacio de trabajo?» → «Confiar en el espacio de trabajo». |
| N1-07 | Un vistazo a la pantalla, que es la misma en todo el curso. A la izquierda, tus conversaciones. En el centro, hablas con Claude. Y a la derecha, lo que va tocando: archivos y cambios. | `APP` · se señalan las tres zonas, una a una. |
| N1-08 | Antes de escribir nada, mira en qué modo está. Pulso el más, junto al cuadro de texto, y Modo de permisos. Si pone Automático, lo cambio a Manual: así, antes de cambiar nada, te pregunta. Empieza siempre por ahí. | `APP` · «+» → Modo de permisos → Manual. Bajo el cuadro queda la etiqueta «Manual». |
| N1-09 | Y le escribo como le escribiría a una persona. | `APP` · **Escribe:** «En esta carpeta hay un archivo, leads-sucios.csv. Límpialo: quita los duplicados y las filas vacías, arregla mayúsculas y correos mal escritos, y separa el nombre del cargo. Guarda el resultado como leads.csv, sin tocar el original, y dime qué has cambiado.» |
| N1-10 | Tres cosas hacen bueno este encargo. Le digo qué archivo. Le digo qué quiero que haga con él. Y le pido que no toque el original: esa es mi copia de seguridad. | El encargo en grande, con las tres partes marcadas una a una. |
| N1-11 | Claude abre el archivo, lo lee, y se para. Quiere guardar el resultado y me pide permiso. Cuidado con el botón grande, Permitir siempre: con ese, en esta conversación ya no vuelve a preguntar. Abro la flecha y elijo Permitir una vez. | `APP` · la tarjeta de permiso → la flecha → «Permitir una vez». |
| N1-12 | A veces lo que pide no es guardar un archivo, sino ejecutar un comando: un texto raro, en inglés. No tienes que entenderlo. Arriba, en gris, pone en claro qué va a hacer. Si es lo que le pediste, Permitir una vez. Y si no lo ves claro, le dices que no y le preguntas. | `APP` · un permiso de comando, con la explicación en gris subrayada. |
| N1-13 | Y me cuenta lo que ha hecho. De sesenta filas quedan cincuenta y una. Ha quitado duplicados y filas vacías, ha arreglado correos y ha separado el nombre del cargo. Y me avisa de cuatro empresas que no tienen correo. No se lo inventa: me lo dice. | `APP` · el resumen de Claude, con las cifras a la vista. |
| N1-14 | No te lo creas porque sí. A la derecha, en Archivos, abro la lista nueva y miro tres filas al azar. Esta estaba en mayúsculas. Esta tenía el cargo pegado al nombre. Bien. Y el original sigue como estaba. | `APP` · panel Archivos → `leads.csv`; después `leads-sucios.csv`. |
| N1-15 | Si algo hubiera salido mal, borro el archivo nuevo y se lo vuelvo a pedir. Por eso nunca le dejes trabajar sobre el único archivo que tienes. | `CARPETA` · los dos archivos, uno al lado del otro. |
| N1-16 | Tu turno. Coge tu lista, la que tengas, aunque sea un Excel de hace tres años. Métela en una carpeta y pídele esto mismo. Para el vídeo y hazlo. | `RÓTULO` · Tu turno 1. |
| N1-17 | Ya tengo la lista limpia. Pero Claude no sabe nada de mi agencia, ni a quién le vendo. Eso es lo siguiente. | La carpeta: se enciende `leads.csv`. |

## Nivel 2 · Que te conozca

**Enseña:** que cada sesión empieza de cero, la ficha del negocio, el panel Instrucciones, una sesión por tarea, el medidor de contexto y el modelo. **Deja:** `agencia.md` y `top-10.csv`. **Dura:** 5:00.

| # | Se dice | Se ve |
|---|---|---|
| N2-01 | Nivel dos. Claude tiene un defecto: cada conversación nueva empieza de cero. No se acuerda de ti. Lo arreglamos con dos cosas: un archivo que cuente quién eres, y unas normas que lea siempre. | `CARA`. Chip «Nivel 2 · Que te conozca». `WEB` · Documentación: «Cada sesión de Claude Code comienza con una ventana de contexto nueva». |
| N2-02 | El archivo no lo escribo yo. Le pido que me entreviste. | `APP` · **Escribe:** «Entrevístame, con una sola pregunta cada vez, hasta que entiendas mi agencia: qué vendo, a quién, a qué precio y cómo hablo. Usa solo lo que yo te diga. Guárdalo en agencia.md.» |
| N2-03 | Una pregunta cada vez, porque si no te suelta veinte de golpe. Y «usa solo lo que yo te diga», para que no rellene con inventos. | El encargo, con esas dos frases marcadas. |
| N2-04 | Me pregunta qué vendo. A quién. Cuánto cobro. Cómo hablo con los clientes. Contesto con mis palabras, sin pensarlo mucho. | `APP` · las preguntas y las respuestas, aceleradas. Las respuestas salen de `kit/agencia.md`. |
| N2-05 | Unas preguntas después, me pide permiso y lo guarda. Es un archivo de texto normal: lo abro, lo leo y corrijo lo que no sea verdad. Este archivo es tuyo, y lo vas a usar en todo lo que hagas con Claude. | `APP` · permiso → Archivos → `agencia.md`. |
| N2-06 | En la ficha, cuatro cosas: qué vendes, a quién sí y a quién no, cuánto cuesta y cómo hablas. Con un par de frases tuyas de ejemplo. | `APP` · `agencia.md`, con esas cuatro partes señaladas. |
| N2-07 | Ahora, las normas. A la derecha, en Instrucciones, escribo tres. Si no lo ves, pulsa el icono de la lista, arriba a la derecha. | `APP` · panel Instrucciones. **Escribe:** «Antes de empezar, lee agencia.md. No inventes datos de un lead: si falta algo, dilo. Escribe en español, de tú y sin anglicismos.» → Guardar. |
| N2-08 | Lo que pongas aquí, Claude lo lee al empezar cada conversación en esta carpeta, sin que se lo pidas. Por eso, pocas y claras: si metes cuarenta, las importantes se pierden. | `WEB` · Documentación, memoria: «instrucciones que escribes para darle a Claude contexto persistente». |
| N2-09 | Que no se te mezclen. La ficha cuenta quién eres, y puede ser larga. Las Instrucciones son órdenes, y son cortas. Y hay una tercera cosa, la memoria: apuntes que va tomando Claude por su cuenta mientras trabajáis. Esa no la escribes tú. | `RÓTULO` · tres columnas: Ficha · Instrucciones · Memoria, con quién la escribe y cuándo se lee. |
| N2-10 | Y la costumbre que más ahorra: una tarea, una conversación. Pulso Nueva sesión. Empieza limpia, pero lee mis normas, y mis normas le mandan leer la ficha. | `APP` · Nueva sesión. |
| N2-11 | Ahora sí. | `APP` · **Escribe:** «Puntúa cada lead de leads.csv del 1 al 5 según nuestro cliente ideal, con el motivo en una línea. Añade las columnas Encaje y Motivo, y guarda los diez mejores en top-10.csv.» |
| N2-12 | Lee la ficha, lee la lista y puntúa las cincuenta y una. Cuando acaba, la lista tiene dos columnas nuevas, y hay un archivo con los diez mejores. | `APP` · trabajando (acelerado) → permiso → resumen. |
| N2-13 | Abro los diez mejores. Lo importante no es el número, es el motivo. Si no estás de acuerdo con uno, se lo discutes y lo corrige. Aquí sigues mandando tú. | `APP` · `top-10.csv`: se recorren tres motivos. |
| N2-14 | Un truco: para señalarle un archivo concreto, escribe una arroba y empieza a teclear su nombre. Así no se equivoca de lista. | `APP` · se teclea «@top» y aparece `top-10.csv` para elegirlo. |
| N2-15 | Dos detalles para gastar menos. Debajo del cuadro de texto hay un medidor: es lo que lleva cargado esta conversación. Cuanto más lleno, más gasta y peor trabaja. Otra razón para abrir una nueva en cada tarea. | `APP` · clic en el medidor de contexto. |
| N2-16 | Y al lado, el modelo. Para limpiar una lista o puntuar leads no necesitas el más potente. Con uno más ligero va más rápido y tu plan dura más. | `APP` · el menú de modelos. |
| N2-17 | Tu turno: que te entreviste a ti. Diez minutos, y no se lo vuelves a explicar nunca. | `RÓTULO` · Tu turno 2. |
| N2-18 | Ya sabe quién soy y a quién escribir. Ahora quiero algo que enseñar en la llamada de venta. | La carpeta: se encienden `agencia.md` y `top-10.csv`. |

## Nivel 3 · Crea cosas reales

**Enseña:** el modo Planificación, aceptar un plan, la vista previa al lado, corregir señalando y con palabras. **Deja:** `calculadora.html`. **Dura:** 4:45.

| # | Se dice | Se ve |
|---|---|---|
| N3-01 | Nivel tres. Hasta ahora Claude ha ordenado cosas que yo ya tenía. Ahora va a construir una que no existe: una calculadora de ahorro, para enseñarla en mis llamadas de venta. Y sin programar. | `CARA`. Chip «Nivel 3 · Crea cosas reales». |
| N3-02 | Para algo así cambio el modo. En el más, Modo de permisos, elijo Planificación. Con este modo, Claude primero me cuenta lo que va a hacer, y no toca nada hasta que yo diga que sí. | `APP` · sesión nueva; «+» → Modo de permisos → Planificación. |
| N3-03 | Y le explico lo que quiero, como se lo explicaría a alguien que me la fuera a hacer. | `APP` · **Escribe:** «Quiero una calculadora de ahorro para enseñar en mis llamadas de venta. El cliente pone cuántas horas a la semana pierde en tareas repetitivas y cuánto le cuesta la hora, y ve el ahorro al año y en cuántos meses recupera lo que cuesta el proyecto. En un solo archivo, calculadora.html, que se abra con doble clic.» |
| N3-04 | Fíjate en lo que no hago: no le digo cómo hacerla. Le digo para qué es, qué pone el cliente y qué tiene que ver. Y que sea un solo archivo, para poder mandarlo por correo. | El encargo, con las tres partes marcadas. |
| N3-05 | Aquí está el plan. Lo leo: los dos campos, las dos cifras, y el precio del proyecto lo saca de mi ficha. Me encaja. | `APP` · el plan, abierto a la derecha. |
| N3-06 | Si algo no me encaja, no acepto: pulso Modificar y se lo digo. Corregir un plan cuesta diez segundos. Rehacer la página, diez minutos. | `APP` · Modificar. **Escribe:** «Que el precio del proyecto también se pueda cambiar en la llamada.» → el plan, corregido. |
| N3-07 | Para aceptar, cuidado otra vez con el botón grande: ese, además, activa el modo automático. Abro la flecha y elijo Aceptar y permitir ediciones. Así escribe el archivo sin preguntarme a cada paso. | `APP` · la flecha → «Aceptar y permitir ediciones». |
| N3-08 | Y construye. Cuando termina, me deja un enlace al archivo. Lo pulso, y se abre aquí al lado, en el navegador de la app. A veces, para enseñártela, te pide permiso para iniciar un servidor. Es solo para verla en tu ordenador: Permitir para esta sesión. | `APP` · el enlace → panel Navegador con la calculadora. Si sale, la tarjeta «¿Permitir que Claude inicie el servidor…?» → «Permitir para esta sesión». |
| N3-09 | La pruebo. Doce horas a la semana. Veintidós euros la hora. Y ahí lo tiene el cliente: lo que ahorra al año, y en cuántos meses recupera lo que me paga. La primera vez, haz tú la cuenta con el móvil. Si cuadra, te fías. | `APP` · se rellenan los dos campos; aparece el resultado. Inserto: la misma cuenta en la calculadora del móvil. |
| N3-10 | Y si no cuadra, se lo dices con el ejemplo: con doce horas y veintidós euros a mí me sale tanto, y tú pones tanto. Lo encuentra y lo arregla. | `APP` · la cuenta, a la vista junto al resultado. |
| N3-11 | Ahora, a corregir. Hay dos maneras. La primera, señalando: en el navegador de la app pulso el icono del puntero, hago clic en la cifra del ahorro, y le digo qué quiero. | `APP` · el icono del puntero, en la barra del panel Navegador → clic en la cifra. **Escribe:** «Esto, más grande y en verde.» |
| N3-12 | La segunda, con palabras. | `APP` · **Escribe:** «Pon el nombre de la agencia arriba y, debajo del resultado, un botón que diga Reservar llamada y abra un correo para mí.» |
| N3-13 | Cada cambio lo veo al momento, aquí al lado. Y si uno no me gusta, se lo digo: vuelve a como estaba. | `APP` · la página cambia dos veces. |
| N3-14 | Y lo mejor: no vive dentro de Claude. Está en mi carpeta. Doble clic, y se abre en el navegador, sin internet. La comparto en la llamada, o se la mando al cliente. | `CARPETA` · doble clic en `calculadora.html` → se abre en el navegador. |
| N3-15 | Tu turno: tu calculadora, tu presupuesto o tu propuesta, en una página. Eso que hoy haces a mano en un Word. | `RÓTULO` · Tu turno 3. |
| N3-16 | Tengo a quién escribir y qué enseñar. Me falta escribirles. Y eso no lo quiero explicar cada vez. | La carpeta: se enciende `calculadora.html`. |

## Nivel 4 · Enséñale tu método

**Enseña:** qué es una skill, crearla hablando, usarla con la barra, mejorarla. **Deja:** la skill `primer-contacto` y la carpeta `contactos/`. **Dura:** 3:45.

| # | Se dice | Se ve |
|---|---|---|
| N4-01 | Nivel cuatro. Hay trabajos que haces siempre igual. El primer mensaje a un cliente nuevo, por ejemplo. Se lo puedes explicar a Claude cada vez, o se lo enseñas una vez y lo guarda. Eso es una skill. | `CARA`. Chip «Nivel 4 · Enséñale tu método». `WEB` · Documentación, skills: «Cree un skill cuando siga pegando las mismas instrucciones». |
| N4-02 | Primero lo hago una vez, a mano, hasta que salga como yo quiero. En la carpeta tengo una nota por empresa, con lo que dice su web. | `APP` · sesión nueva. **Escribe:** «Escribe el primer mensaje para el primer lead de top-10.csv. Usa su nota de la carpeta notas-web. Menos de 90 palabras y una sola pregunta al final.» |
| N4-03 | No está mal. Pero es largo, y saluda como saluda todo el mundo. | `APP` · el primer mensaje. |
| N4-04 | Se lo digo. | `APP` · **Escribe:** «Más corto, y quita el saludo de relleno.» |
| N4-05 | Este sí lo firmaría. Y ahora lo importante: que no tenga que repetirle estas correcciones nunca más. | `APP` · el segundo mensaje. **Escribe:** «Guarda esto como una skill de esta carpeta que se llame primer-contacto. Le doy el nombre de un lead y me devuelve su ficha en cinco líneas, el ángulo y el mensaje, siempre con este formato y estas reglas. Que deje cada resultado en la carpeta contactos.» |
| N4-06 | Me pide permiso un par de veces, porque escribe en una carpeta especial. Permitir una vez. Y lo que ha creado es esto: un archivo de texto con los pasos, mis reglas y el ejemplo que acabamos de hacer. Nada de código. Lo puedes leer y cambiar. | `APP` · permisos → Archivos → `.claude/skills/primer-contacto/SKILL.md`, abierto. |
| N4-07 | Para usarla abro una sesión nueva, escribo una barra, y ahí está, en la lista de skills. La elijo y pongo el nombre del segundo lead. | `APP` · «/» → se abre la lista, con el apartado Skills → `primer-contacto` → el nombre → Intro. |
| N4-08 | La ficha en cinco líneas, el ángulo, y el mensaje. Corto, sin relleno y con una pregunta al final. Igual que el primero, y sin explicarle nada. | `APP` · el resultado. `contactos/` ya tiene dos archivos. |
| N4-09 | Dos cosas más. Una: si le pides algo parecido sin la barra, la usa él solo, porque sabe para qué sirve cada skill. Y dos: cuando le corrijas algo, dile «apúntalo en la skill». Cada semana sale mejor. | `WEB` · Documentación: «Claude lo añade a su kit de herramientas». Después, la skill con una línea nueva. |
| N4-10 | Ideas para una agencia: responder a quien pregunta el precio, preparar una propuesta con tus tarifas, resumir una llamada en cinco puntos, y el informe de la semana. | `RÓTULO` · las cuatro ideas, una debajo de otra. |
| N4-11 | Y no todas las tienes que escribir tú. Hay skills ya hechas, en paquetes que se llaman plugins. Están en el más, junto al cuadro de texto. Instala pocas, y lee antes qué hace cada una: las ha escrito otra persona. | `WEB` · el catálogo oficial, «Plugins populares». |
| N4-12 | Tu turno: eso que explicas siempre igual. Un presupuesto, una respuesta, un informe. Hazlo una vez bien, y guárdalo. | `RÓTULO` · Tu turno 4. |
| N4-13 | Y con la skill hecha, ya no hace falta que esté yo delante. | La carpeta: se enciende `contactos/`. |

## Nivel 5 · Que trabaje por ti

**Enseña:** subagentes y tareas programadas, con sus dos avisos. **Deja:** `seguimientos/` y una tarea semanal. **Dura:** 4:15.

| # | Se dice | Se ve |
|---|---|---|
| N5-01 | Nivel cinco. Hasta aquí, Claude ha trabajado mientras yo miraba. Ahora, dos cosas para que trabaje sin mí: varios Claudes a la vez, y un encargo que se repite solo cada lunes. | `CARA`. Chip «Nivel 5 · Que trabaje por ti». |
| N5-02 | Lo primero se llama subagentes. Me quedan tres leads por preparar. En vez de ir uno por uno, se lo pido así. | `APP` · sesión nueva; «+» → Modo de permisos → Aceptar ediciones. **Escribe:** «Pon un subagente con cada uno de los tres siguientes leads de top-10.csv. Que cada uno use primer-contacto y guarde su resultado en la carpeta contactos.» |
| N5-03 | Claude reparte el trabajo: un ayudante por lead, los tres a la vez. Cada uno lee su nota, sigue la skill y guarda su archivo. Y al principal solo le llega el resumen. | `APP` · los tres subagentes trabajando; `contactos/` pasa de dos archivos a cinco. |
| N5-04 | Si pulso en uno, veo lo que está haciendo ese ayudante, sin que se mezcle con mi conversación. | `APP` · clic en un subagente: su trabajo, aparte. |
| N5-05 | Sirven para trabajos que se pueden partir en trozos que no dependen unos de otros. Y un aviso: tres ayudantes gastan como tres. Para una sola cosa, no los uses. | `WEB` · Documentación, subagentes: «devuelve solo el resumen». |
| N5-06 | Lo segundo: dejarlo programado. A la izquierda, Programadas, que a veces está dentro de Más. Y Nueva tarea. | `APP` · Programadas → Nueva tarea. |
| N5-07 | Le pongo nombre: Seguimiento del lunes. Y en Instrucciones, el encargo, escrito como si se lo dejara a alguien que no ha visto nada de esto. Porque cada lunes empieza de cero. | `APP` · el formulario. **Escribe:** «Mira en leads.csv quién lleva más de siete días sin contestar desde el último contacto. Escribe un mensaje de seguimiento para cada uno en la carpeta seguimientos y déjame un resumen. No envíes nada.» |
| N5-08 | Elijo la carpeta, agencia. En permisos, Aceptar ediciones, para que pueda guardar los archivos sin que yo esté. Y en Programación: Semanal, los lunes, a las nueve. Crear. | `APP` · carpeta → permisos → Semanal, lunes, 9:00 → Crear. |
| N5-09 | No espero al lunes. Pulso Ejecutar ahora y miro qué hace. Si pide algún permiso, esta vez sí: Permitir siempre. El lunes no voy a estar delante. | `APP` · Ejecutar ahora → el historial → la sesión de esa ejecución. |
| N5-10 | Y aquí está. Cuatro empresas llevan más de una semana sin contestar. Un mensaje para cada una, y un resumen. Y fíjate en lo que no ha hecho: no ha enviado nada. Lo deja listo, y decido yo. | `APP` · `seguimientos/`: cuatro mensajes y el resumen. |
| N5-11 | Para cambiarla, el lápiz. Y en el historial tienes cada ejecución: si un lunes falla, entras y ves por qué. | `APP` · el lápiz → el historial de la tarea. |
| N5-12 | Dos cosas que tienes que saber. La tarea corre en tu ordenador: si a las nueve está apagado, o la app cerrada, no se hace. Al abrirla, hace una sola puesta al día. En Ajustes puedes pedirle que no deje dormirse al ordenador, pero si cierras la tapa del portátil, se duerme igual. Y antes de programar nada, hazlo a mano dos o tres veces. Si no, vas a tener el mismo fallo todos los lunes. | `WEB` · Documentación, tareas programadas: «solo se activa mientras la aplicación está abierta». |
| N5-13 | Tu turno: una sola tarea. La que hoy haces a mano cada semana. | `RÓTULO` · Tu turno 5. |
| N5-14 | Todo esto ha pasado dentro de una carpeta. Falta sacarlo fuera: a tu correo. | La carpeta: se enciende `seguimientos/`. |

## Nivel 6 · Conecta tus apps

**Enseña:** dónde están los conectores, conectar uno y decidir qué puede hacer. **Deja:** un borrador en Gmail. **Dura:** 2:15. **Este nivel lo graba el autor en su ordenador** (ver «Por comprobar», punto 7).

| # | Se dice | Se ve |
|---|---|---|
| N6-01 | Nivel seis. El más corto, y el que más respeto da. Un conector le da a Claude acceso a tus herramientas de verdad: tu correo, tu calendario, tu CRM. | `CARA`. Chip «Nivel 6 · Conecta tus apps». `WEB` · el catálogo de conectores. |
| N6-02 | Los hay para casi todo: Gmail, Google Calendar, Drive, Slack, Notion, HubSpot. Mi consejo: conecta solo lo que vayas a usar esta semana. | `WEB` · el catálogo, pasando por esos seis. |
| N6-03 | Junto al cuadro de texto pulso el más, entro en Conectores, busco Gmail y pulso Conectar. Se abre Google, entro con mi cuenta y acepto. | `APP` · «+» → Conectores → Gmail → Conectar → la ventana de Google. |
| N6-04 | Antes de usarlo, mira esto. Cada conector trae la lista de lo que puede hacer, y en cada cosa decides tú: sin preguntar, preguntando, o nunca. Yo lo dejo así. Leer, sin preguntar. Crear borradores, preguntando. Y enviar, nunca. | `APP` · los permisos del conector, uno a uno. |
| N6-05 | Y se lo pido. | `APP` · **Escribe:** «Crea un borrador en Gmail con el mensaje de contactos para el primer lead. No lo envíes.» |
| N6-06 | Me pide permiso para crear el borrador. Sí. Abro Gmail, y ahí está, en Borradores, con su asunto y su mensaje. Lo leo, cambio una palabra, y lo envío yo. | `APP` · el permiso → Gmail, carpeta Borradores, con el mensaje (a una dirección inventada). |
| N6-07 | ¿Por qué tanto cuidado? Porque aquí un error ya no se queda en tu carpeta: sale con tu nombre. | `APP` · Gmail, el borrador abierto. |
| N6-08 | Esa es la regla con los conectores: Claude prepara, tú envías. Empieza siempre por borradores. | `RÓTULO` · «Claude prepara. Tú envías.» |
| N6-09 | Tu turno: conecta una sola herramienta, la que más usas, y pídele un borrador. | `RÓTULO` · Tu turno 6. |
| N6-10 | Ya está todo. Solo falta verlo junto. | La escalera: seis peldaños encendidos; falta el último. |

## ★ Proyecto final · El panel de captación

**Junta:** la lista, los diez mejores, los mensajes, los seguimientos y la tarea. **Deja:** `panel.html`. **Dura:** 2:45.

| # | Se dice | Se ve |
|---|---|---|
| F-01 | Proyecto final. Tengo la lista, los diez mejores, los mensajes y los seguimientos, repartidos en archivos. Quiero abrir una sola pantalla el lunes y saber qué me toca. | `CARA`. Chip «★ Proyecto final». |
| F-02 | Sesión nueva, modo Planificación, y se lo pido. | `APP` · **Escribe:** «Hazme panel.html con los datos de leads.csv: cuántos leads hay en cada estado, los diez mejores con su encaje, y los seguimientos de esta semana con su mensaje listo para copiar. En un solo archivo.» |
| F-03 | Leo el plan, acepto y permito ediciones, como antes. Y lo abre aquí al lado. | `APP` · el plan → la flecha → «Aceptar y permitir ediciones» → panel Navegador. |
| F-04 | Arriba, cuántos leads tengo en cada estado. En medio, los diez mejores, con su puntuación y su motivo. Y abajo, los seguimientos de esta semana: pulso Copiar, y tengo el mensaje listo para pegar. | `APP` · recorrido por el panel, de arriba abajo; clic en Copiar. |
| F-05 | Le pido un cambio, y lo veo cambiar aquí al lado. | `APP` · **Escribe:** «Pon arriba del todo una caja con lo que me toca hacer hoy.» → el panel, con la caja nueva. |
| F-06 | ¿Por qué un archivo y no una aplicación? Porque no hay nada que instalar ni que pagar. Se abre con doble clic, y es tuyo. | `CARPETA` · doble clic en `panel.html` → el navegador. |
| F-07 | Una cosa que tienes que saber: el panel lleva los datos dentro, como una foto. No se pone al día solo. Así que vuelvo a la tarea del lunes, pulso el lápiz, y añado una línea al final. | `APP` · Programadas → la tarea → el lápiz. **Escribe:** «Cuando termines, actualiza panel.html con los datos de hoy.» |
| F-08 | Guardar, y Ejecutar ahora. A partir de aquí, cada lunes a las nueve tengo los seguimientos escritos y el panel al día. | `APP` · Guardar → Ejecutar ahora → el panel, con la fecha nueva. |
| F-09 | Mira la carpeta. Hace media hora había un archivo: una lista sucia. Ahora hay una lista limpia, la ficha de mi agencia, los diez mejores, una calculadora, una skill, los mensajes, los seguimientos, un panel, y una tarea que corre sola. Y todo eso lo has pedido con frases normales. | `CARPETA` · antes y después, lado a lado. Los archivos se encienden según se nombran. |

## Cierre

**Dura:** 0:30.

| # | Se dice | Se ve |
|---|---|---|
| C-01 | Seis cosas: una carpeta, unas normas, el modo Planificación, las skills, las tareas programadas y los conectores. Con eso tienes para meses. | La escalera completa, encendida. |
| C-02 | Me he dejado fuera, a propósito, la terminal y todo lo que es para programadores. Para esto no te hace falta. | `RÓTULO` pequeño · «Fuera de este curso: la terminal, los hooks y los servidores MCP a mano». |
| C-03 | Hoy haz solo el nivel uno, con tu lista. Mañana, el dos. Y si quieres que grabe el siguiente con un caso tuyo, cuéntamelo en los comentarios. | `CARA`. Al lado, el siguiente vídeo. |

---

## Tarjetas «Tu turno»

Lo que sale en pantalla al final de cada nivel: el mismo encargo, con huecos.

1. «En esta carpeta hay un archivo, **[tu lista]**. Límpialo: quita duplicados y filas vacías, y arregla **[lo que esté mal]**. Guarda el resultado con otro nombre, sin tocar el original, y dime qué has cambiado.»
2. «Entrevístame, con una sola pregunta cada vez, hasta que entiendas **[mi negocio]**: qué vendo, a quién, a qué precio y cómo hablo. Usa solo lo que yo te diga. Guárdalo en **[negocio]**.md.»
3. «Quiero **[una calculadora / un presupuesto / una propuesta]** para **[cuándo la enseñas]**. El cliente pone **[sus datos]** y ve **[el resultado]**. En un solo archivo que se abra con doble clic.»
4. «Guarda esto como una skill de esta carpeta que se llame **[nombre]**. Le doy **[qué]** y me devuelve **[qué]**, siempre con este formato y estas reglas.»
5. «**[Cada cuánto]**, mira **[dónde]** y prepárame **[qué]** en la carpeta **[cuál]**. Déjame un resumen. No envíes nada.»
6. «Crea un borrador en **[tu correo]** con **[qué mensaje]**. No lo envíes.»

## Por comprobar en el ensayo

Nada se da por bueno hasta verlo en la app. Lo marcado **visto** se comprobó en la app en español (24 y 26-12-2026); el resto sale de la documentación oficial o está por ver.

1. **Carpeta y confianza.** «Elegir carpeta» → «Abrir una carpeta» → «¿Confiar en este espacio de trabajo?» → «Confiar en el espacio de trabajo»: **visto**.
2. **Las pestañas.** En el ordenador de grabación de P son dos iconos (chat y Code, este con dos picos). Con una cuenta normal pueden ser tres y llevar texto. La frase vale para los dos casos; falta verlo en la app del autor.
3. **El modo de permisos.** Está en el «+», junto al cuadro de texto: «Modo de permisos», con Automático (marcado como recomendado), Manual, Aceptar ediciones y Planificación: **visto**. **Ojo: en una carpeta nueva el modo que venía puesto era Automático**, no Manual. Por eso el nivel 1 enseña a cambiarlo antes del primer encargo.
4. **Permisos.** «Permitir siempre» en el botón grande y «Permitir una vez» en la flecha: **visto**. En el plan, «Aceptar y usar el modo automático» en el grande y «Aceptar y permitir ediciones» en la flecha: **visto**.
5. **La arroba (N2-14).** Al teclear «@» salen los archivos de la carpeta, y al seguir escribiendo se filtran: **visto**.
6. **La barra (N4-07).** Al teclear «/» se abre una lista con el apartado «Skills»: **visto**. Falta ver que la skill nueva sale ahí sin abrir otra sesión.
7. **Instrucciones y Memoria (N2-07 a N2-09).** Están en el panel de detalles de la sesión, que se abre con el icono de la lista, arriba a la derecha: **visto**.
8. **Panel lateral.** En una sesión nueva ofrece Cambios, Archivos y Terminal; con la sesión empezada, también Navegador y Chat lateral: **visto**.
9. **Señalar un elemento (N3-11).** En la barra del panel Navegador hay un icono de puntero: **visto**, pero apagado, porque no había página cargada. Falta usarlo con la calculadora abierta y ver cómo queda en el cuadro de texto. Si no convence, la fila se queda solo con palabras.
10. **El servidor de la vista previa (N3-08).** Al abrir el Navegador en una carpeta con una página, la app puede preguntar «¿Permitir que Claude inicie el servidor…?», con «Denegar» y «Permitir para esta sesión»: **visto**. Falta saber si con la calculadora sale siempre, o si basta con el enlace.
11. **«Vuelve a como estaba» (N3-13).** Hay que ver que deshace bien un cambio. Si falla, se sustituye por pedirle una copia antes de cada cambio grande.
12. **La skill (N4).** Dónde la crea y cuántos permisos pide. Con «de esta carpeta» debería ir a `.claude/skills/` dentro de `agencia`.
13. **Subagentes (N5-03 y N5-04).** Si cada subagente puede usar la skill o hay que pasarle las reglas, y cómo se ven en pantalla los tres a la vez.
14. **Tarea programada (N5-06 a N5-09).** «Programadas» en la barra de la izquierda (o dentro de «Más»), el formulario (Nombre, Instrucciones, carpeta, permisos, Programación, Crear), el lápiz y «Ejecutar ahora»: **visto**. Lo de la puesta al día al abrir la app y lo de no dejar dormirse al ordenador salen de la documentación.
15. **Nivel 6, entero.** En el ordenador de grabación de P no hay conectores ni catálogo de plugins (la app va en un modo que no los trae). Lo graba el autor en el suyo: unos 40 segundos, con un borrador a una dirección inventada. Los nombres de los botones y de los tres permisos hay que copiarlos de su pantalla. Los plugins del nivel 4 se enseñan con la página oficial.
16. **El panel (F-03 a F-08).** Que funcione con doble clic y sin internet, y que el botón Copiar copie.
17. **Las cifras.** 51 empresas, 4 sin correo y 4 seguimientos dependen del kit (E1). Se ajustan a lo que salga de verdad en la grabación.
18. **Medidor y modelos (N2-15 y N2-16).** El medidor está bajo el cuadro de texto, a la derecha, junto al modelo: **visto**. Falta ver qué modelos le salen a alguien con el plan Pro; se enseña el menú sin recomendar uno por su nombre.

## Palabras y tiempos

Se calcula con `python3 guion/cuenta.py`. Cuenta lo que se dice y lo que se teclea (los encargos se leen en voz alta mientras se escriben), a 140 palabras por minuto, y añade un margen para los ratos en que la app trabaja sin voz encima.
