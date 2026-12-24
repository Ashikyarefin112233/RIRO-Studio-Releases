## RIRO Studio v0.32

- New Studio designs section automatically discovers native W3 BINs in the public Releases repository's `faces/` folder; no manifest or manual import needed.
- Tap Open to validate and store a face internally. Existing identical local files are reused, and catalog/previews are cached.
- Added AREFIN W3 Calibrated, RIRO Iron Signal, and W3 Animation Test to the online catalog.
- Live preview now loops candidate 12-frame graphic resources at up to five frames per second; static editing remains frame-selectable. Simulation only: hardware animation format and cadence still require verification from an original animated BIN.
- Same application ID, signing certificate and automatic update channel. Original BIN bytes and transfer protocol remain unchanged.
- Android build and offline JVM tests passed; mobile catalog and physical playback require device testing.
