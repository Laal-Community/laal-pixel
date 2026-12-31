#!/bin/sh
# Local build: bitmap sources -> UFO -> TTF (+WOFF2). CI uses `gftools builder sources/config.yaml`.
set -e
python3 sources/build_ufo.py
python3 -m fontmake -u sources/LaalPixel-Regular.ufo -o ttf --output-path fonts/ttf/LaalPixel-Regular.ttf
python3 -c "from fontTools.ttLib import TTFont; f=TTFont('fonts/ttf/LaalPixel-Regular.ttf'); f.flavor='woff2'; f.save('fonts/webfonts/LaalPixel-Regular.woff2')" 2>/dev/null || true
