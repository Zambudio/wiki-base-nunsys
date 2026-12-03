# Cómo funciona una wiki de conocimiento mantenida por IA

## La idea

La forma habitual de usar documentos con IA es subirlos y preguntar. El asistente busca en ellos en cada pregunta, encuentra trozos y responde. Funciona, pero no se acumula nada: cada pregunta vuelve a empezar de cero, y lo que se aprende en una conversación se pierde al cerrarla.

Una wiki de conocimiento funciona al revés. El agente de IA **lee cada documento una vez y lo convierte en páginas ordenadas**: una página por cada cosa y por cada forma de hacer algo, enlazadas entre sí y con un índice. Cuando llega un documento nuevo, el agente no lo apila: actualiza las páginas que ya había, añade lo nuevo y marca lo que contradice a lo anterior. El conocimiento queda **compilado y al día**, y cada documento y cada pregunta lo enriquecen.

Las personas aportan los documentos, deciden qué importa y hacen las preguntas. El agente hace el trabajo pesado: resumir, ordenar, enlazar, mantener el índice y el historial.

La idea parte del patrón «LLM Wiki» que describió Andrej Karpathy en un texto público (`llm-wiki.md`, publicado como gist en GitHub). Este kit es una forma concreta de aplicarlo, con reglas y comprobaciones que hemos visto que hacen falta para que la wiki no se degrade con el tiempo.

## Las tres capas

| Capa | Qué es | Quién la escribe |
|---|---|---|
| **Fuentes (`RAW/`)** | Los documentos originales tal cual: manuales, PDF, Word, actas, notas, exportaciones. Nunca se modifican. | Las personas |
| **La wiki (`Entities/`, `Concepts/`, `index.md`, `log.md`)** | Páginas cortas en Markdown, enlazadas entre sí. | El agente |
| **Las reglas (`SCHEMA.md`)** | Cómo está organizada la wiki y cómo tiene que trabajar el agente en ella. Es lo que convierte a un asistente genérico en alguien que mantiene la wiki con disciplina. | Se adapta una vez al crear la wiki |

**Markdown** es texto plano con un formato sencillo (los títulos empiezan por `#`, las listas por `-`). Se lee bien en cualquier editor, lo entienden todos los agentes y se guarda en git como cualquier otro archivo.

## Las tres operaciones

1. **Indexar.** Se copia un documento a `RAW/` y se pide al agente que lo indexe. El agente lo lee, crea o amplía las páginas que tocan, las enlaza, actualiza el índice y apunta en el log lo que ha hecho.
2. **Consultar.** Se pregunta al agente. Empieza por `index.md`, lee las páginas que hacen falta y responde diciendo en qué páginas se basa. Si la respuesta es útil para otros, se guarda en la wiki.
3. **Revisar.** De vez en cuando se comprueba la salud de la wiki: enlaces rotos, páginas sueltas, contradicciones, datos superados. Lo estructural lo hacen dos scripts sin gastar nada; lo de fondo, un agente.

## Las dos clases de páginas

| Carpeta | Qué va | Ejemplos |
|---|---|---|
| `Entities/` | Una página por **cosa**: qué es, sus datos, cómo se comporta. | Una máquina, un programa, un módulo, un cliente, un sistema. |
| `Concepts/` | Una página por **cómo se hace**: procedimientos, métodos, problemas y soluciones. | Diagnóstico de alarmas, procedimiento de alta, buenas prácticas de diseño. |

Cada página empieza con un pequeño bloque de datos (temas, fecha de la última actualización y documentos de los que sale) y termina con dos secciones: **Cross-references** (páginas relacionadas) y **Fuentes** (documentos de `RAW/` en los que se basa). Así cualquier dato se puede rastrear hasta su origen.

## El índice y el log

- **`index.md`** es el catálogo: todas las páginas, agrupadas por tema, con una línea de qué contiene cada una. Es lo primero que lee el agente al consultar. Con unos cientos de páginas funciona bien sin necesidad de buscadores ni bases de datos.
- **`log.md`** es el diario: cada indexación, corrección o revisión deja una entrada con su fecha, la más reciente arriba. Sirve para saber qué ha cambiado y cuándo.

## Por qué funciona

Lo que hace abandonar una wiki no es leer ni pensar: es el mantenimiento. Actualizar enlaces, mantener el índice, notar que un dato nuevo contradice uno viejo. A las personas les aburre y lo dejan; al agente no le cuesta. Por eso la wiki se mantiene.

Pero un agente sin reglas también la estropea: escribe datos de memoria, deja enlaces de un solo sentido, olvida el índice. Este kit añade las reglas (`SCHEMA.md` y las guías) y dos comprobaciones automáticas para que eso no pase. Ver [Escribir en la wiki](03_Escribir_en_la_wiki.md).

## Herramientas opcionales

- **Obsidian** (gratuito) abre la carpeta de la wiki y la muestra como un mapa: cada página es un punto y cada enlace, una línea. Es la mejor forma de ver páginas sueltas o mal conectadas. No es necesario: la wiki son archivos de texto.
- **markitdown** (gratuito, `pip install markitdown`) convierte PDF, Word, Excel y PowerPoint a Markdown. Los agentes trabajan mucho mejor con texto que con PDF.
- **git**: la wiki es una carpeta de un repositorio. Se gana historial, ramas y trabajo en equipo sin hacer nada más.

## Siguiente paso

[Montar una wiki](02_Montar_una_wiki.md).
