# RIRO Studio v0.37 — One-tap watch transfers

- Compact Get/Open and Delete buttons side by side in Studio, Saved and My edits.
- Tap Send to watch once. The existing container validation, local transfer simulation, W3 identity/profile checks, saved session resumption and payload limits remain in force.
- Progress starts automatically when the intended W3 is ready; no extra Send or replacement prompt. A single attempt cannot automatically retry or switch watches.
- After a successful protocol acknowledgement, close the progress dialog automatically and show a brief success message. No installation-confirmation prompt; a protocol acknowledgement does not prove visual installation. Failure and cancel handling remain available.
- Android release build, one-tap guard unit tests and existing regression workflow passed. Stable signing certificate; physical watch testing of the new UI remains pending.
