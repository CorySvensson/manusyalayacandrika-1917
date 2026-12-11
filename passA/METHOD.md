# Pass A: method

- Start: 2026-12-11
- Input: source/scan.pdf (56 pages, image-only), SHA-256 checked against source/SHA256.txt.
- Tools: pdftoppm (page rendering; low-dpi contact sheets, 300 dpi page images, 400 dpi crops via tools/crop_a.sh), PIL (contact sheets, crop viewing). No OCR, no text layer, no e-text.
- Workflow: each text page rendered at 300 dpi and read in horizontal strips; doubtful places read again from a 400 dpi crop; one record per verse added with tools/add_record.py; commit every 5 verses.

## Record format
{"n": running number, "kind": "verse" | "colophon" | "heading", "chapter": adhyāya number, "printed_number": the printed verse number (ASCII digits), "deva": the verse as printed (Devanāgarī, line breaks as printed), "scan_page": [..], "printed_page": "..", "footnotes": [editor's footnote text, as printed, keyed to the verse], "uncertain": [..], "notes": [..]}

## Page extent
(filled in as read)

## Decision log
- 2026-12-11: the protocol allowed the second DLI scan (in.ernet.dli.2015.281060) for damaged pages. Its page images show a different work (a Navya-Nyāya text, running heads 'vyāptivādaḥ'); it is mislabelled and is not used. Faint places are read from the original jp2 page images of 281062 with contrast enhancement (crops kept) and marked uncertain.
- Verses with no printed number are recorded with printed_number null; the edition numbers only some verses, but its numbering is continuous, so the missing numbers can be inferred and are noted in each record.
- Editor's footnotes (variant readings from MSS क, ख, ग) are kept in the record's footnotes field; editor's notes marked * and bracketed queries printed in the verse line are kept as printed and flagged in notes.
