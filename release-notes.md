## RIRO Studio v0.34 — Aesthetic Collection and faster opening

- Added 10 original analog and 10 original digital faces to Studio designs, with matching previews and native 410 × 502 W3 BINs.
- Catalog sync now prefetches actual digest-verified BINs into a disposable 32 MB disk cache. First sync requires internet; cached opens do not need to re-download.
- Index local imported copies by Git blob ID rather than reading/hashing every library file on each open.
- Parse the selected BIN once prior to import and editing; thumbnail workloads are moved to the thumbnail pool. Analog thumbnail-pose matching is deferred until after opening the editor.
- Analog / Digital catalog category filters. Existing edit, animation and transfer features retained.
- Same package ID and permanent signing certificate; install over v0.33.
- Android build and JVM tests passed, including cache restart and corruption rejection. All 20 faces passed offline round-trip and transfer loopback; physical watch and mobile performance verification still pending.
