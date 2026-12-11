#!/usr/bin/env python3
"""tools/build_scan.py: rebuild source/scan.pdf from the page images of Internet Archive item in.ernet.dli.2015.281062
(file 2015.281062.The-Manushyalaya_jp2.zip, unpacked into a folder given as the first argument). Grayscale, 300 dpi, one page
per image, no text layer. The SHA-256 of the result may differ with the PIL version; the page images are the evidence.
Usage: python3 tools/build_scan.py JP2_FOLDER"""
import glob, sys
from PIL import Image
fs = sorted(glob.glob(sys.argv[1].rstrip('/') + '/**/*.jp2', recursive=True))
ims = [Image.open(f).convert('L') for f in fs]
ims[0].save('source/scan.pdf', save_all=True, append_images=ims[1:], resolution=300, quality=85)
print(len(ims), 'pages')
