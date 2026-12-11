# Pass B method log

- Start: 2026-12-11T14:20:21-05:00
- Input check: `sha256sum source/scan.pdf` = 63db8902e42eb3e4ccb4c76421d6cc87a38a07473447477012b5b37d6b44d5c5, matches source/SHA256.txt.
- Tools: pdftoppm (tools/render.sh) for page images at 300 dpi; ImageMagick for strip cutting / montage; tools/crop_b.sh for 400-dpi crops; reading by eye only (no OCR); records saved with tools/add_record.py after each unit.
- passA/ was not opened, listed or read.

## Decision log
- Typography: the space before a daṇḍa is normalised to one space (' ।', ' ॥'); where the print sets ॥N॥ without spaces it is kept so. Line breaks as printed; a hyphen at a line end is kept as '-'.
- Scan p. 18: two lines begin in the gutter and lose their first akṣara (conjecture recorded in 'uncertain'). The second DLI scan was not consulted (not needed for page images elsewhere; letters supplied only as flagged conjecture).
- Self-check (scan p. 13): the ligature of reph + ऋ (निर्ऋति, नैर्ऋत) is one sort in this fount; transcribed uniformly as र्ऋ. Records 246, 251, 253, 254, 256 first had रृ and were changed to र्ऋ.
- Self-check, record 41: "सुविहितमिह" -> "सुविहितामिह" (long ā after hita on scan p. 16).
- Self-check, record 44: "धात्रीतलेऽब्ध्यंशिनि मानुषाख्यं" -> "धात्रीतलेऽब्ध्यंशिनि, मानुषाख्यं" (comma printed after aṃśini).
- Self-check, record 52: footnote 'लतं वा' -> 'लतं बा' (scan p. 17 foot).
- Self-check, record 71: "करकिष्कुवरत्नि" -> "करकिष्क्वरत्नि" (ligature is ष्क्व, no u-sign, scan p. 21).
- Self-check, record 92: "पादुकयुगलाव्ध्यधिको" -> "पादुकयुगलावधिको" (self-check: no ya after dh, scan p. 24).
- Self-check, record 107: "वितानविहतायामं" -> "विताननिहतायामं" (self-check crop p26_vihata: नि, not वि).
- Self-check, record 128: "शुद्राद्यागम" -> "शूद्राद्यागम" (self-check: long ū visible, scan p. 29).
- Self-check, record 141: "कश्चिच्चतुःशाल" -> "क्वचिच्चतुःशाल" (self-check crop p31_kvacit: क्व ligature, not कश्).
- Self-check, record 150: footnote read 'न्तर्वितौ' (was 'न्तर्विते').
- Self-check, record 158: "द्व्यङ्गुलोच्चोनितम्" -> "द्वित्र्यङ्गुलोच्चोनितम्" (self-check crop p34_dvitrya: द्वि + त्र्य).
- Self-check: the कॢप्त ligature (scan pp. 36-37, 46) shows no separate प; kept as कॢप्त and flagged in record 168.
- Self-check, record 195: "ग्रेघान्याम्" -> "ग्रेधान्याम्" (self-check crop p40_dhanya: ध).
- Self-check, record 197: "कोटिलुपाग्रकल्पितशिखा" -> "कोटिलुपाग्रकल्पिताशिखा" (self-check crop p40_kalpita: long ā).
- Self-check, record 197: "लुपाग्रकल्पितशिखा तस्मा" -> "लुपाग्रकल्पिताशिखा तस्मा" (self-check p40: long ā in line 3 as well).
- Self-check, record 218: "शरगिरि" -> "शरागिरि" (self-check crop p44_sara2: शरा clearly printed).
- Self-check, record 223: "भुजङ्गमपतङ्गाढ्यौ" -> "भुवङ्गमपतङ्गाढ्यौ" (self-check p45: व printed, not ज).
- Self-check, record 224: "स्त्वेष्टायामो" -> "स्वेष्टायामो" (self-check p45: स्वे).
- Self-check, record 232: "सम्प्रकॢप्त" -> "सम्प्रक्लृप्त" (self-check crop p46_klpta: क + लृ + प्त printed separately).
- Self-check, record 232: "रससप्तांशकात्तायतं" -> "रससप्तादंशकात्तायतं" (self-check crop p46_sapta: ता + द with a hook below, then ंश).
