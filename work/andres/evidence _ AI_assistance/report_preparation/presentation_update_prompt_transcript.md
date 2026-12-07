# Specify the presentation deliverables

**Dates (New York)** 2026-12-06.  
**Original session** [Open in Codex](codex://threads/01a24d59-1d21-70f0-b989-5e9124ed99e0) · `01a24d59-1d21-70f0-b989-5e9124ed99e0`.  
**Recovery source** Codex rollout `sessions/2026/12/06/rollout-2026-12-06T16-53-35-01a24d59-1d21-70f0-b989-5e9124ed99e0.jsonl`.

**Available dialogue** 1 user messages, 0 assistant updates, and 1 assistant responses.

### Message 001

**Andres (user)** · source event `13`.

Crea un prompt en ingles, redaccion en parrafos para actualizar la presentacion en hyperframes, y que el resultado final sea el un video en mp4 sin audio, y una presentacion que permita ir adelante y atras tipo powerpoint y el guion en texto aparte (con el texto sugerido por cada participante. en el repositorio solo quiero subir la presentacion pero no quiero subir un monton de archivos que los humanos no entendemos. solo la presentacion que podemos manejar pero que sea en un formato que no requiera de un servidor web.

### Message 002

**Assistant response** · source event `17`.

Update the existing presentation in HyperFrames using the current deck, the project materials, and any feedback or wording supplied by the participants. Keep the slides readable and make sure the slide order, titles, and key content match across the video, the presentation, and the script.

Render the updated HyperFrames composition as a silent MP4 with no audio track. Give viewers enough time to read each slide, and check the exported video from beginning to end for clipped text, missing assets, and abrupt transitions.

Deliver the presentation as a single editable PowerPoint file (`.pptx`). It must open locally without a web server or internet connection and let presenters move forward and backward at their own pace using standard slideshow controls. Embed the required images and other media in the file, keep slide text editable, and verify that the deck opens offline and supports navigation in both directions.

Provide the speaking script as a separate plain-text file (`.txt`). Organize it by slide and label who speaks each part. Include the wording each participant has already suggested. Where wording is missing, draft suggested remarks in a natural speaking style and mark them as proposed. If a speaker has yet to be assigned, label that section clearly.

Include only the `.pptx` in the repository changes. Deliver the MP4 and script separately, and keep the HyperFrames project files, dependencies, and render outputs outside the repository. Before handing off the work, verify that the PowerPoint file is the only deliverable included in the repository changes.
