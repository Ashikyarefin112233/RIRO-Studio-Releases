# RIRO Studio v0.36 — Gallery management

- Get face imports the verified watch face directly into Saved on the phone without a confirmation prompt. Stay in the gallery; Open launches the editor.
- Back returns one screen at a time, including the originating gallery page and scroll position.
- Removed gallery search and global connection controls. Watch connection is now in Settings.
- Owner-only Delete removes the chosen Studio BIN, its preview, and catalog entry in one non-forced GitHub commit; then removes the matching local saved copy and cache. Edited copies are preserved. The owner must configure a fine-grained token for RIRO-Studio-Releases only, Contents read/write, in Settings. Credentials are protected by Android Keystore and never embedded in the APK.
- Android build, mocked deletion unit tests, and existing JVM regression workflow passed. Same permanent signing certificate. Actual phone interaction and authenticated live deletion require device validation; no real catalog face was deleted during testing.
