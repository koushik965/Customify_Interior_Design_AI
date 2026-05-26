"""
Blueprint Generation Service
Generates professional 2D floor plan PDF using ReportLab.
"""
import os
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.units import cm
from reportlab.pdfgen import canvas as rl_canvas
from reportlab.lib import colors

# Per-room furniture layouts (x, y, w, h in metres, colour RGB 0-1)
LAYOUTS = {
    "living_room": [
        {"name": "Sofa",         "x": 0.4,  "y": 0.4,  "w": 2.4, "h": 0.9, "c": (.55,.38,.28)},
        {"name": "Coffee Table", "x": 0.9,  "y": 1.5,  "w": 1.0, "h": 0.55,"c": (.72,.62,.5)},
        {"name": "TV Unit",      "x": 3.2,  "y": 0.25, "w": 1.6, "h": 0.4, "c": (.28,.28,.28)},
        {"name": "Armchair",     "x": 3.0,  "y": 1.3,  "w": 0.85,"h": 0.85,"c": (.48,.38,.28)},
        {"name": "Bookshelf",    "x": 0.15, "y": 2.8,  "w": 0.4, "h": 1.3, "c": (.42,.32,.22)},
        {"name": "Floor Lamp",   "x": 2.75, "y": 2.55, "w": 0.3, "h": 0.3, "c": (.85,.75,.15)},
        {"name": "Area Rug",     "x": 0.5,  "y": 1.0,  "w": 2.5, "h": 1.8, "c": (.70,.60,.80), "alpha": 0.3},
    ],
    "bedroom": [
        {"name": "Bed",          "x": 0.55, "y": 0.3,  "w": 2.1, "h": 1.7, "c": (.72,.52,.52)},
        {"name": "Wardrobe",     "x": 3.35, "y": 0.2,  "w": 0.5, "h": 2.1, "c": (.5,.42,.32)},
        {"name": "Nightstand",   "x": 0.2,  "y": 0.5,  "w": 0.42,"h": 0.42,"c": (.6,.5,.4)},
        {"name": "Nightstand",   "x": 2.72, "y": 0.5,  "w": 0.42,"h": 0.42,"c": (.6,.5,.4)},
        {"name": "Dresser",      "x": 0.2,  "y": 2.6,  "w": 1.25,"h": 0.5, "c": (.5,.42,.32)},
        {"name": "Study Desk",   "x": 3.3,  "y": 2.5,  "w": 0.85,"h": 0.55,"c": (.38,.38,.38)},
    ],
    "kitchen": [
        {"name": "Dining Table", "x": 1.1,  "y": 1.1,  "w": 1.6, "h": 0.95,"c": (.58,.48,.38)},
        {"name": "Chair",        "x": 0.65, "y": 1.2,  "w": 0.42,"h": 0.42,"c": (.5,.42,.32)},
        {"name": "Chair",        "x": 0.65, "y": 1.72, "w": 0.42,"h": 0.42,"c": (.5,.42,.32)},
        {"name": "Chair",        "x": 2.75, "y": 1.2,  "w": 0.42,"h": 0.42,"c": (.5,.42,.32)},
        {"name": "Chair",        "x": 2.75, "y": 1.72, "w": 0.42,"h": 0.42,"c": (.5,.42,.32)},
        {"name": "Island",       "x": 1.4,  "y": 0.22, "w": 1.1, "h": 0.55,"c": (.42,.42,.42)},
        {"name": "Cabinets",     "x": 0.12, "y": 0.12, "w": 0.42,"h": 2.9, "c": (.32,.32,.32)},
        {"name": "Fridge",       "x": 3.6,  "y": 0.12, "w": 0.55,"h": 0.62,"c": (.72,.72,.8)},
    ],
    "dining_room": [
        {"name": "Dining Table", "x": 0.9,  "y": 0.9,  "w": 2.2, "h": 1.1, "c": (.52,.42,.32)},
        {"name": "Chair",        "x": 0.45, "y": 0.95, "w": 0.42,"h": 0.42,"c": (.42,.32,.22)},
        {"name": "Chair",        "x": 0.45, "y": 1.5,  "w": 0.42,"h": 0.42,"c": (.42,.32,.22)},
        {"name": "Chair",        "x": 3.15, "y": 0.95, "w": 0.42,"h": 0.42,"c": (.42,.32,.22)},
        {"name": "Chair",        "x": 3.15, "y": 1.5,  "w": 0.42,"h": 0.42,"c": (.42,.32,.22)},
        {"name": "Sideboard",    "x": 0.15, "y": 3.0,  "w": 1.9, "h": 0.42,"c": (.32,.22,.22)},
        {"name": "Chandelier",   "x": 1.75, "y": 1.3,  "w": 0.6, "h": 0.6, "c": (.85,.72,.2)},
    ],
    "home_office": [
        {"name": "Desk",            "x": 0.35, "y": 0.35, "w": 1.7, "h": 0.72,"c": (.38,.38,.38)},
        {"name": "Ergonomic Chair", "x": 0.6,  "y": 1.15, "w": 0.65,"h": 0.65,"c": (.22,.22,.32)},
        {"name": "Bookshelf",       "x": 3.3,  "y": 0.25, "w": 0.42,"h": 2.6, "c": (.5,.42,.32)},
        {"name": "Filing Cabinet",  "x": 2.5,  "y": 0.25, "w": 0.52,"h": 0.52,"c": (.5,.5,.5)},
        {"name": "Sofa",            "x": 0.25, "y": 2.4,  "w": 1.9, "h": 0.72,"c": (.48,.38,.28)},
    ],
    "bathroom": [
        {"name": "Bathtub",  "x": 0.2,  "y": 0.2,  "w": 1.8, "h": 0.85,"c": (.7,.8,.9)},
        {"name": "Shower",   "x": 2.4,  "y": 0.2,  "w": 0.85,"h": 0.85,"c": (.6,.72,.82)},
        {"name": "Vanity",   "x": 0.2,  "y": 2.35, "w": 1.1, "h": 0.5, "c": (.5,.5,.5)},
        {"name": "Mirror",   "x": 0.28, "y": 2.1,  "w": 0.9, "h": 0.12,"c": (.82,.9,1.0)},
        {"name": "Toilet",   "x": 2.4,  "y": 1.6,  "w": 0.52,"h": 0.72,"c": (.9,.9,.9)},
    ],
}

STYLE_ACCENT = {
    "modern":       (0.48, 0.22, 0.93),
    "minimalist":   (0.3,  0.3,  0.3),
    "bohemian":     (0.72, 0.42, 0.12),
    "scandinavian": (0.25, 0.6,  0.5),
    "luxury":       (0.6,  0.5,  0.1),
    "industrial":   (0.32, 0.32, 0.38),
    "rustic":       (0.52, 0.35, 0.2),
}

def generate_blueprint(design_id: int, room_type: str, width: float,
                        height: float, style: str) -> str:
    os.makedirs("outputs", exist_ok=True)
    out_path = f"outputs/blueprint_{design_id}.pdf"

    PW, PH = landscape(A4)
    c = rl_canvas.Canvas(out_path, pagesize=(PW, PH))
    accent = STYLE_ACCENT.get(style, (0.48, 0.22, 0.93))

    # ── Header bar ─────────────────────────────────────────────────────────
    c.setFillColorRGB(*accent)
    c.rect(0, PH - 58, PW, 58, fill=1, stroke=0)
    c.setFillColorRGB(1, 1, 1)
    c.setFont("Helvetica-Bold", 17)
    c.drawString(22, PH - 34, "CUSTOMIFY  —  AI INTERIOR DESIGNER  |  2D FLOOR PLAN")
    c.setFont("Helvetica", 10)
    room_label = room_type.replace("_", " ").title()
    c.drawString(22, PH - 50, f"Room: {room_label}   Style: {style.title()}   "
                              f"Dimensions: {width}m × {height}m   Area: {round(width*height,1)} m²")
    c.setFillColorRGB(1, 1, 0.8)
    c.setFont("Helvetica-Bold", 10)
    c.drawRightString(PW - 22, PH - 38, f"Design #{design_id}")
    c.drawRightString(PW - 22, PH - 52, "Customify  ·  Parul University 2026")

    # ── Drawing area ────────────────────────────────────────────────────────
    ML, MB = 65, 75
    DW = PW - ML - 100
    DH = PH - 80 - MB

    scale_x = DW / (width  + 0.8)
    scale_y = DH / (height + 0.8)
    S  = min(scale_x, scale_y) * 0.88

    def tx(x): return ML + 0.4*cm + x * S
    def ty(y): return MB + 0.4*cm + y * S

    rw = width  * S
    rh = height * S

    # Floor fill
    c.setFillColorRGB(0.96, 0.94, 0.90)
    c.rect(tx(0), ty(0), rw, rh, fill=1, stroke=0)

    # Grid
    c.setStrokeColorRGB(0.88, 0.86, 0.82)
    c.setLineWidth(0.3)
    for i in range(1, int(width) + 1):
        c.line(tx(i), ty(0), tx(i), ty(height))
    for i in range(1, int(height) + 1):
        c.line(tx(0), ty(i), tx(width), ty(i))

    # Walls
    c.setStrokeColorRGB(*accent)
    c.setLineWidth(4)
    c.rect(tx(0), ty(0), rw, rh, fill=0, stroke=1)

    # Door (bottom-left)
    door = 0.9 * S
    c.setStrokeColorRGB(0.42, 0.32, 0.22)
    c.setLineWidth(1.8)
    c.line(tx(0), ty(0), tx(0), ty(0) + door)
    c.arc(tx(0), ty(0), tx(0) + door, ty(0) + door, 0, 90)

    # Window (top centre) — Fix: renamed sx2 → win_x to avoid shadowing outer scale var
    win_half_w = 1.2 * S / 2
    wy = ty(height)
    c.setStrokeColorRGB(0.5, 0.7, 0.92)
    c.setLineWidth(3)
    c.line(tx(width/2) - win_half_w, wy, tx(width/2) + win_half_w, wy)
    c.setLineWidth(1)
    for sub in [-0.3, 0, 0.3]:
        win_x = tx(width/2 + sub)
        c.line(win_x, wy - 5, win_x, wy + 5)

    # Furniture
    layout = LAYOUTS.get(room_type, LAYOUTS["living_room"])
    c.setFont("Helvetica", 6)
    for item in layout:
        ix = tx(item["x"]); iy = ty(item["y"])
        iw = item["w"] * S; ih = item["h"] * S
        r, g, b = item["c"]
        alpha_val = item.get("alpha", 0.75)
        c.setFillColorRGB(r, g, b, alpha_val)
        c.setStrokeColorRGB(r * 0.6, g * 0.6, b * 0.6)
        c.setLineWidth(0.8)
        c.roundRect(ix, iy, iw, ih, 3, fill=1, stroke=1)
        c.setFillColorRGB(1, 1, 1)
        c.drawCentredString(ix + iw / 2, iy + ih / 2 - 3, item["name"])

    # Dimension arrows
    c.setStrokeColorRGB(0.35, 0.35, 0.35)
    c.setFillColorRGB(0.2, 0.2, 0.2)
    c.setFont("Helvetica-Bold", 9)
    c.setLineWidth(0.8)
    ay = ty(0) - 26
    c.line(tx(0), ay, tx(width), ay)
    c.line(tx(0), ay - 4, tx(0), ay + 4)
    c.line(tx(width), ay - 4, tx(width), ay + 4)
    c.drawCentredString(tx(width / 2), ay - 12, f"{width} m")
    ax = tx(0) - 26
    c.line(ax, ty(0), ax, ty(height))
    c.line(ax - 4, ty(0), ax + 4, ty(0))
    c.line(ax - 4, ty(height), ax + 4, ty(height))
    c.saveState()
    c.translate(ax - 12, ty(height / 2))
    c.rotate(90)
    c.drawCentredString(0, 0, f"{height} m")
    c.restoreState()

    c.setFont("Helvetica", 8)
    c.setFillColorRGB(0.45, 0.45, 0.45)
    c.drawString(ML, MB - 22,
                 f"Scale: 1 grid = 1 m   |   Total Area: {round(width * height, 1)} m²   |   "
                 f"AI-generated blueprint for planning purposes only")

    # ── Legend ──────────────────────────────────────────────────────────────
    LX = tx(width) + 20
    LY = ty(height)
    c.setFillColorRGB(*accent)
    c.rect(LX, LY - 18, 115, 18, fill=1, stroke=0)
    c.setFillColorRGB(1, 1, 1)
    c.setFont("Helvetica-Bold", 8)
    c.drawString(LX + 5, LY - 12, "FURNITURE LEGEND")
    y_pos = LY - 34
    seen = set()
    c.setFont("Helvetica", 7.5)
    for item in layout:
        nm = item["name"]
        if nm in seen: continue
        seen.add(nm)
        r, g, b = item["c"]
        c.setFillColorRGB(r, g, b)
        c.rect(LX + 5, y_pos, 11, 9, fill=1, stroke=0)
        c.setFillColorRGB(0.1, 0.1, 0.1)
        c.drawString(LX + 20, y_pos + 1, nm)
        y_pos -= 14

    # ── Footer ──────────────────────────────────────────────────────────────
    c.setFillColorRGB(*accent)
    c.rect(0, 0, PW, 26, fill=1, stroke=0)
    c.setFillColorRGB(1, 1, 1)
    c.setFont("Helvetica", 8)
    c.drawString(20, 9, "Generated by Customify — AI Interior Designer  |  © 2026 Parul University Project")
    c.drawRightString(PW - 20, 9, "This blueprint is AI-generated for planning purposes only")

    c.save()
    return out_path
