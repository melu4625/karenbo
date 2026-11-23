#!/usr/bin/env bash
# 原稿チェック → 表紙・Wordテンプレート作成 → EPUB と Word を book/out/ に出力
set -euo pipefail
cd "$(dirname "$0")"
python3 check.py
NODE_PATH="$(npm root -g)" node style/make_cover.js
python3 style/make_reference.py
mkdir -p out
opts=(metadata.yaml src/*.md -f markdown+hard_line_breaks --toc --toc-depth=1
      --lua-filter=style/entry.lua -M toc-title=目次)
pandoc "${opts[@]}" --css=style/epub.css --epub-cover-image=cover.jpg -o out/engineer-eitango.epub
pandoc "${opts[@]}" --reference-doc=style/reference.docx -o out/engineer-eitango.docx
ls -la out cover.jpg
