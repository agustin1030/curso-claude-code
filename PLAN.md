# Plan del curso · Claude Code desde cero

**Promesa.** En media hora sabes usar las funciones de Claude Code en la app de escritorio, sin terminal y sin programar. Y te llevas montado un sistema pequeño de captación de clientes.

**Para quién.** Gente que vende a empresas (agencias, consultores, freelancers) y que usa la IA solo para chatear.

**El caso, de principio a fin.** Una agencia de IA pequeña que necesita clientes. Todo ocurre en una carpeta, `agencia/`, que empieza con un archivo y acaba con un sistema entero. Empresas, personas y cifras son inventadas, y se dice en pantalla.

## Las reglas del curso

1. **Una función por nivel.** Se enseña con clics reales en la app y se dice cada clic.
2. **Un mini proyecto por nivel.** Pequeño: un encargo principal y, como mucho, dos correcciones. Cualquiera con el plan Pro lo repite en cinco minutos sin quedarse sin uso.
3. **Cada nivel deja un archivo nuevo en la carpeta.** Al final se ve la carpeta llena: esa es la transformación.
4. **Cada nivel acaba con «tu turno»:** la misma frase, con huecos, para el negocio de quien mira.
5. **Nada que no se pueda usar mañana.** Si un ejemplo es vistoso pero no sirve para vender, fuera.

## Estructura y tiempos

| | Bloque | Función de Claude Code | Mini proyecto | Archivo que deja | Min |
|---|---|---|---|---|---|
| 0 | **Tráiler** | Claude Code en dos minutos | — | — | 2:00 |
| 1 | **Empieza bien** | Instalar, pestaña Code, carpeta, permisos | Limpiar la lista de leads | `leads.csv` | 5:15 |
| 2 | **Que te conozca** | Instrucciones, contexto, sesiones, modelo | ¿A quién escribo primero? | `agencia.md`, `top-10.csv` | 5:00 |
| 3 | **Crea cosas reales** | Planificación, vista previa, señalar y deshacer | La calculadora de ahorro | `calculadora.html` | 4:45 |
| 4 | **Enséñale tu método** | Skills | La skill `/primer-contacto` | la skill y `contactos/` | 3:45 |
| 5 | **Que trabaje por ti** | Subagentes y tareas programadas | El seguimiento del lunes | `seguimientos/` y una tarea | 4:15 |
| 6 | **Conecta tus apps** | Conectores (Gmail, calendario, CRM) | Borradores en tu Gmail | un borrador | 2:15 |
| ★ | **Proyecto final** | Todo junto | El panel de captación | `panel.html` | 2:45 |
| | Cierre | | | | 0:30 |
| | | | | **Total** | **30:30** |

## Nivel por nivel

### 0 · Tráiler: Claude Code en dos minutos
Como el ejemplo del autor: rápido, con capturas reales de webs oficiales y la frase subrayada, memes y la escalera de niveles. Acaba en «esto era solo el tráiler». Guion en [`guion/intro.md`](guion/intro.md).

_Los tiempos se ajustaron al escribir el guion (`guion/curso.md`): los dos primeros niveles llevan más pasos, porque es donde se pierde quien empieza._

### 1 · Empieza bien
**Se enseña:** qué plan hace falta, descargar la app, la pestaña Code, elegir una carpeta, confiar en ella, escribir el primer encargo, el permiso (qué significa cada botón), ver lo que ha cambiado y deshacer.

**Mini proyecto: limpiar la lista de leads.** En la carpeta hay `leads-sucios.csv`: 60 empresas sacadas de LinkedIn, una feria y un formulario, con duplicados, correos mal escritos y columnas mezcladas.

> En esta carpeta hay un archivo, leads-sucios.csv. Límpialo: quita los duplicados y las filas vacías, arregla mayúsculas y correos mal escritos, y separa el nombre del cargo. Guarda el resultado como leads.csv, sin tocar el original, y dime qué has cambiado.

**Lo que se ve:** Claude lee el archivo, pide permiso para escribir, deja `leads.csv` y cuenta qué quitó. Se abre el archivo y se comprueba.

**Tu turno:** tu propia lista, la que tengas, aunque sea un Excel desordenado.

### 2 · Que te conozca
**Se enseña:** que cada sesión empieza sin acordarse de nada; el panel Instrucciones (tus normas, que lee siempre); dejarle archivos de contexto; abrir una sesión nueva por tarea; el medidor de contexto y qué modelo elegir para gastar menos.

**Mini proyecto: ¿a quién escribo primero?** Primero, la ficha de la agencia: `agencia.md` (qué vendemos, a quién, precios y tono). Sale de una entrevista:

> Entrevístame, con una sola pregunta cada vez, hasta que entiendas mi agencia: qué vendo, a quién, a qué precio y cómo hablo. Usa solo lo que yo te diga. Guárdalo en agencia.md.

En Instrucciones, tres normas:

> Antes de empezar, lee agencia.md. No inventes datos de un lead: si falta algo, dilo. Escribe en español, de tú y sin anglicismos.

Y el encargo:

> Puntúa cada lead de leads.csv del 1 al 5 según nuestro cliente ideal, con el motivo en una línea. Añade las columnas Encaje y Motivo, y guarda los diez mejores en top-10.csv.

**Tu turno:** que te entreviste a ti.

### 3 · Crea cosas reales
**Se enseña:** el modo Planificación (te cuenta qué va a hacer antes de hacerlo), la vista previa al lado mientras construye, señalar con el lápiz lo que está mal y volver atrás.

**Mini proyecto: la calculadora de ahorro.** Una página para enseñar en la llamada de venta.

> Quiero una calculadora de ahorro para enseñar en mis llamadas de venta. El cliente pone cuántas horas a la semana pierde en tareas repetitivas y cuánto le cuesta la hora, y ve el ahorro al año y en cuántos meses recupera lo que cuesta el proyecto. En un solo archivo, calculadora.html, que se abra con doble clic.

Dos correcciones: una señalando con el lápiz («esto, más grande») y otra escrita («pon el nombre de la agencia arriba y un botón Reservar llamada»).

**Tu turno:** tu calculadora, tu presupuesto o tu propuesta en una página.

### 4 · Enséñale tu método
**Se enseña:** qué es una skill (un procedimiento guardado), cómo se crea hablando y cómo se usa con la barra inclinada.

**Mini proyecto: la skill `/primer-contacto`.** Primero se hace una vez a mano, para el mejor lead:

> Escribe el primer mensaje para el primer lead de top-10.csv. Usa su nota de la carpeta notas-web. Menos de 90 palabras y una sola pregunta al final.

Se corrige una vez («más corto, y quita el saludo de relleno») y se guarda:

> Guarda esto como una skill que se llame primer-contacto. Le doy el nombre de un lead y me devuelve su ficha en cinco líneas, el ángulo y el mensaje, siempre con este formato y estas reglas.

Se prueba con otro lead: `/primer-contacto` y el nombre.

**Tu turno:** eso que explicas siempre igual, guardado una vez.

### 5 · Que trabaje por ti
**Se enseña:** los subagentes (varios Claudes a la vez, cada uno con un encargo) y las tareas programadas (Programadas, Nueva tarea, con su carpeta, su permiso y su horario; Ejecutar ahora para probar). Se avisa: una tarea local solo corre con la app abierta y el ordenador despierto, y varios subagentes gastan más.

**Mini proyecto: el seguimiento del lunes.**

> Pon un subagente con cada uno de los tres siguientes leads de top-10.csv. Que cada uno use primer-contacto y guarde su resultado en la carpeta contactos.

Y la tarea, creada a mano en el formulario:

> Mira en leads.csv quién lleva más de siete días sin contestar desde el último contacto. Escribe un mensaje de seguimiento para cada uno en la carpeta seguimientos y déjame un resumen. No envíes nada.

Semanal, lunes a las nueve.

**Tu turno:** una sola tarea, la que hoy haces a mano cada semana.

### 6 · Conecta tus apps
**Se enseña:** dónde están los conectores, cómo se conecta Gmail o el calendario y cómo dejar cada herramienta en «solo leer» o «pedir permiso».

**Mini proyecto: borradores en tu Gmail.**

> Crea un borrador en Gmail con el mensaje de contactos para el primer lead. No lo envíes.

**Pendiente:** este nivel necesita una cuenta real conectada. Hay que decidir con el autor cómo se graba (ver `ESTADO.md`).

### ★ Proyecto final: el panel de captación
Todo lo anterior, junto, en una pantalla que se abre con doble clic.

> Hazme panel.html con los datos de leads.csv: cuántos leads hay en cada estado, los diez mejores con su encaje, y los seguimientos de esta semana con su mensaje listo para copiar. En un solo archivo.

Y una línea más en la tarea del lunes: que actualice el panel. Se cierra con la carpeta del principio (un archivo) al lado de la del final (lista limpia, ficha, top 10, calculadora, skill, contactos, seguimientos, panel y una tarea que corre sola).

## Qué queda fuera, a propósito
La terminal, hooks, servidores MCP a mano, worktrees, SSH, plugins de desarrollo y todo lo que solo le sirve a quien programa. Se nombra en diez segundos al final, con dónde seguir.

## Dudas abiertas
- **Nivel 6:** cómo se graba con una cuenta real conectada.
- **Panel:** un archivo suelto no puede leer otro archivo del disco al abrirse con doble clic; por eso el panel lleva los datos dentro y se actualiza pidiéndoselo a Claude o desde la tarea del lunes. Hay que decirlo en pantalla.
- **Nombre de la agencia ficticia** y su especialidad: lo propone E en el kit (encargo E1) y lo elige el autor.
