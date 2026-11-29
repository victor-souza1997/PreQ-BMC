"""Small helper layer over python-pptx for the LADC 2026 deck (adapted from the SBESC 2026 deck_lib).

Text markup used in every string passed to these helpers:
  **bold**   _{subscript}   ^{superscript}   [[accent-coloured]]   `monospace`
"""
from __future__ import annotations

import copy
import html
import re
import uuid
from dataclasses import dataclass, field
from pathlib import Path

from lxml import etree
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_LEGEND_POSITION
from pptx.enum.dml import MSO_LINE
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Emu, Inches, Pt

# ---------------------------------------------------------------- palette (restrained academic, UFAM-compatible)
TEXT = "222222"      # body text
BLUE = "2B5C9E"      # accent inside text ([[...]])
INDIGO = "1F3A68"    # navy: headings, table header, verification outlines
NAVY = INDIGO
GREEN = "2E7D4F"     # verified / accepted
AMBER = "A0660A"     # inconclusive
GREY = "5C5C5C"      # secondary text
LIGHT = "B3B7C6"     # light grey
CARD = "EEF2F8"      # light tint
CARD_LINE = "C9D2E3" # rules and borders
GREEN_TINT = "EAF4EE"
AMBER_TINT = "FBF3E6"
WHITE = "FFFFFF"
FONT = "Arial"
MONO = "Courier New"
MATH = "Cambria Math"

W_IN, H_IN = 10.0, 5.625


def rgb(h): return RGBColor.from_string(h)


# ---------------------------------------------------------------- inline markup
TOKEN = re.compile(r"(\*\*.+?\*\*|_\{.+?\}|\^\{.+?\}|\[\[.+?\]\]|`.+?`)")


def parse_markup(s: str, base: dict | None = None):
    """Return [(text, {bold, sub, sup, accent, mono})]. Bold and accent spans may contain sub/superscripts."""
    base = dict(base or {})
    out = []
    for part in TOKEN.split(s):
        if not part:
            continue
        if part.startswith("**"):
            out += parse_markup(part[2:-2], {**base, "bold": True})
        elif part.startswith("[["):
            out += parse_markup(part[2:-2], {**base, "accent": True})
        elif part.startswith("_{"):
            out.append((part[2:-1], {**base, "sub": True}))
        elif part.startswith("^{"):
            out.append((part[2:-1], {**base, "sup": True}))
        elif part.startswith("`"):
            out.append((part[1:-1], {**base, "mono": True}))
        else:
            out.append((part, base))
    return out


def markup_to_html(s: str) -> str:
    res = []
    for t, st in parse_markup(s):
        t = html.escape(t)
        if st.get("bold"): t = f"<b>{t}</b>"
        if st.get("sub"): t = f"<sub>{t}</sub>"
        if st.get("sup"): t = f"<sup>{t}</sup>"
        if st.get("accent"): t = f'<font color="#{BLUE}">{t}</font>'
        if st.get("mono"): t = f'<font face="{MONO}">{t}</font>'
        res.append(t)
    return "".join(res)


def plain(s: str) -> str:
    return "".join(t for t, _ in parse_markup(s))


# ---------------------------------------------------------------- paragraphs
@dataclass
class P:
    text: str
    size: float | None = None
    bold: bool | None = None
    color: str | None = None
    bullet: bool = False
    align: str | None = None
    space_before: float = 0
    font: str | None = None
    italic: bool = False
    number: bool = False


def _as_p(x):
    return x if isinstance(x, P) else P(str(x))


ALIGN = {"l": PP_ALIGN.LEFT, "c": PP_ALIGN.CENTER, "r": PP_ALIGN.RIGHT}
ANCHOR = {"t": MSO_ANCHOR.TOP, "m": MSO_ANCHOR.MIDDLE, "b": MSO_ANCHOR.BOTTOM}


def _set_bullet(p, size_pt):
    pPr = p._p.get_or_add_pPr()
    ind = int(Pt(size_pt * 0.95))
    pPr.set("marL", str(ind))
    pPr.set("indent", str(-ind))
    for tag in ("a:buNone", "a:buChar", "a:buAutoNum"):
        for el in pPr.findall(qn(tag)):
            pPr.remove(el)
    buFont = etree.SubElement(pPr, qn("a:buFont"))
    buFont.set("typeface", FONT)
    bu = etree.SubElement(pPr, qn("a:buChar"))
    bu.set("char", "•")


def _set_number(p, size_pt):
    """Auto-numbered paragraph (1. 2. 3.) with a hanging indent."""
    pPr = p._p.get_or_add_pPr()
    ind = int(Pt(size_pt * 1.6))
    pPr.set("marL", str(ind))
    pPr.set("indent", str(-ind))
    for tag in ("a:buNone", "a:buChar", "a:buAutoNum", "a:buFont"):
        for el in pPr.findall(qn(tag)):
            pPr.remove(el)
    etree.SubElement(pPr, qn("a:buFont")).set("typeface", FONT)
    etree.SubElement(pPr, qn("a:buAutoNum")).set("type", "arabicPeriod")


def fill_frame(tf, paras, size=14, color=TEXT, bold=False, align="l", font=FONT, line_spacing=None):
    tf.word_wrap = True
    paras = [_as_p(x) for x in (paras if isinstance(paras, (list, tuple)) else [paras])]
    for i, pr in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = ALIGN[pr.align or align]
        if line_spacing:
            p.line_spacing = line_spacing
        if pr.space_before:
            p.space_before = Pt(pr.space_before)
        sz = pr.size or size
        if pr.bullet:
            _set_bullet(p, sz)
        elif pr.number:
            _set_number(p, sz)
        for text, st in parse_markup(pr.text):
            r = p.add_run()
            r.text = text
            f = r.font
            f.size = Pt(sz)
            f.name = MONO if st.get("mono") else (pr.font or font)
            f.bold = True if st.get("bold") else (pr.bold if pr.bold is not None else bold)
            f.italic = pr.italic
            f.color.rgb = rgb(BLUE if st.get("accent") else (pr.color or color))
            if st.get("sub") or st.get("sup"):
                r._r.get_or_add_rPr().set("baseline", "-25000" if st.get("sub") else "30000")


def text(slide, x, y, w, h, paras, size=14, color=TEXT, bold=False, align="l", anchor="t",
         font=FONT, margin=0.0, line_spacing=None, name=None):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.margin_left = tf.margin_right = Inches(margin)
    tf.margin_top = tf.margin_bottom = Inches(margin * 0.5)
    tf.vertical_anchor = ANCHOR[anchor]
    fill_frame(tf, paras, size, color, bold, align, font, line_spacing)
    if name:
        tb.name = name
    return tb


def shape(slide, x, y, w, h, fill=None, line=None, line_w=1.0, dash=False, kind="round", radius=0.08,
          paras=None, size=12, color=TEXT, bold=False, align="c", anchor="m", margin=0.06, shadow=False,
          name=None):
    st = {"round": MSO_SHAPE.ROUNDED_RECTANGLE, "rect": MSO_SHAPE.RECTANGLE, "pill": MSO_SHAPE.ROUNDED_RECTANGLE,
          "oval": MSO_SHAPE.OVAL, "chevron": MSO_SHAPE.CHEVRON, "pent": MSO_SHAPE.PENTAGON,
          "diamond": MSO_SHAPE.DIAMOND}[kind]
    s = slide.shapes.add_shape(st, Inches(x), Inches(y), Inches(w), Inches(h))
    if kind == "round":
        s.adjustments[0] = min(0.5, radius / max(0.01, min(w, h)))
    if kind == "pill":
        s.adjustments[0] = 0.5
    if fill:
        s.fill.solid()
        s.fill.fore_color.rgb = rgb(fill)
    else:
        s.fill.background()
    if line:
        s.line.color.rgb = rgb(line)
        s.line.width = Pt(line_w)
        if dash:
            s.line.dash_style = MSO_LINE.DASH
    else:
        s.line.fill.background()
    if not shadow:
        # explicit empty effect list: no theme shadow
        spPr = s._element.spPr
        if spPr.find(qn("a:effectLst")) is None:
            etree.SubElement(spPr, qn("a:effectLst"))
    tf = s.text_frame
    tf.margin_left = tf.margin_right = Inches(margin)
    tf.margin_top = tf.margin_bottom = Inches(margin * 0.6)
    tf.vertical_anchor = ANCHOR[anchor]
    if paras is not None:
        fill_frame(tf, paras, size, color, bold, align)
    else:
        tf.text = ""
    if name:
        s.name = name
    return s


def arrow(slide, x1, y1, x2, y2, color=GREY, width=1.5, dash=False, head=True, begin=None, end=None):
    c = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    c.line.color.rgb = rgb(color)
    c.line.width = Pt(width)
    if dash:
        c.line.dash_style = MSO_LINE.DASH
    if head:
        ln = c.line._get_or_add_ln()
        te = etree.SubElement(ln, qn("a:tailEnd"))
        te.set("type", "triangle")
        te.set("w", "med")
        te.set("len", "med")
    if begin is not None:
        c.begin_connect(*begin)
    if end is not None:
        c.end_connect(*end)
    return c


def picture(slide, path, x, y, w=None, h=None):
    kw = {}
    if w is not None: kw["width"] = Inches(w)
    if h is not None: kw["height"] = Inches(h)
    return slide.shapes.add_picture(str(path), Inches(x), Inches(y), **kw)


# ---------------------------------------------------------------- tables
def table(slide, x, y, w, rows, col_w, row_h=0.32, size=11, header_fill=INDIGO, band=None,
          group_rows=(), align=None, bold_cols=()):
    nrows, ncols = len(rows), len(rows[0])
    gt = slide.shapes.add_table(nrows, ncols, Inches(x), Inches(y), Inches(w), Inches(row_h * nrows))
    tbl = gt.table
    # plain style: drop the template's banding/first-row style flags
    tblPr = tbl._tbl.tblPr
    for a in ("bandRow", "firstRow"):
        tblPr.set(a, "0")
    for j, cw in enumerate(col_w):
        tbl.columns[j].width = Inches(cw)
    for i in range(nrows):
        tbl.rows[i].height = Inches(row_h)
        for j in range(ncols):
            cell = tbl.cell(i, j)
            val = rows[i][j]
            cell.margin_left = cell.margin_right = Inches(0.06)
            cell.margin_top = cell.margin_bottom = Inches(0.025)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            is_head = i == 0
            is_group = i in group_rows
            al = (align[j] if align else "l")
            if is_group and j > 0:
                val = ""
            fill_frame(cell.text_frame, [P(val)], size=size,
                       color=WHITE if is_head else (INDIGO if is_group else TEXT),
                       bold=is_head or is_group or j in bold_cols, align=al)
            cell.fill.solid()
            if is_head:
                cell.fill.fore_color.rgb = rgb(header_fill)
            elif is_group:
                cell.fill.fore_color.rgb = rgb(CARD)
            elif band and i % 2 == 0:
                cell.fill.fore_color.rgb = rgb(band)
            else:
                cell.fill.fore_color.rgb = rgb(WHITE)
        if i in group_rows:
            tbl.cell(i, 0).merge(tbl.cell(i, ncols - 1))
    # thin horizontal rules
    for i in range(nrows):
        for j in range(ncols):
            tcPr = tbl.cell(i, j)._tc.get_or_add_tcPr()
            for side in ("a:lnL", "a:lnR", "a:lnT", "a:lnB"):
                ln = etree.SubElement(tcPr, qn(side))
                if side in ("a:lnL", "a:lnR"):
                    ln.set("w", "0")
                    etree.SubElement(ln, qn("a:noFill"))
                else:
                    ln.set("w", str(int(Pt(0.75))))
                    sf = etree.SubElement(ln, qn("a:solidFill"))
                    c = etree.SubElement(sf, qn("a:srgbClr"))
                    c.set("val", CARD_LINE)
            # schema order: lnL lnR lnT lnB must precede fill -> move fill to the end
            for tag in ("a:solidFill", "a:noFill"):
                for el in tcPr.findall(qn(tag)):
                    tcPr.remove(el)
                    tcPr.append(el)
    return gt


# ---------------------------------------------------------------- diagrams (pptx + draw.io from one spec)
STYLES = {
    #  name     fill    line       dash   txt    bold-first
    "box":    (WHITE, INDIGO, False, TEXT, True),
    "soft":   (CARD, CARD_LINE, False, TEXT, True),
    "key":    (BLUE, BLUE, False, WHITE, True),
    "finder": (WHITE, GREY, True, TEXT, True),
    "muted":  (WHITE, LIGHT, True, GREY, True),
    "lane":   (CARD, CARD_LINE, False, INDIGO, True),
    "plain":  (None, None, False, TEXT, False),
    "chip":   (CARD, INDIGO, False, INDIGO, False),
}


@dataclass
class Node:
    id: str
    x: float
    y: float
    w: float
    h: float
    paras: list
    style: str = "box"
    size: float = 11
    align: str = "c"
    anchor: str = "m"


@dataclass
class Edge:
    a: str
    b: str
    label: str | None = None
    dash: bool = False
    side: str = "auto"   # auto | h | v
    color: str = GREY


@dataclass
class Diagram:
    name: str
    title: str
    nodes: list = field(default_factory=list)
    edges: list = field(default_factory=list)
    texts: list = field(default_factory=list)   # free labels: (x, y, w, h, paras, size, align, color)

    def node(self, id, x, y, w, h, paras, style="box", size=11, align="c", anchor="m"):
        self.nodes.append(Node(id, x, y, w, h, paras if isinstance(paras, list) else [paras], style, size, align, anchor))
        return self

    def edge(self, a, b, label=None, dash=False, side="auto", color=GREY):
        self.edges.append(Edge(a, b, label, dash, side, color))
        return self

    def label(self, x, y, w, h, paras, size=10, align="c", color=GREY):
        self.texts.append((x, y, w, h, paras if isinstance(paras, list) else [paras], size, align, color))
        return self

    # ---- geometry
    def _n(self, id):
        return next(n for n in self.nodes if n.id == id)

    def _pts(self, e):
        a, b = self._n(e.a), self._n(e.b)
        horizontal = e.side == "h" or (e.side == "auto" and (b.x >= a.x + a.w - 1e-6 or b.x + b.w <= a.x + 1e-6))
        if horizontal:
            ya = a.y + a.h / 2
            yb = b.y + b.h / 2
            y = ya if abs(ya - yb) < 0.02 else None
            if b.x >= a.x + a.w - 1e-6:
                return (a.x + a.w, y or ya, b.x, y or yb), (3, 1)
            return (a.x, y or ya, b.x + b.w, y or yb), (1, 3)
        xa = a.x + a.w / 2
        xb = b.x + b.w / 2
        x = xa if abs(xa - xb) < 0.02 else None
        if b.y >= a.y + a.h - 1e-6:
            return (x or xa, a.y + a.h, x or xb, b.y), (2, 0)
        return (x or xa, a.y, x or xb, b.y + b.h), (0, 2)

    # ---- pptx
    def render(self, slide, ox=0.0, oy=0.0):
        shapes = {}
        for n in self.nodes:
            fill, line, dash, tcol, boldfirst = STYLES[n.style]
            paras = []
            for i, p in enumerate(n.paras):
                p = _as_p(p)
                if i == 0 and boldfirst and p.bold is None:
                    p = copy.copy(p)
                    p.bold = True
                paras.append(p)
            kind = "rect" if n.style in ("lane", "plain") else "round"
            shapes[n.id] = shape(slide, ox + n.x, oy + n.y, n.w, n.h, fill=fill, line=line,
                                 line_w=1.25 if n.style != "lane" else 0.75, dash=dash, kind=kind,
                                 paras=paras, size=n.size, color=tcol, align=n.align,
                                 anchor="t" if n.style == "lane" else n.anchor,
                                 margin=0.08, name=f"{self.name}:{n.id}")
        for e in self.edges:
            (x1, y1, x2, y2), (ia, ib) = self._pts(e)
            arrow(slide, ox + x1, oy + y1, ox + x2, oy + y2, color=e.color, dash=e.dash,
                  begin=(shapes[e.a], ia), end=(shapes[e.b], ib))
            if e.label:
                lx, ly = (x1 + x2) / 2, (y1 + y2) / 2
                if abs(y1 - y2) < 0.02:   # horizontal: label above
                    text(slide, ox + lx - 1.0, oy + ly - 0.3, 2.0, 0.25, [P(e.label)], size=9, color=GREY, align="c")
                else:                      # vertical: label right of arrow
                    text(slide, ox + lx + 0.08, oy + ly - 0.13, 2.6, 0.26, [P(e.label)], size=9, color=GREY)
        for (x, y, w, h, paras, size, align, color) in self.texts:
            text(slide, ox + x, oy + y, w, h, paras, size=size, align=align, color=color)
        return shapes

    # ---- draw.io
    def drawio(self, scale=100) -> str:
        cells = ['<mxCell id="0"/>', '<mxCell id="1" parent="0"/>']
        for n in sorted(self.nodes, key=lambda n: n.style != "lane"):
            fill, line, dash, tcol, boldfirst = STYLES[n.style]
            lines = []
            for i, p in enumerate(n.paras):
                p = _as_p(p)
                h = markup_to_html(p.text)
                if (i == 0 and boldfirst and p.bold is None) or p.bold:
                    h = f"<b>{h}</b>"
                if p.bullet:
                    h = "• " + h
                lines.append(h)
            value = "<br>".join(lines)
            style = ("rounded=1;arcSize=12;" if n.style not in ("lane", "plain") else "rounded=0;") + \
                    f"whiteSpace=wrap;html=1;fontFamily={FONT};fontSize={n.size};fontColor=#{tcol};" + \
                    (f"fillColor=#{fill};" if fill else "fillColor=none;") + \
                    (f"strokeColor=#{line};" if line else "strokeColor=none;") + \
                    ("dashed=1;" if dash else "") + \
                    ("verticalAlign=top;align=left;spacingLeft=8;" if n.style == "lane" else
                     f"align={'center' if n.align == 'c' else 'left'};verticalAlign=middle;")
            cells.append(
                f'<mxCell id="{n.id}" value="{html.escape(value, quote=True)}" style="{style}" vertex="1" parent="1">'
                f'<mxGeometry x="{n.x * scale:.0f}" y="{n.y * scale:.0f}" width="{n.w * scale:.0f}" '
                f'height="{n.h * scale:.0f}" as="geometry"/></mxCell>')
        for k, e in enumerate(self.edges):
            style = (f"endArrow=block;endFill=1;html=1;rounded=0;strokeColor=#{e.color};strokeWidth=1.5;"
                     f"fontFamily={FONT};fontSize=9;fontColor=#{GREY};edgeStyle=orthogonalEdgeStyle;"
                     + ("dashed=1;" if e.dash else ""))
            val = html.escape(e.label or "", quote=True)
            cells.append(f'<mxCell id="e{k}" value="{val}" style="{style}" edge="1" parent="1" '
                         f'source="{e.a}" target="{e.b}"><mxGeometry relative="1" as="geometry"/></mxCell>')
        for k, (x, y, w, h, paras, size, align, color) in enumerate(self.texts):
            value = "<br>".join(markup_to_html(_as_p(p).text) for p in paras)
            style = (f"text;html=1;whiteSpace=wrap;fontFamily={FONT};fontSize={size};fontColor=#{color};"
                     f"align={'center' if align == 'c' else 'left'};verticalAlign=top;")
            cells.append(f'<mxCell id="t{k}" value="{html.escape(value, quote=True)}" style="{style}" vertex="1" '
                         f'parent="1"><mxGeometry x="{x * scale:.0f}" y="{y * scale:.0f}" width="{w * scale:.0f}" '
                         f'height="{h * scale:.0f}" as="geometry"/></mxCell>')
        did = uuid.uuid5(uuid.NAMESPACE_URL, self.name)
        return ('<mxfile host="build_deck.py">'
                f'<diagram id="{did}" name="{html.escape(self.title)}"><mxGraphModel grid="1" gridSize="10" '
                'page="1" pageWidth="1000" pageHeight="563" math="0" shadow="0"><root>'
                + "".join(cells) + "</root></mxGraphModel></diagram></mxfile>\n")

    def save_drawio(self, folder: Path):
        (folder / f"{self.name}.drawio").write_text(self.drawio(), encoding="utf-8")


# ---------------------------------------------------------------- charts
def style_chart_text(chart, size=11):
    chart.font.size = Pt(size)
    chart.font.name = FONT
    chart.font.color.rgb = rgb(TEXT)


def bar_chart(slide, x, y, w, h, categories, series, colors, horizontal=False, stacked=False,
              number_format="#,##0", label_colors=None, legend=False, title=None, gap=60,
              point_colors=None, axis_max=None, axis_title=None, show_val_axis=True, size=11,
              axis_min=None, major_unit=None, legend_pos="bottom", patterns=None, label_size=None,
              axis_format=None):
    cd = CategoryChartData()
    cd.categories = categories
    for name, vals in series:
        cd.add_series(name, vals)
    if horizontal:
        ct = XL_CHART_TYPE.BAR_STACKED if stacked else XL_CHART_TYPE.BAR_CLUSTERED
    else:
        ct = XL_CHART_TYPE.COLUMN_STACKED if stacked else XL_CHART_TYPE.COLUMN_CLUSTERED
    gf = slide.shapes.add_chart(ct, Inches(x), Inches(y), Inches(w), Inches(h), cd)
    ch = gf.chart
    style_chart_text(ch, size)
    ch.has_legend = legend
    if legend:
        ch.legend.position = XL_LEGEND_POSITION.TOP if legend_pos == "top" else XL_LEGEND_POSITION.BOTTOM
        ch.legend.include_in_layout = False
        ch.legend.font.size = Pt(size)
    if title:
        ch.has_title = True
        ch.chart_title.text_frame.text = title
        tp = ch.chart_title.text_frame.paragraphs[0]
        for r in tp.runs:
            r.font.size = Pt(size + 1)
            r.font.bold = True
            r.font.name = FONT
            r.font.color.rgb = rgb(TEXT)
    else:
        ch.has_title = False
    plot = ch.plots[0]
    plot.gap_width = gap
    if stacked:
        plot.overlap = 100
    va = ch.value_axis
    va.has_major_gridlines = True
    va.major_gridlines.format.line.color.rgb = rgb("E6E7EF")
    va.major_gridlines.format.line.width = Pt(0.5)
    va.format.line.fill.background()
    va.tick_labels.font.size = Pt(size - 1)
    va.tick_labels.font.color.rgb = rgb(GREY)
    va.tick_labels.number_format = axis_format or number_format
    va.tick_labels.number_format_is_linked = False
    va.visible = show_val_axis
    if not show_val_axis:
        va.has_major_gridlines = False
    if axis_max is not None:
        va.maximum_scale = axis_max
        va.minimum_scale = 0 if axis_min is None else axis_min
    if major_unit is not None:
        va.major_unit = major_unit
    if axis_title:
        va.has_title = True
        va.axis_title.text_frame.text = axis_title
        for r in va.axis_title.text_frame.paragraphs[0].runs:
            r.font.size = Pt(size - 1)
            r.font.bold = False
            r.font.color.rgb = rgb(GREY)
    ca = ch.category_axis
    ca.has_major_gridlines = False
    ca.format.line.color.rgb = rgb(LIGHT)
    ca.tick_labels.font.size = Pt(size)
    ca.tick_labels.font.color.rgb = rgb(TEXT)
    # keep category labels horizontal (wrap instead of auto-rotating)
    txPr = ca._element.find(qn("c:txPr"))
    if txPr is not None:
        bp = txPr.find(qn("a:bodyPr"))
        bp.set("rot", "0")
        bp.set("vert", "horz")
    for k, s in enumerate(plot.series):
        pat = patterns[k] if patterns else None
        if pat:
            from pptx.enum.dml import MSO_PATTERN
            s.format.fill.patterned()
            s.format.fill.pattern = {"wdUpDiag": MSO_PATTERN.WIDE_UPWARD_DIAGONAL}[pat]
            s.format.fill.fore_color.rgb = rgb("333333")
            s.format.fill.back_color.rgb = rgb(colors[k])
        else:
            s.format.fill.solid()
            s.format.fill.fore_color.rgb = rgb(colors[k])
        s.format.line.color.rgb = rgb("333333")
        s.format.line.width = Pt(0.5)
        s.invert_if_negative = False
        dl = s.data_labels
        dl.show_value = True
        dl.number_format = number_format
        dl.number_format_is_linked = False
        dl.font.size = Pt(label_size or size)
        dl.font.bold = True
        dl.font.color.rgb = rgb((label_colors or [TEXT] * len(colors))[k])
        dl.position = XL_LABEL_POSITION.CENTER if stacked else XL_LABEL_POSITION.OUTSIDE_END
        if point_colors:
            for i, c in enumerate(point_colors):
                pt = s.points[i]
                pt.format.fill.solid()
                pt.format.fill.fore_color.rgb = rgb(c)
    return gf


# ---------------------------------------------------------------- sections + notes
def add_sections(prs, sections):
    """sections: list of (name, [slide objects]) -> p14:sectionLst."""
    P14 = "http://schemas.microsoft.com/office/powerpoint/2010/main"
    pres = prs.part._element
    extLst = pres.find(qn("p:extLst"))
    if extLst is None:
        extLst = etree.SubElement(pres, qn("p:extLst"))
    for ext in extLst.findall(qn("p:ext")):
        if ext.get("uri") == "{521415D9-36F7-43E2-AB2F-B90AF26B5E84}":
            extLst.remove(ext)
    ext = etree.Element(qn("p:ext"))
    ext.set("uri", "{521415D9-36F7-43E2-AB2F-B90AF26B5E84}")
    sl = etree.SubElement(ext, f"{{{P14}}}sectionLst", nsmap={"p14": P14})
    for name, slides in sections:
        sec = etree.SubElement(sl, f"{{{P14}}}section")
        sec.set("name", name)
        sec.set("id", "{" + str(uuid.uuid5(uuid.NAMESPACE_URL, "sec:" + name)).upper() + "}")
        lst = etree.SubElement(sec, f"{{{P14}}}sldIdLst")
        for s in slides:
            e = etree.SubElement(lst, f"{{{P14}}}sldId")
            e.set("id", str(s.slide_id))
    extLst.insert(0, ext)


def set_notes(slide, body: str):
    slide.notes_slide.notes_text_frame.text = body


def drop_all_slides(prs):
    lst = prs.slides._sldIdLst
    for sid in list(lst):
        prs.part.drop_rel(sid.rId)
        lst.remove(sid)


def set_theme_fonts(prs, font=FONT):
    """Template theme uses Aptos; switch major/minor Latin fonts to Arial (the template's slide font)."""
    master = prs.slide_master
    theme_part = master.part.part_related_by(
        "http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme")
    root = etree.fromstring(theme_part.blob)
    ns = {"a": "http://schemas.openxmlformats.org/drawingml/2006/main"}
    for tag in ("a:majorFont", "a:minorFont"):
        for lat in root.findall(f".//{tag}/a:latin", ns):
            lat.set("typeface", font)
    theme_part._blob = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)


# ---------------------------------------------------------------- LADC additions
def poly(slide, pts, color=GREY, width=1.25, dash=False, head=True):
    """Open polyline through pts (inches) with an optional arrowhead at the last point."""
    u = 1000.0                       # local unit = 1/1000 inch
    fb = slide.shapes.build_freeform(int(pts[0][0] * u), int(pts[0][1] * u), scale=Inches(1) / u)
    fb.add_line_segments([(int(x * u), int(y * u)) for x, y in pts[1:]], close=False)
    s = fb.convert_to_shape()
    s.fill.background()
    s.line.color.rgb = rgb(color)
    s.line.width = Pt(width)
    if dash:
        s.line.dash_style = MSO_LINE.DASH
    spPr = s._element.spPr
    if spPr.find(qn("a:effectLst")) is None:
        etree.SubElement(spPr, qn("a:effectLst"))
    if head:
        ln = s.line._get_or_add_ln()
        te = etree.SubElement(ln, qn("a:tailEnd"))
        te.set("type", "triangle")
        te.set("w", "med")
        te.set("len", "med")
    return s


def slide_number(slide, x, y, w, h, number, size=9, color=GREY, align="r"):
    """Text box holding an automatic slide-number field (cached value = number)."""
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = ALIGN[align]
    fld = etree.SubElement(p._p, qn("a:fld"))
    fld.set("id", "{" + str(uuid.uuid4()).upper() + "}")
    fld.set("type", "slidenum")
    rPr = etree.SubElement(fld, qn("a:rPr"))
    rPr.set("lang", "en-US")
    rPr.set("sz", str(int(size * 100)))
    sf = etree.SubElement(rPr, qn("a:solidFill"))
    etree.SubElement(sf, qn("a:srgbClr")).set("val", color)
    etree.SubElement(rPr, qn("a:latin")).set("typeface", FONT)
    etree.SubElement(fld, qn("a:t")).text = str(number)
    tb.name = "Slide number"
    return tb


def _xy_value_labels(ser, fmt, size, color, pos):
    """Insert <c:dLbls> (value labels) into a scatter <c:ser>, before <c:xVal> as the schema requires."""
    C = "http://schemas.openxmlformats.org/drawingml/2006/chart"
    A = "http://schemas.openxmlformats.org/drawingml/2006/main"
    xml = (f'<c:dLbls xmlns:c="{C}" xmlns:a="{A}">'
           f'<c:numFmt formatCode="{fmt}" sourceLinked="0"/>'
           '<c:spPr><a:noFill/><a:ln><a:noFill/></a:ln></c:spPr>'
           '<c:txPr><a:bodyPr/><a:lstStyle/><a:p><a:pPr>'
           f'<a:defRPr sz="{int(size * 100)}" b="1"><a:solidFill><a:srgbClr val="{color}"/></a:solidFill>'
           f'<a:latin typeface="{FONT}"/></a:defRPr></a:pPr><a:endParaRPr lang="en-US"/></a:p></c:txPr>'
           f'<c:dLblPos val="{pos}"/><c:showLegendKey val="0"/><c:showVal val="1"/><c:showCatName val="0"/>'
           '<c:showSerName val="0"/><c:showPercent val="0"/><c:showBubbleSize val="0"/></c:dLbls>')
    el = etree.fromstring(xml)
    for old in ser.findall(qn("c:dLbls")):
        ser.remove(old)
    ser.find(qn("c:xVal")).addprevious(el)


def xy_chart(slide, x, y, w, h, series, colors, markers, x_title, y_title, x_min, x_max, y_min, y_max,
             log_y=False, x_major=1, y_major=None, size=10, labels_for=(), label_fmt="0.0", legend=True,
             y_format="0", label_pos="r"):
    """Native XY scatter-with-lines chart. series: [(name, [(x, y), ...])]."""
    from pptx.chart.data import XyChartData
    from pptx.enum.chart import XL_MARKER_STYLE
    cd = XyChartData()
    for name, pts in series:
        s = cd.add_series(name)
        for px, py in pts:
            s.add_data_point(px, py)
    gf = slide.shapes.add_chart(XL_CHART_TYPE.XY_SCATTER_LINES, Inches(x), Inches(y), Inches(w), Inches(h), cd)
    ch = gf.chart
    style_chart_text(ch, size)
    ch.has_title = False
    ch.has_legend = legend
    if legend:
        ch.legend.position = XL_LEGEND_POSITION.TOP
        ch.legend.include_in_layout = False
        ch.legend.font.size = Pt(size)
    mk = {"circle": XL_MARKER_STYLE.CIRCLE, "square": XL_MARKER_STYLE.SQUARE,
          "triangle": XL_MARKER_STYLE.TRIANGLE, "diamond": XL_MARKER_STYLE.DIAMOND}
    for k, s in enumerate(ch.plots[0].series):
        s.smooth = False
        s.format.line.color.rgb = rgb(colors[k])
        s.format.line.width = Pt(2)
        s.marker.style = mk[markers[k]]
        s.marker.size = 7
        s.marker.format.fill.solid()
        s.marker.format.fill.fore_color.rgb = rgb(colors[k])
        s.marker.format.line.color.rgb = rgb(colors[k])
        if k in labels_for:
            _xy_value_labels(s._element, label_fmt, size, colors[k], {"r": "r", "a": "t", "b": "b", "l": "l"}[label_pos])
    for ax, title, lo, hi, major, fmt in ((ch.category_axis, x_title, x_min, x_max, x_major, "0"),
                                          (ch.value_axis, y_title, y_min, y_max, y_major, y_format)):
        ax.minimum_scale = lo
        ax.maximum_scale = hi
        if major:
            ax.major_unit = major
        ax.has_major_gridlines = ax is ch.value_axis
        if ax.has_major_gridlines:
            ax.major_gridlines.format.line.color.rgb = rgb("E3E6EE")
            ax.major_gridlines.format.line.width = Pt(0.5)
        ax.format.line.color.rgb = rgb(LIGHT)
        ax.tick_labels.font.size = Pt(size)
        ax.tick_labels.font.color.rgb = rgb(GREY)
        ax.tick_labels.number_format = fmt
        ax.tick_labels.number_format_is_linked = False
        ax.has_title = True
        ax.axis_title.text_frame.text = title
        for r in ax.axis_title.text_frame.paragraphs[0].runs:
            r.font.size = Pt(size)
            r.font.bold = False
            r.font.name = FONT
            r.font.color.rgb = rgb(GREY)
    if log_y:
        scaling = ch.value_axis._element.find(qn("c:scaling"))
        lb = etree.Element(qn("c:logBase"))
        lb.set("val", "10")
        scaling.insert(0, lb)
    return gf


def polygon(slide, pts, fill, line=None, line_w=0.75, transparency=None):
    """Closed filled polygon through pts (inches)."""
    u = 1000.0
    fb = slide.shapes.build_freeform(int(pts[0][0] * u), int(pts[0][1] * u), scale=Inches(1) / u)
    fb.add_line_segments([(int(x * u), int(y * u)) for x, y in pts[1:]], close=True)
    s = fb.convert_to_shape()
    s.fill.solid()
    s.fill.fore_color.rgb = rgb(fill)
    if line:
        s.line.color.rgb = rgb(line)
        s.line.width = Pt(line_w)
    else:
        s.line.fill.background()
    spPr = s._element.spPr
    if spPr.find(qn("a:effectLst")) is None:
        etree.SubElement(spPr, qn("a:effectLst"))
    return s


def layout_picture(prs, layout, path, x, y, h, name="Logo"):
    """Place a picture on a slide layout (inherited by every slide that uses it)."""
    from PIL import Image as _Img
    w_px, h_px = _Img.open(path).size
    w = h * w_px / h_px
    image_part, rId = layout.part.get_or_add_image_part(str(path))
    P_NS = "http://schemas.openxmlformats.org/presentationml/2006/main"
    A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"
    R_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
    tree = layout.shapes._spTree
    ids = [int(e.get("id")) for e in tree.iter() if e.tag.endswith("}cNvPr") and e.get("id", "").isdigit()]
    xml = (f'<p:pic xmlns:p="{P_NS}" xmlns:a="{A_NS}" xmlns:r="{R_NS}">'
           f'<p:nvPicPr><p:cNvPr id="{max(ids + [1]) + 1}" name="{name}" descr="{name}"/>'
           '<p:cNvPicPr><a:picLocks noChangeAspect="1"/></p:cNvPicPr><p:nvPr userDrawn="1"/></p:nvPicPr>'
           f'<p:blipFill><a:blip r:embed="{rId}"/><a:stretch><a:fillRect/></a:stretch></p:blipFill>'
           f'<p:spPr><a:xfrm><a:off x="{int(Inches(x))}" y="{int(Inches(y))}"/>'
           f'<a:ext cx="{int(Inches(w))}" cy="{int(Inches(h))}"/></a:xfrm>'
           '<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr></p:pic>')
    tree.append(etree.fromstring(xml))
