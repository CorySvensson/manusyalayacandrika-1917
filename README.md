# Manuṣyālayacandrikā: the 1917 Trivandrum Sanskrit Series print, transcribed letter by letter from the page images

**Version 0.9: public review draft.** Corrections are welcome (see "Report a correction" below). Version 1.0 follows an independent human proofreading.

**Series:** one of the Akṣara Editions, Sanskrit texts transcribed letter by letter from public-domain prints: https://github.com/CorySvensson/sanskrit-akshara-editions

> न जायते म्रियते वा विपश्चिन् नायं कुतश्चिन् न बभूव कश्चित् ।\
> अजो नित्यः शाश्वतोऽयं पुराणो न हन्यते हन्यमाने शरीरे ॥
>
> na jāyate mriyate vā vipaścin nāyaṃ kutaścin na babhūva kaścit |\
> ajo nityaḥ śāśvato 'yaṃ purāṇo na hanyate hanyamāne śarīre ||
>
> *The knowing self is not born and does not die. It came from nowhere and became no one. Unborn, eternal, everlasting, ancient, it is not slain when the body is slain.*

> *These editions are dedicated to Śiva and Śakti, who answered me in a time of need when all I had to offer was a plea for help. To the sages who first taught these words, the gurus who passed them on, the scribes who copied them leaf by leaf, and the families, temples and libraries who kept them safe over the centuries, so that we may read them today. To my family, who gave me the time and space to do this work. And to those who have passed from this life into the next: not lost, only gone on ahead.*
>
> *May all who read them find the same grace.*

**By:** Cory Svensson, computer engineer and independent researcher. Contact: C.J.Svensson@proton.me. ORCID: https://orcid.org/0009-0007-1628-6065.

## What this is
A letter-by-letter transcription of the Manuṣyālayacandrikā ("moonlight on human dwellings"), the Kerala treatise on building houses (site testing, orientation, the vāstu grid and its deities, units of measure, the proportion formulas, plinth, pillars, beams, roof, doors, wells, outbuildings), as printed in Trivandrum Sanskrit Series LVI (Trivandrum: Government Press, 1917), edited by T. Gaṇapati Śāstrī (died 1926). Library catalogues ascribe the work to Nīlakaṇṭha. The print is in the public domain.

All seven chapters are transcribed: 246 verses, the title, the chapter headings and the colophons. The editor's footnotes (readings of his manuscripts क, ख, ग) are kept in `established/text.json`. The English and Sanskrit title pages, the preface and the publisher's list are not transcribed.

It records what is printed. Misprints stay as printed. Those found where the two passes differed are listed in `compare/decisions.tsv` (for example सवसारा- for सर्वसारा-, नदुपरि for तदुपरि). The edition prints verse numbers only for some verses; the numbering is continuous, so a verse's number can be counted from its position (the printed number is in `printed_number`; most unnumbered verses give the counted number in `notes`). It is not a translation and not a critical edition.

The git history of this repository is part of the evidence: every transcription step was committed as it was made (rules in `PROTOCOL.md`, fixed before the first transcription commit).

## Files
- `release/`: the text in Devanagari and IAST (without the footnote figures).
- `established/text.json`: every unit with its scan page, printed page, the editor's footnotes, doubts raised by either reader, and the decisions that settled it.
- `passA/`, `passB/`: the two independent transcriptions, each with its method and the crops it used.
- `compare/`: the machine comparison of the two passes, every difference settled from the page image (`decisions.tsv`, `footnotes.tsv`, crops), the conventions and the scripts.
- `source/SHA256.txt`: the fingerprint of the scan used: an image-only PDF assembled from the page images (JPEG 2000) of Internet Archive item `in.ernet.dli.2015.281062`; the archive's OCR layer was not used.

## How to check any unit yourself
1. Download the page images (`2015.281062.The-Manushyalaya_jp2.zip`) of `in.ernet.dli.2015.281062` from the Internet Archive and rebuild the PDF with `python3 tools/build_scan.py FOLDER`; compare with `source/SHA256.txt` (the checksum can differ with the imaging library version: the page images are the evidence).
2. Look up the unit in `established/text.json`; open the scan at `scan_page` and read it against our text.
3. To rebuild from the two passes: `python3 compare/diff_passes.py`, `python3 compare/tools/establish.py`, `python3 compare/tools/export_text.py`.

## How the text was settled
The two passes were compared by script word by word: about 3,340 words each, 77 differences, all settled from close-ups of the page (`compare/decisions.tsv`, crops in `compare/crops/`): 27 for pass A, 48 for pass B, one form read by neither pass and one split between them. Where the passes placed or read an editor's footnote differently, the page decides (`compare/footnotes.tsv`, 25 units).

## Limits
- Both passes were made by the same AI system (Claude, an Anthropic model), run as two separate sessions without access to each other's output, under the author's direction. Independence is procedural. An outside human proofreader is the condition for version 1.0.
- Many units carry a recorded doubt (`uncertain` in `established/text.json`), mostly faint or broken type. Four akṣaras lost in the binding margin (scan p. 18: [या]वत्, [म]र्यादा-) or too faint to read (scan p. 28: [उत्त]रादेः) are supplied by sense in square brackets.
- The other Internet Archive scan catalogued under this title (`in.ernet.dli.2015.281060`) holds a different work, so no second copy of the print could be compared.
- A few footnote figures could not be seen on the page (units 31, 61 (figure 2), 75, 108, 139, 150, 168, 192); there the figure is placed by sense near the letters the variant concerns, the unit's `uncertain` list says so, and the position is approximate. In unit 67 the footnote is attached by sense with no figure in the verse.
- Pass A planned a separate self-check of its own reading; it was not run, and the comparison with pass B took its place. Neither pass kept the every-5-verses commit rule of `PROTOCOL.md` exactly: commits hold 1 to 9 verses, most 5 to 7 (see the git history).
- The scan PDF itself (`source/scan.pdf`) is not in the repository; rebuild it from the Internet Archive page images (below).
- No outside e-text was used.

## Report a correction
Give the unit number and scan page, and what the page shows. Every accepted correction is listed in `CHANGELOG.md` with its evidence.

## Licence and citation
Transcription, notes and audit files: Creative Commons Attribution 4.0 International (CC BY 4.0), see `LICENSE`. The 1917 print itself is public domain.

**How to credit**: "Transcription: Cory Svensson, Akṣara Editions (https://github.com/CorySvensson/manusyalayacandrika-1917), CC BY 4.0". How to cite in scholarship: `CITATION.cff`.
