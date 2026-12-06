"""Genera la presentación de defensa de la tesis en formato PowerPoint (.pptx).

Replica fielmente el diseño limpio y sobrio de TrabajoFinalEyTBChillonFedericoAluar_HOMOGENEO.pptx:
- 16:9 widescreen (13.333 x 7.50 in)
- Header sólido Deep Navy (#0B2545) sin líneas decorativas inferiores
- Tarjetas con esquinas suavemente redondeadas (#F1F4F8), SIN barras laterales ni barras superiores de acento
- Texto limpio directo sobre fondo blanco (sin viñetas cuadradas ni cajas sobrecargadas)
- Gráficos en contenedor blanco con borde sutil redondeado
- Portada, Síntesis Final (tarjetas claras + bullets limpios sobre #0B2545) y Cierre idénticos al modelo de bursátil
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

# Paleta exacta de TrabajoFinalEyTBChillonFedericoAluar_HOMOGENEO.pptx
NAVY = RGBColor(0x0B, 0x25, 0x45)
ORANGE = RGBColor(0xE8, 0x83, 0x3A)
SLATE = RGBColor(0x5C, 0x6B, 0x7F)
DARK_TEXT = RGBColor(0x1E, 0x29, 0x3B)
CARD_BG = RGBColor(0xF1, 0xF4, 0xF8)
SOFT_ROW = RGBColor(0xF5, 0xF7, 0xFA)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT_SLATE = RGBColor(0xCB, 0xD5, 0xE1)
BORDER_SUBTLE = RGBColor(0xDC, 0xE3, 0xEC)
CRIMSON = RGBColor(0xA6, 0x1C, 0x1C)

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


def add_card(slide, x, y, w, h, fill_color: RGBColor = CARD_BG, line_color: RGBColor | None = None, radius: float = 0.06):
    sh = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.adjustments[0] = radius
    sh.fill.solid()
    sh.fill.fore_color.rgb = fill_color
    if line_color is None:
        sh.line.fill.background()
    else:
        sh.line.color.rgb = line_color
        sh.line.width = Pt(0.75)
    return sh


def add_header(slide, section: str, title: str, slide_num: int):
    # Header idéntico al de bursátil: bloque sólido #0B2545 limpio, sin línea naranja debajo
    add_rect(slide, 0.0, 0.0, 13.333, 0.76, NAVY)

    tb = slide.shapes.add_textbox(Inches(0.50), Inches(0.08), Inches(12.33), Inches(0.64))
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

    # Footer discreto abajo a la derecha (idéntico a bursátil)
    fr = slide.shapes.add_textbox(Inches(8.80), Inches(7.16), Inches(4.03), Inches(0.22))
    fr.text_frame.margin_right = fr.text_frame.margin_top = 0
    pfr = fr.text_frame.paragraphs[0]
    pfr.alignment = PP_ALIGN.RIGHT
    rr = pfr.add_run()
    rr.text = f"Deuda Pública Argentina 2026–2035 - FCE UNCUYO  |  {slide_num:02d}"
    rr.font.name = FONT_SANS
    rr.font.size = Pt(8)
    rr.font.color.rgb = SLATE


def add_kpi_card(slide, x, y, w, h, label: str, value: str, sub: str = "", value_color: RGBColor = NAVY):
    # Tarjeta redondeada limpia #F1F4F8 sin barras de color (exactamente como S03 y S13 de bursátil)
    add_card(slide, x, y, w, h, CARD_BG, BORDER_SUBTLE, radius=0.07)

    tb = slide.shapes.add_textbox(Inches(x + 0.16), Inches(y + 0.14), Inches(w - 0.32), Inches(h - 0.22))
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
    r2.font.size = Pt(21)
    r2.font.bold = True
    r2.font.color.rgb = value_color

    if sub:
        p3 = tf.add_paragraph()
        p3.space_before = Pt(3)
        r3 = p3.add_run()
        r3.text = sub
        r3.font.name = FONT_SANS
        r3.font.size = Pt(8.5)
        r3.font.color.rgb = SLATE


def add_soft_box(slide, x, y, w, h, title: str, body: str, bg: RGBColor = CARD_BG, title_color: RGBColor = NAVY):
    # Caja suave redondeada SIN barra vertical a la izquierda
    add_card(slide, x, y, w, h, bg, BORDER_SUBTLE, radius=0.05)

    tb = slide.shapes.add_textbox(Inches(x + 0.18), Inches(y + 0.14), Inches(w - 0.36), Inches(h - 0.24))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0

    p1 = tf.paragraphs[0]
    r1 = p1.add_run()
    r1.text = title
    r1.font.name = FONT_SANS
    r1.font.size = Pt(10.5)
    r1.font.bold = True
    r1.font.color.rgb = title_color

    p2 = tf.add_paragraph()
    p2.space_before = Pt(4)
    p2.line_spacing = 1.18
    r2 = p2.add_run()
    r2.text = body
    r2.font.name = FONT_SANS
    r2.font.size = Pt(9.8)
    r2.font.color.rgb = DARK_TEXT


def add_prose_list(slide, x, y, w, h, heading: str | None, items: list[tuple[str, str]], font_pt: float = 10.5):
    # Texto limpio directo sobre fondo blanco, sin viñetas de colores artificiales (como S03 de bursátil)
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
        p.space_before = Pt(8)
        p.line_spacing = 1.18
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


def add_picture_card(slide, img_path: pathlib.Path, x, y, w, h, caption: str | None = None):
    # Contenedor blanco redondeado con borde sutil (idéntico a S03 y S13 de bursátil)
    add_card(slide, x, y, w, h, WHITE, BORDER_SUBTLE, radius=0.03)
    pad_x, pad_top, pad_bot = 0.14, 0.12, (0.34 if caption else 0.12)
    max_w = w - 2 * pad_x
    max_h = h - pad_top - pad_bot
    with Image.open(img_path) as im:
        iw, ih = im.size
    ratio = iw / ih
    box_ratio = max_w / max_h
    if ratio > box_ratio:
        pw = max_w
        ph = max_w / ratio
    else:
        ph = max_h
        pw = max_h * ratio
    px = x + pad_x + (max_w - pw) / 2
    py = y + pad_top + (max_h - ph) / 2
    slide.shapes.add_picture(str(img_path), Inches(px), Inches(py), width=Inches(pw), height=Inches(ph))
    if caption:
        ctb = slide.shapes.add_textbox(Inches(x + 0.14), Inches(y + h - 0.30), Inches(w - 0.28), Inches(0.24))
        ctb.text_frame.word_wrap = True
        ctb.text_frame.margin_top = ctb.text_frame.margin_left = 0
        p = ctb.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.LEFT
        r = p.add_run()
        r.text = caption
        r.font.name = FONT_SANS
        r.font.size = Pt(7.8)
        r.font.italic = True
        r.font.color.rgb = SLATE


def add_styled_table(slide, x, y, w, h, headers: list[str], rows: list[list[str]], col_widths: list[float] | None = None, highlight_rows: set[int] | None = None, font_pt: float = 9.5):
    tbl_shape = slide.shapes.add_table(len(rows) + 1, len(headers), Inches(x), Inches(y), Inches(w), Inches(h))
    tbl = tbl_shape.table
    if col_widths:
        for i, cw in enumerate(col_widths):
            tbl.columns[i].width = Inches(cw)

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

    hl = highlight_rows or set()
    for r_idx, row in enumerate(rows):
        bg = CARD_BG if (r_idx % 2 == 1) else WHITE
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
            r.font.size = Pt(font_pt - 0.2)
            r.font.bold = (r_idx in hl)
            r.font.color.rgb = NAVY if r_idx in hl else DARK_TEXT


def add_notes(slide, text: str):
    slide.notes_slide.notes_text_frame.text = text


def build_deck():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # =========================================================================
    # SLIDE 1 — PORTADA (limpia, idéntica a bursatil_01.png, sin barras)
    # =========================================================================
    s1 = prs.slides.add_slide(blank)
    set_bg(s1, NAVY)

    logo = FIG_DIR / "logo_fce_uncuyo.png"
    if logo.exists():
        add_card(s1, 10.35, 0.55, 2.38, 0.96, WHITE, None, radius=0.08)
        with Image.open(logo) as im:
            iw, ih = im.size
        ratio = iw / ih
        pw = 2.14
        ph = pw / ratio
        s1.shapes.add_picture(str(logo), Inches(10.47), Inches(0.55 + (0.96 - ph) / 2), width=Inches(pw), height=Inches(ph))

    tb_title = s1.shapes.add_textbox(Inches(0.95), Inches(1.85), Inches(11.2), Inches(2.5))
    tf = tb_title.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.line_spacing = 1.15
    r = p.add_run()
    r.text = "PROBABILIDAD DE NO ESTABILIZACIÓN DE LA DEUDA PÚBLICA ARGENTINA, 2026–2035"
    r.font.name = FONT_SERIF
    r.font.size = Pt(31)
    r.font.bold = True
    r.font.color.rgb = WHITE

    p_sub = tf.add_paragraph()
    p_sub.space_before = Pt(18)
    r_sub = p_sub.add_run()
    r_sub.text = "Un modelo SVARX con determinantes macroeconómicos y política monetaria de Estados Unidos\nAutores: Santiago Páez, Federico Chillón y Emiliano Carricondo  |  Director: Pablo Mahnic"
    r_sub.font.name = FONT_SANS
    r_sub.font.size = Pt(14)
    r_sub.font.color.rgb = LIGHT_SLATE

    tb_foot = s1.shapes.add_textbox(Inches(0.95), Inches(6.55), Inches(11.2), Inches(0.4))
    pf = tb_foot.text_frame.paragraphs[0]
    rf = pf.add_run()
    rf.text = "Facultad de Ciencias Económicas - UNCUYO  |  Tesis Final de Grado  |  Mendoza, Diciembre de 2026"
    rf.font.name = FONT_SANS
    rf.font.size = Pt(10.5)
    rf.font.color.rgb = SLATE

    add_notes(s1, "Presentación de la tesis de grado en Economía (FCE UNCUYO). Evaluamos la sostenibilidad probabilística de la deuda pública argentina en 2026–2035 con un modelo SVARX identificado, comparable directamente con el escenario base y la métrica del FMI (2026).")

    # =========================================================================
    # SLIDE 2 — CONTEXTO Y PREGUNTAS DE INVESTIGACIÓN
    # =========================================================================
    s2 = prs.slides.add_slide(blank)
    set_bg(s2, WHITE)
    add_header(s2, "Contexto | Motivación", "¿Alcanza el superávit primario para estabilizar la deuda en 2026–2035?", 2)

    add_kpi_card(s2, 0.50, 1.02, 2.92, 1.18, "Deuda federal bruta (2025)", "80,3% PIB", "Punto de partida FMI (2026)")
    add_kpi_card(s2, 3.63, 1.02, 2.92, 1.18, "Deuda en moneda extranjera", "USD 248.458 M", "Admin. Central a jul-2026 (OPC)")
    add_kpi_card(s2, 6.77, 1.02, 2.92, 1.18, "No estabilización FMI", "1% / <3%", "Mediano plazo (2031) y 2035")
    add_kpi_card(s2, 9.90, 1.02, 2.93, 1.18, "Deuda consolidada BCRA", "52,1% PIB", "Extensión (pasivos BCRA: 3,3%)")

    add_prose_list(s2, 0.50, 2.50, 5.95, 3.25, "El problema económico e institucional", [
        ("Patrón histórico:", "dependencia externa, interrupciones súbitas de capitales y cesaciones de pago (2001, 2020)."),
        ("Descalce de monedas:", "más de la mitad de la deuda está en moneda extranjera; una depreciación real mueve la ratio más que años de ajuste fiscal."),
        ("Ley 27.612:", "exige ley especial del Congreso para emisiones en moneda y legislación extranjeras sobre el tope presupuestario y para programas con el FMI."),
        ("Vacío en la evaluación oficial:", "el abanico del FMI genera shocks sin identificar su origen ni retroalimentación de la deuda."),
    ], font_pt=10.5)

    add_soft_box(s2, 6.77, 2.52, 6.06, 1.48, "Pregunta principal",
                 "¿En qué medida el crecimiento, el tipo de cambio real, el riesgo país y el resultado primario de Argentina (1996–2025) condicionan la sostenibilidad de la deuda en 2026–2035, y cuál es la probabilidad de que no se estabilice bajo el escenario base del FMI?")
    add_soft_box(s2, 6.77, 4.18, 6.06, 1.38, "Pregunta específica (política monetaria de Estados Unidos)",
                 "¿Cómo y en qué magnitud impactaría un endurecimiento de la política monetaria de la Reserva Federal (FED) sobre la trayectoria de la deuda y su probabilidad de no estabilizarse en 2026–2035?")
    add_soft_box(s2, 0.50, 5.86, 12.33, 1.00, "Comparabilidad directa con el FMI (2026)",
                 "Se usa el mismo perímetro (deuda federal bruta), el mismo stock inicial (80,3% del PIB), el mismo escenario base 2026–2035 (CR 26/105) y la definición operativa de su guía (FMI, 2022, recuadro 3 y párr. 63), sumando una métrica anual que conserva la valuación cambiaria.")

    add_notes(s2, "Presentar la motivación: tras el ajuste fiscal de 2024 y la colocación local en dólares de dic-2025 (rendimiento 9,26%), la deuda federal cerró 2025 en 80,3% del PIB. El FMI estima solo 1% de no estabilización en 2031 y <3% en 2035.")

    # =========================================================================
    # SLIDE 3 — HIPÓTESIS Y VACANCIA
    # =========================================================================
    s3 = prs.slides.add_slide(blank)
    set_bg(s3, WHITE)
    add_header(s3, "Diseño de Investigación | Hipótesis", "Tres hipótesis contrastables con reglas fijadas antes de estimar", 3)

    cards = [
        ("HIPÓTESIS H1a", "Suficiencia del superávit primario",
         "Crecimiento, TCRM, riesgo país y resultado primario condicionan la sostenibilidad; el superávit primario por sí solo no basta.\n\n"
         "Condición (i): varianza no fiscal > fiscal en 2035 (IC 90% excluye 0).\n\n"
         "Condición (ii): llevando el superávit de 2031 al máximo histórico (3,29% PIB), la probabilidad de no estabilización (métrica FMI) sigue > 1%."),
        ("HIPÓTESIS H1b", "Comparación frente al abanico del FMI",
         "La probabilidad de no estabilización de la deuda federal bruta supera la que informa el FMI (1% en 2031 y 3% en 2035), porque el modelo incluye retroalimentación de la deuda.\n\n"
         "Criterio: el límite inferior del IC 90% (definición operativa del FMI) supera 1% en 2031 y 3% en 2035.\n\n"
         "Se informa además la corrección de Bonferroni (IC 95%)."),
        ("HIPÓTESIS H2", "Endurecimiento de la tasa de la FED",
         "Un endurecimiento de la FED eleva la trayectoria esperada de la deuda y su probabilidad de no estabilización en 2035.\n\n"
         "Escenario 1: +1 desvío estándar permanente (+0,501 pp desde 2026T1).\n\n"
         "Escenario 2: repetición de la senda 2022–2025 (+5,25 pp, queda +3,82 pp). Respaldada si IC 90% excluye 0 en probabilidad y deuda esperada."),
    ]
    for i, (tag, tit, body) in enumerate(cards):
        cx = 0.50 + i * 4.20
        add_card(s3, cx, 1.05, 3.94, 4.20, CARD_BG, BORDER_SUBTLE, radius=0.05)
        tb = s3.shapes.add_textbox(Inches(cx + 0.20), Inches(1.22), Inches(3.54), Inches(3.88))
        tf = tb.text_frame
        tf.word_wrap = True
        p0 = tf.paragraphs[0]
        r0 = p0.add_run(); r0.text = tag; r0.font.name = FONT_SANS; r0.font.size = Pt(8.5); r0.font.bold = True; r0.font.color.rgb = SLATE
        p1 = tf.add_paragraph(); p1.space_before = Pt(4)
        r1 = p1.add_run(); r1.text = tit; r1.font.name = FONT_SERIF; r1.font.size = Pt(13.5); r1.font.bold = True; r1.font.color.rgb = NAVY
        p2 = tf.add_paragraph(); p2.space_before = Pt(10); p2.line_spacing = 1.16
        r2 = p2.add_run(); r2.text = body; r2.font.name = FONT_SANS; r2.font.size = Pt(9.6); r2.font.color.rgb = DARK_TEXT

    add_soft_box(s3, 0.50, 5.48, 12.33, 1.38, "Área de vacancia y aporte de la tesis",
                 "1) Estimación de caso único para Argentina con shocks estructurales identificados comparable con la métrica y escenario del FMI (Celasun et al., 2006 y Medeiros, 2012 trabajan en panel sin identificación estructural).   "
                 "2) Traducción explícita de shocks monetarios de la FED (Uribe y Yue, 2006; Canova, 2005) a probabilidad de no estabilización.   "
                 "3) Extensión al perímetro consolidado con el BCRA y métrica anual que conserva la valuación cambiaria.")

    add_notes(s3, "Destacar ante el jurado que las reglas de decisión de las tres hipótesis se fijaron ex ante (Tabla 4.4).")

    # =========================================================================
    # SLIDE 4 — MARCO TEÓRICO
    # =========================================================================
    s4 = prs.slides.add_slide(blank)
    set_bg(s4, WHITE)
    add_header(s4, "Marco Teórico | Sostenibilidad", "Por qué la solvencia asintótica de Bohn no garantiza estabilización a 10 años", 4)

    add_soft_box(s4, 0.50, 1.02, 6.02, 1.48, "Identidad de acumulación de la deuda (con valuación cambiaria)",
                 "dₜ = dₜ₋₁ · Mₜ − pbₜ + sfₜ + riₜ\n"
                 "Mₜ = [(1 + iₜ + (1−a)·xₜ)(1 + (1−a)·eₜ)] / [(1 + πₜ)(1 + gₜ)]\n"
                 "Con a = 0,422 (tramo en pesos), una depreciación real eₜ encarece directamente el 57,8% en moneda extranjera.")

    add_soft_box(s4, 6.80, 1.02, 6.03, 1.48, "Regla fiscal de Bohn (1998) y techo por fatiga fiscal",
                 "pbₜ = α + ρ · dₜ₋₁ + γ · zₜ + uₜ\n"
                 "ρ > 0 asegura solvencia asintótica, pero la ratio solo converge si ρ > (r − g)/(1 + g). En episodios de estrés externo, (r − g) supera holgadamente ρ y la fatiga fiscal (Ghosh et al., 2013) limita el ajuste.")

    add_styled_table(
        s4, 0.50, 2.75, 12.33, 2.45,
        ["Dimensión", "Definición operativa del FMI (FMI, 2022, recuadro 3 y párr. 63)", "Métrica anual complementaria (esta tesis)"],
        [
            ["Qué mide", "Si el resultado primario previsto en T cubre el primario estabilizador calculado con shocks promediados desde 2026.", "Si el resultado primario previsto en T alcanza para estabilizar la deuda en ese año específico (dₜ ≤ dₜ₋₁)."],
            ["Valuación cambiaria (TCRM)", "Excluida por construcción (asume variación nula del desvío de TCRM).", "Incluida año por año sobre el tramo dolarizado (1 − a = 57,8%)."],
            ["Ajuste stock-flujo (sfₜ)", "Excluido por construcción.", "Incluido y escalado por perímetro de deuda en pesos."],
            ["Rol en la tesis", "Métrica principal de contraste para H1b y H1a(ii) (comparabilidad directa).", "Métrica complementaria que capta la exposición cambiaria anual."],
        ],
        col_widths=[2.25, 5.15, 4.93],
        highlight_rows={1},
        font_pt=9.5,
    )

    add_prose_list(s4, 0.50, 5.42, 12.33, 1.50, None, [
        ("Restricción externa (Diamand, 1972; Thirlwall, 1979; Aruguete, 2021):", "crecer demanda divisas para insumos y bienes de capital; esas mismas divisas sirven la deuda en dólares."),
        ("Canales externos:", "la tasa de la FED eleva con rezago el riesgo país (Uribe y Yue, 2006), deprecia el TCRM (Canova, 2005) y encarece el costo directo en dólares; el riesgo país amplifica el ciclo (Neumeyer y Perri, 2005) y el VIX es la variable global más robusta (Adler y Sosa, 2013)."),
    ], font_pt=9.8)

    add_notes(s4, "Explicar la diferencia clave entre la definición operativa del FMI y nuestra métrica anual. Esta distinción explica casi todo el resultado central.")

    # =========================================================================
    # SLIDE 5 — DATOS Y VENTANA 1996–2025
    # =========================================================================
    s5 = prs.slides.add_slide(blank)
    set_bg(s5, WHITE)
    add_header(s5, "Datos | Ventana 1996–2025", "Serie trimestral 1996–2025 (111 obs.): tres décadas de cambios de régimen", 5)

    add_picture_card(
        s5, FIG_DIR / "fig5_2_variables_endogenas.png",
        0.50, 1.02, 7.15, 5.88,
        "Figura 5.2. Variables endógenas por mandato presidencial (1996T1–2025T4). Fuente: elaboración propia."
    )

    add_styled_table(
        s5, 7.90, 1.02, 4.93, 3.70,
        ["Variable", "Fuente y tratamiento"],
        [
            ["Deuda federal bruta", "MECON (desde 1998T1); stock inicial 80,3% FMI (2026)."],
            ["Deuda consolidada BCRA", "MECON + BCRA neta (desde 2002T1); stock 52,1% FMI."],
            ["Resultado primario", "MECON sin rentas de propiedad (% PIB), igual al FMI."],
            ["Crecimiento real PIB", "INDEC (variación trimestral); estacionalidad vía dummies."],
            ["Riesgo país (EMBI)", "J.P. Morgan / Ámbito; empalme 1996–1998T3 validado OOS."],
            ["TCRM", "BCRA; empalme 1996 con tipo de cambio real amplio BIS."],
            ["FED y VIX (exógenas)", "FRED + tasa sombra Wu-Xia (2016) en ZLB; CBOE VIX."],
        ],
        col_widths=[1.80, 3.13],
        font_pt=8.7,
    )

    add_soft_box(s5, 7.90, 4.95, 4.93, 1.95, "Control de calidad y empalmes (Apéndice A.2)",
                 "Estimación sobre 1998T2–2025T4 (111 trimestres efectivos). El empalme del EMBI entra solo en 1998T2–1998T3 y rezagos.\n\n"
                 "Incluye prueba de cointegración del empalme (Engle-Granger y Johansen en A.2), validación fuera de muestra y robustez desde 1999 sin empalme.")

    add_notes(s5, "Todas las series son públicas y reproducibles en Python. La robustez desde 1999 confirma que los resultados no dependen de los empalmes de 1996–1998.")

    # =========================================================================
    # SLIDE 6 — METODOLOGÍA (4 tarjetas limpias redondeadas, sin bloques 01-04 de IA)
    # =========================================================================
    s6 = prs.slides.add_slide(blank)
    set_bg(s6, WHITE)
    add_header(s6, "Metodología | Arquitectura", "SVARX en niveles con retroalimentación y simulación de Monte Carlo", 6)

    blocks = [
        ("1. Sistema SVARX en niveles (p = 2)",
         "Cuatro endógenas (resultado primario, crecimiento, EMBI y TCRM) con deuda rezagada en las cuatro ecuaciones (Favero y Giavazzi, 2007).\n\n"
         "Exógenas: ΔFED (2 rezagos), VIX, estacionales, quiebres de Bai y Perron (2006T2, 2018T1) y 7 binarias presidenciales.\n\n"
         "Niveles consistentes con raíces unitarias (Sims et al., 1990); p = 2 por Hannan-Quinn (autovalor máx. 0,776)."),
        ("2. Identificación estructural",
         "Bloque fiscal y actividad según Blanchard y Perotti (2002): elasticidad cíclica automática de 0,25 (robustez 0 y 0,5).\n\n"
         "Bloque cambiario y de riesgo (EMBI + TCRM) identificado en conjunto, sin imponer un orden recursivo arbitrario entre ellos.\n\n"
         "Robustez con dos ordenamientos de Cholesky (primario primero y último). Bloque externo (FED y VIX) exógeno."),
        ("3. Simulación de Monte Carlo",
         "20.000 trayectorias (2026–2035) sobre el escenario base FMI (2026), reproducido con desvío máximo de 0,12 pp.\n\n"
         "Remuestreo conjunto de shocks estructurales e innovaciones AR(1) de VIX y FED en bloques de 8 trimestres (como los bloques de 2 años del FMI).\n\n"
         "Refinanciamiento anual λ = 0,282 (sensibilidad 0,15 y 0,40) y retroalimentación de deuda actualizada al cierre de cada año."),
        ("4. Inferencia y batería de robustez",
         "Bootstrap de bloques móviles de 4 trimestres con diseño recursivo (Brüggemann et al., 2016): 1.000 réplicas × 1.000 trayectorias.\n\n"
         "Intervalos al 90% por percentiles de Hall (1992) y simples para varianzas; corrección de Bonferroni al 95%.\n\n"
         "21 especificaciones de robustez: diferencias, mixta, sin binarias, sin quiebres, 1 y 3 rezagos, sin empalme y corrección de sesgo de Kilian (1998)."),
    ]
    for i, (tit, body) in enumerate(blocks):
        col = i % 2
        row = i // 2
        cx = 0.50 + col * 6.32
        cy = 1.05 + row * 2.98
        add_card(s6, cx, cy, 6.02, 2.74, CARD_BG, BORDER_SUBTLE, radius=0.05)
        tb = s6.shapes.add_textbox(Inches(cx + 0.22), Inches(cy + 0.16), Inches(5.58), Inches(2.44))
        tf = tb.text_frame
        tf.word_wrap = True
        p1 = tf.paragraphs[0]
        r1 = p1.add_run(); r1.text = tit; r1.font.name = FONT_SERIF; r1.font.size = Pt(13.5); r1.font.bold = True; r1.font.color.rgb = NAVY
        p2 = tf.add_paragraph(); p2.space_before = Pt(8); p2.line_spacing = 1.18
        r2 = p2.add_run(); r2.text = body; r2.font.name = FONT_SANS; r2.font.size = Pt(9.6); r2.font.color.rgb = DARK_TEXT

    add_notes(s6, "Si preguntan por estacionariedad: MCO en niveles es consistente (Sims et al., 1990), H1a exige medir la reacción al nivel de deuda, y las variantes mixta y en diferencias ya están calculadas en la Tabla 6.7.")

    # =========================================================================
    # SLIDE 7 — RESULTADOS 1/4: REACCIÓN FISCAL Y RESPUESTA A LA FED
    # =========================================================================
    s7 = prs.slides.add_slide(blank)
    set_bg(s7, WHITE)
    add_header(s7, "Resultados | Estimación SVARX", "El resultado primario reacciona a la deuda, pero el canal macro de la FED es impreciso", 7)

    add_picture_card(
        s7, FIG_DIR / "fig6_1_respuesta_fed.png",
        0.50, 1.02, 7.35, 5.88,
        "Figura 6.1. Respuestas dinámicas ante +1 pp en la tasa de la FED (IC 90%, Hall). Fuente: elaboración propia."
    )

    add_kpi_card(s7, 8.10, 1.02, 2.28, 1.22, "Reacción fiscal LP (ρ)", "0,079", "Signo positivo (Bohn)")
    add_kpi_card(s7, 10.55, 1.02, 2.28, 1.22, "Estabilidad SVARX", "0,776", "Autovalor máx. (p = 2)")

    add_prose_list(s7, 8.10, 2.50, 4.73, 4.40, "Hallazgos de la estimación", [
        ("Regla de Bohn verificada:", "el resultado primario responde positivamente a la deuda rezagada, pero un ρ de 0,079 solo estabiliza si (r − g) < 8%."),
        ("Canal de riesgo país (EMBI):", "con binarias presidenciales, el EMBI responde al alza entre 4 y 6 trimestres tras un shock de la FED (IC 90% excluye 0)."),
        ("Canales cambiario y fiscal:", "las respuestas del TCRM (leve apreciación) y del primario no muestran un patrón estable en una sola serie de 30 años."),
        ("Diagnóstico residual:", "persiste autocorrelación leve (Portmanteau p = 0,031) y heterocedasticidad en TCRM, atendida con bootstrap en bloques."),
    ], font_pt=9.8)

    add_notes(s7, "Honestidad empírica: la reacción fiscal es positiva y el canal del EMBI aparece con rezago (Uribe y Yue, 2006), pero con 111 trimestres de un solo país no se miden con precisión todos los canales indirectos.")

    # =========================================================================
    # SLIDE 8 — RESULTADOS 2/4: ABANICO 2026–2035 Y H1b
    # =========================================================================
    s8 = prs.slides.add_slide(blank)
    set_bg(s8, WHITE)
    add_header(s8, "Resultados | Hipótesis H1b", "Métrica FMI vs. métrica anual: la brecha está en la valuación cambiaria anual", 8)

    add_picture_card(
        s8, FIG_DIR / "fig6_2_abanico_deuda.png",
        0.50, 1.02, 6.75, 5.88,
        "Figura 6.2. Abanico de simulación de la deuda federal bruta 2026–2035. Fuente: elaboración propia."
    )

    add_styled_table(
        s8, 7.50, 1.02, 5.33, 2.65,
        ["Métrica (deuda federal bruta)", "2031", "2035"],
        [
            ["Referencia FMI (2026)", "1,0%", "< 3,0%"],
            ["SVARX · Definición operativa FMI", "3,1% [0,0; 6,3]", "5,1% [0,0; 10,2]"],
            ["SVARX · Métrica anual (con TCRM)", "27,7% [20,6; 34,7]", "29,0% [25,0; 36,1]"],
            ["SVARX · Deuda 2031 > Deuda 2029", "20,0% [17,3; 26,7]", "—"],
            ["Ancho del abanico (P95 − P5)", "40,5 pp", "—"],
        ],
        col_widths=[2.48, 1.43, 1.42],
        highlight_rows={1, 2},
        font_pt=9.0,
    )

    add_soft_box(s8, 7.50, 3.92, 5.33, 1.40, "Veredicto H1b: NO respaldada",
                 "Con la definición operativa del FMI (3,1% en 2031 y 5,1% en 2035), el límite inferior del IC 90% es 0,0% y no supera los umbrales de 1% y 3%. No hay evidencia de que el FMI subestime el riesgo medido con su propia regla.",
                 CARD_BG, CRIMSON)

    add_soft_box(s8, 7.50, 5.50, 5.33, 1.40, "Qué revela la métrica anual (27,7% / 29,0%)",
                 "Al conservar la valuación cambiaria año por año (excluida en la fórmula del FMI), casi 3 de cada 10 trayectorias no estabilizan en 2031, y en 1 de cada 5 la deuda sube a lo largo de dos años (2029–2031).")

    add_notes(s8, "Resultado central: H1b no se respalda bajo la definición del FMI, pero la métrica anual destapa el riesgo cambiario que el promedio del FMI excluye.")

    # =========================================================================
    # SLIDE 9 — RESULTADOS 3/4: VARIANZA Y SUFICIENCIA FISCAL (H1a)
    # =========================================================================
    s9 = prs.slides.add_slide(blank)
    set_bg(s9, WHITE)
    add_header(s9, "Resultados | Hipótesis H1a", "88% de la varianza es externa y cambiaria; el superávit fiscal explica solo 1,6%", 9)

    add_picture_card(
        s9, FIG_DIR / "fig6_3_varianza_por_bloque.png",
        0.50, 1.02, 6.02, 3.65,
        "Figura 6.3. Descomposición de la varianza de la deuda en 2035 por bloque."
    )
    add_picture_card(
        s9, FIG_DIR / "fig6_4_suficiencia_superavit.png",
        6.78, 1.02, 6.05, 3.65,
        "Figura 6.4. Probabilidad de no estabilización en 2031 según superávit primario."
    )

    add_kpi_card(s9, 0.50, 4.90, 2.30, 1.10, "Bloque externo", "59,4%", "VIX domina sobre FED (13,3%)")
    add_kpi_card(s9, 2.98, 4.90, 2.30, 1.10, "Cambiario y riesgo", "28,3%", "TCRM + EMBI")
    add_kpi_card(s9, 5.46, 4.90, 2.15, 1.10, "Bloque fiscal", "1,6%", "Actividad: 10,7% (dif. 96,8 pp)")

    add_soft_box(s9, 7.82, 4.90, 5.01, 2.00, "Veredicto H1a: NO respaldada (1 de 2 condiciones)",
                 "Condición (i) cumplida: shocks no fiscales dominan la varianza (98,4% vs. 1,6%; IC 90% excluye 0).\n"
                 "Condición (ii) no cumplida con métrica FMI: llevar el superávit de 2031 al máximo histórico (3,29% PIB) baja la probabilidad a 0,9% (< 1%).\n"
                 "Con métrica anual, ese 3,29% deja 23,0% sin estabilizar (bajar a 1% exigiría ~9% del PIB todos los años).",
                 CARD_BG, CRIMSON)

    add_prose_list(s9, 0.50, 6.16, 7.10, 0.74, None, [
        ("Lectura integrada:", "el superávit protege ante deterioros persistentes de tasa y crecimiento (lo que mide el FMI), pero no aísla la deuda de saltos cambiarios anuales."),
    ], font_pt=9.6)

    add_notes(s9, "Las dos condiciones de H1a muestran una conclusión matizada: la varianza es no fiscal, pero bajo la métrica promediada del FMI el superávit máximo histórico sí perfora el 1%.")

    # =========================================================================
    # SLIDE 10 — RESULTADOS 4/4: SHOCK DE LA FED (H2)
    # =========================================================================
    s10 = prs.slides.add_slide(blank)
    set_bg(s10, WHITE)
    add_header(s10, "Resultados | Hipótesis H2", "Repetir la senda FED 2022–2025 suma +18,4 pp a la probabilidad de no estabilización", 10)

    add_picture_card(
        s10, FIG_DIR / "fig5_3_fed_y_vix.png",
        0.50, 1.02, 6.40, 5.88,
        "Figura 5.3. Tasa de la FED (tasa sombra Wu-Xia en el límite cero) e índice VIX, 1996–2025."
    )

    add_styled_table(
        s10, 7.15, 1.02, 5.68, 2.30,
        ["Escenario FED (efecto en 2035)", "Δ Prob. anual", "Δ Prob. FMI", "Δ Deuda media"],
        [
            ["+1 DE permanente (+0,501 pp)", "+1,9 pp*", "+1,1 pp", "+2,4 pp PIB"],
            ["Senda 2022–2025 (+5,25 / +3,82)", "+18,4 pp**\n[6,3; 29,1]", "+17,1 pp*\n[0,6; 32,6]", "+19,3 pp PIB\n[-0,3; 31,3]"],
        ],
        col_widths=[2.12, 1.18, 1.19, 1.19],
        highlight_rows={1},
        font_pt=8.8,
    )
    nt = s10.shapes.add_textbox(Inches(7.15), Inches(3.38), Inches(5.68), Inches(0.24))
    nt.text_frame.margin_left = nt.text_frame.margin_top = 0
    rn = nt.text_frame.paragraphs[0].add_run()
    rn.text = "* IC 90% excluye cero.  ** Resiste además la corrección de Bonferroni (IC 95%)."
    rn.font.name = FONT_SANS
    rn.font.size = Pt(8.0)
    rn.font.italic = True
    rn.font.color.rgb = SLATE

    add_kpi_card(s10, 7.15, 3.72, 2.74, 1.18, "Canal directo en dólares", "77%", "14,8 de 19,3 pp por la identidad")
    add_kpi_card(s10, 10.09, 3.72, 2.74, 1.18, "Robustez senda 2022–25", "20 / 21", "Excluye 0 en 20 de 21 specs")

    add_soft_box(s10, 7.15, 5.08, 5.68, 1.82, "Veredicto H2: PARCIALMENTE respaldada",
                 "Respaldada en probabilidad (métrica anual) bajo la senda 2022–2025 (+18,4 pp, resiste Bonferroni y 20/21 especificaciones).\n"
                 "No respaldada en deuda esperada (+19,3 pp, IC 90% incluye 0 por margen mínimo: -0,3) ni en el escenario +1 DE bajo Bonferroni.\n"
                 "El 77% del impacto opera por el costo contable directo en dólares.")

    add_notes(s10, "Separar con transparencia el 77% de efecto contable directo del 23% de canal endógeno estimado en el SVARX.")

    # =========================================================================
    # SLIDE 11 — DISCUSIÓN: ABANICO SVARX VS. FMI
    # =========================================================================
    s11 = prs.slides.add_slide(blank)
    set_bg(s11, WHITE)
    add_header(s11, "Discusión | Contraste Metodológico", "Por qué el abanico SVARX (40,5 pp) es más angosto que el del FMI (71,5 pp)", 11)

    add_picture_card(
        s11, FIG_DIR / "fig7_1_abanico_svarx_vs_fmi.png",
        0.50, 1.02, 6.08, 4.35,
        "Figura 7.1. Abanico SVARX vs. procedimiento del FMI sobre historia argentina."
    )
    add_picture_card(
        s11, FIG_DIR / "fig7_2_impulsores_historicos.png",
        6.78, 1.02, 6.05, 4.35,
        "Figura 7.2. Impulsores anuales históricos (1997–2025) y peso extremo de 2002."
    )

    add_soft_box(s11, 0.50, 5.56, 12.33, 1.34, "Tres mecanismos que explican la diferencia entre abanicos (40,5 vs. 71,5 vs. 148,4 pp en 2031)",
                 "1) El procedimiento del FMI toma desvíos respecto de una única media sobre regímenes incompatibles (convertibilidad, 2002, cepo), inflando el ancho a 148,4 pp (sin 2002 cae a 115,7 pp; el FMI, 2023, diap. 8 y 12 advierte esta limitación).\n"
                 "2) El SVARX absorbe cambios de régimen con quiebres y binarias presidenciales, remuestrea solo sorpresas no anticipadas y reprecia la deuda gradualmente según vencimientos (λ = 0,282).\n"
                 "3) Pese al abanico más angosto, la métrica anual da 27,7% porque conserva la volatilidad cambiaria de cada año, mientras el FMI la promedia y excluye.")

    add_notes(s11, "Responde de antemano a la pregunta clásica del jurado sobre cómo un abanico más angosto coexiste con una probabilidad anual más alta.")

    # =========================================================================
    # SLIDE 12 — ROBUSTEZ Y EXTENSIÓN BCRA
    # =========================================================================
    s12 = prs.slides.add_slide(blank)
    set_bg(s12, WHITE)
    add_header(s12, "Robustez | 21 Especificaciones", "Qué se mantiene en todas las variantes y qué cambia con diferencias y BCRA", 12)

    add_styled_table(
        s12, 0.50, 1.02, 12.33, 4.15,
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
        col_widths=[4.30, 2.05, 1.98, 1.45, 2.55],
        highlight_rows={0, 1, 7},
        font_pt=8.9,
    )

    add_soft_box(s12, 0.50, 5.38, 6.02, 1.50, "Extensión consolidada con el BCRA (exploratoria)",
                 "Con deuda consolidada (stock inicial 52,1% PIB), la probabilidad de no estabilización supera al FMI incluso con la definición operativa (11,0% [2,7; 20,2] en 2031). Como 368 de 1.000 réplicas presentan trayectorias explosivas, se interpreta como ejercicio exploratorio.")

    add_soft_box(s12, 6.80, 5.38, 6.03, 1.50, "Sensibilidad a estacionariedad (niveles vs. diferencias)",
                 "Se estimaron variantes mixta y en diferencias (Tabla 6.7): la brecha entre métrica anual y definición del FMI se mantiene, mientras que en diferencias puras cambian H1a(ii) y la significancia de H2.")

    add_notes(s12, "Batería completa de 21 variantes, declarando con transparencia dónde los resultados son sensibles.")

    # =========================================================================
    # SLIDE 13 — LIMITACIONES Y ALCANCE
    # =========================================================================
    s13 = prs.slides.add_slide(blank)
    set_bg(s13, WHITE)
    add_header(s13, "Alcance | Limitaciones", "Cuatro límites explícitos del diseño y agenda de trabajo futuro", 13)

    lims = [
        ("Condicionado al escenario base del FMI",
         "Todas las probabilidades suponen vigente la senda macro del FMI (2026) (donde r < g toda la década) y que la dinámica histórica 1996–2025 sigue gobernando los shocks."),
        ("Muestra única y autocorrelación residual",
         "Con 111 trimestres de un solo país atravesado por crisis, queda autocorrelación residual leve (Portmanteau p = 0,031) y baja precisión en las respuestas individuales a la FED."),
        ("Supuestos estructurales fijos",
         "La proporción de deuda en pesos (a = 0,422) queda fija en todo el horizonte, igual que en el marco del FMI; no se simulan cambios endógenos de moneda ni plazos."),
        ("Sensibilidad a especificación y perímetro BCRA",
         "La extensión consolidada (desde 2002) proyecta un BCRA hoy casi sin pasivos con parámetros de un régimen anterior, y la versión en diferencias altera H1a(ii) y H2."),
    ]
    for i, (tit, body) in enumerate(lims):
        col = i % 2
        row = i // 2
        cx = 0.50 + col * 6.32
        cy = 1.08 + row * 2.15
        add_soft_box(s13, cx, cy, 6.02, 1.92, tit, body)

    add_prose_list(s13, 0.50, 5.48, 12.33, 1.40, "Líneas de investigación futura", [
        ("1. Panel Argentina–Chile:", "ganar potencia estadística en las respuestas a la FED con dos economías expuestas a materias primas y financiamiento externo."),
        ("2. Shocks de alta frecuencia y balanza de pagos:", "usar sorpresas monetarias del FOMC, incorporar términos de intercambio y un módulo explícito de balanza de pagos."),
    ], font_pt=9.8)

    add_notes(s13, "Declarar los límites con rigor técnico desactiva la mayoría de las objeciones en la defensa.")

    # =========================================================================
    # SLIDE 14 — IMPLICANCIAS DE POLÍTICA (LEY 27.612)
    # =========================================================================
    s14 = prs.slides.add_slide(blank)
    set_bg(s14, WHITE)
    add_header(s14, "Implicancias | Ley 27.612", "Qué debe mirar el Congreso al evaluar sostenibilidad de la deuda", 14)

    add_kpi_card(s14, 0.50, 1.05, 3.88, 1.25, "Medido como el FMI", "3,1% (2031)", "Mismo orden que el 1% oficial (IC incluye 1%)")
    add_kpi_card(s14, 4.72, 1.05, 3.88, 1.25, "Con valuación cambiaria anual", "27,7% (2031)", "Casi 3 de cada 10 trayectorias no estabilizan", CRIMSON)
    add_kpi_card(s14, 8.95, 1.05, 3.88, 1.25, "Riesgo de ciclo FED (2022–25)", "+18,4 pp", "Eleva la probabilidad de no estabilización en 2035")

    add_prose_list(s14, 0.50, 2.62, 12.33, 2.90, "Tres mensajes para la decisión de política pública", [
        ("1. No hay subestimación dentro de la métrica del FMI:", "bajo su propia regla operativa (promediada y sin TCRM), nuestros resultados con shocks identificados y retroalimentación arrojan el mismo orden de magnitud."),
        ("2. Esa métrica sola es insuficiente para una economía dolarizada:", "dejar afuera la valuación cambiaria anual oculta la principal fuente de incertidumbre (87,7% de la varianza proviene de shocks externos, cambiarios y de riesgo país)."),
        ("3. Lectura complementaria para la Ley 27.612:", "las evaluaciones remitidas al Congreso al autorizar emisiones por encima del límite presupuestario o acuerdos con el FMI deben leerse junto con métricas de exposición cambiaria anual y pruebas de estrés del ciclo monetario de Estados Unidos."),
    ], font_pt=10.8)

    add_soft_box(s14, 0.50, 5.76, 12.33, 1.10, "Superávit primario: condición necesaria, no blindaje completo",
                 "El equilibrio fiscal sigue siendo indispensable para anclar la trayectoria ante deterioros persistentes de tasas y crecimiento, pero no sustituye la gestión del descalce de monedas ni la acumulación de reservas frente a shocks externos.")

    add_notes(s14, "Cerrar el arco con la Ley 27.612 de la Introducción.")

    # =========================================================================
    # SLIDE 15 — SÍNTESIS FINAL (idéntica a bursatil_20.png: fondo #0B2545 + tarjetas claras arriba + texto blanco limpio abajo)
    # =========================================================================
    s15 = prs.slides.add_slide(blank)
    set_bg(s15, NAVY)

    tb_h = s15.shapes.add_textbox(Inches(0.80), Inches(0.62), Inches(11.73), Inches(0.85))
    p = tb_h.text_frame.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = "Hipótesis y conclusión final"
    r.font.name = FONT_SERIF; r.font.size = Pt(36); r.font.bold = True; r.font.color.rgb = WHITE

    top_cards = [
        ("H1a · SUFICIENCIA FISCAL", "NO RESPALDADA", CRIMSON),
        ("H1b · VS. ABANICO FMI", "NO RESPALDADA", CRIMSON),
        ("H2 · SHOCK DE LA FED", "PARCIAL", NAVY),
        ("MÉTRICA FMI (2031)", "3,1%", NAVY),
        ("MÉTRICA ANUAL (2031)", "27,7%", CRIMSON),
    ]
    for i, (lbl, val, vcol) in enumerate(top_cards):
        cx = 0.55 + i * 2.48
        add_card(s15, cx, 1.95, 2.32, 1.25, WHITE, None, radius=0.06)
        tb = s15.shapes.add_textbox(Inches(cx + 0.14), Inches(2.12), Inches(2.04), Inches(0.95))
        tf = tb.text_frame; tf.word_wrap = True
        p0 = tf.paragraphs[0]
        r0 = p0.add_run(); r0.text = lbl; r0.font.name = FONT_SANS; r0.font.size = Pt(8.2); r0.font.bold = True; r0.font.color.rgb = SLATE
        p1 = tf.add_paragraph(); p1.space_before = Pt(6)
        r1 = p1.add_run(); r1.text = val; r1.font.name = FONT_SERIF; r1.font.size = Pt(16.5 if len(val) > 8 else 20); r1.font.bold = True; r1.font.color.rgb = vcol

    tb_b = s15.shapes.add_textbox(Inches(0.55), Inches(3.68), Inches(12.23), Inches(3.25))
    tfb = tb_b.text_frame; tfb.word_wrap = True
    summary_lines = [
        "Medido con la definición operativa del FMI (3,1% en 2031 y 5,1% en 2035), la tesis no encuentra que el organismo subestime el riesgo.",
        "Al incorporar la valuación cambiaria anual, la probabilidad de no estabilización sube a 27,7% en 2031 y 29,0% en 2035.",
        "El 87,7% de la varianza de la deuda en 2035 proviene de shocks externos (59,4%) y cambiarios y de riesgo (28,3%); el bloque fiscal explica 1,6%.",
        "Llevar el superávit de 2031 al máximo histórico (3,29% PIB) baja la probabilidad a 0,9% en la métrica del FMI, pero deja 23,0% sin estabilizar en la métrica anual.",
        "Repetir la senda de la FED de 2022–2025 suma +18,4 pp a la probabilidad anual en 2035 (resiste Bonferroni y 20/21 especificaciones), con 77% por costo directo en dólares.",
        "Implicancia bajo Ley 27.612: la cifra del FMI debe leerse junto con métricas de exposición cambiaria anual y pruebas de estrés del ciclo monetario de Estados Unidos.",
    ]
    for i, line in enumerate(summary_lines):
        pb = tfb.paragraphs[0] if i == 0 else tfb.add_paragraph()
        pb.space_before = Pt(10 if i > 0 else 0)
        rb = pb.add_run()
        rb.text = line
        rb.font.name = FONT_SANS
        rb.font.size = Pt(11.5)
        rb.font.bold = True
        rb.font.color.rgb = WHITE

    add_notes(s15, "Cierre ejecutivo idéntico a la slide de síntesis de Economía y Técnica Bursátil: tarjetas blancas arriba y conclusiones directas abajo sobre fondo azul marino.")

    # =========================================================================
    # SLIDE 16 — CIERRE (idéntico a S21 de bursátil: limpio, sin barras)
    # =========================================================================
    s16 = prs.slides.add_slide(blank)
    set_bg(s16, NAVY)

    tb_g = s16.shapes.add_textbox(Inches(0.95), Inches(2.15), Inches(11.43), Inches(1.3))
    pg = tb_g.text_frame.paragraphs[0]
    pg.alignment = PP_ALIGN.CENTER
    rg = pg.add_run(); rg.text = "¡Gracias!"
    rg.font.name = FONT_SERIF; rg.font.size = Pt(64); rg.font.bold = True; rg.font.color.rgb = WHITE

    tb_a = s16.shapes.add_textbox(Inches(0.95), Inches(3.65), Inches(11.43), Inches(0.9))
    tfa = tb_a.text_frame; tfa.word_wrap = True
    pa1 = tfa.paragraphs[0]; pa1.alignment = PP_ALIGN.CENTER
    ra1 = pa1.add_run(); ra1.text = "Santiago Páez  ·  Federico Chillón  ·  Emiliano Carricondo"
    ra1.font.name = FONT_SANS; ra1.font.size = Pt(15); ra1.font.bold = True; ra1.font.color.rgb = WHITE
    pa2 = tfa.add_paragraph(); pa2.alignment = PP_ALIGN.CENTER; pa2.space_before = Pt(6)
    ra2 = pa2.add_run(); ra2.text = "Director: Pablo Mahnic  |  Licenciatura en Economía - FCE UNCUYO  |  Diciembre de 2026"
    ra2.font.name = FONT_SANS; ra2.font.size = Pt(11.5); ra2.font.color.rgb = LIGHT_SLATE

    tb_ref = s16.shapes.add_textbox(Inches(0.85), Inches(5.35), Inches(11.63), Inches(1.4))
    tfr = tb_ref.text_frame; tfr.word_wrap = True
    pr1 = tfr.paragraphs[0]; pr1.alignment = PP_ALIGN.CENTER; pr1.line_spacing = 1.25
    rr1 = pr1.add_run()
    rr1.text = (
        "Blanchard y Perotti (2002) · Bohn (1998, 2007) · Brüggemann, Jentsch y Trenkler (2016) · Calvo, Izquierdo y Talvi (2003) · "
        "Celasun, Debrun y Ostry (2006) · Favero y Giavazzi (2007) · FMI (2021, 2022, 2026) · Ghosh et al. (2013) · "
        "Neumeyer y Perri (2005) · Sims, Stock y Watson (1990) · Uribe y Yue (2006) · Wu y Xia (2016)."
    )
    rr1.font.name = FONT_SANS; rr1.font.size = Pt(9.5); rr1.font.color.rgb = LIGHT_SLATE

    tb_disc = s16.shapes.add_textbox(Inches(0.85), Inches(6.62), Inches(11.63), Inches(0.35))
    pd = tb_disc.text_frame.paragraphs[0]; pd.alignment = PP_ALIGN.CENTER
    rd = pd.add_run(); rd.text = "Tesis Final de Grado · Facultad de Ciencias Económicas, Universidad Nacional de Cuyo (Mendoza, 2026)."
    rd.font.name = FONT_SANS; rd.font.size = Pt(9.5); rd.font.color.rgb = SLATE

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
