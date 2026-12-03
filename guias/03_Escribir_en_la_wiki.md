# Escribir en la wiki

Reglas que se aplican **en cada entrada**, por pequeña que sea. Son las mismas de `SCHEMA.md`, explicadas con el porqué. Si se las das al agente (o están en su `SCHEMA.md`), las sigue.

## Por qué hacen falta

Una wiki que crece a base de entradas sueltas, cada una correcta en apariencia, se degrada sin que nadie lo note. En una wiki técnica real que había crecido durante meses sin estas reglas, una revisión encontró cientos de problemas acumulados. Los más frecuentes:

| Qué pasó | Ejemplo | Regla que lo evita |
|---|---|---|
| Datos escritos de memoria, sin mirar la fuente | Funciones y parámetros que no existían, códigos de retorno inventados | [Fuente antes que memoria](#1-fuente-antes-que-memoria) |
| Resúmenes que cambiaban el sentido | Dos símbolos con el significado intercambiado | [Fuente antes que memoria](#1-fuente-antes-que-memoria) |
| Enlaces de un solo sentido | Una página nueva enlazaba a cinco y ninguna la enlazaba a ella | [Relaciones](#3-relaciones) |
| Copias que divergían | Se corregía una página y no el documento del que se generaba, o al revés | [Copias y contenido generado](#24-copias-y-contenido-generado) |
| Temas duplicados | Dos páginas sobre lo mismo, cada una con su versión | [Una página por tema](#22-una-página-por-tema) |
| Índice y log sin mantener | Descripciones del índice que ya no correspondían a la página | [Índice y log](#4-índice-y-log) |
| Formato inconsistente | Ficheros guardados con codificaciones distintas | [Formato](#5-formato) |
| Explicaciones plausibles pero falsas | «Esto falla por X», cuando la causa real era otra | [Afirmaciones sin comprobar](#25-afirmaciones-sin-comprobar) |

Ninguno de estos fallos se veía al escribir la entrada. Todos se acumularon.

## 1. Fuente antes que memoria

- Cada nombre, dato, cifra, paso o parámetro se comprueba **en la fuente** (un documento de `RAW/`) antes de escribirlo.
- Lo que la fuente no resuelve se prueba, y se cita la prueba con su fecha («comprobado el 12/03/2026 en la versión 4»).
- Si no se puede comprobar, no se publica como hecho: se marca como «sin comprobar» o se deja fuera.
- Al corregir un error, se busca el mismo error en **toda** la wiki: los errores se copian de una página a otra.
- Al resumir, se conserva el sentido exacto de la fuente.

## 2. Contenido

### 2.1 Dónde va cada cosa

Antes de escribir, se decide la página. Por orden:

1. ¿Ya hay una página que trata el tema? Se amplía esa.
2. ¿Es la ficha de una cosa concreta? Va a `Entities/`.
3. ¿Es un procedimiento, un método, un problema y su solución? Va a `Concepts/`.
4. Solo si no encaja en ninguna página existente se crea una nueva.

Lo que no es conocimiento estable (estado de un trabajo, tareas pendientes, decisiones de un proyecto concreto) no va a la wiki: va a la documentación del proyecto.

### 2.2 Una página por tema

Si dos páginas tratan lo mismo, una es la principal y la otra la resume y enlaza a ella. Nunca dos explicaciones completas en paralelo: acaban contradiciéndose.

### 2.3 Wiki autocontenida

La wiki tiene que funcionar sola, aunque se copie a otro sitio. Ninguna página apunta a nada de fuera de su carpeta: ni con enlaces ni con rutas escritas en el texto (documentos del proyecto, carpetas de un servidor, rutas de tu ordenador, otras wikis). Lo que haga falta de fuera se trae dentro: al texto de la página o a `RAW/`, con una cita que diga de dónde sale («acta de la reunión del 05/02/2026», «manual del fabricante, versión 4»). A otra wiki se la nombra sin ruta («ver la wiki de calidad»).

`Check-WikiGraph.py` busca rutas de tu ordenador escritas en el texto. Si tu repositorio tiene carpetas a las que la wiki no debe apuntar, añádelas a la lista `OUTSIDE_PATTERNS` del principio del script.

### 2.4 Copias y contenido generado

- Si una página se genera con un script (por ejemplo, una tabla sacada de un catálogo), se corrige el **script** y se regenera; no se parchean filas a mano, porque la siguiente generación las pisaría.
- Si una página es copia de un documento interno de `RAW/` que mantiene el equipo, se corrigen los dos a la vez. Es la única excepción a «RAW no se toca», y nunca se aplica a documentación oficial de terceros.

### 2.5 Afirmaciones sin comprobar

- Las explicaciones de por qué falla algo se comprueban igual que los datos. Una explicación plausible y falsa es peor que ninguna.
- Las generalizaciones («lo recomendado es…») se marcan como opinión o inferencia si la fuente no lo dice.
- Lo que sí es conocimiento es el alcance de lo comprobado: «válido para la versión 4», «causa no identificada».

## 3. Relaciones

- Toda página de `Entities/` y `Concepts/` termina en `## Cross-references` y después `## Fuentes`.
- **Toda relación va en los dos sentidos.** Al enlazar de A a B, en la misma tarea se enlaza de B a A. Es el fallo más frecuente.
- Al crear una página, se buscan sus páginas hermanas (por el tema y sus palabras clave) y se enlazan en ambos sentidos.
- Los enlaces a apartados (`Pagina.md#apartado`) llevan los acentos del título.
- Los corchetes técnicos (`[[...]]`, `[texto](algo-que-no-es-una-ruta)`) van entre comillas invertidas, para que Obsidian no los tome por enlaces y cree páginas fantasma.

## 4. Índice y log

- `index.md` se actualiza **en la misma tarea** que la página, no después.
- La línea del índice dice qué contiene la página **hoy**, con las palabras por las que alguien la buscaría. Si la página cambia de alcance, se cambia su línea.
- El índice se agrupa por tema, no por orden de creación.
- `log.md`: entrada nueva **arriba**, con el formato `## [AAAA-MM-DD] acción | Descripción`, diciendo qué se hizo, en qué páginas y con qué fuente. No se reescriben entradas antiguas; si algo se corrige, se dice en la entrada nueva.
- El bloque inicial de la página se actualiza al tocarla: `updated` con la fecha del cambio; entre 2 y 5 temas en minúsculas con guiones, el primero igual a la carpeta (`entities` o `concepts`).

## 5. Formato

- UTF-8 sin BOM, conservando el tipo de salto de línea que ya tiene el fichero.
- Nada de `|` sin escapar dentro de las celdas de una tabla.
- Al editar con scripts de Python, abrir y guardar con `encoding="utf-8", newline=""`. En PowerShell 5.1, `Set-Content` no escribe UTF-8 por defecto.

## 6. Antes de cerrar una entrada

Desde la carpeta de la wiki:

```
python Check-WikiGraph.py                    # cuatro contadores a 0: huérfanas, fantasmas, enlaces fuera, rutas de fuera
python -X utf8 Lint-Wiki.py . lint.json      # sin hallazgos nuevos (-X utf8: tildes y eñes bien)
```

Lista corta para repasar:

- [ ] Cada dato nuevo está comprobado en la fuente o probado; si no, no se publica como hecho.
- [ ] La página es la que corresponde y no duplica otra.
- [ ] Si tiene un script generador o un documento espejo, se corrigieron también.
- [ ] Cada enlace nuevo tiene su vuelta.
- [ ] `index.md` describe la página como está ahora.
- [ ] Entrada en `log.md`, arriba, sin tareas pendientes.
- [ ] `updated` al día, UTF-8 sin BOM.
- [ ] Las dos comprobaciones, limpias.

## Siguiente paso

[Mantener y revisar la wiki](04_Mantener_y_revisar.md).
