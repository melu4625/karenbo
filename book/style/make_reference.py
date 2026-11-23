"""Word版のデザイン（style/reference.docx）を作る。pandoc の既定テンプレートにスタイルを足す。
使い方: python3 style/make_reference.py  （build.sh から自動で呼ばれる）"""
import subprocess
import sys
from pathlib import Path

from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor

OUT = Path(__file__).parent / "reference.docx"
TEAL, GRAY = RGBColor(0x0F, 0x76, 0x6E), RGBColor(0x5B, 0x6B, 0x7C)
JA_FONT = "游ゴシック"  # Windows/Mac の Word に標準で入っている

OUT.write_bytes(subprocess.run(["pandoc", "--print-default-data-file", "reference.docx"],
                               check=True, capture_output=True).stdout)
doc = Document(OUT)
styles = doc.styles


def get(name, kind):
    try:
        return styles[name]
    except KeyError:
        return styles.add_style(name, kind)


def font(style, size=None, bold=None, color=None, ja=JA_FONT):
    f = style.font
    if size: f.size = Pt(size)
    if bold is not None: f.bold = bold
    if color: f.color.rgb = color
    rpr = style.element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = rpr.makeelement(qn("w:rFonts"), {})
        rpr.append(rfonts)
    for k in ("w:eastAsia", "w:ascii", "w:hAnsi"):
        rfonts.set(qn(k), ja)
    for k in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme"):
        rfonts.attrib.pop(qn(k), None)


def spacing(style, before=0, after=4, line=1.5):
    pf = style.paragraph_format
    pf.space_before, pf.space_after, pf.line_spacing = Pt(before), Pt(after), line


P, C = WD_STYLE_TYPE.PARAGRAPH, WD_STYLE_TYPE.CHARACTER
for name in ("Normal", "Body Text", "First Paragraph", "Compact"):
    s = get(name, P); font(s, 10.5); spacing(s, 0, 6)
s = get("Title", P); font(s, 28, True)
s = get("Subtitle", P); font(s, 13, False, GRAY)
s = get("Heading 1", P); font(s, 20, True); spacing(s, 0, 18); s.paragraph_format.page_break_before = True
s = get("Heading 2", P); font(s, 16, True); spacing(s, 18, 4, 1.2); s.paragraph_format.keep_with_next = True

for name, size, bold, color in [("Meaning", 10.5, False, None), ("Example", 11.5, True, None),
                                ("Translation", 10.5, False, None), ("Memo", 9.5, False, GRAY)]:
    s = get(name, P); s.base_style = styles["Normal"]; font(s, size, bold, color); spacing(s, 0, 3)
    s.paragraph_format.keep_with_next = name != "Memo"
s = styles["Memo"]; spacing(s, 4, 6)

for name, size, bold, color in [("Label", 8, True, TEAL), ("Chapter Number", 11, True, TEAL),
                                ("Entry Number", 8, False, GRAY), ("Part of Speech", 9, False, GRAY)]:
    s = get(name, C); font(s, size, bold, color)

doc.save(OUT)
print(f"wrote {OUT}", file=sys.stderr)
