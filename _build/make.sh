#!/bin/sh
# Rebuild the yahalomart preview site from scratch.
# Needs: python3 with Pillow. Images are re-downloaded from the live site.
set -e
cd "$(dirname "$0")"
python3 dl.py        # downloads the source images into img/
python3 build.py     # resizes images, builds the gallery index into out/
python3 gen.py       # writes the 11 HTML pages into out/
cp style.css site.js out/
echo "done: out/ is the site"
