"""原稿チェック：件数・重複・項目の型・例文の語数・表記揺れ。問題があれば終了コード1。"""
import re
import sys
from pathlib import Path

SRC = Path(__file__).parent / "src"
FIELDS = ["意味：", "例文：", "和訳：", "メモ："]
# 表記揺れ：左に一致したら NG（右が統一表記）
VARIANTS = {r"サーバ(?!ー)": "サーバー", r"ユーザ(?!ー)": "ユーザー", r"インタフェース": "インターフェース",
            r"デプロイを行": "デプロイする", r"リファクタリングする": "リファクタする"}

errors, words, phrases = [], [], []
for f in sorted(SRC.glob("0[1-9]_*.md")):
    text = f.read_text(encoding="utf-8")
    for pat, ok in VARIANTS.items():
        for m in re.finditer(pat, text):
            errors.append(f"{f.name}: 表記揺れ「{m.group()}」→「{ok}」")
    for block in re.split(r"^## ", text, flags=re.M)[1:]:
        head, *body = block.strip().split("\n")
        word = re.sub(r"（.*?）$", "", head).strip()
        (phrases if f.name.startswith("06") else words).append(word)
        lines = [l for l in body if l.strip() and not l.startswith("# ")]
        if [l[:3] for l in lines] != FIELDS:
            errors.append(f"{f.name}: {word}: 項目の型が違う")
            continue
        n = len(lines[1][3:].split())
        if n > 15:
            errors.append(f"{f.name}: {word}: 例文が{n}語（15語以内）")

for name, items, want in [("単語", words, 250), ("フレーズ", phrases, 50)]:
    if len(items) != want:
        errors.append(f"{name}が{len(items)}個（{want}個のはず）")
allw = [w.lower() for w in words + phrases]
errors += [f"重複: {w}" for w in sorted({w for w in allw if allw.count(w) > 1})]

print(f"単語 {len(words)} / フレーズ {len(phrases)}")
print("\n".join(errors) or "OK")
sys.exit(1 if errors else 0)
