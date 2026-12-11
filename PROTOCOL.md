# Clean-room transcription protocol (public history from the first commit)

This repository is built so that its ENTIRE git history can be published. Rules, fixed before the first transcription commit:

1. **Inputs.** The only input is `source/scan.pdf`, the public-domain scan of Trivandrum Sanskrit Series LVI, the Manuṣyālayacandrikā (Trivandrum: Government Press, 1917; edited by T. Gaṇapati Śāstrī), made from the page images of Internet Archive item `in.ernet.dli.2015.281062` (the JPEG 2000 page images only, assembled into an image-only PDF; the archive's OCR text layer is not used). SHA-256 in `source/SHA256.txt`. A second scan of the same print (`in.ernet.dli.2015.281060`) may be consulted, as page images only, where a page of the first scan is damaged; every such use is logged.
2. **Two passes, separated.** `passA/` and `passB/` are made in separate sessions, each without access to the other's files (the second starts only after the first is finished and is given only the scan). Each pass commits every 5 verses.
3. **Nothing private enters history.** Relative paths only; no absolute local paths; no names of other projects; no third-party texts. Author identity on every commit: the author's public name and a non-personal address.
4. **Comparison.** `compare/` diffs the two passes by script and settles every difference from the page image, keeping each image crop and a one-line decision.
5. **Outside check, kept outside.** Any comparison with third-party e-texts is run outside this repository; only our own decisions (verse, scan page, what the page shows) are committed here, never their text.
6. **Disclosure.** The passes are made by an AI model under the author's direction; this is stated in the README. Independence is procedural. Version 1.0 requires an outside human proofreader.
7. **No OCR.** Every letter is read by eye from page images; no OCR engine is run on the scan in either pass.

**Scope of this repository:** the verses of the Manuṣyālayacandrikā with the work's own chapter colophons, and the editor's footnotes that report manuscript readings (kept in a separate field of each record, marked as edition matter). The English and Sanskrit title pages, the editor's preface, any index and the running heads are not transcribed.

**Rights check (2026-12-11):** title page read as an image (scan p. 1): "Trivandrum Sanskrit Series. No. LVI. The Manushyâlayachandrikâ. Edited by T. Ganapati Sâstrî, Curator of the Department for the publication of Sanskrit Manuscripts, Trivandrum. Published under the authority of the Government of His Highness the Maharajah of Travancore. Trivandrum: printed by the Superintendent, Government Press, 1917." The preface is signed "Trivandrum, 18th May 1917, T. Ganapati Sâstrî". The editor died in 1926; the text is pre-modern. Public domain in Canada (and, as a 1917 publication, in the United States).
