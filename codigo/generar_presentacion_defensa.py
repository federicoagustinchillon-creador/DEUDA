"""Genera la presentación de defensa de la tesis en formato PowerPoint (.pptx).

Replica exactamente la identidad visual de la presentación de Economía y Técnica Bursátil
(TrabajoFinalEyTBChillonFedericoAluar_HOMOGENEO.pptx):
- Formato 16:9 widescreen (13.333 x 7.50 pulgadas)
- Paleta institucional: Deep Navy (#0B2545), Naranja/Ámbar (#E8833A), Gris Pizarra (#5C6B7F),
  Tarjetas Gris Hielo (#F1F4F8), Blanco (#FFFFFF)
- Tipografías: Georgia (títulos) y Segoe UI (cuerpo, KPIs, tablas, etiquetas)
- Header homogéneo full-width (#0B2545) + acento inferior (#E8833A)
- Portada, síntesis final y cierre sobre fondo oscuro #0B2545
- Figuras reales de la tesis (tesis/figuras/*.png) preservando relación de aspecto exacta
"""
from __future__ import annotations

import pathlib
from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt

REPO = pathlib.Path(r"c:\Users\fedea\Deuda")
FIG_DIR = REPO / "tesis" / "figuras"
OUT_LOCAL = REPO / "tesis" / "Presentacion_Defensa_Tesis_Deuda_2026.pptx"
OUT_DRIVE = pathlib.Path(
    r"G:\Mi unidad\Federico_Chillon_Master\04_Universidad_UNCUYO_y_Tesis\Entrega_Tesis_y_Plan\Presentacion_Defensa_Tesis_Deuda_2026.pptx"
)

# Paleta idéntica a TrabajoFinalEyTBChillonFedericoAluar_HOMOGENEO.pptx
NAVY = RGBColor(0x0B, 0x25, 0x45)
ORANGE = RGBColor(0xE8, 0x83, 0x3A)
SLATE = RGBColor(0x5C, 0x6B, 0x7F)
DARK_TEXT = RGBColor(0x1E, 0x29, 0x3B)
CARD_BG = RGBColor(0xF1, 0xF4, 0xF8)
SOFT_ORANGE_BG = RGBColor(0xFD, 0xF2, 0xE9)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT_SLATE = RGBColor(0xCB, 0xD5, 0xE1)
BORDER_GRAY = RGBColor(0xD8, 0xE0, 0xEA)
GREEN_OK = RGBColor(0x15, 0x80, 0x3D)
RED_NO = RGBColor(0xB9, 0x1C, 0x1C)
AMBER_PART = RGBColor(0xB4, 0x53, 0x09)

FONT_SERIF = "Georgia"
FONT_SANS = "Segoe UI"


def set_bg(slide, color: RGBColor):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_rect(slide, x, y, w, h, fill_color: RGBColor, line_color: RGBColor | None = None, line_pt: float = 0.75):
    sh = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.fill.solid()
    sh.fill.fore_color.rgb = fill_color
    if line_color is None:
        sh.line.fill.background()
    else:
        sh.line.color.rgb = line_color
        sh.line.width = Pt(line_pt)
    return sh


def add_header(slide, section: str, title: str, slide_num: int):
    # Banda superior full-width #0B2545 (idéntica a S03/S13 de bursátil)
    add_rect(slide, 0.0, 0.0, 13.333, 0.80, NAVY)
    add_rect(slide, 0.0, 0.80, 13.333, 0.04, ORANGE)

    tb = slide.shapes.add_textbox(Inches(0.45), Inches(0.08), Inches(12.4), Inches(0.68))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0

    p1 = tf.paragraphs[0]
    r1 = p1.add_run()
    r1.text = section.upper()
    r1.font.name = FONT_SANS
    r1.font.size = Pt(9.5)
    r1.font.bold = True
    r1.font.color.rgb = ORANGE

    p2 = tf.add_paragraph()
    p2.space_before = Pt(1)
    r2 = p2.add_run()
    r2.text = title
    r2.font.name = FONT_SERIF
    r2.font.size = Pt(18.5)
    r2.font.bold = True
    r2.font.color.rgb = WHITE

    # Footer homogéneo
    fl = slide.shapes.add_textbox(Inches(0.45), Inches(7.14), Inches(6.5), Inches(0.24))
    fl.text_frame.margin_left = fl.text_frame.margin_top = 0
    rp = fl.text_frame.paragraphs[0].add_run()
    rp.text = "Deuda Pública Argentina 2026–2035 (SVARX)  ·  FCE UNCUYO"
    rp.font.name = FONT_SANS
    rp.font.size = Pt(8)
    rp.font.color.rgb = SLATE

    fr = slide.shapes.add_textbox(Inches(10.8), Inches(7.14), Inches(2.08), Inches(0.24))
    fr.text_frame.margin_right = fr.text_frame.margin_top = 0
    pfr = fr.text_frame.paragraphs[0]
    pfr.alignment = PP_ALIGN.RIGHT
    rr = pfr.add_run()
    rr.text = f"Slide {slide_num:02d} / 16"
    rr.font.name = FONT_SANS
    rr.font.size = Pt(8)
    rr.font.bold = True
    rr.font.color.rgb = SLATE


def add_kpi_card(slide, x, y, w, h, label: str, value: str, sub: str, accent: RGBColor = ORANGE, value_color: RGBColor = NAVY):
    add_rect(slide, x, y, w, h, CARD_BG, BORDER_GRAY, 0.5)
    add_rect(slide, x, y, w, 0.055, accent)

    tb = slide.shapes.add_textbox(Inches(x + 0.14), Inches(y + 0.12), Inches(w - 0.28), Inches(h - 0.18))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0

    p1 = tf.paragraphs[0]
    r1 = p1.add_run()
    r1.text = label.upper().replace("Ρ", "ρ")
    r1.font.name = FONT_SANS
    r1.font.size = Pt(8.5)
    r1.font.bold = True
    r1.font.color.rgb = SLATE

    p2 = tf.add_paragraph()
    p2.space_before = Pt(4)
    r2 = p2.add_run()
    r2.text = value
    r2.font.name = FONT_SERIF
    r2.font.size = Pt(22)
    r2.font.bold = True
    r2.font.color.rgb = value_color

    p3 = tf.add_paragraph()
    p3.space_before = Pt(3)
    r3 = p3.add_run()
    r3.text = sub
    r3.font.name = FONT_SANS
    r3.font.size = Pt(8.8)
    r3.font.color.rgb = SLATE


def add_callout(slide, x, y, w, h, title: str, body: str, accent: RGBColor = ORANGE, bg: RGBColor = CARD_BG):
    add_rect(slide, x, y, w, h, bg, BORDER_GRAY, 0.5)
    add_rect(slide, x, y, 0.08, h, accent)

    tb = slide.shapes.add_textbox(Inches(x + 0.20), Inches(y + 0.10), Inches(w - 0.32), Inches(h - 0.18))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0

    p1 = tf.paragraphs[0]
    r1 = p1.add_run()
    r1.text = title
    r1.font.name = FONT_SANS
    r1.font.size = Pt(10.5)
    r1.font.bold = True
    r1.font.color.rgb = NAVY

    p2 = tf.add_paragraph()
    p2.space_before = Pt(3)
    r2 = p2.add_run()
    r2.text = body
    r2.font.name = FONT_SANS
    r2.font.size = Pt(10)
    r2.font.color.rgb = DARK_TEXT


def add_bullets(slide, x, y, w, h, heading: str | None, items: list[tuple[str, str]], font_pt: float = 10.5):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    first = True

    if heading:
        p0 = tf.paragraphs[0]
        r0 = p0.add_run()
        r0.text = heading
        r0.font.name = FONT_SERIF
        r0.font.size = Pt(13)
        r0.font.bold = True
        r0.font.color.rgb = NAVY
        first = False

    for lead, text in items:
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.space_before = Pt(6)
        p.line_spacing = 1.15
        r_bul = p.add_run()
        r_bul.text = "▪  "
        r_bul.font.name = FONT_SANS
        r_bul.font.size = Pt(font_pt)
        r_bul.font.bold = True
        r_bul.font.color.rgb = ORANGE

        if lead:
            r_l = p.add_run()
            r_l.text = lead + " "
            r_l.font.name = FONT_SANS
            r_l.font.size = Pt(font_pt)
            r_l.font.bold = True
            r_l.font.color.rgb = NAVY

        r_t = p.add_run()
        r_t.text = text
        r_t.font.name = FONT_SANS
        r_t.font.size = Pt(font_pt)
        r_t.font.color.rgb = DARK_TEXT


def add_picture_fit(slide, img_path: pathlib.Path, x, y, max_w, max_h, caption: str | None = None):
    with Image.open(img_path) as im:
        iw, ih = im.size
    ratio = iw / ih
    box_ratio = max_w / max_h
    if ratio > box_ratio:
        w = max_w
        h = max_w / ratio
    else:
        h = max_h
        w = max_h * ratio
    px = x + (max_w - w) / 2
    py = y + (max_h - h) / 2
    slide.shapes.add_picture(str(img_path), Inches(px), Inches(py), width=Inches(w), height=Inches(h))
    if caption:
        ctb = slide.shapes.add_textbox(Inches(x), Inches(y + max_h + 0.04), Inches(max_w), Inches(0.24))
        ctb.text_frame.word_wrap = True
        ctb.text_frame.margin_top = ctb.text_frame.margin_left = 0
        p = ctb.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run()
        r.text = caption
        r.font.name = FONT_SANS
        r.font.size = Pt(8)
        r.font.italic = True
        r.font.color.rgb = SLATE


def add_styled_table(slide, x, y, w, h, headers: list[str], rows: list[list[str]], col_widths: list[float] | None = None, highlight_rows: set[int] | None = None, font_pt: float = 9.5):
    tbl_shape = slide.shapes.add_table(len(rows) + 1, len(headers), Inches(x), Inches(y), Inches(w), Inches(h))
    tbl = tbl_shape.table
    if col_widths:
        for i, cw in enumerate(col_widths):
            tbl.columns[i].width = Inches(cw)

    # Header
    for c, htxt in enumerate(headers):
        cell = tbl.cell(0, c)
        cell.fill.solid()
        cell.fill.fore_color.rgb = NAVY
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        cell.margin_left = Inches(0.08)
        cell.margin_right = Inches(0.08)
        p = cell.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.LEFT if c == 0 else PP_ALIGN.CENTER
        r = p.add_run()
        r.text = htxt
        r.font.name = FONT_SANS
        r.font.size = Pt(font_pt)
        r.font.bold = True
        r.font.color.rgb = WHITE

    # Body
    hl = highlight_rows or set()
    for r_idx, row in enumerate(rows):
        bg = SOFT_ORANGE_BG if r_idx in hl else (WHITE if r_idx % 2 == 0 else CARD_BG)
        for c, val in enumerate(row):
            cell = tbl.cell(r_idx + 1, c)
            cell.fill.solid()
            cell.fill.fore_color.rgb = bg
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.margin_left = Inches(0.08)
            cell.margin_right = Inches(0.08)
            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.LEFT if c == 0 else PP_ALIGN.CENTER
            r = p.add_run()
            r.text = val
            r.font.name = FONT_SANS
            r.font.size = Pt(font_pt - 0.3)
            r.font.bold = (r_idx in hl) or (c == 0 and r_idx in hl)
            r.font.color.rgb = NAVY if r_idx in hl else DARK_TEXT


def add_notes(slide, text: str):
    slide.notes_slide.notes_text_frame.text = text


def build_deck():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # =========================================================================
    # SLIDE 1 — PORTADA (Fondo #0B2545, estilo bursátil)
    # =========================================================================
    s1 = prs.slides.add_slide(blank)
    set_bg(s1, NAVY)
    add_rect(s1, 0.0, 0.0, 0.22, 7.5, ORANGE)
    add_rect(s1, 0.85, 4.95, 2.2, 0.05, ORANGE)

    logo = FIG_DIR / "logo_fce_uncuyo.png"
    if logo.exists():
        # Colocar logo sobre pastilla blanca sutil arriba a la derecha
        add_rect(s1, 10.25, 0.55, 2.45, 1.05, WHITE)
        add_picture_fit(s1, logo, 10.35, 0.62, 2.25, 0.90)

    tb_tag = s1.shapes.add_textbox(Inches(0.85), Inches(0.85), Inches(8.8), Inches(0.4))
    p = tb_tag.text_frame.paragraphs[0]
    r = p.add_run()
    r.text = "TESIS FINAL DE GRADO  ·  LICENCIATURA EN ECONOMÍA  ·  FCE UNCUYO"
    r.font.name = FONT_SANS
    r.font.size = Pt(11)
    r.font.bold = True
    r.font.color.rgb = ORANGE

    tb_title = s1.shapes.add_textbox(Inches(0.85), Inches(1.55), Inches(11.4), Inches(2.4))
    tf = tb_title.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.line_spacing = 1.15
    r = p.add_run()
    r.text = "Probabilidad de no estabilización de la deuda pública argentina, 2026–2035"
    r.font.name = FONT_SERIF
    r.font.size = Pt(36)
    r.font.bold = True
    r.font.color.rgb = WHITE

    p_sub = tf.add_paragraph()
    p_sub.space_before = Pt(14)
    r_sub = p_sub.add_run()
    r_sub.text = "Un modelo SVARX con determinantes macroeconómicos y política monetaria de Estados Unidos"
    r_sub.font.name = FONT_SANS
    r_sub.font.size = Pt(17)
    r_sub.font.color.rgb = LIGHT_SLATE

    tb_meta = s1.shapes.add_textbox(Inches(0.85), Inches(5.25), Inches(11.4), Inches(1.6))
    tfm = tb_meta.text_frame
    tfm.word_wrap = True
    for lbl, val in [
        ("Autores:", "Santiago Páez  ·  Federico Chillón  ·  Emiliano Carricondo"),
        ("Director:", "Pablo Mahnic"),
        ("Institución:", "Facultad de Ciencias Económicas, Universidad Nacional de Cuyo  ·  Mendoza, Diciembre de 2026"),
    ]:
        pm = tfm.paragraphs[0] if lbl == "Autores:" else tfm.add_paragraph()
        pm.space_before = Pt(6)
        rl = pm.add_run()
        rl.text = lbl + "  "
        rl.font.name = FONT_SANS
        rl.font.size = Pt(12)
        rl.font.bold = True
        rl.font.color.rgb = ORANGE
        rv = pm.add_run()
        rv.text = val
        rv.font.name = FONT_SANS
        rv.font.size = Pt(12)
        rv.font.color.rgb = WHITE

    add_notes(s1, "Presentación de la tesis de grado en Economía (FCE UNCUYO). Evaluamos la sostenibilidad probabilística de la deuda pública argentina en 2026–2035 con un modelo SVARX identificado, comparable directamente con el escenario base y la métrica del FMI (2026).")

    # =========================================================================
    # SLIDE 2 — CONTEXTO Y PREGUNTAS DE INVESTIGACIÓN
    # =========================================================================
    s2 = prs.slides.add_slide(blank)
    set_bg(s2, WHITE)
    add_header(s2, "Contexto y Motivación", "¿Alcanza el superávit primario para estabilizar la deuda en 2026–2035?", 2)

    add_kpi_card(s2, 0.45, 1.05, 2.95, 1.25, "Deuda federal bruta (2025)", "80,3% PIB", "Punto de partida FMI (2026, anexo II)", NAVY, NAVY)
    add_kpi_card(s2, 3.60, 1.05, 2.95, 1.25, "Deuda en moneda extranjera", "USD 248.458 M", "Admin. Central a jul-2026 (OPC, 2026)", ORANGE, ORANGE)
    add_kpi_card(s2, 6.75, 1.05, 2.95, 1.25, "No estabilización FMI", "1% / <3%", "Mediano plazo (2031) y 10 años (2035)", NAVY, NAVY)
    add_kpi_card(s2, 9.90, 1.05, 2.98, 1.25, "Deuda consolidada BCRA", "52,1% PIB", "Extensión con pasivos BCRA (3,3% en 2025)", SLATE, NAVY)

    add_bullets(s2, 0.45, 2.55, 6.05, 3.1, "El problema económico e institucional", [
        ("Patrón histórico:", "dependencia externa, interrupciones súbitas de capitales y cesaciones de pago (2001, 2020)."),
        ("Descalce de monedas:", "más de la mitad de la deuda está en moneda extranjera; una depreciación real mueve la ratio más que años de ajuste fiscal."),
        ("Relevancia institucional (Ley 27.612):", "exige ley especial del Congreso para emisiones en moneda y legislación extranjeras sobre el tope presupuestario y para acuerdos con el FMI."),
        ("Punto ciego:", "la evaluación de referencia es la del FMI, que genera shocks sin identificar su origen ni retroalimentación de la deuda."),
    ], font_pt=10.5)

    add_callout(s2, 6.75, 2.60, 6.13, 1.45, "Pregunta principal",
                "¿En qué medida el crecimiento, el tipo de cambio real, el riesgo país y el resultado primario de Argentina (1996–2025) condicionan la sostenibilidad de la deuda en 2026–2035, y cuál es la probabilidad de que no se estabilice bajo el escenario base del FMI?",
                NAVY, CARD_BG)
    add_callout(s2, 6.75, 4.25, 6.13, 1.35, "Pregunta específica (política monetaria de EE. UU.)",
                "¿Cómo y en qué magnitud impactaría un endurecimiento de la política monetaria de la Reserva Federal (FED) sobre la trayectoria de la deuda y su probabilidad de no estabilizarse en 2026–2035?",
                ORANGE, SOFT_ORANGE_BG)
    add_callout(s2, 0.45, 5.88, 12.43, 1.02, "Comparabilidad estricta con el FMI (2026)",
                "Se emplea exactamente el mismo perímetro (deuda federal bruta), el mismo stock inicial (80,3% del PIB), el mismo escenario base 2026–2035 (CR 26/105) y la definición operativa de su guía (FMI, 2022, recuadro 3 y párr. 63), sumando una métrica anual que conserva la valuación cambiaria.",
                NAVY, CARD_BG)

    add_notes(s2, "Presentar la motivación: tras el ajuste fiscal de 2024 y el regreso parcial al mercado local en dólares en dic-2025 (rendimiento 9,26%), la deuda federal cerró 2025 en 80,3% del PIB. El FMI estima solo 1% de probabilidad de no estabilización en 2031 y <3% en 2035. Nuestra tesis aporta una segunda medición independiente con shocks estructurales identificados.")

    # =========================================================================
    # SLIDE 3 — HIPÓTESIS, CRITERIOS DE CONTRASTE Y APORTE
    # =========================================================================
    s3 = prs.slides.add_slide(blank)
    set_bg(s3, WHITE)
    add_header(s3, "Diseño de Investigación", "Tres hipótesis contrastables con reglas fijadas antes de estimar", 3)

    cards = [
        ("HIPÓTESIS H1a", "Suficiencia del superávit primario",
         "Crecimiento, TCRM, riesgo país y resultado primario condicionan la sostenibilidad; el superávit primario por sí solo no basta.\n\n• Condición (i): varianza no fiscal > fiscal en 2035 (IC 90% excluye 0).\n• Condición (ii): aun llevando el superávit de 2031 al máximo histórico (3,29% PIB), la prob. de no estabilización (métrica FMI) sigue > 1%.", NAVY),
        ("HIPÓTESIS H1b", "Comparación frente al abanico del FMI",
         "La probabilidad de no estabilización de la deuda federal bruta supera la que informa el FMI (1% en 2031 y 3% en 2035), porque nuestro modelo incluye retroalimentación de la deuda.\n\n• Criterio: límite inferior del IC 90% (definición operativa del FMI) supera 1% en 2031 y 3% en 2035.\n• Se informa además corrección de Bonferroni (IC 95%).", ORANGE),
        ("HIPÓTESIS H2", "Endurecimiento de la tasa de la FED",
         "Un endurecimiento de la FED eleva la trayectoria esperada de la deuda y su probabilidad de no estabilización en 2035.\n\n• Escenario 1: +1 desvío estándar permanente (+0,501 pp desde 2026T1).\n• Escenario 2: repetición de la senda 2022–2025 (+5,25 pp, queda +3,82 pp).\n• Respaldada si IC 90% excluye 0 en prob. y deuda esperada.", NAVY),
    ]
    for i, (tag, tit, body, acc) in enumerate(cards):
        cx = 0.45 + i * 4.22
        add_rect(s3, cx, 1.05, 4.00, 4.15, CARD_BG, BORDER_GRAY, 0.5)
        add_rect(s3, cx, 1.05, 4.00, 0.08, acc)
        tb = s3.shapes.add_textbox(Inches(cx + 0.18), Inches(1.22), Inches(3.64), Inches(3.85))
        tf = tb.text_frame
        tf.word_wrap = True
        p0 = tf.paragraphs[0]
        r0 = p0.add_run(); r0.text = tag; r0.font.name = FONT_SANS; r0.font.size = Pt(9); r0.font.bold = True; r0.font.color.rgb = acc
        p1 = tf.add_paragraph(); p1.space_before = Pt(3)
        r1 = p1.add_run(); r1.text = tit; r1.font.name = FONT_SERIF; r1.font.size = Pt(14); r1.font.bold = True; r1.font.color.rgb = NAVY
        p2 = tf.add_paragraph(); p2.space_before = Pt(8); p2.line_spacing = 1.15
        r2 = p2.add_run(); r2.text = body; r2.font.name = FONT_SANS; r2.font.size = Pt(9.8); r2.font.color.rgb = DARK_TEXT

    add_callout(s3, 0.45, 5.42, 12.43, 1.48, "Área de vacancia y triple aporte de la tesis",
                "1) Caso único para Argentina con shocks estructurales identificados comparable 1 a 1 con la métrica y el escenario del FMI (Celasun et al., 2006 y Medeiros, 2012 trabajan en panel sin identificación estructural).   "
                "2) Traducción explícita de shocks monetarios de la FED (Uribe y Yue, 2006; Canova, 2005) a probabilidad de no estabilización.   "
                "3) Extensión al perímetro consolidado con el BCRA y adición de una métrica anual que conserva la valuación cambiaria.",
                ORANGE, SOFT_ORANGE_BG)

    add_notes(s3, "Destacar ante el jurado que las reglas de decisión de las tres hipótesis se fijaron ex ante (Tabla 4.4), evitando cherry-picking de métricas o niveles de significancia.")

    # =========================================================================
    # SLIDE 4 — MARCO TEÓRICO: REGLA DE BOHN Y DOS MÉTRICAS DE ESTABILIZACIÓN
    # =========================================================================
    s4 = prs.slides.add_slide(blank)
    set_bg(s4, WHITE)
    add_header(s4, "Marco Teórico", "Por qué la solvencia asintótica de Bohn no garantiza estabilización a 10 años", 4)

    add_callout(s4, 0.45, 1.05, 6.05, 1.45, "Identidad de acumulación de la deuda (con valuación cambiaria)",
                "dₜ = dₜ₋₁ · Mₜ − pbₜ + sfₜ + riₜ\n"
                "Mₜ = [(1 + iₜ + (1−a)·xₜ)(1 + (1−a)·eₜ)] / [(1 + πₜ)(1 + gₜ)]\n"
                "Con a = 0,422 (proporción en pesos federal), una depreciación real eₜ encarece directamente el 57,8% en moneda extranjera.",
                NAVY, CARD_BG)

    add_callout(s4, 6.80, 1.05, 6.08, 1.45, "Regla fiscal de Bohn (1998) y restricción de corto/mediano plazo",
                "pbₜ = α + ρ · dₜ₋₁ + γ · zₜ + uₜ\n"
                "• ρ > 0 asegura solvencia asintótica, pero la ratio solo converge si ρ > (r − g)/(1 + g).\n"
                "• En crisis externas con depreciación real y riesgo país alto, (r − g) supera holgadamente ρ y la fatiga fiscal (Ghosh et al., 2013) pone techo al ajuste.",
                ORANGE, SOFT_ORANGE_BG)

    add_styled_table(
        s4, 0.45, 2.75, 12.43, 2.45,
        ["Dimensión", "Definición operativa del FMI (FMI, 2022, recuadro 3 y párr. 63)", "Métrica anual complementaria (esta tesis)"],
        [
            ["Qué mide", "Si el resultado primario previsto en T cubre el primario estabilizador calculado con shocks promediados desde 2026.", "Si el resultado primario previsto en T alcanza para estabilizar la deuda en ese año específico (dₜ ≤ dₜ₋₁)."],
            ["Valuación cambiaria (TCRM)", "Excluida por construcción (asume variación nula del desvío de TCRM).", "Incluida año por año sobre el tramo dolarizado (1 − a = 57,8%)."],
            ["Ajuste stock-flujo (sfₜ)", "Excluido por construcción.", "Incluido y escalado por perímetro de deuda en pesos."],
            ["Rol en la tesis", "Métrica principal de contraste para H1b y H1a(ii) (comparabilidad directa).", "Métrica complementaria que capta la exposición cambiaria anual."],
        ],
        col_widths=[2.25, 5.20, 4.98],
        highlight_rows={1},
        font_pt=9.5,
    )

    add_callout(s4, 0.45, 5.45, 12.43, 1.42, "Canales externos y restricción externa",
                "• Restricción externa (Diamand, 1972; Thirlwall, 1979; Aruguete, 2021): crecer exige divisas para insumos y bienes de capital; esas mismas divisas sirven la deuda en dólares.\n"
                "• Shocks de la FED: elevan con rezago el riesgo país (Uribe y Yue, 2006), deprecian el TCRM (Canova, 2005), deprimen el crecimiento (amplificado por riesgo país; Neumeyer y Perri, 2005) y encarecen el costo directo en dólares.\n"
                "• Condiciones financieras globales: el VIX es la variable global más robusta para sostenibilidad en América Latina (Adler y Sosa, 2013).",
                NAVY, CARD_BG)

    add_notes(s4, "Explicar con claridad la diferencia clave entre la definición operativa del FMI (que promedia los shocks de toda la trayectoria y deja afuera el TCRM) y nuestra métrica anual. Esta diferencia conceptual explica casi todo el resultado central de la tesis.")

    # =========================================================================
    # SLIDE 5 — DATOS Y VENTANA 1996–2025
    # =========================================================================
    s5 = prs.slides.add_slide(blank)
    set_bg(s5, WHITE)
    add_header(s5, "Datos y Fuentes", "Serie trimestral 1996–2025 (111 obs.): tres décadas de cambios de régimen", 5)

    add_picture_fit(
        s5, FIG_DIR / "fig5_2_variables_endogenas.png",
        0.40, 1.00, 7.20, 5.75,
        "Figura 5.2. Evolución de las cuatro variables endógenas por mandato presidencial (1996T1–2025T4)."
    )

    add_styled_table(
        s5, 7.80, 1.05, 5.08, 3.65,
        ["Variable", "Fuente / Notas"],
        [
            ["Deuda federal bruta", "MECON (desde 1998T1); stock inicial 80,3% FMI (2026)."],
            ["Deuda consolidada BCRA", "MECON + BCRA neta (desde 2002T1); stock 52,1% FMI."],
            ["Resultado primario", "MECON sin rentas de propiedad (% PIB), alineado al FMI."],
            ["Crecimiento real PIB", "INDEC (variación trimestral); estacionalidad vía dummies."],
            ["Riesgo país (EMBI)", "J.P. Morgan / Ámbito; empalme 1996–1998T3 validado OOS."],
            ["TCRM", "BCRA; empalme 1996 con tipo de cambio real amplio BIS."],
            ["FED y VIX (exógenas)", "FRED + tasa sombra Wu-Xia (2016) en ZLB; CBOE VIX."],
        ],
        col_widths=[1.85, 3.23],
        font_pt=8.8,
    )

    add_callout(s5, 7.80, 4.92, 5.08, 1.98, "Control de calidad y empalmes (Apéndice A.2)",
                "• Estimación sobre 1998T2–2025T4 (111 trimestres efectivos).\n"
                "• Empalme EMBI solo entra en 1998T2–1998T3 y rezagos.\n"
                "• Prueba de cointegración del empalme (Engle-Granger y Johansen) incorporada en A.2; validación por pronóstico fuera de muestra y robustez desde 1999 sin empalme.",
                ORANGE, SOFT_ORANGE_BG)

    add_notes(s5, "Destacar la transparencia en datos: todas las series son públicas y reproducibles en Python. Señalar que el empalme del EMBI se validó fuera de muestra (y con cointegración en A.2 a pedido del director) y que la robustez desde 1999 confirma que los resultados no dependen de 1996–1998.")

    # =========================================================================
    # SLIDE 6 — ESTRATEGIA METODOLÓGICA (SVARX + MONTE CARLO)
    # =========================================================================
    s6 = prs.slides.add_slide(blank)
    set_bg(s6, WHITE)
    add_header(s6, "Metodología", "Arquitectura SVARX en niveles con retroalimentación y simulación de Monte Carlo", 6)

    steps = [
        ("01", "SVARX en niveles (p = 2)",
         "• 4 endógenas: resultado primario, crecimiento, EMBI, TCRM.\n"
         "• Exógenas: ΔFED (2 rezagos), VIX, estacionales, 2 quiebres (Bai-Perron: 2006T2, 2018T1) y 7 binarias presidenciales.\n"
         "• Deuda rezagada en las 4 ecuaciones (Favero y Giavazzi, 2007).\n"
         "• Niveles consistentes con raíces unitarias (Sims et al., 1990); p = 2 por Hannan-Quinn (autovalor máx. 0,776).", NAVY),
        ("02", "Identificación estructural",
         "• Bloque fiscal-actividad a la Blanchard y Perotti (2002): elasticidad cíclica automática de 0,25 (robustez 0 y 0,5).\n"
         "• Bloque cambiario y de riesgo (EMBI + TCRM) identificado en conjunto (sin supuesto arbitrario de orden interno).\n"
         "• Robustez con dos ordenamientos de Cholesky (primario primero y último).\n"
         "• Bloque externo (FED y VIX): exógeno por economía pequeña y abierta.", ORANGE),
        ("03", "Simulación Monte Carlo",
         "• 20.000 trayectorias (2026–2035) sobre escenario base FMI (2026), reproducido con desvío máx. de 0,12 pp.\n"
         "• Remuestreo conjunto de shocks estructurales e innovaciones AR(1) de VIX y FED en bloques de 8 trimestres (como el FMI).\n"
         "• Refinanciamiento anual λ = 0,282 (sensibilidad 0,15 y 0,40).\n"
         "• Retroalimentación de la deuda actualizada al cierre de cada año.", NAVY),
        ("04", "Inferencia y robustez",
         "• Bootstrap de bloques móviles (4 trimestres, diseño recursivo; Brüggemann et al., 2016) con 1.000 réplicas × 1.000 trayectorias.\n"
         "• Intervalos al 90% por percentiles de Hall (1992) y simples para varianzas; corrección de Bonferroni al 95%.\n"
         "• 21 especificaciones de robustez (incluidas diferencias, mixta, sin binarias, sin quiebres, 1 y 3 rezagos, Kilian 1998).", ORANGE),
    ]
    for i, (num, tit, body, acc) in enumerate(steps):
        col = i % 2
        row = i // 2
        cx = 0.45 + col * 6.32
        cy = 1.05 + row * 2.98
        add_rect(s6, cx, cy, 6.10, 2.75, CARD_BG, BORDER_GRAY, 0.5)
        add_rect(s6, cx, cy, 0.62, 2.75, acc)

        tn = s6.shapes.add_textbox(Inches(cx + 0.04), Inches(cy + 1.05), Inches(0.54), Inches(0.6))
        pn = tn.text_frame.paragraphs[0]
        pn.alignment = PP_ALIGN.CENTER
        rn = pn.add_run(); rn.text = num; rn.font.name = FONT_SERIF; rn.font.size = Pt(20); rn.font.bold = True; rn.font.color.rgb = WHITE

        tb = s6.shapes.add_textbox(Inches(cx + 0.78), Inches(cy + 0.14), Inches(5.18), Inches(2.50))
        tf = tb.text_frame
        tf.word_wrap = True
        p1 = tf.paragraphs[0]
        r1 = p1.add_run(); r1.text = tit; r1.font.name = FONT_SERIF; r1.font.size = Pt(13.5); r1.font.bold = True; r1.font.color.rgb = NAVY
        p2 = tf.add_paragraph(); p2.space_before = Pt(6); p2.line_spacing = 1.18
        r2 = p2.add_run(); r2.text = body; r2.font.name = FONT_SANS; r2.font.size = Pt(9.5); r2.font.color.rgb = DARK_TEXT

    add_notes(s6, "Si el jurado pregunta por estacionariedad: responder que en niveles MCO es consistente (Sims et al., 1990), que H1a requiere medir la reacción al nivel de deuda, y que las variantes mixta y en diferencias ya están estimadas y reportadas en la Tabla 6.7.")

    # =========================================================================
    # SLIDE 7 — RESULTADOS (1/4): REACCIÓN FISCAL Y RESPUESTA A LA FED
    # =========================================================================
    s7 = prs.slides.add_slide(blank)
    set_bg(s7, WHITE)
    add_header(s7, "Resultados · Estimación SVARX", "El resultado primario reacciona a la deuda, pero el canal macro de la FED es impreciso", 7)

    add_picture_fit(
        s7, FIG_DIR / "fig6_1_respuesta_fed.png",
        0.40, 1.02, 7.45, 5.75,
        "Figura 6.1. Respuestas dinámicas ante un aumento de +1 punto porcentual en la tasa de la FED (IC 90%)."
    )

    add_kpi_card(s7, 8.05, 1.05, 2.35, 1.25, "Reacción fiscal LP (ρ)", "0,079", "Superávit sube ante mayor deuda (Bohn)", NAVY, NAVY)
    add_kpi_card(s7, 10.55, 1.05, 2.33, 1.25, "Estabilidad SVARX", "0,776", "Autovalor máx. < 1 (p = 2, HQ)", ORANGE, ORANGE)

    add_bullets(s7, 8.05, 2.52, 4.83, 4.35, "Hallazgos de la estimación (1998T2–2025T4)", [
        ("Regla de Bohn verificada:", "el resultado primario responde positivamente a la deuda rezagada, pero un ρ de 0,079 solo estabiliza si (r−g) < 8%."),
        ("Canal de riesgo país (EMBI):", "con binarias presidenciales, el EMBI responde al alza entre 4 y 6 trimestres tras un shock de la FED (IC 90% excluye 0)."),
        ("Canales cambiario y fiscal:", "las respuestas del TCRM (leve apreciación) y del primario no muestran un patrón estable en una serie única de 30 años."),
        ("Diagnóstico honesto:", "persiste autocorrelación residual leve (Portmanteau p = 0,031) y heterocedasticidad en TCRM, atendida con bootstrap en bloques."),
    ], font_pt=9.8)

    add_notes(s7, "Mostrar honestidad empírica: la reacción fiscal es positiva y el canal del EMBI aparece con rezago (en línea con Uribe y Yue, 2006), pero con 111 trimestres de un solo país no se estiman con precisión todos los canales macro de la FED.")

    # =========================================================================
    # SLIDE 8 — RESULTADOS (2/4): ABANICO 2026–2035 Y CONTRASTE DE H1b
    # =========================================================================
    s8 = prs.slides.add_slide(blank)
    set_bg(s8, WHITE)
    add_header(s8, "Resultados · Hipótesis H1b", "Métrica FMI vs. métrica anual: la brecha está en la valuación cambiaria anual", 8)

    add_picture_fit(
        s8, FIG_DIR / "fig6_2_abanico_deuda.png",
        0.40, 1.02, 6.85, 5.75,
        "Figura 6.2. Abanico de simulación de la deuda federal bruta 2026–2035 (percentiles 5, 25, 50, 75 y 95)."
    )

    add_styled_table(
        s8, 7.45, 1.05, 5.43, 2.65,
        ["Métrica (deuda federal bruta)", "2031", "2035"],
        [
            ["Referencia FMI (2026)", "1,0%", "< 3,0%"],
            ["SVARX · Definición operativa FMI", "3,1% [0,0; 6,3]", "5,1% [0,0; 10,2]"],
            ["SVARX · Métrica anual (con TCRM)", "27,7% [20,6; 34,7]", "29,0% [25,0; 36,1]"],
            ["SVARX · Deuda 2031 > Deuda 2029", "20,0% [17,3; 26,7]", "—"],
            ["Ancho del abanico (P95 − P5)", "40,5 pp", "—"],
        ],
        col_widths=[2.53, 1.45, 1.45],
        highlight_rows={1, 2},
        font_pt=9.0,
    )

    add_callout(s8, 7.45, 3.92, 5.43, 1.40, "Veredicto H1b: NO respaldada",
                "Con la definición operativa del FMI (3,1% en 2031 y 5,1% en 2035), el límite inferior del IC 90% es 0,0% y no supera los umbrales de 1% y 3%. La tesis no encuentra evidencia de que el FMI subestime el riesgo medido con su propia regla.",
                RED_NO, CARD_BG)

    add_callout(s8, 7.45, 5.48, 5.43, 1.42, "Qué revela la métrica anual (27,7% / 29,0%)",
                "Al conservar la valuación cambiaria año a año (excluida en la fórmula del FMI), casi 3 de cada 10 trayectorias no estabilizan en 2031, y en 1 de cada 5 la deuda sube a lo largo de dos años (2029–2031).",
                ORANGE, SOFT_ORANGE_BG)

    add_notes(s8, "Este es el resultado central de la tesis. Enfatizar la disciplina científica: H1b NO se respalda con la definición del FMI. Pero la métrica anual destapa el riesgo que la definición promediada del FMI oculta por construcción.")

    # =========================================================================
    # SLIDE 9 — RESULTADOS (3/4): VARIANZA Y SUFICIENCIA FISCAL (H1a)
    # =========================================================================
    s9 = prs.slides.add_slide(blank)
    set_bg(s9, WHITE)
    add_header(s9, "Resultados · Hipótesis H1a", "88% de la varianza es externa y cambiaria; el superávit fiscal explica solo 1,6%", 9)

    add_picture_fit(
        s9, FIG_DIR / "fig6_3_varianza_por_bloque.png",
        0.40, 1.02, 6.10, 3.55,
        "Figura 6.3. Descomposición de la varianza de la deuda en 2035 por bloque."
    )
    add_picture_fit(
        s9, FIG_DIR / "fig6_4_suficiencia_superavit.png",
        6.75, 1.02, 6.13, 3.55,
        "Figura 6.4. Probabilidad de no estabilización en 2031 según superávit primario."
    )

    add_kpi_card(s9, 0.45, 4.92, 2.35, 1.10, "Bloque externo", "59,4%", "VIX domina sobre FED (13,3%)", NAVY, NAVY)
    add_kpi_card(s9, 2.95, 4.92, 2.35, 1.10, "Cambiario y riesgo", "28,3%", "TCRM + EMBI", ORANGE, ORANGE)
    add_kpi_card(s9, 5.45, 4.92, 2.15, 1.10, "Bloque fiscal", "1,6%", "Actividad: 10,7% (dif. 96,8 pp)", SLATE, NAVY)

    add_callout(s9, 7.80, 4.92, 5.08, 1.98, "Veredicto H1a: NO respaldada (se cumple 1 de 2 condiciones)",
                "• Condición (i) SÍ se cumple: shocks no fiscales dominan la varianza (98,4% vs. 1,6%; IC 90% excluye 0 en todas las identificaciones).\n"
                "• Condición (ii) NO se cumple bajo métrica FMI: llevar el superávit de 2031 al máximo histórico (3,29% PIB) baja la prob. a 0,9% (< 1%).\n"
                "• Contraste clave: con métrica anual, ese mismo 3,29% deja 23,0% sin estabilizar (bajar a 1% exigiría ~9% del PIB todos los años).",
                RED_NO, SOFT_ORANGE_BG)

    add_callout(s9, 0.45, 6.14, 7.15, 0.76, "Lectura económica integrada",
                "El superávit protege frente a deterioros persistentes de tasa y crecimiento (lo que mide el FMI), pero no aísla la ratio de deuda de saltos cambiarios anuales.",
                NAVY, CARD_BG)

    add_notes(s9, "Resaltar que las dos condiciones de H1a arrojan una conclusión matizada y muy rica: la varianza es abrumadoramente no fiscal, pero en la métrica promediada del FMI el superávit máximo histórico sí logra perforar el 1% (0,9%).")

    # =========================================================================
    # SLIDE 10 — RESULTADOS (4/4): SHOCK DE LA FED (H2)
    # =========================================================================
    s10 = prs.slides.add_slide(blank)
    set_bg(s10, WHITE)
    add_header(s10, "Resultados · Hipótesis H2", "Repetir la senda FED 2022–2025 suma +18,4 pp a la probabilidad de no estabilización", 10)

    add_picture_fit(
        s10, FIG_DIR / "fig5_3_fed_y_vix.png",
        0.40, 1.02, 6.50, 5.75,
        "Figura 5.3. Tasa de la FED (tasa sombra Wu-Xia en el límite cero) e índice VIX, 1996–2025 (incluye senda 2022–2025)."
    )

    add_styled_table(
        s10, 7.15, 1.05, 5.73, 2.35,
        ["Escenario FED (efecto en 2035)", "Δ Prob. anual", "Δ Prob. FMI", "Δ Deuda media"],
        [
            ["+1 DE permanente (+0,501 pp)", "+1,9 pp*", "+1,1 pp", "+2,4 pp PIB"],
            ["Senda 2022–2025 (+5,25 / +3,82)", "+18,4 pp**\n[6,3; 29,1]", "+17,1 pp*\n[0,6; 32,6]", "+19,3 pp PIB\n[-0,3; 31,3]"],
        ],
        col_widths=[2.13, 1.20, 1.20, 1.20],
        highlight_rows={1},
        font_pt=8.8,
    )
    nt = s10.shapes.add_textbox(Inches(7.15), Inches(3.44), Inches(5.73), Inches(0.26))
    nt.text_frame.margin_left = nt.text_frame.margin_top = 0
    rn = nt.text_frame.paragraphs[0].add_run()
    rn.text = "* IC 90% excluye cero.  ** Resiste además la corrección de Bonferroni (IC 95%)."
    rn.font.name = FONT_SANS
    rn.font.size = Pt(8.0)
    rn.font.italic = True
    rn.font.color.rgb = SLATE

    add_kpi_card(s10, 7.15, 3.80, 2.78, 1.18, "Canal directo en dólares", "77%", "14,8 de 19,3 pp entran por la identidad", ORANGE, ORANGE)
    add_kpi_card(s10, 10.10, 3.80, 2.78, 1.18, "Robustez senda 2022–25", "20 / 21", "Excluye 0 en 20 de 21 specs (excep. 2004)", NAVY, NAVY)

    add_callout(s10, 7.15, 5.15, 5.73, 1.75, "Veredicto H2: PARCIALMENTE respaldada",
                "• Respaldada en probabilidad (métrica anual) bajo la senda 2022–2025 (+18,4 pp, resiste Bonferroni y 20/21 especificaciones).\n"
                "• No respaldada en deuda esperada (+19,3 pp, IC 90% incluye el 0 por margen mínimo: -0,3) ni en el escenario +1 DE bajo Bonferroni.\n"
                "• El efecto opera sobre todo por el costo contable directo (77%), no por el canal indirecto estimado en el SVARX.",
                AMBER_PART, SOFT_ORANGE_BG)

    add_notes(s10, "Aclarar al jurado el asterisco (*): excluye cero al 90%; (**): resiste además la corrección de Bonferroni al 95%. Destacar la honestidad de separar el 77% de efecto contable directo del 23% de respuesta endógena.")

    # =========================================================================
    # SLIDE 11 — DISCUSIÓN: POR QUÉ NUESTRO ABANICO ES MÁS ANGOSTO
    # =========================================================================
    s11 = prs.slides.add_slide(blank)
    set_bg(s11, WHITE)
    add_header(s11, "Discusión · Contraste Metodológico", "Por qué el abanico SVARX (40,5 pp) es más angosto que el del FMI (71,5 pp)", 11)

    add_picture_fit(
        s11, FIG_DIR / "fig7_1_abanico_svarx_vs_fmi.png",
        0.40, 1.02, 6.20, 4.30,
        "Figura 7.1. Abanico SVARX vs. procedimiento del FMI sobre historia argentina."
    )
    add_picture_fit(
        s11, FIG_DIR / "fig7_2_impulsores_historicos.png",
        6.80, 1.02, 6.08, 4.30,
        "Figura 7.2. Impulsores anuales históricos (1997–2025) y peso extremo de 2002."
    )

    add_callout(s11, 0.45, 5.58, 12.43, 1.32, "Tres mecanismos que explican la diferencia entre abanicos (40,5 vs. 71,5 vs. 148,4 pp en 2031)",
                "1) El procedimiento del FMI toma desvíos respecto de una única media histórica sobre regímenes incompatibles (convertibilidad, 2002, cepo), lo que infla el ancho a 148,4 pp (sin 2002 cae a 115,7 pp; el propio FMI, 2023, diap. 8 y 12 advierte esta limitación).\n"
                "2) El SVARX absorbe los cambios de régimen con quiebres y binarias presidenciales, remuestrea solo las sorpresas no anticipadas y reprecia la tasa en dólares gradualmente según vencimientos (λ = 0,282).\n"
                "3) Pese a un abanico más angosto, la métrica anual del SVARX da 27,7% porque conserva la volatilidad cambiaria de cada año, mientras el FMI la promedia y excluye.",
                NAVY, CARD_BG)

    add_notes(s11, "Esta slide anticipa una pregunta clásica del jurado: '¿Cómo puede darles un abanico más angosto que el FMI y a la vez una probabilidad anual mucho mayor?' La respuesta está en estos tres mecanismos.")

    # =========================================================================
    # SLIDE 12 — ROBUSTEZ: 21 ESPECIFICACIONES Y EXTENSIÓN BCRA
    # =========================================================================
    s12 = prs.slides.add_slide(blank)
    set_bg(s12, WHITE)
    add_header(s12, "Robustez y Extensión", "Los hallazgos sobreviven en 21 especificaciones; qué cambia con diferencias y con el BCRA", 12)

    add_styled_table(
        s12, 0.45, 1.05, 12.43, 4.15,
        ["Especificación", "Prob. anual 2031", "Prob. FMI 2031", "Ancho 2031", "Δ Prob. FED 2035"],
        [
            ["Principal (deuda federal bruta, niveles, p = 2)", "27,7% [20,6; 34,7]", "3,1% [0,0; 6,3]", "40,5", "+18,4 pp [6,3; 29,1]"],
            ["Deuda consolidada con el BCRA (desde 2002)", "31,1% [27,6; 41,5]", "11,0% [2,7; 20,2]", "55,2", "+19,2 pp [3,2; 33,8]"],
            ["Canal de tasas en pesos (EMBI reprecia LC)", "29,5% [24,3; 36,5]", "9,0% [2,7; 17,0]", "51,6", "+22,7 pp [9,6; 35,3]"],
            ["Sin binarias presidenciales", "25,7% [19,0; 32,7]", "2,7% [0,0; 5,6]", "39,9", "+9,7 pp [1,5; 19,0]"],
            ["Sin retroalimentación de la deuda", "27,2% [22,0; 34,1]", "1,3% [0,0; 2,7]", "38,1", "+16,6 pp [6,3; 26,4]"],
            ["Un rezago (Schwarz) / Tres rezagos", "29,4% / 26,4%", "3,9% / 2,9%", "38,5 / 42,6", "+20,5 pp / +15,7 pp"],
            ["Muestra desde 1999 (sin empalme EMBI)", "28,0% [21,4; 35,5]", "3,2% [0,0; 6,5]", "40,9", "+19,4 pp [6,5; 30,8]"],
            ["Variante mixta / Variante en diferencias (Tabla 6.7)", "Consistentes en H1b", "H1b sigue NO resp.", "Estable", "Cambian H1a(ii) y H2"],
        ],
        col_widths=[4.35, 2.05, 2.00, 1.45, 2.58],
        highlight_rows={0, 1, 7},
        font_pt=8.9,
    )

    add_callout(s12, 0.45, 5.38, 6.05, 1.50, "Extensión consolidada con el BCRA (exploratoria)",
                "Con deuda consolidada (stock inicial 52,1% PIB), la probabilidad de no estabilización supera al FMI incluso con la definición operativa (11,0% [2,7; 20,2] en 2031). Sin embargo, 368 de 1.000 réplicas presentan trayectorias explosivas; se reporta como ejercicio exploratorio.",
                ORANGE, SOFT_ORANGE_BG)

    add_callout(s12, 6.75, 5.38, 6.13, 1.50, "Sensibilidad a estacionariedad (niveles vs. diferencias)",
                "En respuesta directa a la observación sobre raíces unitarias, se estimaron variantes mixta y en diferencias (Tabla 6.7): los resultados sobre la brecha métrica anual vs. FMI se sostienen, mientras que en diferencias puras se modifican H1a(ii) y la significancia de H2.",
                NAVY, CARD_BG)

    add_notes(s12, "Esta slide demuestra rigor extremo: el jurado ve de un vistazo que probamos 21 variantes (rezagos, muestras, sin empalme, Cholesky, Kilian 1998, sin quiebres, sin binarias, diferencias y mixta) y que declaramos sin ocultar dónde hay sensibilidad.")

    # =========================================================================
    # SLIDE 13 — LIMITACIONES Y ALCANCE
    # =========================================================================
    s13 = prs.slides.add_slide(blank)
    set_bg(s13, WHITE)
    add_header(s13, "Alcance y Limitaciones", "Cuatro límites explícitos del diseño y agendas de extensión futura", 13)

    lims = [
        ("Condicionado al escenario base del FMI",
         "Todas las probabilidades suponen vigente la senda macro del FMI (2026) (donde r < g toda la década) y que la estructura histórica 1996–2025 sigue gobernando los shocks.", NAVY),
        ("Muestra única y autocorrelación residual",
         "Con 111 trimestres de un solo país atravesado por crisis, queda autocorrelación residual leve (Portmanteau p = 0,031) y baja precisión en las IRF individuales ante la FED.", ORANGE),
        ("Supuestos estructurales fijos",
         "La proporción de deuda en pesos (a = 0,422) queda fija en el horizonte, igual que en el marco del FMI; no se simulan cambios endógenos de composición de moneda ni plazos.", NAVY),
        ("Sensibilidad a especificación y perímetro BCRA",
         "La extensión consolidada (desde 2002) proyecta un BCRA hoy casi sin pasivos con parámetros de un régimen anterior, y la versión en diferencias altera H1a(ii) y H2.", ORANGE),
    ]
    for i, (tit, body, acc) in enumerate(lims):
        col = i % 2
        row = i // 2
        cx = 0.45 + col * 6.32
        cy = 1.08 + row * 2.18
        add_callout(s13, cx, cy, 6.10, 1.95, tit, body, acc, CARD_BG if acc == NAVY else SOFT_ORANGE_BG)

    add_callout(s13, 0.45, 5.55, 12.43, 1.32, "Líneas de investigación futura",
                "1) Panel conjunto Argentina–Chile para ganar potencia estadística en las respuestas a la FED.   "
                "2) Shocks monetarios de alta frecuencia (sorpresas de comunicados FOMC) en lugar de variaciones trimestrales de la tasa.   "
                "3) Términos de intercambio como variable exógena y módulo explícito de balanza de pagos para contrastar directamente la restricción externa.",
                NAVY, CARD_BG)

    add_notes(s13, "Reconocer las limitaciones de frente antes de que las marque el jurado desactiva el 80% de las preguntas hostiles en la defensa.")

    # =========================================================================
    # SLIDE 14 — IMPLICANCIA DE POLÍTICA E INSTITUCIONAL (LEY 27.612)
    # =========================================================================
    s14 = prs.slides.add_slide(blank)
    set_bg(s14, WHITE)
    add_header(s14, "Implicancias de Política", "Qué debe mirar el Congreso bajo la Ley 27.612 al evaluar sostenibilidad", 14)

    add_kpi_card(s14, 0.45, 1.10, 3.90, 1.35, "Medido como el FMI", "3,1% (2031)", "Mismo orden que el 1% oficial (IC incluye 1%)", NAVY, NAVY)
    add_kpi_card(s14, 4.72, 1.10, 3.90, 1.35, "Con valuación cambiaria anual", "27,7% (2031)", "Casi 3 de cada 10 trayectorias no estabilizan", ORANGE, ORANGE)
    add_kpi_card(s14, 8.98, 1.10, 3.90, 1.35, "Riesgo de ciclo FED (2022–25)", "+18,4 pp", "Eleva la prob. de no estabilización en 2035", NAVY, NAVY)

    add_bullets(s14, 0.45, 2.75, 12.43, 2.75, "Tres mensajes para la decisión de política pública", [
        ("1. No hay subestimación oculta dentro de la métrica del FMI:", "bajo su propia regla operativa (promediada y sin TCRM), nuestros resultados con shocks identificados y retroalimentación arrojan el mismo orden de magnitud."),
        ("2. Pero esa métrica sola es insuficiente para una economía dolarizada:", "dejar afuera la valuación cambiaria anual oculta la principal fuente de incertidumbre (87,7% de la varianza viene de shocks externos, cambiarios y de riesgo país)."),
        ("3. Lectura complementaria obligatoria para la Ley 27.612:", "toda evaluación remitida al Congreso al autorizar emisiones en moneda y legislación extranjeras sobre el tope presupuestario o programas con el FMI debe acompañar la cifra del organismo con métricas de exposición cambiaria anual y pruebas de estrés del ciclo monetario de EE. UU."),
    ], font_pt=11.0)

    add_callout(s14, 0.45, 5.75, 12.43, 1.12, "Superávit primario: condición necesaria, no blindaje completo",
                "El equilibrio fiscal sigue siendo indispensable para anclar la trayectoria ante deterioros persistentes de tasas y crecimiento, pero no sustituye la gestión del descalce de monedas ni la acumulación de reservas frente a shocks externos.",
                ORANGE, SOFT_ORANGE_BG)

    add_notes(s14, "Cerrar el arco con la Ley 27.612 que abrimos en la Introducción: la tesis no es ni una crítica ideológica al FMI ni una apología ciega, sino una herramienta técnica complementaria para decisiones parlamentarias de deuda.")

    # =========================================================================
    # SLIDE 15 — SÍNTESIS FINAL (Fondo #0B2545, estilo S20 de bursátil)
    # =========================================================================
    s15 = prs.slides.add_slide(blank)
    set_bg(s15, NAVY)
    add_rect(s15, 0.0, 0.0, 13.333, 0.08, ORANGE)

    tb_h = s15.shapes.add_textbox(Inches(0.65), Inches(0.45), Inches(12.0), Inches(0.9))
    p = tb_h.text_frame.paragraphs[0]
    r = p.add_run(); r.text = "Síntesis final y veredicto de hipótesis"
    r.font.name = FONT_SERIF; r.font.size = Pt(34); r.font.bold = True; r.font.color.rgb = WHITE

    verdicts = [
        ("H1a · Suficiencia fiscal", "NO RESPALDADA",
         "Shocks no fiscales explican 98,4% de la varianza (cond. i cumplida), pero con la métrica del FMI el superávit máximo histórico baja la prob. a 0,9% (< 1%). Con métrica anual queda en 23,0%.", ORANGE),
        ("H1b · Comparación con el FMI", "NO RESPALDADA",
         "Con la definición operativa del FMI (3,1% en 2031; 5,1% en 2035), el IC 90% incluye 0% y no supera los umbrales de 1% y 3%. El riesgo alto (27,7%) surge al incluir la valuación cambiaria anual.", ORANGE),
        ("H2 · Endurecimiento de la FED", "PARCIALMENTE RESPALDADA",
         "La senda 2022–2025 suma +18,4 pp a la probabilidad anual en 2035 (resiste Bonferroni y 20/21 specs), pero la deuda esperada (+19,3 pp) roza el 0 y el 77% opera por costo directo en dólares.", WHITE),
    ]
    for i, (hip, ver, desc, vcol) in enumerate(verdicts):
        cx = 0.65 + i * 4.10
        add_rect(s15, cx, 1.55, 3.85, 3.45, RGBColor(0x13, 0x33, 0x5B), RGBColor(0x28, 0x4E, 0x7A), 1.0)
        add_rect(s15, cx, 1.55, 3.85, 0.07, ORANGE if i < 2 else LIGHT_SLATE)
        tb = s15.shapes.add_textbox(Inches(cx + 0.18), Inches(1.75), Inches(3.49), Inches(3.10))
        tf = tb.text_frame; tf.word_wrap = True
        p0 = tf.paragraphs[0]
        r0 = p0.add_run(); r0.text = hip.upper(); r0.font.name = FONT_SANS; r0.font.size = Pt(9.5); r0.font.bold = True; r0.font.color.rgb = LIGHT_SLATE
        p1 = tf.add_paragraph(); p1.space_before = Pt(6)
        r1 = p1.add_run(); r1.text = ver; r1.font.name = FONT_SERIF; r1.font.size = Pt(16); r1.font.bold = True; r1.font.color.rgb = vcol
        p2 = tf.add_paragraph(); p2.space_before = Pt(10); p2.line_spacing = 1.2
        r2 = p2.add_run(); r2.text = desc; r2.font.name = FONT_SANS; r2.font.size = Pt(10); r2.font.color.rgb = WHITE

    add_rect(s15, 0.65, 5.30, 12.05, 1.45, RGBColor(0x13, 0x33, 0x5B), ORANGE, 1.2)
    tb_t = s15.shapes.add_textbox(Inches(0.90), Inches(5.48), Inches(11.55), Inches(1.15))
    tft = tb_t.text_frame; tft.word_wrap = True
    pt = tft.paragraphs[0]
    rt1 = pt.add_run(); rt1.text = "Conclusión central:  "; rt1.font.name = FONT_SERIF; rt1.font.size = Pt(13); rt1.font.bold = True; rt1.font.color.rgb = ORANGE
    rt2 = pt.add_run()
    rt2.text = (
        "Bajo la métrica del FMI, la deuda federal bruta argentina presenta un riesgo de no estabilización del mismo orden que el informado por el organismo; "
        "sin embargo, al incorporar la valuación anual en moneda extranjera y el ciclo monetario de Estados Unidos, el riesgo efectivo asciende a casi 3 de cada 10 trayectorias "
        "y queda dominado en un 88% por shocks externos, cambiarios y de riesgo soberano que el superávit fiscal no controla."
    )
    rt2.font.name = FONT_SANS; rt2.font.size = Pt(11); rt2.font.color.rgb = WHITE

    add_notes(s15, "Pausa de cierre ejecutivo antes del '¡Gracias!': dejar en pantalla los tres veredictos claros y la conclusión central para abrir la ronda de preguntas del jurado.")

    # =========================================================================
    # SLIDE 16 — CIERRE (Fondo #0B2545, estilo S21 de bursátil)
    # =========================================================================
    s16 = prs.slides.add_slide(blank)
    set_bg(s16, NAVY)
    add_rect(s16, 0.0, 0.0, 0.22, 7.5, ORANGE)

    tb_g = s16.shapes.add_textbox(Inches(0.95), Inches(1.90), Inches(11.4), Inches(1.3))
    pg = tb_g.text_frame.paragraphs[0]
    rg = pg.add_run(); rg.text = "¡Gracias!"
    rg.font.name = FONT_SERIF; rg.font.size = Pt(60); rg.font.bold = True; rg.font.color.rgb = WHITE

    add_rect(s16, 0.95, 3.30, 2.4, 0.05, ORANGE)

    tb_a = s16.shapes.add_textbox(Inches(0.95), Inches(3.55), Inches(11.4), Inches(1.2))
    tfa = tb_a.text_frame; tfa.word_wrap = True
    pa1 = tfa.paragraphs[0]
    ra1 = pa1.add_run(); ra1.text = "Santiago Páez  ·  Federico Chillón  ·  Emiliano Carricondo"
    ra1.font.name = FONT_SANS; ra1.font.size = Pt(16); ra1.font.bold = True; ra1.font.color.rgb = WHITE
    pa2 = tfa.add_paragraph(); pa2.space_before = Pt(6)
    ra2 = pa2.add_run(); ra2.text = "Director: Pablo Mahnic   |   Licenciatura en Economía · FCE UNCUYO · Diciembre de 2026"
    ra2.font.name = FONT_SANS; ra2.font.size = Pt(12); ra2.font.color.rgb = LIGHT_SLATE

    tb_ref = s16.shapes.add_textbox(Inches(0.95), Inches(5.35), Inches(11.4), Inches(1.5))
    tfr = tb_ref.text_frame; tfr.word_wrap = True
    pr0 = tfr.paragraphs[0]
    rr0 = pr0.add_run(); rr0.text = "Referencias metodológicas principales:"
    rr0.font.name = FONT_SANS; rr0.font.size = Pt(9.5); rr0.font.bold = True; rr0.font.color.rgb = ORANGE
    pr1 = tfr.add_paragraph(); pr1.space_before = Pt(4); pr1.line_spacing = 1.2
    rr1 = pr1.add_run()
    rr1.text = (
        "Blanchard y Perotti (2002) · Bohn (1998, 2007) · Brüggemann, Jentsch y Trenkler (2016) · Calvo, Izquierdo y Talvi (2003) · "
        "Celasun, Debrun y Ostry (2006) · Favero y Giavazzi (2007) · FMI (2021, 2022, 2026) · Ghosh et al. (2013) · "
        "Neumeyer y Perri (2005) · Sims, Stock y Watson (1990) · Uribe y Yue (2006) · Wu y Xia (2016)."
    )
    rr1.font.name = FONT_SANS; rr1.font.size = Pt(9.5); rr1.font.color.rgb = LIGHT_SLATE

    add_notes(s16, "Cierre formal y apertura a preguntas del tribunal.")

    OUT_LOCAL.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(OUT_LOCAL))
    if OUT_DRIVE.parent.exists():
        prs.save(str(OUT_DRIVE))
    print(f"[OK] Guardado local: {OUT_LOCAL} ({OUT_LOCAL.stat().st_size:,} B)")
    if OUT_DRIVE.exists():
        print(f"[OK] Guardado Drive: {OUT_DRIVE} ({OUT_DRIVE.stat().st_size:,} B)")


if __name__ == "__main__":
    build_deck()
