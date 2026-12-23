"""Render docs/writeup.md to docs/writeup.pdf (T-032).

Minimal markdown subset for a 1-2 page artifact: #/## headings, - bullets,
![img](path) figures, | tables (monospace), plain paragraphs. Core latin-1
fonts only, so unicode is ASCII-sanitized first.

Usage:  python docs/make_writeup_pdf.py
"""

from pathlib import Path

import fpdf
from fpdf import XPos, YPos

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "docs" / "writeup.md"
OUT = ROOT / "docs" / "writeup.pdf"

SUB = {
    "—": "-", "–": "-", "×": "x", "≈": "~", "≥": ">=", "≤": "<=",
    "’": "'", "“": '"', "”": '"', "→": "->", "·": "-",
}


def clean(s):
    for k, v in SUB.items():
        s = s.replace(k, v)
    return s.encode("latin-1", "replace").decode("latin-1")


def mc(pdf, text, h=5, font=("Helvetica", "", 10)):
    """multi_cell with an explicit left/next cursor (fpdf2 defaults drift)."""
    pdf.set_font(*font)
    pdf.multi_cell(0, h, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT)


def main():
    pdf = fpdf.FPDF(format="A4")
    pdf.set_auto_page_break(True, 18)
    pdf.add_page()

    for line in clean(SRC.read_text(encoding="utf-8")).splitlines():
        if not line.strip():
            pdf.ln(2)
            continue
        if line.startswith("!["):                      # figure
            path = line.split("](", 1)[1].rstrip(")")
            img = (ROOT / "docs" / path) \
                if not Path(path).is_absolute() else Path(path)
            pdf.image(str(img), w=170)
            pdf.set_x(pdf.l_margin)
            pdf.ln(3)
        elif line.startswith("## "):
            mc(pdf, line[3:], 6, ("Helvetica", "B", 12))
        elif line.startswith("# "):
            mc(pdf, line[2:], 8, ("Helvetica", "B", 16))
            pdf.ln(2)
        elif line.startswith("|"):                     # table: monospace rows
            mc(pdf, line, 4, ("Courier", "", 8))
        elif line.startswith("- "):
            mc(pdf, "  " + line)
        else:
            mc(pdf, line)

    pdf.output(str(OUT))
    print("wrote", OUT)


if __name__ == "__main__":
    main()