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
