#!/bin/sh
# Build slide decks and copy the PDFs into public/slides.
#   ./make.sh            all decks
#   ./make.sh exp3 exp7  only these
# Add --png to also write a PNG per slide to out/<exp>/png for checking.
# First time: npm install && npx playwright install chromium-headless-shell
set -e
cd "$(dirname "$0")"

PNG=""
DECKS=""
for a in "$@"; do
  if [ "$a" = "--png" ]; then PNG=1; else DECKS="$DECKS $a"; fi
done
[ -n "$DECKS" ] || DECKS="exp1 exp2 exp3 exp4 exp5 exp6 exp7 exp8 exp9 exp10"

for e in $DECKS; do
  # The published PDF keeps the experiment page's name, e.g. exp7-fragments.pdf
  pdf=$(ls ../public/slides/"$e"-*.pdf 2>/dev/null | head -1)
  [ -n "$pdf" ] || { echo "no public/slides/$e-*.pdf to replace" >&2; exit 1; }

  if [ -f "decks/$e.py" ]; then
    python3 build.py "decks/$e.py" "out/$e"        # generated deck
  else
    rm -rf "out/$e"; mkdir -p "out/$e"
    cp -R "decks/$e/project" "out/$e/"             # hand-written deck
    cp deck.css "out/$e/project/deck.css"
  fi

  if [ -n "$PNG" ]; then
    node render.mjs "out/$e" "out/$e.pdf" --png "out/$e/png"
  else
    node render.mjs "out/$e" "out/$e.pdf"
  fi
  cp "out/$e.pdf" "$pdf"
  echo "-> $pdf"
done
