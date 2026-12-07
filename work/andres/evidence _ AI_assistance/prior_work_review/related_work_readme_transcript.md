# Update the related-work README

**Dates (New York)** 2026-11-18.  
**Original session** [Open in Codex](codex://threads/01a1eea0-445a-7182-b369-c5ff1cb71664) · `01a1eea0-445a-7182-b369-c5ff1cb71664`.  
**Recovery source** Codex `thread_history_1.sqlite`, `thread_items` and `thread_turns`.

**Available dialogue** 1 user messages, 3 assistant updates, and 1 assistant responses.
**Publication review** Marked redactions cover source workstation path (1).

### Message 001

**Andres (user)** · source event `13`.

haz una revision del Readme en [https://github.com/Andres-ArangoMartinez/DS675---Smoking-Addiction-Dataset/tree/main/work/andres/related_work_sources](https://github.com/Andres-ArangoMartinez/DS675---Smoking-Addiction-Dataset/tree/main/work/andres/related_work_sources) asume los roles que mejor se ajusten a la tarea. Analiza lo que tenemos en el archivo  [https://github.com/Andres-ArangoMartinez/DS675---Smoking-Addiction-Dataset/blob/main/work/andres/related_work_sources/Background.md](https://github.com/Andres-ArangoMartinez/DS675---Smoking-Addiction-Dataset/blob/main/work/andres/related_work_sources/Background.md) y lo que hemos avanzando con relacion a [related_work_sources](<ML NJIT/MiniProject/DS675 - Smoking Addiction Dataset/work/andres/related_work_sources/>)   y actualiza el readme.md

### Message 002

**Assistant update** · source event `14`.

Voy a revisar el README, el contexto de `Background.md` y los archivos locales como revisor académico y editor técnico, y actualizaré el README para que refleje el avance verificable.

### Message 003

**Assistant update** · source event `32`.

Encontré dos problemas principales: el README aún marca como pendientes datos que ya están documentados y verificados en otros archivos, y todavía no incorpora la síntesis de `Background.md`. También contiene enlaces a un protocolo que no existe en este checkout; comprobaré su estado antes de actualizar esas referencias.

### Message 004

**Assistant update** · source event `62`.

Confirmé que el README local coincide con `main`. El protocolo y sus auditorías están en `tmp/predictive_protocol/`, fuera de Git; por eso sus enlaces publicados están rotos. También verifiqué el hash del CSV local. Actualizaré el README para incorporar los cuatro ejes de `Background.md`, corregir los pendientes resueltos y distinguir los avances locales de la evidencia disponible en GitHub.

### Message 005

**Assistant response** · source event `81`.

Actualicé el [README.md](</[redacted source workstation path]/work/andres/related_work_sources/README.md>) con criterios de revisión académica, metodológica y documental.

- Incorporé los cuatro ejes de `Background.md` y su relación con el dataset.
- Corregí contradicciones sobre verificaciones ya realizadas y actualicé las referencias a Fisher, Perski, Leppin, Davis y Adams.
- Documenté los avances y pendientes, incluidos los enlaces rotos al protocolo, cuyos archivos permanecen en `tmp/`, fuera de Git.
- Distinguí propuestas, preparación de datos y resultados experimentales.

Verifiqué **36 enlaces y anclas locales**, las **16 publicaciones**, los hashes de los **8 PDFs** y las dimensiones, faltantes y hash del CSV. `git diff --check` pasó.

Solo modifiqué el README; la actualización está **local, sin commit ni push**.

## Selected execution records

Each entry provides the source event and the available project-relevant command, selected output, or paths. Selected outputs may omit intervening lines. Tool payloads and system records remain in the source session.

<details>
<summary>File change (completed) · source event 66</summary>

Source event `66` · after [message 004](#message-004).

~~~text
work/andres/related_work_sources/README.md
~~~

</details>

<details>
<summary>File change (completed) · source event 77</summary>

Source event `77` · after [message 004](#message-004).

~~~text
work/andres/related_work_sources/README.md
~~~

</details>
