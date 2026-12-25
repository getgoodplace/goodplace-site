# The PDFs Larkmoor's website links to: a brochure for each open community, the included
# features sheet and the warranty summary. Written into out/assets/docs.
import os
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak, ListFlowable, ListItem
from bible import *

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.normpath(os.path.join(HERE, "..", "larkmoor", "assets")); DOCS = os.path.join(SITE, "docs"); DRAW = os.path.join(SITE, "drawings"); PHOTO = os.path.join(SITE, "photos")
GREEN = colors.HexColor("#1f3a34"); CLAY = colors.HexColor("#b8643a"); CREAM = colors.HexColor("#f7f4ee")
H1 = ParagraphStyle("h1", fontName="Times-Roman", fontSize=30, leading=34, textColor=GREEN, spaceAfter=8)
H2 = ParagraphStyle("h2", fontName="Times-Roman", fontSize=18, leading=22, textColor=GREEN, spaceBefore=14, spaceAfter=6)
B = ParagraphStyle("b", fontName="Helvetica", fontSize=10.5, leading=15, textColor=colors.HexColor("#22302c"))
SM = ParagraphStyle("sm", parent=B, fontSize=8, leading=11, textColor=colors.HexColor("#5d6b66"))
TAG = ParagraphStyle("tag", parent=B, fontSize=9, textColor=CLAY, spaceAfter=4)
FOOT = "Larkmoor Homes is a made-up builder. This document exists only to test Goodplace software. No home, price or person in it is real."

def table(rows, widths=None, head=True):
    t = Table(rows, colWidths=widths, repeatRows=1 if head else 0)
    st = [("FONT", (0, 0), (-1, -1), "Helvetica", 9.5), ("VALIGN", (0, 0), (-1, -1), "TOP"), ("LINEBELOW", (0, 0), (-1, -1), .5, colors.HexColor("#e2ddd2")), ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5)]
    if head: st += [("BACKGROUND", (0, 0), (-1, 0), CREAM), ("FONT", (0, 0), (-1, 0), "Helvetica-Bold", 9.5)]
    else: st += [("FONT", (0, 0), (0, -1), "Helvetica-Bold", 9.5)]
    t.setStyle(TableStyle(st)); return t

def bullets(items):
    return ListFlowable([ListItem(Paragraph(x, B), leftIndent=14) for x in items], bulletType="bullet", start="•", leftIndent=14)

def footer(revised):
    def draw(canvas, doc):
        canvas.saveState(); canvas.setFont("Helvetica", 7.5); canvas.setFillColor(colors.HexColor("#5d6b66"))
        canvas.drawString(.75 * inch, .5 * inch, f"Larkmoor Homes · {COMPANY['phone']} · {revised} · Page {doc.page}")
        canvas.drawString(.75 * inch, .36 * inch, FOOT); canvas.restoreState()
    return draw

def doc(name, story, revised):
    os.makedirs(DOCS, exist_ok=True)
    d = SimpleDocTemplate(os.path.join(DOCS, name), pagesize=letter, leftMargin=.75 * inch, rightMargin=.75 * inch, topMargin=.7 * inch, bottomMargin=.8 * inch, title=name.replace("-", " ").replace(".pdf", "").title(), author="Larkmoor Homes")
    d.build(story, onFirstPage=footer(revised), onLaterPages=footer(revised))

def brochure(ck, photo, revised):
    c = COMMUNITIES[ck]; s = []
    s += [Paragraph("LARKMOOR HOMES", TAG), Paragraph(c["name"], H1), Paragraph(f"{c['kind']} in {c['city']}, Utah. {c['tagline']}.", B), Spacer(1, 10),
          Image(os.path.join(PHOTO, photo + "-wide.jpg"), width=7 * inch, height=7 * inch * 760 / 1600), Spacer(1, 10), Paragraph(c["description"], B)]
    facts = [["City", f"{c['city']}, {c['county']}, Utah {c['zip']}"], ["Homesites", c["homesites_words"]]]
    if c["lot_sizes"]: facts.append(["Homesite sizes", c["lot_sizes"]])
    if ck not in SITE_HIDES_HOA:
        facts.append(["HOA", f"${c['hoa_monthly']} a month, plus ${c['hoa_setup']} at closing. Covers {c['hoa_covers']}."])
    else:
        facts.append(["HOA", "Yes. See the HOA summary for the current budget."])
    facts += [["Schools", c["school_district"]], ["Utilities", c["utilities"]], ["Build time", c["build_time"]]]
    if c.get("rental_cap"): facts += [["Rentals", c["rental_cap"]], ["Pets", c["pets"]]]
    s += [Paragraph("The neighborhood", H2), table([[a, Paragraph(b, B)] for a, b in facts], [1.3 * inch, 5.7 * inch], head=False), Paragraph("Nearby", H2), bullets(c["amenities"] + c["drive_times"]), PageBreak()]
    rows = [["Plan", "Type", "Bedrooms", "Baths", "Finished sq ft", "Garage"]]
    for pk in c["plans"]:
        p = PLANS[pk]; sq = BROCHURE_SQFT.get(pk, p["sqft"]) if ck == "juniper-bench" else p["sqft"]
        beds = str(p["beds"]) if p["beds"] == p["beds_max"] else f"{p['beds']} to {p['beds_max']}"
        rows.append([p["name"], p["kind"], beds, str(p["baths"]).replace(".0", ""), f"{sq:,}", f"{p['garage']}-car"])
    s += [Paragraph(f"Floor plans at {c['name']}", H2), table(rows, [1.5 * inch, 1.6 * inch, .9 * inch, .7 * inch, 1.1 * inch, .9 * inch]),
          Paragraph("Ask your New Home Consultant for today's price sheet. Prices are not printed in this brochure because they change.", SM), Spacer(1, 8)]
    cells = []
    for pk in c["plans"]:
        st = ["farmhouse", "craftsman", "prairie"][list(PLANS).index(pk) % 3]
        cells.append([Image(os.path.join(DRAW, f"elev-{pk}-{st}.png"), width=2.2 * inch, height=2.2 * inch * 400 / 640), Paragraph(f"<b>{PLANS[pk]['name']}</b><br/>{PLANS[pk]['blurb']}", SM)])
    grid = [cells[i:i + 3] for i in range(0, len(cells), 3)]
    for row in grid:
        while len(row) < 3: row.append("")
    t = Table(grid, colWidths=[2.33 * inch] * 3); t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("BOTTOMPADDING", (0, 0), (-1, -1), 10)])); s += [t, PageBreak()]
    series = "Row" if ck == "alder-row" else "Homestead"
    s += [Paragraph("Included in every home", H2), bullets(INCLUDED[series]), Paragraph("Site map", H2), Image(os.path.join(DRAW, f"map-{ck}.png"), width=7 * inch, height=7 * inch * _ratio(os.path.join(DRAW, f"map-{ck}.png")))]
    p = next(x for x in PEOPLE if x["key"] == c["consultant"]); m = c["model"]
    visit = f"{PLANS[m['plan']]['name']} model, {m['address']}, {c['city']}. {c['hours']}" if m else c["hours"]
    s += [Paragraph("Visit", H2), Paragraph(f"{visit}<br/>{p['name']}, {p['title']}: {p['phone']}", B), Spacer(1, 8),
          Paragraph("Equal Housing Opportunity. Plans, features and availability can change without notice. Square footage is approximate. Drawings are artist's drawings.", SM)]
    doc(f"{ck}-brochure.pdf", s, revised)

def _ratio(png):
    from PIL import Image as I
    w, h = I.open(png).size; return h / w

def features():
    s = [Paragraph("LARKMOOR HOMES", TAG), Paragraph("Included features", H1), Paragraph("What the base price of every Larkmoor home already covers.", B),
         Paragraph("Homestead series: single-family homes", H2), bullets(INCLUDED["Homestead"]), Paragraph("Row series: townhomes", H2), bullets(INCLUDED["Row"]), Paragraph("Energy", H2), Paragraph(ENERGY, B),
         Paragraph("Popular options", H2), table([["Option", "Price", "Offered on"]] + [[n, (f"${pr[0]:,} to ${pr[1]:,}" if isinstance(pr, tuple) else f"${pr:,}"), Paragraph(ap, B)] for n, cat, pr, ap, by in OPTIONS], [2.6 * inch, 1.5 * inch, 2.9 * inch])]
    doc("larkmoor-included-features.pdf", s, "Revised November 2026")

def warranty():
    s = [Paragraph("LARKMOOR HOMES", TAG), Paragraph("Warranty summary", H1), Paragraph(WARRANTY["summary"], B), Spacer(1, 8), table([[a, b] for a, b in WARRANTY["terms"]], [1.3 * inch, 5.7 * inch], head=False),
         Paragraph("How to ask for service", H2), Paragraph(WARRANTY["how"], B), Paragraph("Scheduled visits", H2), Paragraph("Customer care visits every home 30 days after closing and again at 11 months.", B),
         Paragraph("Not covered", H2), Paragraph("Normal wear, damage from changes made after closing, landscaping after the first 30 days, and appliances, which carry their maker's own warranty.", B),
         Spacer(1, 10), Paragraph("This is a summary. The warranty booklet you receive at closing sets the terms.", SM)]
    doc("larkmoor-warranty-summary.pdf", s, "Revised January 2026")

if __name__ == "__main__":
    brochure("juniper-bench", "ext-jb", "Brochure revised March 2026")      # the old one: The Dogwood at 2,262 sq ft
    brochure("wren-hollow", "ext-pond", "Brochure revised October 2026")
    brochure("alder-row", "townhomes", "Brochure revised October 2026")
    brochure("halden-fields", "ext-hf", "Brochure revised August 2026")
    features(); warranty()
    for f in sorted(os.listdir(DOCS)): print(f, os.path.getsize(os.path.join(DOCS, f)) // 1024, "KB")
