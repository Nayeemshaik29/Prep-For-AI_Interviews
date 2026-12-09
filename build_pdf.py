import re, sys, glob, os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
                                PageBreak, Table, TableStyle, Preformatted, KeepTogether,
                                ListFlowable, ListItem, CondPageBreak)
from reportlab.platypus.tableofcontents import TableOfContents

NOTES_DIR = sys.argv[1]
OUT = sys.argv[2]

INK = colors.HexColor("#1f2937")
ACCENT = colors.HexColor("#1d4ed8")
SOFT = colors.HexColor("#eff6ff")
CODEBG = colors.HexColor("#f3f4f6")
TIPBG = colors.HexColor("#fef9c3")
RULE = colors.HexColor("#cbd5e1")

base = ParagraphStyle("base", fontName="Helvetica", fontSize=10, leading=13.9, textColor=INK, spaceAfter=5)
h1 = ParagraphStyle("h1", parent=base, fontName="Helvetica-Bold", fontSize=22, leading=27, textColor=ACCENT, spaceAfter=10, spaceBefore=0)
h2 = ParagraphStyle("h2", parent=base, fontName="Helvetica-Bold", fontSize=15, leading=19, textColor=INK, spaceBefore=12, spaceAfter=5)
h3 = ParagraphStyle("h3", parent=base, fontName="Helvetica-Bold", fontSize=12, leading=16, textColor=ACCENT, spaceBefore=8, spaceAfter=3)
bul = ParagraphStyle("bul", parent=base, spaceAfter=2.5)
tip = ParagraphStyle("tip", parent=base, backColor=None, spaceAfter=0, fontSize=10, leading=14)
cell = ParagraphStyle("cell", parent=base, fontSize=9, leading=11.8, spaceAfter=0)
cellh = ParagraphStyle("cellh", parent=cell, fontName="Helvetica-Bold", textColor=colors.white)
code = ParagraphStyle("code", fontName="Courier", fontSize=8.6, leading=11, textColor=INK)
toc1 = ParagraphStyle("toc1", parent=base, fontName="Helvetica-Bold", fontSize=11, leading=17, leftIndent=0)
toc2 = ParagraphStyle("toc2", parent=base, fontSize=9.5, leading=13, leftIndent=14, textColor=colors.HexColor("#475569"))


def inline(t):
    t = t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    t = re.sub(r"`([^`]+)`", r'<font face="Courier" color="#9d174d">\1</font>', t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"(?<![\w*])\*([^*\s][^*]*)\*(?![\w*])", r"<i>\1</i>", t)
    return t


class Doc(BaseDocTemplate):
    def __init__(self, fn, **kw):
        super().__init__(fn, pagesize=A4, leftMargin=19*mm, rightMargin=19*mm,
                         topMargin=18*mm, bottomMargin=19*mm,
                         title="AI Engineer Interview Prep Notes",
                         author="Prepared for Nayeem", **kw)
        fr = Frame(self.leftMargin, self.bottomMargin, self.width, self.height, id="f")
        self.addPageTemplates([PageTemplate(id="p", frames=[fr], onPage=self.deco)])
        self._k = 0

    def deco(self, c, d):
        c.saveState()
        c.setStrokeColor(RULE); c.setLineWidth(0.5)
        c.line(20*mm, 15*mm, A4[0]-20*mm, 15*mm)
        c.setFont("Helvetica", 8); c.setFillColor(colors.HexColor("#64748b"))
        c.drawString(20*mm, 10.5*mm, "AI Engineer Interview Prep Notes")
        c.drawRightString(A4[0]-20*mm, 10.5*mm, "Page %d" % d.page)
        c.restoreState()

    def afterFlowable(self, f):
        if isinstance(f, Paragraph):
            lvl = {"h1": 0, "h2": 1}.get(f.style.name)
            if lvl is not None:
                txt = f.getPlainText()
                import hashlib
                key = "k" + hashlib.md5(txt.encode()).hexdigest()[:10]
                self.canv.bookmarkPage(key)
                self.canv.addOutlineEntry(txt, key, lvl, 0)
                self.notify("TOCEntry", (lvl, txt, self.page, key))


def table_flow(rows):
    width = A4[0] - 38*mm
    ncol = len(rows[0])
    data = []
    for i, r in enumerate(rows):
        r = (r + [""] * ncol)[:ncol]
        data.append([Paragraph(inline(x.strip()), cellh if i == 0 else cell) for x in r])
    # column widths proportional to max text length (bounded)
    lens = [max(len(rows[i][j]) if j < len(rows[i]) else 0 for i in range(len(rows))) for j in range(ncol)]
    lens = [min(max(l, 8), 60) for l in lens]
    tot = sum(lens)
    cw = [width * l / tot for l in lens]
    t = Table(data, colWidths=cw, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), ACCENT),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, SOFT]),
        ("GRID", (0, 0), (-1, -1), 0.4, RULE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 5), ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 3.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 3.5),
    ]))
    return [t, Spacer(1, 7)]


def code_flow(lines):
    width = A4[0] - 38*mm
    rows = []
    chunk = 10
    for i in range(0, len(lines), chunk):
        txt = "\n".join(l.replace("\t", "    ") for l in lines[i:i+chunk])
        rows.append([Preformatted(txt, code)])
    t = Table(rows, colWidths=[width])
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), CODEBG),
                           ("BOX", (0, 0), (-1, -1), 0.4, RULE),
                           ("LEFTPADDING", (0, 0), (-1, -1), 7),
                           ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
                           ("TOPPADDING", (0, 0), (-1, 0), 6), ("BOTTOMPADDING", (0, -1), (-1, -1), 6)]))
    return [t, Spacer(1, 7)]


def tip_flow(text):
    width = A4[0] - 38*mm
    t = Table([[Paragraph(inline(text), tip)]], colWidths=[width])
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), TIPBG),
                           ("LINEBEFORE", (0, 0), (0, -1), 3, colors.HexColor("#ca8a04")),
                           ("LEFTPADDING", (0, 0), (-1, -1), 9), ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                           ("TOPPADDING", (0, 0), (-1, -1), 6), ("BOTTOMPADDING", (0, 0), (-1, -1), 6)]))
    return [t, Spacer(1, 7)]


def parse(md):
    story = []
    lines = md.split("\n")
    i = 0
    first_h1 = True
    while i < len(lines):
        ln = lines[i]
        s = ln.rstrip()
        if s.startswith("```"):
            j = i + 1; buf = []
            while j < len(lines) and not lines[j].startswith("```"):
                buf.append(lines[j].rstrip()); j += 1
            story += code_flow(buf); i = j + 1; continue
        if s.startswith("# "):
            story.append(PageBreak())
            story.append(Paragraph(inline(s[2:]), h1))
            story.append(Spacer(1, 4)); i += 1; continue
        if s.startswith("## "):
            story.append(CondPageBreak(35*mm))
            story.append(Paragraph(inline(s[3:]), h2)); i += 1; continue
        if s.startswith("### "):
            story.append(CondPageBreak(28*mm))
            story.append(Paragraph(inline(s[4:]), h3)); i += 1; continue
        if s.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                r = lines[i].strip().strip("|").split("|")
                if not all(re.fullmatch(r"\s*:?-{2,}:?\s*", c) for c in r):
                    rows.append(r)
                i += 1
            if rows: story += table_flow(rows)
            continue
        if s.startswith("> "):
            buf = []
            while i < len(lines) and lines[i].startswith("> "):
                buf.append(lines[i][2:].strip()); i += 1
            story += tip_flow(" ".join(buf)); continue
        m = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)$", s)
        if m:
            items = []
            while i < len(lines):
                m = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)$", lines[i].rstrip())
                if not m: break
                items.append((len(m.group(1)) // 2, m.group(2), m.group(3))); i += 1
            for lvl, marker, text in items:
                bullet = marker if marker[0].isdigit() else ("-" if lvl else "•")
                st = ParagraphStyle("b%d" % lvl, parent=bul, leftIndent=14 + 14*lvl, bulletIndent=3 + 14*lvl)
                story.append(Paragraph(inline(text), st, bulletText=bullet))
            story.append(Spacer(1, 4)); continue
        if s.strip() == "":
            i += 1; continue
        # paragraph (join following plain lines)
        buf = [s.strip()]; i += 1
        while i < len(lines) and lines[i].strip() and not re.match(r"^(#|\||>|```|\s*([-*]|\d+\.)\s)", lines[i]):
            buf.append(lines[i].strip()); i += 1
        story.append(Paragraph(inline(" ".join(buf)), base))
    return story


files = sorted(glob.glob(os.path.join(NOTES_DIR, "[0-9][0-9]-*.md")))
story = []
# cover
story.append(Spacer(1, 55*mm))
story.append(Paragraph("AI Engineer Interview Prep Notes", ParagraphStyle("t", parent=h1, fontSize=32, leading=38)))
story.append(Paragraph("n8n, AI Agents, RAG, Vector Databases, LLM Basics, MCP and Claude Code", ParagraphStyle("st", parent=base, fontSize=14, leading=20, textColor=colors.HexColor("#475569"))))
story.append(Spacer(1, 10*mm))
story.append(Paragraph("Built around the chapters of the 27-hour course \"Learn AI From Zero in 2027\" (Kamran AI Insights). "
                       "Written for AI Engineer and AI Forward Deployed Engineer interviews. Each chapter has simple explanations, "
                       "how it works, common mistakes, and interview questions with sample answers.", base))
story.append(Spacer(1, 8*mm))
story += tip_flow("**How these notes were made:** the topics follow the video's chapter list. The explanations come from general "
                  "AI engineering knowledge, not from a transcript of the video. Tool names, prices and menus change fast, so check "
                  "official docs before you rely on a detail in an interview.")
story.append(PageBreak())
story.append(Paragraph("Contents", ParagraphStyle("ct", parent=h1)))
toc = TableOfContents()
toc.levelStyles = [toc1, toc2]
story.append(toc)
for f in files:
    story += parse(open(f, encoding="utf-8").read())

doc = Doc(OUT)
doc.multiBuild(story)
print("built", OUT)
