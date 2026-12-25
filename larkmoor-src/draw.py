# Drawings for Larkmoor's website and brochures, all made here: floor plans, front views and
# site maps, as SVG text. Nothing is traced or copied from any real builder.
from bible import PLANS, COMMUNITIES, lots

INK = "#22302c"

# ------------------------------------------------------------------ floor plans
def R(name, kind="room"):
    return ("room", name, kind)

def Hs(*parts):   # side by side, left to right: (weight, node)
    return ("h", parts)

def Vs(*parts):   # stacked, back of the house first: (weight, node)
    return ("v", parts)

def _lay(node, x, y, w, h, out):
    if node[0] == "room":
        out.append((node[1], node[2], x, y, w, h))
        return
    total = sum(p[0] for p in node[1])
    at = x if node[0] == "h" else y
    for weight, child in node[1]:
        share = weight / total
        if node[0] == "h":
            _lay(child, at, y, w * share, h, out); at += w * share
        else:
            _lay(child, x, at, w, h * share, out); at += h * share

def _flip(node):
    if node[0] == "room":
        return node
    parts = tuple((wt, _flip(ch)) for wt, ch in node[1])
    return (node[0], tuple(reversed(parts)) if node[0] == "h" else parts)

def two_story(p, mirror=False):
    g = p["garage"]; gw = 0.56 if g == 2 else 0.64
    big = p["sqft"] >= 2400
    front_room = "Office" if p["sqft"] >= 2200 else "Flex Room"
    back = Hs((0.56, R("Great Room")), (0.44, Vs((0.58, R("Kitchen")), (0.42, R("Dining")))))
    if p["beds"] >= 5 and not p.get("main_primary"):
        back = Hs((0.46, R("Great Room")), (0.32, Vs((0.58, R("Kitchen")), (0.42, R("Dining")))), (0.22, Vs((0.62, R("Guest Suite")), (0.38, R("Bath 3", "bath")))))
    if p["name"] == "The Linden":
        back = Hs((0.34, Vs((0.62, R("Primary Suite")), (0.38, R("Primary Bath", "bath")))), (0.36, R("Great Room")), (0.30, Vs((0.58, R("Kitchen")), (0.42, R("Dining")))))
    main = Vs((0.40, back),
              (0.16, Hs((0.24, R("Pantry", "closet")), (0.20, R("Powder", "bath")), (0.30, R("Stairs", "stairs")), (0.26, R("Mudroom")))),
              (0.44, Hs((gw, R(f"{g}-Car Garage", "garage")), (1 - gw, Vs((0.62, R(front_room)), (0.38, R("Entry", "entry")))))))
    beds_up = p["beds"] - 1 - (1 if p["beds"] >= 5 else 0)
    if p["name"] == "The Linden":
        beds_up = 3
    row = [R(f"Bedroom {i + 2}") for i in range(beds_up)]
    if len(row) < 3 or big:
        row.append(R("Loft"))
    top = Hs((0.58, R("Primary Suite")), (0.42, Vs((0.55, R("Primary Bath", "bath")), (0.45, R("Walk-in Closet", "closet")))))
    if p["name"] == "The Linden":
        top = Hs((0.5, R("Loft")), (0.25, R("Bath 2", "bath")), (0.25, R("Bath 3", "bath")))
    upper = Vs((0.40, top),
               (0.18, Hs((0.28, R("Laundry")), (0.32, R("Stairs", "stairs")), (0.40, R("Bath 2", "bath") if p["name"] != "The Linden" else R("Open to Below", "open")))),
               (0.42, Hs(*[(1, r) for r in row])))
    return [("Main floor", main, 1.0), ("Upper floor", upper, 0.94)] if not mirror else [("Main floor", _flip(main), 1.0), ("Upper floor", _flip(upper), 0.94)]

def rambler(p, mirror=False):
    g = p["garage"]; gw = 0.36 if g == 2 else 0.44
    if p["sqft"] >= 2000:
        front = Hs((0.24, Vs((0.5, R("Bedroom 2")), (0.5, R("Bedroom 3")))), (0.13, Vs((0.5, R("Bath 2", "bath")), (0.5, R("Powder", "bath")))),
                   (0.19, Vs((0.58, R("Study" if p["name"] != "The Willow" else "Formal Dining")), (0.42, R("Entry", "entry")))), (gw, R(f"{g}-Car Garage", "garage")))
    else:
        front = Hs((0.34, Vs((0.5, R("Bedroom 2")), (0.5, R("Bedroom 3")))), (0.30, Vs((0.42, R("Bath 2", "bath")), (0.58, R("Entry", "entry")))), (gw, R(f"{g}-Car Garage", "garage")))
    main = Vs((0.38, Hs((0.34, R("Primary Suite")), (0.40, R("Great Room")), (0.26, R("Dining")))),
              (0.20, Hs((0.18, R("Primary Bath", "bath")), (0.12, R("Closet", "closet")), (0.34, R("Kitchen")), (0.14, R("Stairs", "stairs")), (0.22, R("Laundry / Mud")))),
              (0.42, front))
    return [("Main floor", _flip(main) if mirror else main, 1.0)]

def townhome(p, mirror=False):
    g = p["garage"]; gw = 0.55 if g == 1 else 0.82
    if p["stories"] == 3:
        ground = Vs((0.42, Hs((0.6, R("Bedroom 4")), (0.4, R("Bath 3", "bath")))), (0.12, Hs((0.5, R("Stairs", "stairs")), (0.5, R("Entry", "entry")))), (0.46, R("2-Car Garage", "garage")))
        mid = Vs((0.36, R("Great Room")), (0.14, Hs((0.5, R("Stairs", "stairs")), (0.5, R("Powder", "bath")))), (0.30, R("Kitchen")), (0.20, R("Dining")))
        top = Vs((0.34, R("Primary Suite")), (0.16, Hs((0.5, R("Primary Bath", "bath")), (0.5, R("Closet", "closet")))), (0.14, Hs((0.34, R("Laundry")), (0.33, R("Stairs", "stairs")), (0.33, R("Bath 2", "bath")))), (0.36, Hs((0.5, R("Bedroom 2")), (0.5, R("Bedroom 3")))))
        return [("Ground floor", ground, 1.0), ("Second floor", mid, 1.0), ("Third floor", top, 1.0)]
    main = Vs((0.30, R("Great Room")), (0.26, R("Kitchen / Dining")), (0.10, Hs((0.5, R("Powder", "bath")), (0.5, R("Stairs", "stairs")))),
              (0.34, Hs((gw, R(f"{g}-Car Garage", "garage")), (1 - gw, R("Entry", "entry")))))
    if p["beds"] == 2:
        upper = Vs((0.36, R("Primary Suite")), (0.16, Hs((0.5, R("Primary Bath", "bath")), (0.5, R("Closet", "closet")))), (0.14, Hs((0.4, R("Laundry")), (0.6, R("Stairs", "stairs")))), (0.34, Hs((0.62, R("Bedroom 2")), (0.38, R("Bath 2", "bath")))))
    else:
        upper = Vs((0.34, R("Primary Suite")), (0.16, Hs((0.5, R("Primary Bath", "bath")), (0.5, R("Closet", "closet")))), (0.14, Hs((0.34, R("Laundry")), (0.33, R("Stairs", "stairs")), (0.33, R("Bath 2", "bath")))), (0.36, Hs((0.5, R("Bedroom 2")), (0.5, R("Bedroom 3")))))
    return [("Main floor", main, 1.0), ("Upper floor", upper, 1.0)]

def basement(p):
    return Vs((0.58, Hs((0.6, R("Future Family Room", "future")), (0.4, R("Future Bedroom", "future")))),
              (0.42, Hs((0.3, R("Mechanical")), (0.25, R("Bath Rough-in", "future")), (0.45, R("Future Bedroom", "future")))))

def floors(pk):
    p = PLANS[pk]; mirror = pk in ("birch", "elm", "fir", "oak")
    if p["series"] == "Row":
        fl = townhome(p, mirror)
    elif p["stories"] == 1:
        fl = rambler(p, mirror)
    else:
        fl = two_story(p, mirror)
    if p["basement"]:
        fl.append(("Basement, unfinished", basement(p), 0.86 if p["stories"] == 1 else 0.6))
    return fl

FILL = {"room": "#ffffff", "garage": "#eceae4", "bath": "#e6efee", "closet": "#f3f1ec", "stairs": "#f3f1ec", "entry": "#fbf7ee", "future": "#fafafa", "open": "#fafafa"}

def floor_svg(pk, index):
    p = PLANS[pk]; name, tree, depth_share = floors(pk)[index]
    S = 11.0; w = p["w"]; d = p["d"] * depth_share
    pad = 26; W = w * S + pad * 2; Hh = d * S + pad * 2 + 42
    rooms = []; _lay(tree, 0, 0, w, d, rooms)
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} {Hh:.0f}" role="img" aria-label="{p["name"]}, {name.lower()} plan" font-family="Helvetica, Arial, sans-serif">']
    o.append(f'<rect width="{W:.0f}" height="{Hh:.0f}" fill="#fdfcf9"/>')
    o.append('<defs><pattern id="hatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="8" stroke="#d9d5cb" stroke-width="2"/></pattern></defs>')
    for nm, kind, x, y, rw, rh in rooms:
        X, Y, RW, RH = pad + x * S, pad + y * S, rw * S, rh * S
        dash = ' stroke-dasharray="6 5"' if kind in ("future", "open") else ""
        o.append(f'<rect x="{X:.1f}" y="{Y:.1f}" width="{RW:.1f}" height="{RH:.1f}" fill="{FILL.get(kind, "#fff")}" stroke="{INK}" stroke-width="{1.2 if dash else 2.2}"{dash}/>')
        if kind == "garage":
            o.append(f'<rect x="{X:.1f}" y="{Y:.1f}" width="{RW:.1f}" height="{RH:.1f}" fill="url(#hatch)" opacity=".55"/>')
        if kind == "stairs":
            n = max(4, int(RW // 9))
            for i in range(1, n):
                o.append(f'<line x1="{X + RW * i / n:.1f}" y1="{Y + 3:.1f}" x2="{X + RW * i / n:.1f}" y2="{Y + RH - 3:.1f}" stroke="{INK}" stroke-width=".8"/>')
        size = 13 if RW > 120 and RH > 60 else 11 if RW > 70 else 9
        words = nm.split(" / ") if RW < 110 and " / " in nm else [nm]
        if RW < 74 and " " in nm and len(nm) > 9:
            words = nm.split(" ")
        cy = Y + RH / 2 - (len(words) - 1) * size * 0.6 - (6 if RW > 90 and RH > 56 and kind not in ("stairs",) else 0)
        if kind == "stairs":
            o.append(f'<rect x="{X + RW / 2 - 22:.1f}" y="{cy - 8:.1f}" width="44" height="17" fill="#f3f1ec"/>')
        for i, wd in enumerate(words):
            o.append(f'<text x="{X + RW / 2:.1f}" y="{cy + i * size * 1.15 + 4:.1f}" text-anchor="middle" font-size="{size}" font-weight="600" fill="{INK}">{wd}</text>')
        if RW > 90 and RH > 56 and kind not in ("stairs", "entry", "closet", "open"):
            o.append(f'<text x="{X + RW / 2:.1f}" y="{cy + len(words) * size * 1.15 + 6:.1f}" text-anchor="middle" font-size="10.5" fill="#5d6b66">{round(rw)}\' x {round(rh)}\'</text>')
    o.append(f'<rect x="{pad}" y="{pad}" width="{w * S:.1f}" height="{d * S:.1f}" fill="none" stroke="{INK}" stroke-width="4.5"/>')
    o.append(f'<text x="{pad}" y="{Hh - 26:.0f}" font-size="12" font-weight="700" fill="{INK}">{p["name"]} · {name}</text>')
    o.append(f'<text x="{pad}" y="{Hh - 11:.0f}" font-size="10" fill="#5d6b66">Front of home at the bottom. Sizes are approximate.</text>')
    o.append("</svg>")
    return "\n".join(o)

# ------------------------------------------------------------------ front views
STYLES = [
    dict(name="Farmhouse", wall="#f4f1ea", trim="#ffffff", roof="#3a3f44", door="#2f4a43", accent="#3a3f44", stone="#c9c2b4", batten=True),
    dict(name="Craftsman", wall="#8a9a8b", trim="#f3efe4", roof="#4b4038", door="#7a3b24", accent="#5b6b5c", stone="#a59b8a", batten=False),
    dict(name="Prairie", wall="#b9a58c", trim="#f1e9da", roof="#40372f", door="#243b53", accent="#8b775f", stone="#8d8474", batten=False),
]

def _window(o, x, y, w, h, st, grid=2):
    o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="#bcd3dc" stroke="{st["trim"]}" stroke-width="4"/>')
    o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="none" stroke="#2b2f33" stroke-width="1"/>')
    for i in range(1, grid):
        o.append(f'<line x1="{x + w * i / grid:.1f}" y1="{y:.1f}" x2="{x + w * i / grid:.1f}" y2="{y + h:.1f}" stroke="#2b2f33" stroke-width="1"/>')
    o.append(f'<line x1="{x:.1f}" y1="{y + h * .45:.1f}" x2="{x + w:.1f}" y2="{y + h * .45:.1f}" stroke="#2b2f33" stroke-width="1"/>')

def _siding(o, x, y, w, h, st):
    o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{st["wall"]}"/>')
    if st["batten"]:
        n = int(w // 14)
        for i in range(1, n):
            o.append(f'<line x1="{x + w * i / n:.1f}" y1="{y:.1f}" x2="{x + w * i / n:.1f}" y2="{y + h:.1f}" stroke="#00000014" stroke-width="1.5"/>')
    else:
        n = int(h // 9)
        for i in range(1, n):
            o.append(f'<line x1="{x:.1f}" y1="{y + h * i / n:.1f}" x2="{x + w:.1f}" y2="{y + h * i / n:.1f}" stroke="#0000001a" stroke-width="1"/>')

def _gable(o, x, w, y, rise, st, over=10):
    o.append(f'<polygon points="{x - over:.1f},{y:.1f} {x + w / 2:.1f},{y - rise:.1f} {x + w + over:.1f},{y:.1f}" fill="{st["roof"]}"/>')
    o.append(f'<polygon points="{x + 6:.1f},{y:.1f} {x + w / 2:.1f},{y - rise + 12:.1f} {x + w - 6:.1f},{y:.1f}" fill="{st["wall"]}"/>')

def _garage_door(o, x, y, w, h, st):
    o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{st["trim"]}" stroke="#2b2f33" stroke-width="1"/>')
    for i in range(1, 4):
        o.append(f'<line x1="{x:.1f}" y1="{y + h * i / 4:.1f}" x2="{x + w:.1f}" y2="{y + h * i / 4:.1f}" stroke="#00000022" stroke-width="1.2"/>')
    n = max(2, int(w // 26))
    for i in range(n):
        o.append(f'<rect x="{x + 5 + i * (w - 6) / n:.1f}" y="{y + 5:.1f}" width="{(w - 6) / n - 6:.1f}" height="{h / 4 - 9:.1f}" fill="#bcd3dc" stroke="#2b2f33" stroke-width=".7"/>')

def _scene(W, Hh, ground):
    return [f'<rect width="{W}" height="{Hh}" fill="#dfeaf0"/>',
            f'<rect width="{W}" height="{ground}" fill="url(#sky)"/>',
            f'<polygon points="0,{ground - 40} {W * .18:.0f},{ground - 96} {W * .34:.0f},{ground - 58} {W * .52:.0f},{ground - 112} {W * .72:.0f},{ground - 66} {W * .88:.0f},{ground - 100} {W},{ground - 52} {W},{ground} 0,{ground}" fill="#c3cfd6"/>',
            f'<rect y="{ground}" width="{W}" height="{Hh - ground}" fill="#9db38c"/>']

def _shrubs(o, xs, ground):
    for x in xs:
        o.append(f'<ellipse cx="{x:.1f}" cy="{ground - 6:.1f}" rx="17" ry="11" fill="#5f7f57"/><ellipse cx="{x + 13:.1f}" cy="{ground - 4:.1f}" rx="12" ry="8" fill="#6f8f63"/>')

def elevation_svg(pk, style=None):
    p = PLANS[pk]
    st = STYLES[(list(PLANS).index(pk) if style is None else style) % 3]
    S = 7.2; W, Hh = 640, 400; ground = 318
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {Hh}" role="img" aria-label="{p["name"]}, {st["name"]} front view" font-family="Helvetica, Arial, sans-serif">',
         '<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#bcd6e6"/><stop offset="1" stop-color="#eef4f3"/></linearGradient></defs>']
    o += _scene(W, Hh, ground)
    if p["series"] == "Row":
        units = 5; uw = p["w"] * S * 0.86; total = units * uw; x0 = (W - total) / 2
        fl = 62; hgt = fl * p["stories"] + 8
        for i in range(units):
            stx = STYLES[(i + list(PLANS).index(pk)) % 3]; x = x0 + i * uw
            _siding(o, x, ground - hgt, uw, hgt, stx)
            _gable(o, x + uw * .12, uw * .76, ground - hgt, 40, stx, over=8) if i % 2 == 0 else o.append(f'<rect x="{x - 3:.1f}" y="{ground - hgt - 12:.1f}" width="{uw + 6:.1f}" height="14" fill="{stx["roof"]}"/>')
            gw = uw * (.42 if p["garage"] == 1 else .62)
            _garage_door(o, x + 8, ground - 50, gw, 50, stx)
            o.append(f'<rect x="{x + gw + 16:.1f}" y="{ground - 56:.1f}" width="{min(26, uw - gw - 24):.1f}" height="56" fill="{stx["door"]}" stroke="{stx["trim"]}" stroke-width="3"/>')
            for s in range(1, p["stories"]):
                _window(o, x + uw * .16, ground - fl * s - 46, uw * .26, 36, stx)
                _window(o, x + uw * .58, ground - fl * s - 46, uw * .26, 36, stx)
            o.append(f'<line x1="{x:.1f}" y1="{ground - hgt:.1f}" x2="{x:.1f}" y2="{ground}" stroke="#00000030" stroke-width="1.5"/>')
        o.append(f'<rect x="{x0 - 6:.1f}" y="{ground}" width="{total + 12:.1f}" height="16" fill="#cfcabf"/>')
        _shrubs(o, [x0 - 30, x0 + total + 22], ground)
    else:
        bw = p["w"] * S; x0 = (W - bw) / 2
        gbay = 78 if p["garage"] == 3 else 0
        gw = (126 + gbay) if p["stories"] == 2 else (120 + gbay)
        left_garage = pk not in ("birch", "elm", "fir")
        gx = x0 if left_garage else x0 + bw - gw
        hx = x0 + gw if left_garage else x0
        hw = bw - gw
        if p["stories"] == 2:
            h2 = 150
            _siding(o, hx, ground - h2, hw, h2, st)
            o.append(f'<polygon points="{hx - 12:.1f},{ground - h2:.1f} {hx + hw / 2:.1f},{ground - h2 - 66:.1f} {hx + hw + 12:.1f},{ground - h2:.1f}" fill="{st["roof"]}"/>')
            _gable(o, hx + hw * .16, hw * .68, ground - h2 + 2, 50, st)
            _siding(o, gx, ground - 104, gw, 104, st)
            o.append(f'<polygon points="{gx - 10:.1f},{ground - 104:.1f} {gx + gw / 2:.1f},{ground - 150:.1f} {gx + gw + 10:.1f},{ground - 104:.1f}" fill="{st["roof"]}"/>')
            _window(o, gx + gw / 2 - 20, ground - 96, 40, 28, st)
            _window(o, hx + hw * .18, ground - h2 + 22, hw * .24, 42, st)
            _window(o, hx + hw * .58, ground - h2 + 22, hw * .24, 42, st)
            _window(o, hx + hw * .58, ground - 62, hw * .26, 46, st, grid=3)
            door_x = hx + hw * .2
        else:
            h1 = 92
            _siding(o, x0, ground - h1, bw, h1, st)
            o.append(f'<polygon points="{x0 - 14:.1f},{ground - h1:.1f} {x0 + bw * .2:.1f},{ground - h1 - 70:.1f} {x0 + bw * .8:.1f},{ground - h1 - 70:.1f} {x0 + bw + 14:.1f},{ground - h1:.1f}" fill="{st["roof"]}"/>')
            _gable(o, gx + 6, gw - 12, ground - h1 + 2, 48, st)
            _gable(o, hx + hw * .5, hw * .34, ground - h1 + 2, 40, st)
            _window(o, hx + hw * .56, ground - 66, hw * .22, 44, st, grid=3)
            _window(o, hx + hw * .08, ground - 66, hw * .16, 44, st)
            door_x = hx + hw * .32
        o.append(f'<rect x="{x0:.1f}" y="{ground - 18:.1f}" width="{bw:.1f}" height="18" fill="{st["stone"]}"/>')
        dw = 86
        doors = [(gx + 14, dw)] + ([(gx + 14 + dw + 12, gw - dw - 40)] if p["garage"] == 3 else [])
        if p["garage"] == 2:
            doors = [(gx + 14, gw - 28)]
        for dx, dwid in doors:
            _garage_door(o, dx, ground - 58, dwid, 58, st)
        # porch and front door
        pw = max(70, hw * .34)
        o.append(f'<rect x="{door_x - 16:.1f}" y="{ground - 84:.1f}" width="{pw:.1f}" height="10" fill="{st["roof"]}"/>')
        for px in (door_x - 12, door_x + pw - 24):
            o.append(f'<rect x="{px:.1f}" y="{ground - 74:.1f}" width="8" height="74" fill="{st["trim"]}" stroke="#00000022"/>')
        o.append(f'<rect x="{door_x + pw / 2 - 28:.1f}" y="{ground - 62:.1f}" width="30" height="62" fill="{st["door"]}" stroke="{st["trim"]}" stroke-width="3"/>')
        o.append(f'<rect x="{door_x - 16:.1f}" y="{ground - 4:.1f}" width="{pw:.1f}" height="6" fill="#cfcabf"/>')
        o.append(f'<polygon points="{gx + 10:.1f},{ground} {gx + gw - 10:.1f},{ground} {gx + gw + 26:.1f},{Hh} {gx - 26:.1f},{Hh}" fill="#d5d1c8"/>')
        _shrubs(o, [hx + hw * .62, hx + hw * .86, (gx - 28 if left_garage else gx + gw + 14)], ground)
    o.append(f'<text x="14" y="{Hh - 12}" font-size="12" fill="#22302cbb">{p["name"]} · {st["name"]} front · artist\'s drawing</text>')
    o.append("</svg>")
    return "\n".join(o)

# ------------------------------------------------------------------ site maps
STATUS_FILL = {"sold": "#d9d6ce", "open": "#ffffff", "ready": "#2f6f5e", "building": "#8fbfae", "under_contract": "#e0a04a", "model": "#22302c", "future": "#f1efe9"}
STATUS_WORD = {"sold": "Sold", "open": "Available homesite", "ready": "Quick move-in, ready now", "building": "Quick move-in, being built", "under_contract": "Under contract", "model": "Model home", "future": "Future release"}

def sitemap_svg(ck, overrides=None):
    c = COMMUNITIES[ck]; d0 = lots(ck); d0.update(overrides or {}); ls = list(d0.items())
    W = 1000; o = []
    town = ck == "alder-row"
    if town:
        per_row = 4; bw, bh = 206, 70; rows = []
        blds = {}
        for label, s in ls:
            b, u = label.split("-"); blds.setdefault(int(b), []).append((u, s))
        keys = sorted(blds); nrows = (len(keys) + per_row - 1) // per_row
        Hh = 150 + nrows * (bh + 74)
        for i, b in enumerate(keys):
            r, col = divmod(i, per_row); x = 60 + col * (bw + 24); y = 90 + r * (bh + 74)
            units = blds[b]; uw = bw / 6
            for j, (u, s) in enumerate(units):
                tcol = "#fff" if s in ("ready", "model") else INK
                o.append(f'<rect x="{x + j * uw:.1f}" y="{y}" width="{uw:.1f}" height="{bh}" fill="{STATUS_FILL[s]}" stroke="{INK}" stroke-width="1.2"{" stroke-dasharray=\"4 3\"" if s == "future" else ""}/>')
                o.append(f'<text x="{x + j * uw + uw / 2:.1f}" y="{y + bh / 2 + 4}" text-anchor="middle" font-size="12" fill="{tcol}">{u}</text>')
            o.append(f'<text x="{x}" y="{y - 8}" font-size="13" font-weight="700" fill="{INK}">Building {b}</text>')
            if col == 0:
                o.append(f'<rect x="40" y="{y + bh + 14}" width="{W - 80}" height="22" fill="#e7e3da"/><text x="{W / 2}" y="{y + bh + 30}" text-anchor="middle" font-size="12" fill="#5d6b66">{c["streets"][r % len(c["streets"])]}</text>')
    else:
        per_row = 16 if len(ls) > 60 else 15; lw = (W - 120) / per_row; lh = 58
        pairs = [ls[i:i + per_row] for i in range(0, len(ls), per_row)]
        Hh = 110 + ((len(pairs) + 1) // 2) * (lh * 2 + 46) + 80
        y = 80
        for i in range(0, len(pairs), 2):
            street = c["streets"][(i // 2) % len(c["streets"])]
            for k, row in enumerate(pairs[i:i + 2]):
                yy = y + (0 if k == 0 else lh + 30)
                for j, (label, s) in enumerate(row):
                    x = 60 + j * lw; tcol = "#fff" if s in ("ready", "model") else INK
                    o.append(f'<rect x="{x:.1f}" y="{yy}" width="{lw:.1f}" height="{lh}" fill="{STATUS_FILL[s]}" stroke="{INK}" stroke-width="1.2"{" stroke-dasharray=\"4 3\"" if s == "future" else ""}/>')
                    o.append(f'<text x="{x + lw / 2:.1f}" y="{yy + lh / 2 + 4}" text-anchor="middle" font-size="12" fill="{tcol}">{label}</text>')
            o.append(f'<rect x="40" y="{y + lh + 4}" width="{W - 80}" height="22" fill="#e7e3da"/><text x="{W / 2}" y="{y + lh + 20}" text-anchor="middle" font-size="12" fill="#5d6b66">{street}</text>')
            y += lh * 2 + 46
        o.append(f'<rect x="60" y="{y}" width="{W - 120}" height="30" rx="6" fill="#cfe0c4"/><text x="{W / 2}" y="{y + 20}" text-anchor="middle" font-size="12" fill="#3d5a3a">Park, trail and open space</text>')
    head = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {Hh}" role="img" aria-label="Site map of {c["name"]}" font-family="Helvetica, Arial, sans-serif">',
            f'<rect width="{W}" height="{Hh}" fill="#fdfcf9"/>',
            f'<text x="40" y="34" font-size="18" font-weight="700" fill="{INK}">{c["name"]} site map</text>',
            f'<text x="40" y="54" font-size="12" fill="#5d6b66">Not to scale. Availability changes daily. Updated December 2026.</text>']
    x = 40
    for s in ["open", "ready", "building", "under_contract", "model", "sold", "future"]:
        if s not in dict(ls).values():
            continue
        head.append(f'<rect x="{x}" y="{Hh - 30}" width="14" height="14" fill="{STATUS_FILL[s]}" stroke="{INK}"/><text x="{x + 19}" y="{Hh - 18}" font-size="11.5" fill="{INK}">{STATUS_WORD[s]}</text>')
        x += 34 + len(STATUS_WORD[s]) * 6.3
    return "\n".join(head + o + ["</svg>"])

def logo_svg(light=False):
    c = "#ffffff" if light else "#1f3a34"
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 250 44" role="img" aria-label="Larkmoor Homes">'
            f'<path d="M4 30 L22 10 L40 30" fill="none" stroke="#b8643a" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M14 30 V22 H30 V30" fill="none" stroke="{c}" stroke-width="3" stroke-linejoin="round"/>'
            f'<text x="50" y="27" font-family="Georgia, \'Times New Roman\', serif" font-size="23" fill="{c}" letter-spacing=".5">Larkmoor</text>'
            f'<text x="51" y="40" font-family="Helvetica, Arial, sans-serif" font-size="9" fill="{c}" letter-spacing="4.2">HOMES</text></svg>')

if __name__ == "__main__":
    import os
    os.makedirs("/tmp/t56/draw", exist_ok=True)
    for pk in PLANS:
        open(f"/tmp/t56/draw/elev-{pk}.svg", "w").write(elevation_svg(pk))
        for i, f in enumerate(floors(pk)):
            open(f"/tmp/t56/draw/floor-{pk}-{i}.svg", "w").write(floor_svg(pk, i))
    for ck in COMMUNITIES:
        open(f"/tmp/t56/draw/map-{ck}.svg", "w").write(sitemap_svg(ck))
    print("drawn")
