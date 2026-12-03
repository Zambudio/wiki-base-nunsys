# Wiki Base

Plantilla para montar una **wiki de conocimiento técnico mantenida por IA**: el equipo deja sus documentos en una carpeta y un agente de IA (Claude Code, Codex, Copilot…) los convierte en páginas ordenadas, enlazadas y con índice, que luego consultan tanto las personas como los agentes.

Sirve para cualquier tema: una máquina, un programa, un proceso, un producto, la forma de trabajar de un departamento.

## Qué hay aquí

| Carpeta o fichero | Qué es |
|---|---|
| [`guias/`](guias/) | Cómo funciona, cómo se monta, cómo se escribe y cómo se mantiene. Empieza por aquí. |
| [`plantilla/`](plantilla/) | La wiki vacía que se copia para empezar: reglas (`SCHEMA.md`), índice, log, carpetas y los dos scripts de comprobación. |
| [`ejemplo/`](ejemplo/) | Una wiki pequeña ya indexada (sobre una máquina ficticia) para ver cómo queda. |
| [`crear_wiki.py`](crear_wiki.py) | Crea una wiki nueva a partir de la plantilla, con el tema y la fecha puestos. |

## Cómo funciona, en un minuto

```
   Documentos             El agente de IA                  La wiki
 (PDF, Word, actas)   lee, resume, ordena y enlaza   (páginas Markdown + índice)
 ──────────────────► ─────────────────────────────► ──────────────────────────►  consultas
       RAW/                  sigue SCHEMA.md          Entities/  Concepts/        de personas
                                                       index.md   log.md          y agentes
```

- **`RAW/`**: los documentos originales, tal cual. Nunca se modifican.
- **`Entities/`**: una página por cada «cosa» (una máquina, un sistema, un módulo).
- **`Concepts/`**: una página por cada «cómo se hace» (procedimientos, problemas y soluciones).
- **`index.md`**: el catálogo de páginas; el agente empieza siempre por aquí.
- **`log.md`**: el diario de cambios.
- **`SCHEMA.md`**: las reglas que sigue el agente.

Tres operaciones: **indexar** (documento nuevo → páginas), **consultar** (pregunta → respuesta con las páginas en que se basa) y **revisar** (comprobaciones automáticas y revisión periódica). Explicación completa en [guias/01_Como_funciona.md](guias/01_Como_funciona.md).

## Empezar

Necesitas un repositorio git del equipo, Python 3.10 o superior y un agente de IA que trabaje con archivos.

1. Descarga este repositorio (botón **Code › Download ZIP**, o `git clone`).
2. Crea vuestra wiki dentro de vuestro repositorio:

   ```
   python crear_wiki.py <ruta-a-vuestro-repo>/Wiki-MiEquipo "Tema de la wiki"
   ```

3. Pide al agente que adapte las reglas:

   > Lee Wiki-MiEquipo/SCHEMA.md. Esta wiki va a tratar de [tema]. Completa la sección 5 y explícame cómo queda organizada.

4. Copia vuestra documentación en `Wiki-MiEquipo/RAW/` y pide que la indexe:

   > Indexa la documentación nueva que hay en Wiki-MiEquipo/RAW siguiendo las reglas de su SCHEMA.md. Crea o amplía las páginas de Entities y Concepts, enlázalas entre sí, actualiza index.md y log.md, pasa las dos comprobaciones y dime qué páginas has creado y qué dudas te han quedado.

5. Consulta:

   > Consulta la wiki Wiki-MiEquipo y respóndeme: [pregunta]. Dime en qué páginas te has basado.

Paso a paso, con cómo avisar al agente de que la wiki existe y cómo convertir PDF y Word: [guias/02_Montar_una_wiki.md](guias/02_Montar_una_wiki.md).

## Las comprobaciones

Cada wiki lleva dos scripts en su carpeta. Se ejecutan desde ahí después de cualquier cambio:

```
python Check-WikiGraph.py                  # sus cuatro contadores a 0: huérfanas, fantasmas, enlaces fuera y rutas de fuera
python -X utf8 Lint-Wiki.py . lint.json    # 0 hallazgos (-X utf8: para que tildes y eñes salgan bien)
```

En Linux y Mac, escribe `python3` en lugar de `python`.

| Script | Qué comprueba |
|---|---|
| `Check-WikiGraph.py` | Páginas que nadie enlaza, enlaces que no llevan a ninguna parte, enlaces que salen de la wiki y rutas de tu ordenador escritas en el texto. Reproduce lo que verías en el mapa de Obsidian. |
| `Lint-Wiki.py` | Formato de cada página (bloque inicial, secciones obligatorias), enlaces y anclas rotos, enlaces sin vuelta, índice completo, documentos de `RAW/` sin enlazar y codificación. |

## Las reglas más importantes

| Regla | Por qué |
|---|---|
| **Fuente antes que memoria** | Nada se escribe sin comprobarlo en un documento de `RAW/` o probándolo. Un agente que escribe de memoria se inventa datos que parecen ciertos. |
| **Enlaces en los dos sentidos** | Si A enlaza a B, B enlaza a A. Si no, la wiki se llena de páginas a las que nadie llega. |
| **Todo indexado y anotado** | Cada página nueva va al índice y cada cambio al log, en la misma tarea. |
| **Una página por tema** | Dos páginas sobre lo mismo acaban contradiciéndose. |
| **Wiki autocontenida** | Nada apunta fuera de la carpeta de la wiki: se puede copiar a otro sitio y sigue funcionando. |
| **Solo conocimiento comprobado** | Las tareas pendientes van a la documentación del proyecto, no a la wiki. |
| **Sin datos confidenciales** | Ni contraseñas, ni datos personales, ni documentación de clientes que no se pueda compartir. |

Todas, con su porqué: [guias/03_Escribir_en_la_wiki.md](guias/03_Escribir_en_la_wiki.md). Mantenimiento y revisiones periódicas: [guias/04_Mantener_y_revisar.md](guias/04_Mantener_y_revisar.md).

## Herramientas útiles (opcionales)

- **[Obsidian](https://obsidian.md)**: abre la carpeta de la wiki y la muestra como un mapa de páginas enlazadas.
- **[markitdown](https://github.com/microsoft/markitdown)**: convierte PDF, Word, Excel y PowerPoint a Markdown (`pip install markitdown`).

## Origen

La idea parte del patrón «LLM Wiki» que describió Andrej Karpathy (texto público `llm-wiki.md`, publicado como gist en GitHub). Este kit añade reglas, una plantilla, un ejemplo y comprobaciones automáticas para aplicarlo en equipos de trabajo.
