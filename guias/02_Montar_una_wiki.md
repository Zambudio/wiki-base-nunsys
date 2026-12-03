# Montar una wiki

Pasos para crear la wiki de tu equipo a partir de este kit. Necesitas:

- Un repositorio git del equipo, clonado en tu ordenador.
- Python 3.10 o superior (para los scripts de comprobación). En Windows se llama con `python`; en Linux y Mac, normalmente con `python3`.
- Un agente de IA que trabaje con archivos: Claude Code (en la app de escritorio, en VS Code o en la terminal), Codex, GitHub Copilot en modo agente u otro parecido.

## 1. Crear la carpeta

Desde la carpeta de este kit:

```
python crear_wiki.py <ruta-a-tu-repositorio>/Wiki-MiEquipo "Tema de la wiki"
```

Por ejemplo: `python crear_wiki.py ../repo-mantenimiento/Wiki-Mantenimiento "Mantenimiento de la línea de mecanizado"`.

Crea la carpeta con `RAW/`, `Entities/`, `Concepts/`, `SCHEMA.md`, `index.md`, `log.md`, los dos scripts de comprobación y un `.gitignore`, con el tema y la fecha ya puestos.

Si prefieres hacerlo a mano: copia la carpeta `plantilla/` a tu repositorio, cámbiale el nombre y sustituye `{{TEMA}}` y `{{FECHA}}` en `SCHEMA.md`, `index.md` y `log.md`.

Nombre de la carpeta: sin espacios ni tildes (por ejemplo `Wiki-Mantenimiento`, `Wiki-ERP`, `Wiki-Calidad`).

## 2. Adaptar las reglas

Abre `SCHEMA.md` y completa la sección 5: qué va en `Entities/`, qué va en `Concepts/` y cuál es la fuente principal. O pídeselo al agente:

> Lee Wiki-MiEquipo/SCHEMA.md. Esta wiki va a tratar de [tema]. Completa la sección 5 con lo que debe ir en Entities y en Concepts y explícame cómo queda organizada.

No cambies las reglas de la sección 4 salvo que el equipo lo decida: son las que evitan que la wiki se estropee.

## 3. Decirle al agente que la wiki existe

Para que el agente la use sin que se lo recuerdes cada vez, añade unas líneas al fichero de instrucciones de tu repositorio: `CLAUDE.md` para Claude Code, `AGENTS.md` para Codex y otros, o `.github/copilot-instructions.md` para Copilot. Por ejemplo:

```markdown
## Wiki del equipo

- La wiki está en `Wiki-MiEquipo/`. Antes de responder sobre [tema], consulta su `index.md`.
- Para escribir en ella, sigue `Wiki-MiEquipo/SCHEMA.md`.
- Al terminar cualquier cambio en la wiki, ejecuta desde su carpeta `python Check-WikiGraph.py` (sus cuatro contadores deben salir a 0) y `python -X utf8 Lint-Wiki.py . lint.json` (sin hallazgos nuevos).
```

## 4. Meter la documentación

Copia los documentos en `RAW/` tal como están, sin ordenarlos ni limpiarlos. Puedes usar subcarpetas (`RAW/Manuales/`, `RAW/Actas/`).

Los PDF y los Office se convierten a Markdown antes de indexar. Pídeselo al agente («convierte a Markdown lo que hay en RAW con markitdown y deja cada .md junto a su original») o hazlo tú:

```
pip install markitdown
markitdown RAW/Manual.pdf -o RAW/Manual.md
```

Revisa por encima la conversión: tablas, saltos de página y pies de página a veces salen mal.

**Antes de meter nada, piensa quién va a leer la wiki y qué agente la va a procesar.** No metas contraseñas, claves, datos personales ni documentación de clientes que no podáis compartir.

## 5. Indexar

> Indexa la documentación nueva que hay en Wiki-MiEquipo/RAW siguiendo las reglas de su SCHEMA.md. Crea o amplía las páginas de Entities y Concepts, enlázalas entre sí, actualiza index.md y log.md, pasa las dos comprobaciones y al final dime qué páginas has creado y qué dudas te han quedado.

Si hay mucha documentación, por tandas (un manual o una carpeta cada vez). Así puedes revisar lo que hace y corregir el rumbo pronto.

## 6. Revisar y guardar

- Lee el resumen del agente y abre dos o tres páginas para ver que dicen lo que dice la fuente.
- Comprueba tú mismo, desde la carpeta de la wiki:

  ```
  python Check-WikiGraph.py
  python -X utf8 Lint-Wiki.py . lint.json
  ```

- Haz commit y push como con cualquier otro cambio. `lint.json` es una salida temporal: el `.gitignore` de la wiki evita que se suba.

## 7. Usarla

- **Consultar:** «Consulta la wiki Wiki-MiEquipo y respóndeme: [pregunta]. Dime en qué páginas te has basado.»
- **Documento nuevo:** a `RAW/` y «indexa lo nuevo de RAW».
- **Algo aprendido trabajando:** «Guarda en la wiki lo que hemos comprobado sobre [tema], con su fuente.»

Para ver cómo queda una wiki ya indexada, abre la carpeta `ejemplo/` de este kit.

## Siguiente paso

[Escribir en la wiki](03_Escribir_en_la_wiki.md): las reglas de cada entrada.
