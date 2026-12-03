# Reglas de la wiki: Fresadora X200 (ejemplo ficticio)

Este fichero le dice al agente de IA cómo está organizada esta wiki y cómo tiene que trabajar en ella. Léelo entero antes de tocar nada. Si una regla de aquí choca con una petición, avisa antes de actuar.

## 1. Estructura

| Pieza | Qué contiene | Quién la escribe |
|---|---|---|
| `RAW/` | Los documentos originales tal cual: manuales, PDF, Word, actas, notas, exportaciones. | Las personas (solo copian archivos) |
| `Entities/` | Una página por «cosa»: un producto, un equipo, un sistema, un módulo, un cliente. Qué es, sus datos y su comportamiento. | El agente |
| `Concepts/` | Una página por «cómo se hace»: procedimientos, métodos, patrones, problemas y soluciones, buenas prácticas. | El agente |
| `index.md` | El catálogo de todas las páginas, agrupado por tema, con una línea de qué contiene cada una. | El agente |
| `log.md` | El diario de la wiki: qué se hizo, cuándo y con qué fuente. Entrada nueva arriba. | El agente |
| `SCHEMA.md` | Estas reglas. | Se adapta al crear la wiki |
| `Check-WikiGraph.py`, `Lint-Wiki.py` | Comprobaciones automáticas. | No se editan salvo para ajustar patrones |

## 2. Operaciones

- **Indexar (ingest).** Lee el documento nuevo de `RAW/`. Si es PDF u Office, conviértelo antes a Markdown (por ejemplo con `markitdown`) y guarda el `.md` al lado del original. Extrae lo que es conocimiento y llévalo a las páginas: amplía la que ya trata el tema o crea una nueva si no encaja en ninguna. Enlaza la página con sus relacionadas en los dos sentidos, actualiza `index.md` y escribe una entrada en `log.md`. Al terminar, di qué páginas has creado o cambiado y qué dudas te han quedado.
- **Consultar (query).** Empieza por `index.md`, abre las páginas que hagan falta y responde citando en qué páginas te basas. Si la respuesta es conocimiento nuevo y útil, propón guardarla en la wiki.
- **Revisar (lint).** Pasa los dos scripts (sección 6) y busca contradicciones entre páginas, datos superados por una fuente más nueva y temas sin página propia.

## 3. Formato de cada página

Toda página de `Entities/` y `Concepts/` empieza con este bloque:

```yaml
---
tags: [concepts, tema-uno, tema-dos]   # 2 a 5, en minúsculas con guiones; la primera es la carpeta (entities o concepts)
updated: AAAA-MM-DD                    # fecha del último cambio de contenido
fuentes: [RAW/documento.md]            # documentos de RAW que alimentan la página
---
```

Después:

1. Un único título `# ...`.
2. El contenido, en frases cortas, con tablas cuando ayuden.
3. `## Cross-references`: enlaces a las páginas relacionadas (`[Nombre](../Concepts/Pagina.md)`).
4. `## Fuentes`: un enlace a cada documento de `RAW/` que aparece en `fuentes`.

`index.md`, `log.md`, `SCHEMA.md` y lo que hay en `RAW/` no llevan este bloque.

## 4. Reglas

| Regla | Qué significa |
|---|---|
| **RAW no se toca** | El agente lee de `RAW/` pero no cambia los originales. Lo único que añade es la conversión a Markdown al lado del original. Única excepción: si una página es copia de un documento interno del equipo guardado en `RAW/`, se corrigen los dos a la vez (nunca la documentación oficial de terceros). |
| **Fuente antes que memoria** | Ningún dato, nombre, cifra o paso se escribe sin comprobarlo en un documento de `RAW/` o probándolo. Lo que no se ha podido comprobar se marca como «sin comprobar» o no se escribe. |
| **Conservar el sentido** | Al resumir, no se cambia lo que dice la fuente. |
| **Una página por tema** | Antes de crear una página se busca si ya existe una que lo trate. Si dos páginas tratan lo mismo, una es la principal y la otra la resume y enlaza. |
| **Enlaces en los dos sentidos** | Si una página enlaza a otra, la otra enlaza de vuelta en su `## Cross-references`. |
| **Todo indexado** | Cada página nueva entra en `index.md` en la misma tarea. Si una página cambia de alcance, se cambia su línea del índice. |
| **Log al día** | Cada cambio deja una entrada en `log.md`, arriba, con el formato `## [AAAA-MM-DD] acción \| Descripción`. No se reescriben entradas antiguas. |
| **Solo conocimiento comprobado** | La wiki no recoge tareas pendientes ni «falta por hacer»: eso va a la documentación del proyecto. |
| **Wiki autocontenida** | Ninguna página apunta a nada de fuera de la carpeta de la wiki: ni enlaces ni rutas escritas en el texto. Lo que haga falta de fuera se trae dentro (al texto de la página o a `RAW/`) con una cita que diga de dónde sale («prueba del 12/03/2026», «manual del fabricante, versión 4»). |
| **Sin datos confidenciales** | No se copian contraseñas, claves, datos personales ni datos de clientes que el equipo no pueda compartir. |
| **Formato** | Texto en UTF-8 sin BOM. Los corchetes técnicos (`[[...]]`, `[texto](algo-que-no-es-una-ruta)`) van entre comillas invertidas para que no se lean como enlaces. |

## 5. Tema de esta wiki

Esta wiki trata de: **Fresadora X200 (ejemplo ficticio)**.

- Qué va en `Entities/`: una página por máquina, con sus datos técnicos.
- Qué va en `Concepts/`: alarmas y diagnóstico, mantenimiento y buenas prácticas del taller.
- Fuente principal: el manual del fabricante. Las notas de taller completan lo que el manual no dice y se citan con su fecha.

## 6. Comprobación antes de dar una tarea por terminada

Desde la carpeta de la wiki:

```
python Check-WikiGraph.py                  # sus cuatro contadores deben salir a 0
python -X utf8 Lint-Wiki.py . lint.json    # sin hallazgos nuevos (-X utf8: para que tildes y eñes salgan bien)
```

- `Check-WikiGraph.py` cuenta las páginas que nadie enlaza (huérfanas), los enlaces que no llevan a ninguna parte (fantasmas), los enlaces que salen de la wiki y las rutas de fuera escritas en el texto.
- `Lint-Wiki.py` revisa el formato: bloque inicial, secciones obligatorias, enlaces y anclas rotos, enlaces sin vuelta, índice completo, documentos de `RAW/` sin enlazar y codificación.

La tarea no está terminada hasta que las dos comprobaciones salen limpias.
