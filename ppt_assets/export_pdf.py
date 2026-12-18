"""
Convert PPT/StyleHub_New_Presentation.pptx directly into PPT/StyleHub_New_Presentation.pdf
matching the Chitkara University template layout, Arial typography, colors, and logo.
"""

import os
from xml.sax.saxutils import escape

from pptx import Presentation
from pptx.enum.text import PP_ALIGN
from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PPTX_PATH = os.path.abspath(
    os.path.join(BASE_DIR, "..", "PPT", "StyleHub_New_Presentation.pptx")
)
PDF_PATH = os.path.abspath(
    os.path.join(BASE_DIR, "..", "PPT", "StyleHub_New_Presentation.pdf")
)
LOGO_PATH = os.path.join(BASE_DIR, "image2.jpg")

PAGE_W = 10.0 * 72.0   # 720 pt
PAGE_H = 7.5 * 72.0    # 540 pt


def register_fonts():
    fonts_dir = r"C:\Windows\Fonts"
    pdfmetrics.registerFont(TTFont("Arial", os.path.join(fonts_dir, "arial.ttf")))
    pdfmetrics.registerFont(TTFont("Arial-Bold", os.path.join(fonts_dir, "arialbd.ttf")))
    pdfmetrics.registerFont(TTFont("Arial-Italic", os.path.join(fonts_dir, "ariali.ttf")))
    pdfmetrics.registerFont(TTFont("Arial-BoldItalic", os.path.join(fonts_dir, "arialbi.ttf")))
    pdfmetrics.registerFontFamily(
        "Arial",
        normal="Arial",
        bold="Arial-Bold",
        italic="Arial-Italic",
        boldItalic="Arial-BoldItalic",
    )


def draw_template_chrome(c):
    """Draw the Chitkara master template header, bottom bar, and logo."""
    # White slide background
    c.setFillColor(HexColor("#FFFFFF"))
    c.rect(0, 0, PAGE_W, PAGE_H, stroke=0, fill=1)

    # Top #FF3300 header bar: (0, 0, 10.0" x 0.92")
    hdr_h = 0.92 * 72.0
    c.setFillColor(HexColor("#FF3300"))
    c.rect(0, PAGE_H - hdr_h, PAGE_W, hdr_h, stroke=0, fill=1)

    # Top-right white logo cutout overlapping bottom of header bar slightly
    # Matches slideLayout1 Google Shape;25: x=7.14", y=0.21", w=2.27", h=0.75"
    card_x = 7.13 * 72.0
    card_w = 2.27 * 72.0
    card_h = 0.75 * 72.0
    card_y_top = 0.21 * 72.0
    c.setFillColor(HexColor("#FFFFFF"))
    c.rect(card_x, PAGE_H - card_y_top - card_h, card_w, card_h, stroke=0, fill=1)

    # Chitkara University logo (image2.jpg): x=7.17", y=0.25", w=2.10", h=0.67"
    if os.path.exists(LOGO_PATH):
        logo_x = 7.17 * 72.0
        logo_w = 2.10 * 72.0
        logo_h = 0.67 * 72.0
        logo_y_top = 0.25 * 72.0
        c.drawImage(
            LOGO_PATH,
            logo_x,
            PAGE_H - logo_y_top - logo_h,
            width=logo_w,
            height=logo_h,
            preserveAspectRatio=True,
            mask="auto",
        )

    # Bottom #FF0000 footer bar: (0, 7.20", 10.0" x 0.30")
    ftr_h = 0.30 * 72.0
    c.setFillColor(HexColor("#FF0000"))
    c.rect(0, 0, PAGE_W, ftr_h, stroke=0, fill=1)


def alignment_map(pp_align):
    if pp_align == PP_ALIGN.CENTER:
        return TA_CENTER
    if pp_align == PP_ALIGN.RIGHT:
        return TA_RIGHT
    return TA_LEFT


def run_color_hex(run, default_hex="#000000"):
    try:
        if run.font.color and run.font.color.rgb is not None:
            return f"#{run.font.color.rgb}"
    except Exception:
        pass
    return default_hex


def render_text_shape(c, sh):
    """Render a python-pptx text shape cleanly onto the ReportLab canvas."""
    tf = sh.text_frame
    if not tf.text.strip():
        return

    l_pt = sh.left.inches * 72.0
    t_pt = sh.top.inches * 72.0
    w_pt = sh.width.inches * 72.0
    h_pt = sh.height.inches * 72.0

    # Text frame margins in points
    ml = (tf.margin_left / 12700.0) if tf.margin_left is not None else 7.2
    mr = (tf.margin_right / 12700.0) if tf.margin_right is not None else 7.2
    mt = (tf.margin_top / 12700.0) if tf.margin_top is not None else 3.6
    mb = (tf.margin_bottom / 12700.0) if tf.margin_bottom is not None else 3.6

    avail_w = max(10.0, w_pt - ml - mr)

    # Identify if shape is title or footer slide number to adjust default colors/margins
    is_title = sh.is_placeholder and sh.placeholder_format.type == 1
    is_sldnum = (
        (sh.is_placeholder and sh.placeholder_format.type == 13)
        or (sh.top.inches >= 7.15)
    )
    default_color = "#FFFFFF" if is_sldnum else "#000000"

    # Build ReportLab Paragraphs and measure total height (for vertical centering)
    flowables = []
    for idx, p in enumerate(tf.paragraphs):
        if not p.text.strip():
            continue

        # Determine dominant font size and line spacing
        run_sizes = [r.font.size.pt for r in p.runs if r.font.size]
        base_sz = max(run_sizes) if run_sizes else (24.0 if is_title else 14.0)
        line_mult = p.line_spacing if isinstance(p.line_spacing, (int, float)) else 1.15
        leading = base_sz * line_mult

        sp_before = p.space_before.pt if p.space_before else 0.0
        sp_after = p.space_after.pt if p.space_after else 0.0
        if idx == 0:
            sp_before = 0.0

        style = ParagraphStyle(
            name=f"p_{idx}",
            fontName="Arial",
            fontSize=base_sz,
            leading=leading,
            alignment=alignment_map(p.alignment),
            spaceBefore=sp_before,
            spaceAfter=sp_after,
        )

        # Build inline markup from runs
        markup_parts = []
        for r in p.runs:
            txt = escape(r.text)
            if not txt:
                continue
            r_sz = r.font.size.pt if r.font.size else base_sz
            r_col = run_color_hex(r, default_color)
            inner = f'<font name="Arial" size="{r_sz}" color="{r_col}">{txt}</font>'
            if r.font.bold and r.font.italic:
                inner = f"<b><i>{inner}</i></b>"
            elif r.font.bold:
                inner = f"<b>{inner}</b>"
            elif r.font.italic:
                inner = f"<i>{inner}</i>"
            markup_parts.append(inner)

        para = Paragraph("".join(markup_parts), style)
        pw, ph = para.wrap(avail_w, h_pt)
        flowables.append((para, ph, sp_before, sp_after))

    if not flowables:
        return

    # Vertical anchoring (MIDDLE for title & footer numbers, TOP otherwise)
    total_h = sum(ph + sb + sa for _, ph, sb, sa in flowables)
    inner_h = max(1.0, h_pt - mt - mb)
    if is_title or is_sldnum:
        offset_y = max(0.0, (inner_h - total_h) / 2.0)
    else:
        offset_y = 0.0

    # Top of text area in ReportLab y-coordinates (origin bottom-left)
    cur_y_top = PAGE_H - t_pt - mt - offset_y

    for para, ph, sb, sa in flowables:
        cur_y_top -= sb
        para.drawOn(c, l_pt + ml, cur_y_top - ph)
        cur_y_top -= ph + sa


def export_pptx_to_pdf(pptx_path=PPTX_PATH, pdf_path=PDF_PATH):
    register_fonts()
    prs = Presentation(pptx_path)
    c = canvas.Canvas(pdf_path, pagesize=(PAGE_W, PAGE_H))
    c.setTitle("StyleHub — Clothing Store Management System")
    c.setAuthor("Pratyush Sonkar, Varinder Singh")

    for slide in prs.slides:
        draw_template_chrome(c)
        for sh in slide.shapes:
            if sh.has_text_frame:
                render_text_shape(c, sh)
        c.showPage()

    c.save()
    print(f"Successfully exported PDF: {pdf_path} ({len(prs.slides)} pages)")


if __name__ == "__main__":
    export_pptx_to_pdf()
