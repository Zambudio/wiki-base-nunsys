# Mantener y revisar la wiki

Cómo revisar una wiki que lleva tiempo creciendo, corregirla y dejarla fácil de mantener, **gastando lo mínimo**. Las reglas de cada entrada están en [Escribir en la wiki](03_Escribir_en_la_wiki.md); esto es el mantenimiento periódico.

Una revisión hecha entera con el modelo de IA más caro funciona, pero puede gastar la cuota de varias semanas. Este procedimiento reparte el trabajo para que cueste una fracción.

## 0. Resumen

1. **No empezar sin plan.** Antes de lanzar nada, acordar con el responsable de la wiki el alcance, el tamaño, las fases, qué modelo hace cada fase y dónde se para si se acaba la cuota ([sección 3](#3-antes-de-empezar-plan-y-presupuesto)).
2. **Elegir siempre la opción barata:** revisión parcial antes que completa, scripts antes que agentes, y modelos baratos para el volumen.
3. **Scripts primero.** Todo lo estructural (enlaces, anclas, codificación, temas, enlaces sin vuelta, índice) lo detectan los scripts sin gastar nada.
4. **El modelo caro solo verifica y decide:** los hallazgos graves, las contradicciones y el cierre.
5. **Por fases, con ficheros intermedios**, para poder parar y seguir otro día o con otro agente sin perder trabajo.

## 1. Cuándo revisar

| Situación | Qué hacer |
|---|---|
| Unas 20 entradas en `log.md` desde la última revisión, o 2-3 meses | Revisión **parcial** ([sección 5](#5-revisión-parcial-el-mantenimiento-normal)) |
| Ingesta grande (un manual entero, un catálogo) | Comprobaciones completas + revisión parcial de lo ingestado |
| Cambio de versión del producto documentado | Revisión completa por bloques, con plan aprobado |
| Aparece un error en una página | Corregirlo y buscar el mismo error en toda la wiki |

Las dos comprobaciones (`Check-WikiGraph.py` y `Lint-Wiki.py`) se pueden pasar en cualquier momento: no gastan nada.

## 2. Quién hace cada cosa

| Nivel | Quién | Coste | Para qué |
|---|---|---|---|
| **0. Scripts** | `Lint-Wiki.py`, `Check-WikiGraph.py` y scripts de corrección | Cero | Todo lo estructural: enlaces y anclas rotos, enlaces sin vuelta, codificación, temas, bloque inicial, índice, documentos sin enlazar |
| **1. Modelos gratuitos** | Un agente de terminal con modelos gratuitos (por ejemplo, OpenCode con un proveedor gratuito compatible con la API de OpenAI) | Cero o casi | Detección masiva: leer una página y su fuente y listar diferencias. Mucho volumen, sin decisiones |
| **2. Modelos baratos** | Modelos pequeños o con poco esfuerzo de razonamiento (Haiku, Sonnet, Codex con esfuerzo bajo o medio) | Bajo | Segunda pasada de lo dudoso y ediciones totalmente especificadas |
| **3. Modelo caro** | El modelo más capaz (Opus, Codex con esfuerzo alto) | Alto | Verificar los hallazgos graves en la fuente, resolver contradicciones, decidir y cerrar |
| **Prueba real** | Ejecutar, abrir el programa, preguntar a quien lo sabe | Cero | Lo que la documentación no resuelve |

Reglas:

- Ningún subagente se lanza con el modelo caro salvo para verificar.
- Como mucho 3-4 agentes a la vez, cada uno con su bloque y sus ficheros.
- Cada subagente recibe instrucciones cerradas: rutas exactas, fuente, formato de salida y ficheros que puede tocar ([sección 7](#7-plantillas-de-encargo)). No sabe nada de la conversación.
- Si la cuota no da para terminar, se deja escrito lo hecho, lo que falta y las reglas, y otro agente sigue desde ahí.

## 3. Antes de empezar: plan y presupuesto

Acordar con el responsable de la wiki:

1. **Alcance:** parcial (qué páginas y desde qué fecha) o completa (qué carpetas).
2. **Tamaño:** cuánto ocupan las páginas a revisar y sus fuentes. Regla aproximada: 1 token ≈ 4 caracteres en español. Un agente relee su contexto en cada paso, así que el consumo real es varias veces lo leído.
3. **Fases, nivel de cada una y número de agentes.**
4. **Punto de corte:** qué fase queda cerrada si se acaba la cuota y quién sigue.
5. **Confidencialidad:** qué contenido puede salir hacia proveedores gratuitos ([sección 6](#6-confidencialidad)).

Los manuales largos nunca se pasan enteros: el agente busca en ellos lo que necesita.

## 4. Fases de una revisión completa

Los ficheros intermedios van a una carpeta de trabajo **fuera de la wiki** (por ejemplo, en la documentación del proyecto). Cada fase deja su fichero y se puede seguir desde él.

### F0. Preparación (scripts y el agente principal)

- Comprobar con `git status` que la wiki no tiene cambios a medias.
- Crear la carpeta de trabajo.
- Inventario: páginas con su tamaño, su fecha `updated` y sus fuentes.
- Repartir las páginas en **bloques** de tamaño parecido, cada uno con su fuente.
- Anotar qué páginas son generadas por un script (se corrige el script) y cuáles son copia de un documento interno (se corrigen las dos).

Salida: `plan.md`. Es lo que se acuerda antes de seguir.

### F1. Comprobaciones y correcciones automáticas (nivel 0)

```
python -X utf8 Lint-Wiki.py <carpeta_wiki> F1_lint.json
python Check-WikiGraph.py <carpeta_wiki>
```

Lo mecánico (codificación, enlaces sin vuelta, temas) se corrige con un script; se revisa el `git diff` antes de seguir. Lo que no se arregla así pasa a F3. Suele ser la mayoría de los hallazgos, y no cuesta nada.

### F2. Revisión de contenido por bloques (nivel 1, o 2 si no hay gratuitos)

Un agente por bloque, **solo lectura**. Compara cada página con su fuente y busca:

- **error:** dato, nombre o cifra que no coincide con la fuente o no existe en ella;
- **distorsión:** el resumen cambia el sentido de la fuente;
- **omisión:** algo importante de la fuente que la página no recoge;
- **contradicción:** dos páginas, o página y fuente, dicen cosas opuestas;
- **obsoleto:** dato superado por una entrada posterior del log;
- **relación que falta o duplicado.**

Salida: `F2_<bloque>.json` con el formato de la [sección 8](#8-formato-de-hallazgo).

### F3. Verificación (nivel 3 + prueba real)

- Unir los `F2_*.json`, quitar duplicados y descartar lo que no tiene evidencia.
- **Verificar en la fuente cada hallazgo grave.** Los modelos baratos dan falsos positivos: no se corrige nada grave sin comprobarlo.
- Lo que la fuente no resuelve se prueba, y el resultado se guarda.

Salida: `F3_verificados.json`.

### F4. Corrección (nivel 2)

- Primero los scripts generadores (y se regenera); después las páginas.
- Cada agente edita **solo sus ficheros**. Nadie más los toca en paralelo.
- `index.md`, `SCHEMA.md`, `log.md` y los enlaces entre bloques no los toca ningún agente de F4.
- Cada agente devuelve qué cambió y dónde.

### F5. Cierre (el agente principal, una sola persona)

- `index.md` al día, `SCHEMA.md` si cambian reglas, enlaces de vuelta pendientes.
- Las dos comprobaciones limpias.
- Entrada en `log.md`: método, cifras y qué se corrigió. Lo que queda por hacer va a la carpeta de trabajo, no a la wiki.

## 5. Revisión parcial: el mantenimiento normal

Es la que se hace por defecto. Revisa solo lo que ha cambiado desde la última revisión y lo que lo rodea.

1. Buscar en `log.md` la última revisión y su fecha.
2. Páginas cambiadas desde entonces:
   ```
   git log --since=<fecha> --name-only --pretty=format: -- <carpeta_wiki> | sort -u
   ```
3. Añadir las páginas enlazadas desde o hacia ellas y una muestra al azar de un 10 % del resto.
4. F1 completo (es gratis) y F2-F5 solo sobre ese conjunto.

Si cada entrada se escribe con las reglas, una revisión parcial es una tarea corta, con uno o dos agentes baratos.

## 6. Confidencialidad

Los proveedores gratuitos pueden guardar o usar lo que reciben. Por eso:

- **Nunca** se envía a modelos gratuitos documentación de clientes, ofertas, datos personales, parámetros de conexión o cualquier cosa que el equipo no pueda compartir.
- Las wikis técnicas sobre productos de terceros (manuales, ejemplos públicos) normalmente sí se pueden enviar, salvo las páginas con datos de proyectos concretos. Ante la duda, nivel 2 con el proveedor contratado por la empresa.

## 7. Plantillas de encargo

### Revisión de contenido (F2)

```
Tarea: revisar páginas de una wiki contra su fuente. Solo lectura: no edites ningún fichero.

Páginas: <rutas exactas>
Fuente: <rutas exactas en RAW; busca en ella lo que necesites, no la leas entera>
Otras páginas para detectar contradicciones: <rutas>

Busca en cada página: errores (datos, nombres, cifras que no están en la fuente o no
coinciden), distorsiones del sentido, omisiones importantes, contradicciones con las otras
páginas y relaciones que faltan.
No informes de estilo ni de redacción. No inventes: si no encuentras la evidencia en la
fuente, no lo informes.

Devuelve SOLO un array JSON con objetos:
{"id","pagina","seccion","tipo","severidad","evidencia_wiki","evidencia_fuente","propuesta"}
tipo: error | distorsion | omision | contradiccion | obsoleto | relacion-faltante | duplicado
severidad: alta (información falsa que hará fallar algo) | media | baja
evidencia_wiki y evidencia_fuente: cita literal corta, con su ruta.
```

### Corrección (F4)

```
Tarea: aplicar correcciones ya verificadas.

Ficheros que puedes editar (y ningún otro): <rutas>
Correcciones: <lista de F3_verificados.json de este bloque>
Reglas: UTF-8 sin BOM; conserva el salto de línea del fichero; pon updated a <fecha>;
si una página tiene copia en RAW (<ruta>), aplica el mismo cambio en las dos; no toques
index.md, SCHEMA.md ni log.md; no cambies nada que no esté en la lista.

Devuelve un JSON con {"fichero","seccion","antes","despues","hallazgo_id"} por cambio.
```

## 8. Formato de hallazgo

```json
{"id": "F2a-014", "pagina": "Concepts/Alarmas_Fresadora_X200.md", "seccion": "## Alarmas",
 "tipo": "error", "severidad": "alta",
 "evidencia_wiki": "Alarma 12: esperar 5 minutos antes de rearmar",
 "evidencia_fuente": "RAW/Manual_Fresadora_X200.md: Esperar 15 minutos antes de rearmar",
 "propuesta": "cambiar 5 por 15 minutos"}
```

Con el mismo formato en todas las fases se pueden unir, filtrar por severidad y repartir las correcciones con un script.

## 9. Lo que funciona y lo que no

**Funciona:**

- Pasar primero las comprobaciones automáticas: separan lo estructural, que no necesita IA.
- Dar a cada encargo su fuente concreta, y probar lo dudoso.
- Corregir el script generador en vez de las filas.
- Que cada agente tenga sus propios ficheros y que cierre una sola persona: no hay conflictos.
- Ficheros intermedios por fase: permiten pasar el trabajo a otro agente a mitad.

**No funciona:**

- Lanzar todos los subagentes con el modelo más caro, también los de búsqueda y edición mecánica: se agota la cuota antes de terminar.
- Bloques demasiado grandes, que el agente relee en cada paso.
- Encargar a agentes trabajo estructural que un script hace en segundos.
- Corregir página a página sin buscar el mismo error en el resto de la wiki.
