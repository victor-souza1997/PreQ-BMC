#!/usr/bin/env bash
# Render the deck to PDF + PNG for visual checks. Usage: build/render.sh <soffice> <outdir>
set -euo pipefail
SOFFICE=${1:-soffice}; OUT=${2:-render}; DECK=${3:-SBESC2026_SSV_PreQ-BMC_v5}
mkdir -p "$OUT"
"$SOFFICE" -env:UserInstallation=file://$(mktemp -d) --headless --convert-to pdf --outdir "$OUT" "$DECK.pptx" >/dev/null 2>&1
rm -f "$OUT"/slide-*.png
pdftoppm -png -r 110 "$OUT/$DECK.pdf" "$OUT/slide"
