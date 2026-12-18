"""
Build StyleHub_New_Presentation.pptx using the Chitkara University template
in ppt_assets/template.pptx (7 slides, simple language, matching styling).
"""

import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TEMPLATE_PATH = os.path.join(BASE_DIR, "template.pptx")
OUTPUT_PATH = os.path.abspath(
    os.path.join(BASE_DIR, "..", "PPT", "StyleHub_New_Presentation.pptx")
)

COLOR_BLACK = RGBColor(0x00, 0x00, 0x00)
COLOR_DARK = RGBColor(0x1E, 0x1E, 0x1E)
COLOR_BODY = RGBColor(0x33, 0x33, 0x33)
COLOR_MUTED = RGBColor(0x55, 0x55, 0x55)
COLOR_RED = RGBColor(0xC0, 0x00, 0x00)
COLOR_WHITE = RGBColor(0xFF, 0xFF, 0xFF)


def clear_text_frame(tf):
    """Remove extra paragraphs, keeping a single clean empty paragraph."""
    while len(tf.paragraphs) > 1:
        p_el = tf.paragraphs[-1]._p
        p_el.getparent().remove(p_el)
    tf.paragraphs[0].text = ""


def disable_bullet(paragraph):
    """Ensure a paragraph has <a:buNone/> and zero inherited list indent."""
    pPr = paragraph._p.get_or_add_pPr()
    pPr.set("marL", "0")
    pPr.set("indent", "0")
    for tag in ("a:buNone", "a:buChar", "a:buAutoNum"):
        for el in pPr.findall(qn(tag)):
            pPr.remove(el)
    buNone = pPr.makeelement(qn("a:buNone"), {})
    pPr.append(buNone)


def style_run(run, size_pt, bold=False, color=COLOR_DARK, italic=False):
    run.font.name = "Arial"
    run.font.size = Pt(size_pt)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = color


def set_slide_title(slide, title_text):
    """Set left-aligned bold black title inside the top red header bar."""
    title_shape = None
    for sh in slide.shapes:
        if sh.is_placeholder and sh.placeholder_format.type == 1:  # TITLE
            title_shape = sh
            break
    if title_shape is None:
        title_shape = slide.shapes.add_textbox(
            Inches(0.17), Inches(0.15), Inches(6.85), Inches(0.60)
        )
    else:
        title_shape.left = Inches(0.17)
        title_shape.top = Inches(0.15)
        title_shape.width = Inches(6.85)
        title_shape.height = Inches(0.60)

    tf = title_shape.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = Inches(0.05)
    tf.margin_right = 0
    tf.margin_top = 0
    tf.margin_bottom = 0
    clear_text_frame(tf)
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.LEFT
    disable_bullet(p)
    r = p.add_run()
    r.text = title_text
    style_run(r, size_pt=24, bold=True, color=COLOR_BLACK)


def set_slide_number(slide, number_int):
    """Set right-aligned white slide number in the bottom red footer bar."""
    num_shape = None
    for sh in slide.shapes:
        if sh.is_placeholder and sh.placeholder_format.type == 13:  # SLIDE_NUMBER
            num_shape = sh
            break

    if num_shape is not None:
        # Remove existing <a:fld> or text and put clean slide number
        tf = num_shape.text_frame
        clear_text_frame(tf)
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.RIGHT
        disable_bullet(p)
        for child in list(p._p):
            if child.tag != qn("a:pPr"):
                p._p.remove(child)
        r = p.add_run()
        r.text = str(number_int)
        style_run(r, size_pt=12, bold=True, color=COLOR_WHITE)
        num_shape.left = Inches(7.17)
        num_shape.top = Inches(7.22)
        num_shape.width = Inches(2.33)
        num_shape.height = Inches(0.24)
    else:
        tb = slide.shapes.add_textbox(
            Inches(7.17), Inches(7.22), Inches(2.33), Inches(0.24)
        )
        tf = tb.text_frame
        tf.margin_left = 0
        tf.margin_right = 0
        tf.margin_top = 0
        tf.margin_bottom = 0
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.RIGHT
        disable_bullet(p)
        r = p.add_run()
        r.text = str(number_int)
        style_run(r, size_pt=12, bold=True, color=COLOR_WHITE)


def get_or_create_body_box(slide):
    """Reuse existing BODY placeholder or create a clean body textbox."""
    body_shape = None
    for sh in slide.shapes:
        if sh.is_placeholder and sh.placeholder_format.type == 2:  # BODY
            body_shape = sh
            break
    if body_shape is None:
        body_shape = slide.shapes.add_textbox(
            Inches(0.55), Inches(1.15), Inches(8.90), Inches(5.75)
        )
    else:
        body_shape.left = Inches(0.55)
        body_shape.top = Inches(1.15)
        body_shape.width = Inches(8.90)
        body_shape.height = Inches(5.75)

    tf = body_shape.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.TOP
    tf.margin_left = Inches(0.10)
    tf.margin_right = Inches(0.10)
    tf.margin_top = Inches(0.05)
    tf.margin_bottom = Inches(0.05)
    clear_text_frame(tf)
    return tf


def populate_content_slide(slide, title, items, page_num):
    """
    Populate a content slide with clean section headings and bullets.
    items: list of tuples:
      ("heading", "SECTION TITLE")
      ("bullet", "Bold Label:", "Plain simple description")
    """
    set_slide_title(slide, title)
    tf = get_or_create_body_box(slide)

    first = True
    for item in items:
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        disable_bullet(p)
        p.alignment = PP_ALIGN.LEFT

        kind = item[0]
        if kind == "heading":
            _, heading_text = item
            p.space_before = Pt(10 if p != tf.paragraphs[0] else 2)
            p.space_after = Pt(6)
            r = p.add_run()
            r.text = heading_text
            style_run(r, size_pt=16, bold=True, color=COLOR_RED)

        elif kind == "bullet":
            _, label, desc = item
            p.space_before = Pt(4)
            p.space_after = Pt(8)
            p.line_spacing = 1.2

            r_bul = p.add_run()
            r_bul.text = "•  "
            style_run(r_bul, size_pt=15, bold=True, color=COLOR_RED)

            if label:
                r_lbl = p.add_run()
                r_lbl.text = label + " "
                style_run(r_lbl, size_pt=15, bold=True, color=COLOR_DARK)

            r_desc = p.add_run()
            r_desc.text = desc
            style_run(r_desc, size_pt=15, bold=False, color=COLOR_BODY)

    set_slide_number(slide, page_num)


def build_title_slide(slide):
    """Update Slide 1 matching the uploaded Chitkara title slide layout."""
    # Update main centered placeholder (Text Placeholder 2)
    main_ph = None
    dept_box = None
    for sh in slide.shapes:
        if sh.is_placeholder and sh.placeholder_format.type == 2:
            main_ph = sh
        elif not sh.is_placeholder and sh.has_text_frame:
            dept_box = sh

    if main_ph is not None:
        main_ph.left = Inches(0.50)
        main_ph.top = Inches(1.25)
        main_ph.width = Inches(9.00)
        main_ph.height = Inches(2.40)

        tf = main_ph.text_frame
        tf.word_wrap = True
        clear_text_frame(tf)

        p0 = tf.paragraphs[0]
        p0.alignment = PP_ALIGN.CENTER
        p0.space_after = Pt(4)
        disable_bullet(p0)
        style_run(p0.add_run(), 22, bold=False, color=COLOR_DARK)
        p0.runs[0].text = "Project Presentation"

        p1 = tf.add_paragraph()
        p1.alignment = PP_ALIGN.CENTER
        p1.space_after = Pt(8)
        disable_bullet(p1)
        style_run(p1.add_run(), 18, bold=False, color=COLOR_MUTED)
        p1.runs[0].text = "on"

        p2 = tf.add_paragraph()
        p2.alignment = PP_ALIGN.CENTER
        p2.space_after = Pt(6)
        disable_bullet(p2)
        style_run(p2.add_run(), 34, bold=True, color=COLOR_BLACK)
        p2.runs[0].text = "StyleHub"

        p3 = tf.add_paragraph()
        p3.alignment = PP_ALIGN.CENTER
        disable_bullet(p3)
        style_run(p3.add_run(), 22, bold=True, color=COLOR_RED)
        p3.runs[0].text = "Clothing Store Management System"

    # Left column: Submitted by
    left_box = slide.shapes.add_textbox(
        Inches(0.95), Inches(4.05), Inches(3.80), Inches(1.50)
    )
    ltf = left_box.text_frame
    ltf.word_wrap = True
    p = ltf.paragraphs[0]
    disable_bullet(p)
    p.space_after = Pt(6)
    r = p.add_run()
    r.text = "Submitted by:"
    style_run(r, 17, bold=True, color=COLOR_BLACK)

    for line in ("Pratyush Sonkar", "Varinder Singh", "BE CSE (3rd Semester)"):
        p_l = ltf.add_paragraph()
        disable_bullet(p_l)
        p_l.space_after = Pt(3)
        rl = p_l.add_run()
        rl.text = line
        style_run(rl, 15, bold=False, color=COLOR_DARK)

    # Right column: Submitted to
    right_box = slide.shapes.add_textbox(
        Inches(5.45), Inches(4.05), Inches(3.80), Inches(1.50)
    )
    rtf = right_box.text_frame
    rtf.word_wrap = True
    p = rtf.paragraphs[0]
    disable_bullet(p)
    p.space_after = Pt(6)
    r = p.add_run()
    r.text = "Submitted to:"
    style_run(r, 17, bold=True, color=COLOR_BLACK)

    for line in ("Department of CSE", "Programming in Java (25CSE0202)"):
        p_r = rtf.add_paragraph()
        disable_bullet(p_r)
        p_r.space_after = Pt(3)
        rr = p_r.add_run()
        rr.text = line
        style_run(rr, 15, bold=False, color=COLOR_DARK)

    # Bottom university box (keep exact template position/style)
    if dept_box is not None:
        dept_box.left = Inches(1.50)
        dept_box.top = Inches(6.05)
        dept_box.width = Inches(7.00)
        dept_box.height = Inches(0.85)
        dtf = dept_box.text_frame
        dtf.word_wrap = True
        clear_text_frame(dtf)

        dp0 = dtf.paragraphs[0]
        dp0.alignment = PP_ALIGN.CENTER
        dp0.space_after = Pt(2)
        disable_bullet(dp0)
        r0 = dp0.add_run()
        r0.text = "Department of Computer Science and Engineering,"
        style_run(r0, 15, bold=False, color=COLOR_BLACK)

        dp1 = dtf.add_paragraph()
        dp1.alignment = PP_ALIGN.CENTER
        disable_bullet(dp1)
        r1 = dp1.add_run()
        r1.text = "Chitkara University, Punjab"
        style_run(r1, 15, bold=False, color=COLOR_BLACK)


def build_thank_you_slide(slide, page_num):
    """Update Thank You slide matching uploaded Slide 5 (Blank layout)."""
    tb = None
    for sh in slide.shapes:
        if not sh.is_placeholder and sh.has_text_frame:
            tb = sh
            break
    if tb is None:
        tb = slide.shapes.add_textbox(
            Inches(1.25), Inches(2.40), Inches(7.50), Inches(2.40)
        )
    else:
        tb.left = Inches(1.25)
        tb.top = Inches(2.40)
        tb.width = Inches(7.50)
        tb.height = Inches(2.40)

    tf = tb.text_frame
    tf.word_wrap = True
    clear_text_frame(tf)

    p0 = tf.paragraphs[0]
    p0.alignment = PP_ALIGN.CENTER
    p0.space_after = Pt(14)
    disable_bullet(p0)
    r0 = p0.add_run()
    r0.text = "Thank You!"
    style_run(r0, 36, bold=True, color=COLOR_BLACK)

    p1 = tf.add_paragraph()
    p1.alignment = PP_ALIGN.CENTER
    p1.space_after = Pt(8)
    disable_bullet(p1)
    r1 = p1.add_run()
    r1.text = "StyleHub — Clothing Store Management System"
    style_run(r1, 18, bold=True, color=COLOR_RED)

    p2 = tf.add_paragraph()
    p2.alignment = PP_ALIGN.CENTER
    p2.space_after = Pt(6)
    disable_bullet(p2)
    r2 = p2.add_run()
    r2.text = "Submitted by: Pratyush Sonkar & Varinder Singh"
    style_run(r2, 15, bold=False, color=COLOR_DARK)

    p3 = tf.add_paragraph()
    p3.alignment = PP_ALIGN.CENTER
    disable_bullet(p3)
    r3 = p3.add_run()
    r3.text = "Department of Computer Science and Engineering, Chitkara University, Punjab"
    style_run(r3, 13, bold=False, color=COLOR_MUTED)

    set_slide_number(slide, page_num)


def move_slide(prs, old_index, new_index):
    """Move a slide cleanly inside presentation._sldIdLst."""
    sldIdLst = prs.slides._sldIdLst
    slides = list(sldIdLst)
    target = slides[old_index]
    sldIdLst.remove(target)
    sldIdLst.insert(new_index, target)


def main():
    prs = Presentation(TEMPLATE_PATH)
    # Template currently has 5 slides:
    # 0: Title (OBJECT)
    # 1: Problem Statement (OBJECT)
    # 2: Project Objectives and Scope (OBJECT)
    # 3: Hardware and Software Interface (OBJECT)
    # 4: Thank You (Blank)

    # Add 2 more OBJECT slides (indices 5 and 6 initially)
    layout_object = prs.slide_layouts[0]
    prs.slides.add_slide(layout_object)
    prs.slides.add_slide(layout_object)

    # Move Thank You (currently index 4) to the end (index 6)
    move_slide(prs, 4, 6)

    # Slide 1: Title Slide
    build_title_slide(prs.slides[0])

    # Slide 2: Problem Statement
    populate_content_slide(
        prs.slides[1],
        "Problem Statement",
        [
            ("bullet", "Manual Stock Tracking:", "Small clothing shops use paper notebooks or spreadsheets, which causes counting mistakes and lost data."),
            ("bullet", "Size Confusion:", "Clothes come in many sizes (S, M, L, XL or 30, 32, 34). Updating stock for each size by hand is slow."),
            ("bullet", "No Role Separation:", "Owners and customers do not have separate login access, so records can be changed by mistake."),
            ("bullet", "No Self-Service Shopping:", "Customers cannot check available clothes, pick a size, manage a cart, or pay digitally on their own."),
            ("bullet", "Our Solution (StyleHub):", "A simple Java console app connected to MySQL that manages login, stock, cart, and wallet payments."),
        ],
        page_num=2,
    )

    # Slide 3: Project Objectives and Scope
    populate_content_slide(
        prs.slides[2],
        "Project Objectives and Scope",
        [
            ("heading", "PROJECT OBJECTIVES"),
            ("bullet", "Separate Login:", "Different menus for Customer and Admin (default admin 'admin / admin123' is created automatically)."),
            ("bullet", "Easy Catalog & Cart:", "Customers view all clothes, choose a size and quantity, and add items to their cart."),
            ("bullet", "Digital Wallet:", "Every customer wallet starts at Rs. 0.0. Users can add money and pay at checkout."),
            ("bullet", "Admin Control:", "Admin can add new clothes, update prices or stock, and delete items anytime."),
            ("bullet", "Safe Data Storage:", "All data is stored in MySQL using PreparedStatement to keep queries safe."),
            ("heading", "PROJECT SCOPE"),
            ("bullet", "Console App + MySQL:", "A menu-driven Java program (Main.java) connected to a local MySQL database ('clothing')."),
        ],
        page_num=3,
    )

    # Slide 4: Project Architecture and Database
    populate_content_slide(
        prs.slides[3],
        "Project Architecture and Database",
        [
            ("heading", "PROJECT FOLDERS (src/)"),
            ("bullet", "model/ :", "Data blueprints — User, Customer, Admin, Clothes, and CartItem."),
            ("bullet", "dao/ :", "Database files — DBConnection, ClothOperations, ClothesDao, and UserDao."),
            ("bullet", "exception/ :", "Custom error class (ClothNotFoundException) to handle invalid clothing IDs safely."),
            ("bullet", "Main.java :", "Shows the menus and connects Customer and Admin actions to the database."),
            ("heading", "MYSQL DATABASE (clothing)"),
            ("bullet", "users table:", "Stores id, username, password, and role for login."),
            ("bullet", "clothes table:", "Stores id, name, category, size, price, and quantity."),
        ],
        page_num=4,
    )

    # Slide 5: Java Concepts and Application Flow
    populate_content_slide(
        prs.slides[4],
        "Java Concepts and Application Flow",
        [
            ("heading", "CORE JAVA CONCEPTS USED"),
            ("bullet", "Encapsulation & Inheritance:", "Private fields with getters/setters; Customer and Admin extend User."),
            ("bullet", "Abstraction & Polymorphism:", "ClothOperations interface, overloaded User constructors, and overridden displayRole()."),
            ("bullet", "Collections & Custom Exception:", "ArrayList stores catalog and cart items; ClothNotFoundException handles missing IDs."),
            ("bullet", "JDBC Connection:", "Connects Java to MySQL (mysql-connector-j) using DriverManager and PreparedStatement."),
            ("heading", "HOW THE APP WORKS"),
            ("bullet", "Customer Flow:", "Register/Login -> View Clothes -> Add to Cart -> Add Wallet Money -> Checkout (stock updates)."),
            ("bullet", "Admin Flow:", "Login -> View Catalog -> Add, Update, or Delete clothes in MySQL."),
        ],
        page_num=5,
    )

    # Slide 6: Hardware and Software Interface
    populate_content_slide(
        prs.slides[5],
        "Hardware and Software Interface",
        [
            ("heading", "SOFTWARE INTERFACE"),
            ("bullet", "Programming Language:", "Java Standard Edition (JDK 17 or higher)"),
            ("bullet", "Database & Tool:", "MySQL Server 8.0 and MySQL Workbench"),
            ("bullet", "Database Driver:", "MySQL Connector/J (mysql-connector-j-26.10.0.jar)"),
            ("bullet", "IDE & OS:", "Visual Studio Code / IntelliJ IDEA on Windows 10 / 11"),
            ("heading", "HARDWARE INTERFACE"),
            ("bullet", "Processor & RAM:", "Intel Core i3 / AMD Ryzen 3 or higher; Minimum 4 GB RAM"),
            ("bullet", "Storage & Devices:", "Minimum 500 MB free disk space; Standard Keyboard and Monitor"),
        ],
        page_num=6,
    )

    # Slide 7: Thank You
    build_thank_you_slide(prs.slides[6], page_num=7)

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    prs.save(OUTPUT_PATH)
    print(f"Successfully created: {OUTPUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    main()
