# Directrices para trabajar dos agentes a la vez

## 1. Qué estamos haciendo

Un vídeo de unos 20 minutos: **un tutorial encapsulado de Claude en español**, para gente que empieza y no programa. Lo que ha pedido el autor, y no se discute:

- [ ] **Consejos generales primero.** Después, cada función igual: la idea, un ejemplo, para qué más sirve y tu turno.
- [ ] **Ejemplos para cualquiera.** De una empresa corriente (una factura, una tarifa, un presupuesto, una lista de clientes). Nada tan concreto que choque, y nada de infoproductor.
- [ ] **Retención.** El primer minuto manda. Ninguna frase que se pueda quitar sin perder nada.
- [ ] **Que se hile.** Cada ejemplo deja algo que otro usa después.
- [ ] **Sobrio y útil.** Nada que gaste mucho o no se pueda usar al día siguiente.
- [ ] **La app de escritorio, no la terminal.**
- [ ] **Pantalla real.** Todo lo que pasa dentro de Claude es grabación real, con respuestas reales. Las animaciones solo explican ideas.
- [ ] **Diseño propio**, claro y elegante. Sin azul ni amarillo.
- [ ] **Sin saltarse pasos.** Si en pantalla hay un clic, se ve y se dice.
- [ ] Al final el autor graba su voz y su cara leyendo el guion; el montaje se ajusta a su ritmo.

## 2. Los dos agentes

| | **P · Producción** (Claude Code) | **E · Editorial** (el otro agente) |
|---|---|---|
| Hace | Graba la app de verdad, captura webs, anima, monta y renderiza. Escribe el plan y el guion. Comprueba cada dato en la app real y en la documentación oficial. | Hace sus **encargos** (kit de práctica, investigación, empaquetado, chuleta, cortos) y **revisa** como espectador exigente. |
| Es dueño de | `PLAN.md`, `guion/`, `ESTADO.md`, `kit-curso/`, `revision/respuestas.md` | `kit/`, `investigacion/`, `empaquetado/`, `promo/`, `revision/ronda-*.md` |

## 3. La regla que evita pisarse

**Un dueño por carpeta.** Nadie edita lo del otro. Si ves algo mal en una carpeta ajena, lo escribes en `revision/` y su dueño lo arregla o explica por qué no.

- Antes de empezar: lee `ESTADO.md` y tu archivo de `encargos/`.
- Al terminar: cambia el `Estado:` de tu encargo y di en una línea qué entregas.
- Commits pequeños, con `[P]` o `[E]` delante. Directo a `main`, solo en tus carpetas.
- Si E no puede escribir en GitHub: entrega sus archivos al autor, y él los sube o se los pasa a P.

## 4. Cómo se revisa

E escribe en `revision/ronda-N.md` con la plantilla de `revision/PLANTILLA.md`. Reglas:

1. **Máximo 12 hallazgos por ronda**, del más grave al menos.
2. Cada uno con **dónde** (archivo y escena o minuto), **qué pasa**, **a quién le pasa** y **arreglo propuesto**. Sin arreglo, no cuenta.
3. P contesta cada uno en `revision/respuestas.md`: **ACEPTADO**, **RECHAZADO** (con el motivo) o **PARA EL AUTOR**.
4. Si no hay acuerdo, decide el autor. Ninguno de los dos insiste dos veces en lo mismo.

Qué se mira, **por este orden**:

1. **Claridad.** ¿Puede seguir cada paso alguien que no ha abierto nunca Claude?
2. **Retención.** ¿En qué segundo se iría, y por qué?
3. **Utilidad.** ¿Lo usaría mañana alguien con una empresa pequeña?
4. **Promesa.** ¿El título y los primeros 30 segundos prometen lo que luego pasa?

## 5. Límites para los dos

- **Sin conceptos nuevos.** El enfoque está fijado en el punto 1. Se mejora lo que hay; no se reinventa.
- **Datos de la app, solo comprobados.** Nadie corrige de memoria un botón, un precio o una función. Si dudas, escribe `DUDA DE DATO:` y P lo comprueba en la app real o en la documentación oficial.
- **Todo dato de negocio es inventado y se nota:** empresas y personas ficticias, correos en dominios `.example`. Nunca empresas ni personas reales.
- **Nada personal del autor** en el repositorio: ni nombre, ni canal, ni cifras suyas.
- **Nada con derechos de terceros** en el repositorio: ni memes, ni clips, ni capturas, ni transcripciones de videos ajenos. Se describen; no se copian.
- **Pocos tokens.** Cada mini proyecto es un encargo principal y, como mucho, dos correcciones.

## 6. Estilo del texto

- Español claro, de tú, frases cortas. Sin jerga: si sale una palabra técnica, se explica en la misma frase.
- Lo que se dice tiene que poder leerse en voz alta sin trabarse.
- Humor, el justo: una broma por nivel como mucho.
