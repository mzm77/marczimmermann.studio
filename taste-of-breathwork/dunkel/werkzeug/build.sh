#!/usr/bin/env bash
# Baut dunkel/index.html aus der hellen Seite neu und packt das Upload-ZIP.
set -euo pipefail
cd "$(dirname "$0")/../.."          # taste-of-breathwork/
python3 dunkel/werkzeug/darkify.py index.html dunkel/index.html
python3 dunkel/werkzeug/post.py dunkel/index.html dunkel/werkzeug/layer.css
rm -f ../taste-of-breathwork-upload.zip
zip -qr ../taste-of-breathwork-upload.zip . -x 'ANLEITUNG.txt' -x 'taste-of-breathwork.md' -x 'dunkel/werkzeug/*'
echo "dunkel/index.html und taste-of-breathwork-upload.zip neu gebaut"
