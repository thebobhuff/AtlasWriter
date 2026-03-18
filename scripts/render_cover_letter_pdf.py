from __future__ import annotations

import argparse
import re
from pathlib import Path

from reportlab.lib.pagesizes import LETTER
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer


CONTACT_LINE_RE = re.compile(r"@|\d{3}[-.]\d{3}[-.]\d{4}|linkedin\.com|http|www\.", re.IGNORECASE)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Render a markdown cover letter to a compact one-page PDF.")
    parser.add_argument("source", help="Path to the markdown cover letter source file.")
    parser.add_argument("--output", help="Optional output PDF path. Defaults to the source path with .pdf extension.")
    return parser.parse_args()


def normalize_lines(text: str) -> list[str]:
    lines = [line.rstrip() for line in text.splitlines()]
    while lines and not lines[0].strip():
        lines.pop(0)
    return lines


def extract_titleless_lines(lines: list[str]) -> list[str]:
    if lines and lines[0].startswith("# "):
        return lines[1:]
    return lines


def build_story(lines: list[str]) -> list:
    styles = getSampleStyleSheet()
    name_style = ParagraphStyle(
        "Name",
        parent=styles["Heading1"],
        fontName="Helvetica-Bold",
        fontSize=16,
        leading=18,
        spaceAfter=3,
        alignment=1,
    )
    contact_style = ParagraphStyle(
        "Contact",
        parent=styles["BodyText"],
        fontName="Helvetica",
        fontSize=9.5,
        leading=11,
        spaceAfter=10,
        alignment=1,
    )
    body_style = ParagraphStyle(
        "Body",
        parent=styles["BodyText"],
        fontName="Times-Roman",
        fontSize=11,
        leading=13,
        spaceAfter=8,
    )
    salutation_style = ParagraphStyle(
        "Salutation",
        parent=body_style,
        fontName="Times-Bold",
        spaceAfter=6,
    )
    closing_style = ParagraphStyle(
        "Closing",
        parent=body_style,
        spaceAfter=2,
    )
    signature_style = ParagraphStyle(
        "Signature",
        parent=body_style,
        fontName="Times-Bold",
        spaceAfter=0,
    )

    content = [line for line in extract_titleless_lines(lines) if line.strip() or line == ""]
    if not content:
        raise ValueError("Cover letter source is empty.")

    story = []
    index = 0

    name = content[index].strip()
    story.append(Paragraph(escape_text(name), name_style))
    index += 1

    contact_parts = []
    while index < len(content):
        stripped = content[index].strip()
        if not stripped:
            index += 1
            break
        if CONTACT_LINE_RE.search(stripped):
            contact_parts.append(stripped)
            index += 1
            continue
        break
    if contact_parts:
        compact_contact = " | ".join(part for part in contact_parts if part)
        story.append(Paragraph(escape_text(compact_contact), contact_style))

    closing_seen = False
    while index < len(content):
        stripped = content[index].strip()
        index += 1
        if not stripped:
            continue
        if stripped == "Sincerely,":
            story.append(Spacer(1, 0.06 * inch))
            story.append(Paragraph(escape_text(stripped), closing_style))
            closing_seen = True
            continue
        style = body_style
        if stripped.startswith("Dear "):
            style = salutation_style
        elif closing_seen:
            style = signature_style
        story.append(Paragraph(escape_text(stripped), style))

    return story


def escape_text(text: str) -> str:
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )


def page_count(pdf_path: Path) -> int:
    data = pdf_path.read_bytes()
    return len(re.findall(rb"/Type\s*/Page\b", data))


def render_pdf(source_path: Path, output_path: Path) -> int:
    lines = normalize_lines(source_path.read_text(encoding="utf-8"))
    story = build_story(lines)
    document = SimpleDocTemplate(
        str(output_path),
        pagesize=LETTER,
        leftMargin=0.72 * inch,
        rightMargin=0.72 * inch,
        topMargin=0.55 * inch,
        bottomMargin=0.55 * inch,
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
    if pages > 1:
        raise SystemExit("Rendered cover letter exceeds one page. Shorten the source or reduce content.")


if __name__ == "__main__":
    main()