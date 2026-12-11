# Pass B method log

- Start: 2026-12-11T14:20:21-05:00
- Input check: `sha256sum source/scan.pdf` = 63db8902e42eb3e4ccb4c76421d6cc87a38a07473447477012b5b37d6b44d5c5, matches source/SHA256.txt.
- Tools: pdftoppm (tools/render.sh) for page images at 300 dpi; ImageMagick for strip cutting / montage; tools/crop_b.sh for 400-dpi crops; reading by eye only (no OCR); records saved with tools/add_record.py after each unit.
- passA/ was not opened, listed or read.

## Decision log
- Typography: the space before a daṇḍa is normalised to one space (' ।', ' ॥'); where the print sets ॥N॥ without spaces it is kept so. Line breaks as printed; a hyphen at a line end is kept as '-'.
- Scan p. 18: two lines begin in the gutter and lose their first akṣara (conjecture recorded in 'uncertain'). The second DLI scan was not consulted (not needed for page images elsewhere; letters supplied only as flagged conjecture).
