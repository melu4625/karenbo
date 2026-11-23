#!/usr/bin/env bash
# 原稿チェック → EPUB と Word を book/out/ に出力
set -euo pipefail
cd "$(dirname "$0")"
python3 check.py
mkdir -p out
opts=(metadata.yaml src/*.md -f markdown+hard_line_breaks --toc --toc-depth=1)
[ -f cover.jpg ] && opts+=(--epub-cover-image=cover.jpg)
pandoc "${opts[@]}" -o out/engineer-eitango.epub
pandoc "${opts[@]}" -o out/engineer-eitango.docx
ls -la out
