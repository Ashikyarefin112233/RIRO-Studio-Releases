## RIRO Studio v0.33 — Animation Studio

- Import an animated GIF or a PNG/JPEG image sequence, with fit/crop, frame sampling and dimensions.
- Native 12-frame transparent, 6-frame opaque and 3-frame opaque profiles; observed playback codes 10, 7 and 12.
- Animation filmstrip with frame selection, playback, reorder, replace and optional size optimization.
- Live watch-face preview supports both transparent and opaque animation; the 5 FPS preview is illustrative, not calibrated to device timing.
- Position, resize, tint, edit and adjust alpha using existing editor controls. Convert opaque animations to 12-frame transparent to edit transparency.
- Retains original files, 410 × 502 display guide, online design catalog, transfer protocol, application ID and permanent signing certificate.
- Android build and offline JVM tests passed, including 266 resources from original and diagnostic BINs. Two diagnostic profiles were confirmed by the user on the watch; new imported animations and editor interaction still need mobile/device testing.
- GIF frames are sampled evenly; original per-frame timing is not exported. One animation layer per created face. Reduced detail may be used to fit native transfer size budget.
