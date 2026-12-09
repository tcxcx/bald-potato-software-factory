---
name: rick-rubin-cut-es
description: Protocolo de edición reductiva implacable para arquitectura, producto y código ("Empieza con 10, recorta a 5, recorta hasta 3, y sé despiadado con lo que vuelva a ganarse su lugar"), inspirado en la filosofía de producción reductiva de Rick Rubin y la disciplina "Less Software" de DHH. Úsala cuando te pidan "aplica rick rubin cut", "corte implacable", "menos software", "simplifica esto", "elimina bloat", "colapsa sistemas duplicados", "quita grasa a esta arquitectura", "qué podemos borrar", o antes de agregar una feature grande a una superficie que ya creció demasiado. Sugiérela proactivamente cada vez que un PR agregue un registro paralelo, tarjetas de UI por herramienta, wrappers redundantes o capas especulativas de compatibilidad.
metadata:
  author: tcxcx
  version: "1.0.0"
  language: es
  argument-hint: <ruta-o-PR-o-feature-o-superficie-de-producto>
---

# Protocolo del Corte Rick Rubin (Rick Rubin Cut)

> "Start with 10. Cut down to 5. Cut all the way down to 3. Then be ruthless about what ever earns its way back."
> *"Empieza con 10. Recorta a 5. Recorta hasta 3. Y luego sé despiadado con lo que alguna vez vuelva a ganarse su lugar."*
> — Edición reductiva, de la filosofía de estudio de Rick Rubin al "Less Software" de DHH

Un protocolo de ingeniería y producto reductivo para la era de la IA. Ejecútalo **antes** de agregar una nueva funcionalidad a una superficie sobrecargada, **durante** un refactor de arquitectura, o **después** de que meses de desarrollo acelerado con IA convirtieran un producto enfocado en una masa amorfa.

La mayoría de las skills de ingeniería te ayudan a agregar cosas con seguridad. Esta skill existe para **borrar** cosas con seguridad: capas muertas, registros paralelos, tarjetas de UI hechas a mano para cada herramienta, abstracciones especulativas, feature flags a medio cablear y adaptadores de compatibilidad que ya nadie invoca.

## El origen: el botón de mute de Rubin + "Less Software" de DHH

En el estudio de grabación, el productor Rick Rubin es famoso por entrar a una mezcla densa de 48 pistas e ir directo a los botones de silencio (*mute*). Despoja el arreglo hasta que silenciar un instrumento más rompa la canción. Todo lo que permaneció silenciado sin romper la canción era ruido disfrazado de oficio. Solo los elementos indispensables vuelven a ganarse su lugar en la mezcla.

En software, David Heinemeier Hansson (DHH) construyó la primera versión de Basecamp en 380 horas trabajando 10 horas por semana, y lanzó 37signals con un lema de dos palabras: **"Less software" (Menos software).** Menos funciones. Menos que aprender. Menos que enseñar. Menos que se rompa. Cada hora que pasas manteniendo diez superficies a medio terminar es una hora robada a hacer inolvidables los tres flujos esenciales.

Junta ambas ideas y obtienes la disciplina central para construir gran software cuando escribir código es barato:

> **Empieza con 10. Recorta a 5. Recorta hasta 3. Haz que esos 3 sean extraordinarios. Jamás dejes volver al #4 sin pruebas de que esos 3 no pueden sostener la canción.**

## Por qué importa ahora: el peligro del "Blob de IA"

Antes de los agentes de código, la fricción de ingeniería funcionaba como un sistema inmune natural contra el bloat. Agregar un segundo registro de herramientas, cuarenta tarjetas de visualización o un adaptador paralelo de API tomaba semanas, así que los equipos lo pensaban dos veces antes de decir que sí.

La IA destruyó esa fricción. Escribir código ahora es casi gratis, lo que invierte el modo de fallo principal de los equipos de software:

1. **Deriva aditiva:** los agentes tienden por defecto a *agregar* un nuevo helper, ruta, tarjeta o capa de compatibilidad junto a la vieja en lugar de reemplazarla.
2. **Columnas vertebrales paralelas:** cada nuevo canal (web, CLI, móvil, MCP, bots, widgets) desarrolla silenciosamente su propio registro, ejecutor, formato de prompt y renderizador.
3. **Proliferación de tarjetas de visualización:** cada herramienta del backend engendra un componente de UI a medida solo de lectura que se pudre en cuanto cambia un campo.
4. **Andamiaje especulativo:** abstracciones construidas para "flexibilidad futura" con un único llamador y tres capas de indirección.
5. **Amplitud a medio cablear:** quince funciones nivel demo que lucen ocupadas en una landing page mientras los tres flujos por los que pagan los clientes aún tienen casos borde rotos.

Como la IA vuelve trivial escribir código, **la contención es ahora la habilidad escasa en ingeniería**. Sin una pasada reductiva deliberada, todo repositorio asistido por IA converge hacia un blob.

## Cuándo ejecutarla

Invócala explícitamente siempre que la complejidad crezca más rápido que el valor para el usuario. Momentos de mayor palanca:

- Antes de agregar una funcionalidad grande a un archivo, módulo o superficie de producto de más de ~500 líneas
- Cuando dos o más canales/clientes duplican orquestación, registros de herramientas o renderizadores de UI
- Después de un sprint intenso de código generado por IA donde el volumen del diff creció más rápido que la claridad de los tests
- Cuando un componente central (`message.tsx`, `router.ts`, `dashboard.tsx`, `engine.ts`) se convirtió en un switch gigante de casos especiales
- Cuando incorporar a un nuevo ingeniero (o agente) requiere páginas de advertencias solo para explicar cuál camino es "el verdadero"
- Antes de un corte a v2 o un lanzamiento público

Omítela para: correcciones puntuales de bugs pequeños, parches de seguridad, invariantes de cumplimiento o utilidades hoja ya mínimas.

## Las Cuatro Leyes del Corte Implacable

### 1. Empieza en 10, recorta a 5, recorta hasta 3

Recortar de a poco ("bajemos un 10%") preserva la estructura rota. Fuerza primero una reducción de un orden de magnitud: pregúntate cómo luce la superficie si solo tienes permitidas **tres** primitivas, **tres** flujos o **un** renderizador canónico. La restricción expone la columna vertebral real al instante.

### 2. Resta antes de sumar

Todo cambio no trivial debe declarar qué muere en la misma ola. Jamás atornilles una arquitectura nueva al lado de una heredada prometiendo "limpiamos la vieja después". Ese después nunca llega; ambos sistemas se contaminan y duplican cada bug futuro.

- ¿Agregas un renderizador de UI canónico guiado por esquemas? Borra las tarjetas heredadas a medida en el mismo PR.
- ¿Migras llamadores a un harness unificado? Migra los llamadores y borra el adaptador viejo en la misma ola.
- ¿Introduces un cliente de servicio compartido? Colapsa las copias privadas por ruta antes de fusionar.

### 3. Una sola columna vertebral canónica; a medida solo para la confianza

Unifica todas las superficies de lectura, análisis, consulta y proyección detrás de **un** harness de ejecución compartido y **un** renderizador declarativo/generativo canónico. Nunca construyas tarjetas de lectura a medida por herramienta ni ejecutores exclusivos por canal.

Reserva el código a medida estrictamente para:

- **Ceremonias de Confianza (*Trust Ceremonies*):** movimiento irreversible de dinero, firma en dispositivo/passkey, aprobaciones humano-en-el-bucle, compuertas de autenticación/onboarding y confirmaciones destructivas.
- **Oficio Interactivo Central:** editores de lienzo, hojas de cálculo y superficies de manipulación directa donde la interacción a medida *es* el producto.

Todo lo demás gana simplicidad fluyendo por la única columna vertebral canónica.

### 4. Gánate el regreso con evidencia

Nada sobrevive a un corte por corazonadas, costo hundido o reutilización hipotética. Para que cualquier componente, flag, shim o abstracción sobreviva o regrese, quien lo defiende debe superar la **Prueba de Reingreso (*Earn-Back Trial*)**:

> *Nombra el flujo real de usuario, registro persistido o límite de confianza que se rompe hoy si este código se borra.*

"Quizá lo necesitemos después", "alguien podría seguir pasando el parámetro viejo" o "la IA ya lo escribió" son descalificaciones automáticas.

## Protocolo de Auditoría Reductiva en Seis Pasadas

Recorre las seis pasadas en orden. No saltes directo a borrar archivos antes de inventariar llamadores y límites de confianza.

### Pasada 1 — Inventariar los 10 (Exponer la superficie real)

Mide el alcance objetivo con comandos reales (`wc -l`, `find`, `git grep`), nunca con estimaciones:

- Total de archivos y líneas de código (LOC) en el alcance
- Cada columna vertebral paralela (registros, ejecutores, routers, constructores de prompts, renderizadores haciendo el mismo trabajo)
- Cada wrapper con un solo llamador, helper pasamanos o feature flag muerto
- Cada componente de lectura/visualización a medida que solo formatea datos estructurados
- Cada Ceremonia de Confianza y límite de datos persistidos que **debe** preservarse

### Pasada 2 — Recortar a 5 (Borrar peso muerto y shims heredados)

Identifica todo lo eliminable sin pérdida de comportamiento:

- [ ] Archivos, componentes, hooks, tipos y tests huérfanos sin referencias (verificados con `git grep` en todo el repo)
- [ ] Shims de compatibilidad heredados cuyos llamadores pueden migrarse en este mismo cambio
- [ ] Funciones wrapper de un solo llamador y módulos pasamanos que agregan indirección sin aislar un límite real
- [ ] Copias duplicadas por canal de lógica de dominio compartida
- [ ] Abstracciones especulativas ("fábrica de fábricas", hooks de plugins sin usar, ramas de configuración muertas)

### Pasada 3 — Recortar a 3 (Colapsar en primitivas canónicas)

Colapsa la proliferación estructural en la forma mínima duradera:

- [ ] Reemplaza N componentes de lectura a medida por 1 renderizador declarativo guiado por esquemas más un recibo compacto de respaldo para historiales persistidos
- [ ] Reemplaza N catálogos estrechos por canal por 1 harness compartido (`search` / `describe` / `execute` o una sola columna RPC tipada)
- [ ] Reemplaza switches gigantes por tablas de datos o despacho por uniones discriminadas sobre un modelo de dominio limpio
- [ ] Mantén cada Ceremonia de Confianza aislada, explícita y visible (jamás entierres firmas o aprobaciones dentro de tarjetas genéricas)

### Pasada 4 — La Prueba del Mute en Estudio (Prueba de rotura)

Recorre cada pieza sobreviviente y pregunta: *"Si silencio este canal ahora mismo, ¿se rompe un flujo real de usuario o una invariante de seguridad?"*

- Si **SÍ**: consérvala y anota el flujo o invariante exacta que protege.
- Si **NO**: márcala como `CORTAR` (o muévela al Backlog de Reingreso si alguien argumenta que corresponde a una versión futura).

### Pasada 5 — La Prueba de Reingreso (*Earn-Back Trial*)

Revisa cada elemento disputado que alguien quiera conservar. Exige prueba concreta:

| Elemento | Razón alegada para conservar | ¿Rompe un flujo real hoy? | Veredicto |
| -------- | ---------------------------- | ------------------------- | --------- |
| `LegacyBurnRateCard.tsx` | "Chats viejos guardaron `tool-getBurnRate`" | No — `<ToolResultReceipt>` compacto renderiza partes históricas de forma segura | **CORTAR** |
| `YellowTrayApprovalCard.tsx` | "Aquí el humano firma transferencias" | Sí — límite de Ceremonia de Confianza | **CONSERVAR** |
| `chatOnlyToolRegistry.ts` | "El chat web lo usaba antes de MCP" | No — el chat web ya enruta por el harness MCP Code Mode compartido | **CORTAR** |

### Pasada 6 — Borrado seguro y verificación

Borrar sin verificación es vandalismo. Antes de dar el corte por terminado:

1. Ejecuta `git grep` en todo el repositorio para cada símbolo, archivo y export borrado (confirma 0 imports rotos).
2. Confirma que los registros históricos persistidos en base de datos degradan limpiamente (por ejemplo, recibo compacto o respaldo de esquema) sin romper hilos viejos.
3. Confirma que toda Ceremonia de Confianza, borde de autenticación, rate limit y registro de auditoría permanece intacto.
4. Ejecuta typecheck, lint, tests unitarios/integración y diff de tamaño de bundle.
5. Mide métricas exactas antes/después: **LOC borradas**, **archivos borrados**, **columnas paralelas colapsadas**, **delta de KB de bundle**.

## Tarjeta de Puntuación de Bloat

Puntúa la superficie objetivo **antes** y **después** del corte en una escala de 0 a 10 (10 = implacablemente limpio, 0 = blob completo). Cualquier puntaje menor a 6 después del corte indica que te detuviste en 7 en lugar de bajar a 3.

| Dimensión | Antes | Después | Evidencia |
| --------- | ----- | ------- | --------- |
| Simplicidad de superficie | | | Cantidad de archivos, LOC, profundidad de ramas |
| Integridad de columna única | | | ¿Cero registros paralelos o ejecutores duplicados? |
| A medida solo para confianza | | | ¿UI a medida limitada a Ceremonias de Confianza y oficio interactivo? |
| Cero peso muerto | | | ¿Cero archivos huérfanos, exports sin usar o wrappers de 1 llamador? |
| Seguridad histórica / migración | | | ¿Los registros viejos degradan bien sin cargar bloat heredado? |
| Mantenibilidad para el siguiente ingeniero | | | ¿Puede alguien nuevo leer la columna vertebral en 5 minutos? |

## Seis Cubetas Recurrentes de Corte

La mayoría de los repositorios obtienen el 80% de su simplificación en una o dos de estas cubetas:

### C1 — Proliferación de tarjetas de visualización a medida
Decenas de componentes React/UI solo de lectura para métricas, tablas, listas o resúmenes por herramienta. **Corte:** reemplaza por un renderizador declarativo canónico + recibo compacto; deja a medida solo las Ceremonias de Confianza.

### C2 — Columnas paralelas por canal
Chat web, CLI, móvil, MCP y bots manteniendo cada uno su propia lista de herramientas, pegamento de prompts o adaptador. **Corte:** enruta todas las superficies por un único harness compartido y borra los registros por canal.

### C3 — Estratos de compatibilidad heredados
Código "v1 viejo" dejado corriendo junto a "v2 nuevo" detrás de flags o respaldos silenciosos mucho después del cambio. **Corte:** migra los llamadores restantes, agrega un pequeño normalizador en el borde si hay datos persistidos y borra v1 por completo.

### C4 — Impuesto de wrappers y capas pasamanos
Tres archivos de funciones delgadas (`service -> manager -> handler -> helper`) con llamadas 1:1 sin aplicar ningún límite real. **Corte:** colapsa wrappers triviales en módulos profundos con interfaces públicas pequeñas y honestas.

### C5 — Bloat especulativo de funciones
Pestañas, ajustes, flags o endpoints a medio cablear construidos "por si acaso" que diluyen el foco y amplían la superficie de ataque. **Corte:** elimina la superficie hasta que un flujo real de usuario la obligue a ganarse su regreso.

### C6 — Duplicación acumulada por IA
Helpers copiados en cuatro carpetas porque cuatro sesiones distintas de agentes no buscaron antes de escribir. **Corte:** extrae una vez a la utilidad compartida canónica, migra todos los llamadores y borra cada copia.

## Banderas Rojas (Olores a Blob)

Detente y dispara un Corte Rick Rubin cuando detectes cualquiera de estas señales:

- Un solo archivo de orquestación o renderizado de mensajes que supera 800 líneas de ramas `if`/`switch`
- Dos archivos en paquetes distintos haciendo la misma normalización, autenticación o despacho de herramientas con derivas sutiles
- Un PR que suma 600+ líneas con 0 borrados en una función ya madura
- Comentarios como `// legacy fallback - keep for now` o `// temporary bridge` más viejos que un release
- Componentes de visualización por herramienta que superan 10-a-1 a las Ceremonias de Confianza reales
- Un agente proponiendo un "adaptador v2 junto a v1 para ir a lo seguro" cuando todos los llamadores viven en el mismo repositorio

## Plantilla de Reporte del Corte Implacable

Termina cada Corte Rick Rubin con un reporte escrito concreto respaldado por números medidos:

```markdown
## Reporte de Corte Rick Rubin

**Alcance:** <módulo / feature / superficie de producto>
**Fecha:** <YYYY-MM-DD>
**Editor:** <agente o humano>

### Delta Medido

| Métrica | Antes | Después | Delta |
| ------- | ----- | ------- | ----- |
| Archivos en alcance | | | |
| Líneas de código (LOC) | | | |
| Columnas / registros paralelos | | | |
| Componentes de lectura a medida | | | |
| Tamaño de bundle (si aplica) | | | |

### Qué se cortó (10 -> 5 -> 3)
1. ...
2. ...

### Qué sobrevivió (Los 3 — y por qué)
1. **Columna vertebral canónica:** ...
2. **Ceremonias de Confianza preservadas:** ...
3. **Oficio central preservado:** ...

### Backlog de Reingreso (Borrado salvo que un dolor real demuestre lo contrario)
- ...

### Verificación de Seguridad
- [ ] `git grep` global confirma 0 imports rotos
- [ ] Registros históricos/persistidos degradan limpiamente
- [ ] Ceremonias de Confianza, auth y rate limits preservados
- [ ] Typecheck, lint y tests pasan (`<comando exacto y conteo>`)

### Puntuación (Antes -> Después)
...
```

## Cómo debe ejecutar esta skill un agente

1. Inspecciona el alcance nombrado leyendo archivos reales, `wc -l` y `git grep` (nunca estimes de memoria).
2. Recorre las Pasadas 1 a 5 en orden: inventaría los 10, marca lo que baja a 5, propón la columna de 3 primitivas, corre la Prueba del Mute y desafía cada elemento con la Prueba de Reingreso.
3. Si el usuario pidió una **auditoría / plan**, presenta el Reporte de Corte y espera antes de borrar; si pidió **ejecutar el corte**, aplica los borrados y colapsos limpiamente en una sola ola y ejecuta la verificación de la Pasada 6.
4. Combina naturalmente con `/gateman-analysis-es`: `/rick-rubin-cut-es` elimina todo lo que no debería existir; `/gateman-analysis-es` verifica que todo lo que quedó en pie sea hermético.

## Qué NO es esta skill

- **No** es borrado imprudente. Nunca cortes tests que atrapan regresiones reales, bordes de seguridad, Ceremonias de Confianza, logs de auditoría ni observabilidad.
- **No** es code-golf prematuro. Borrar 20 líneas convirtiendo código legible en líneas crípticas hace el software *más difícil* de mantener, no más simple. Corta *conceptos, capas y superficies*, no claridad.
- **No** sustituye una auditoría de seguridad o corrección post-implementación: ejecuta `/gateman-analysis-es` después del corte para auditar lo que quedó.

**Empieza con 10. Recorta a 5. Recorta hasta 3. Haz que solo lo indispensable vuelva a ganarse su lugar.**
