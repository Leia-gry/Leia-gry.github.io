#!/bin/bash
# Wdrożenie: work -> repo leia-gry.github.io, ASSET_V = skrót grafik, BUILD_ID = data, commit + push
set -e
MSG="$1"; W=/home/claude/work; R=/home/claude/leia-gry.github.io
cd $W
AV=$(cat svgatlas.json svgatlas_*.webp *.png *.webp 2>/dev/null | sha1sum | cut -c1-8)
BID=$(TZ=Europe/Warsaw date +"%d.%m %H:%M")
# usuń stare strony atlasu w repo (liczba stron może się zmienić)
rm -f $R/svgatlas_*.webp
cp -f *.png *.webp svgatlas.json sw.js phaser.min.js .nojekyll $R/ 2>/dev/null || true
python3 - "$AV" "$BID" <<'P'
import sys,re
av,bid=sys.argv[1],sys.argv[2]
s=open('/home/claude/work/index.html').read()
assert "/*ASSETV*/'dev'" in s and "/*BUILDID*/'dev'" in s
s=s.replace("/*ASSETV*/'dev'","/*ASSETV*/'%s'"%av).replace("/*BUILDID*/'dev'","/*BUILDID*/'%s'"%bid)
open('/home/claude/leia-gry.github.io/index.html','w').write(s)
P
cd $R
git add -A
git commit -q -m "$MSG

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_0158dzXskpEy9ZqEt3TczTdn"
git push -q origin main
echo "OK $AV $BID $(git log --oneline -1)"
