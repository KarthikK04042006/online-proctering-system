#!/usr/bin/env python3
"""Generate placeholder screenshots and convert REPORT.md into REPORT.pdf.

This script creates simple PNG placeholders for the screenshots referenced
in REPORT.md, then lays out the markdown text into a simple PDF using
reportlab. It does not attempt full markdown rendering, but preserves
structure and embeds the placeholder images.
"""
import os
import textwrap
from pathlib import Path

from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader

try:
    from PIL import Image, ImageDraw, ImageFont
except Exception:
    Image = None


ROOT = Path(__file__).resolve().parents[1]
REPORT_MD = ROOT / "REPORT.md"
OUT_PDF = ROOT / "REPORT.pdf"
IMG_DIR = ROOT / "report_images"


def ensure_images():
    IMG_DIR.mkdir(exist_ok=True)
    images = {
        "admin_dashboard.png": "Admin Dashboard (placeholder) — captured by assistant",
        "student_exam_view.png": "Student Exam View (placeholder) — captured by assistant",
        "frame_analysis_example.png": "Frame Analysis Example (placeholder) — captured by assistant",
    }

    for name, text in images.items():
        path = IMG_DIR / name
        if path.exists():
            continue
        # Create a simple image with PIL
        if Image is None:
            # If PIL not available, skip image creation
            continue
        img = Image.new("RGB", (1200, 800), color=(245, 245, 245))
        draw = ImageDraw.Draw(img)
        try:
            # Try to use a default truetype font
            font = ImageFont.truetype("arial.ttf", 36)
        except Exception:
            font = ImageFont.load_default()
        # Draw border
        draw.rectangle([(10, 10), (1190, 790)], outline=(100, 100, 100), width=3)
        # Draw text
        lines = textwrap.wrap(text, width=40)
        y = 360
        for line in lines:
            w, h = draw.textsize(line, font=font)
            draw.text(((1200 - w) / 2, y), line, fill=(30, 30, 30), font=font)
            y += h + 6
        img.save(path)


def md_to_pdf():
    if not REPORT_MD.exists():
        raise FileNotFoundError(f"{REPORT_MD} not found")

    text = REPORT_MD.read_text(encoding="utf-8")

    c = canvas.Canvas(str(OUT_PDF), pagesize=A4)
    width, height = A4
    margin = 50
    max_width = width - 2 * margin

    # Title
    title = "Online Proctoring System — Project Report"
    c.setFont("Helvetica-Bold", 18)
    c.drawString(margin, height - margin, title)

    # Prepare body text
    body = text.splitlines()
    y = height - margin - 30
    c.setFont("Helvetica", 10)
    wrapper = textwrap.TextWrapper(width=100)

    for line in body:
        line = line.rstrip()
        # Handle image markdown lines
        if line.strip().startswith("![") and ")(" in line and line.strip().endswith(")"):
            # extract filename
            try:
                path = line.split("(", 1)[1].rstrip(")")
                img_path = ROOT / path
                if img_path.exists():
                    # Insert image with aspect ratio fit
                    img = ImageReader(str(img_path))
                    iw, ih = img.getSize()
                    scale = min(max_width / iw, 300 / ih, 1)
                    draw_w = iw * scale
                    draw_h = ih * scale
                    if y - draw_h < margin:
                        c.showPage()
                        y = height - margin
                        c.setFont("Helvetica", 10)
                    c.drawImage(img, margin, y - draw_h, width=draw_w, height=draw_h)
                    y = y - draw_h - 20
                    continue
            except Exception:
                pass

        # blank line -> paragraph break
        if not line.strip():
            y -= 8
            if y < margin + 100:
                c.showPage()
                y = height - margin
                c.setFont("Helvetica", 10)
            continue

        # Headings
        if line.startswith("#"):
            level = len(line) - len(line.lstrip('#'))
            text_line = line.lstrip('#').strip()
            if level == 1:
                c.setFont("Helvetica-Bold", 14)
                wrapped = [text_line]
            else:
                c.setFont("Helvetica-Bold", 12)
                wrapped = wrapper.wrap(text_line)
        else:
            c.setFont("Helvetica", 10)
            wrapped = wrapper.wrap(line)

        for wl in wrapped:
            if y < margin + 50:
                c.showPage()
                y = height - margin
                c.setFont("Helvetica", 10)
            c.drawString(margin, y, wl)
            y -= 12

    c.showPage()
    c.save()


def main():
    ensure_images()
    md_to_pdf()
    print("REPORT.pdf generated at", OUT_PDF)


if __name__ == "__main__":
    main()
