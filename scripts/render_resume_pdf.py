from __future__ import annotations

import argparse
import re
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer


SECTION_RE = re.compile(r"^##\s+(.*)$")
SUBSECTION_RE = re.compile(r"^###\s+(.*)$")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Render a markdown executive resume to PDF.")
    parser.add_argument("source", help="Path to the markdown resume source file.")
    parser.add_argument("--output", help="Optional output PDF path. Defaults to the source path with .pdf extension.")
    return parser.parse_args()


def escape_text(text: str) -> str:
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def page_count(pdf_path: Path) -> int:
    return len(re.findall(rb"/Type\s*/Page\b", pdf_path.read_bytes()))


def build_story(lines: list[str]) -> list:
    styles = getSampleStyleSheet()
    name_style = ParagraphStyle(
        "Name",
        parent=styles["Heading1"],
        fontName="Helvetica-Bold",
        fontSize=18,
        leading=20,
        alignment=1,
        spaceAfter=4,
    )
    contact_style = ParagraphStyle(
        "Contact",
        parent=styles["BodyText"],
        fontName="Helvetica",
        fontSize=9.5,
        leading=11,
        alignment=1,
        spaceAfter=10,
    )
    headline_style = ParagraphStyle(
        "Headline",
        parent=styles["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=11.5,
        leading=13,
        alignment=1,
        textColor=colors.HexColor("#1f3a5f"),
        spaceAfter=10,
    )
    section_style = ParagraphStyle(
        "Section",
        parent=styles["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=10.5,
        leading=12,
        textColor=colors.HexColor("#1f3a5f"),
        spaceBefore=6,
        spaceAfter=4,
    )
    subsection_style = ParagraphStyle(
        "Subsection",
        parent=styles["BodyText"],
        fontName="Helvetica-Bold",
        fontSize=10,
        leading=12,
        spaceBefore=5,
        spaceAfter=2,
    )
    body_style = ParagraphStyle(
        "Body",
        parent=styles["BodyText"],
        fontName="Times-Roman",
        fontSize=10.5,
        leading=12.5,
        spaceAfter=5,
    )
    bullet_style = ParagraphStyle(
        "Bullet",
        parent=body_style,
        leftIndent=12,
        firstLineIndent=-8,
        bulletIndent=0,
        spaceAfter=4,
    )

    story = []
    content = [line.rstrip() for line in lines]
    while content and not content[0].strip():
        content.pop(0)
    if not content:
        raise ValueError("Resume source is empty.")

    name = content.pop(0).lstrip("# ").strip()
    story.append(Paragraph(escape_text(name), name_style))

    if content and content[0].strip():
        story.append(Paragraph(escape_text(content.pop(0).strip()), contact_style))
    while content and not content[0].strip():
        content.pop(0)

    if content:
        headline_line = content.pop(0)
        headline = headline_line.replace("## ", "", 1).strip() if headline_line.startswith("## ") else headline_line.strip()
        story.append(Paragraph(escape_text(headline), headline_style))
    while content and not content[0].strip():
        content.pop(0)

    for line in content:
        stripped = line.strip()
        section_match = SECTION_RE.match(stripped)
        subsection_match = SUBSECTION_RE.match(stripped)

        if section_match:
            story.append(Paragraph(escape_text(section_match.group(1)), section_style))
            continue
        if subsection_match:
            story.append(Paragraph(escape_text(subsection_match.group(1)), subsection_style))
            continue
        if not stripped:
            story.append(Spacer(1, 0.03 * inch))
            continue
        if stripped.startswith("- "):
            story.append(Paragraph(f"• {escape_text(stripped[2:])}", bullet_style))
            continue
        story.append(Paragraph(escape_text(stripped), body_style))
    return story


def render_pdf(source_path: Path, output_path: Path) -> int:
    story = build_story(source_path.read_text(encoding="utf-8").splitlines())
    document = SimpleDocTemplate(
        str(output_path),
        pagesize=LETTER,
        leftMargin=0.62 * inch,
        rightMargin=0.62 * inch,
        topMargin=0.5 * inch,
        bottomMargin=0.5 * inch,
    )
    document.build(story)
    return page_count(output_path)


def main() -> None:
    args = parse_args()
    source_path = Path(args.source)
    output_path = Path(args.output) if args.output else source_path.with_suffix(".pdf")
    pages = render_pdf(source_path, output_path)
    print(output_path)
    print(f"PAGE_COUNT={pages}")


if __name__ == "__main__":
    main()