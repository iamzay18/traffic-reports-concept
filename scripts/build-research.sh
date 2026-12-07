#!/bin/sh
# Rebuilds research/*.html from the markdown sources. Run from the repo root.
set -e
for name in evidence-summary post-log; do
  npx -y marked@15 --gfm -i "research/$name.md" -o "/tmp/$name.body.html"
done
python3 scripts/wrap-research.py
