import math, random, json, sys
cfg = json.load(open(sys.argv[1]))
import cairocffi as cairo

W = H = 1200
NAVY = (0.043, 0.082, 0.188)
NAVY2 = (0.075, 0.122, 0.267)
CYAN = (0.149, 0.851, 0.949)
BLUE = (0.239, 0.471, 0.976)
PURPLE = (0.561, 0.361, 0.965)
WHITE = (1, 1, 1)
MUTED = (0.70, 0.76, 0.88)

s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
c = cairo.Context(s)

# background
g = cairo.LinearGradient(0, 0, W, H)
g.add_color_stop_rgb(0, *NAVY)
g.add_color_stop_rgb(1, *NAVY2)
c.set_source(g); c.paint()
# soft glow
rg = cairo.RadialGradient(1050, 120, 0, 1050, 120, 520)
rg.add_color_stop_rgba(0, *PURPLE, 0.28); rg.add_color_stop_rgba(1, *PURPLE, 0)
c.set_source(rg); c.paint()
rg = cairo.RadialGradient(120, 1100, 0, 120, 1100, 520)
rg.add_color_stop_rgba(0, *CYAN, 0.16); rg.add_color_stop_rgba(1, *CYAN, 0)
c.set_source(rg); c.paint()

def font(weight="Bold", size=40):
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL,
                       cairo.FONT_WEIGHT_BOLD if weight == "Bold" else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)

def text(x, y, t, rgb, weight="Bold", size=40):
    font(weight, size); c.set_source_rgb(*rgb); c.move_to(x, y); c.show_text(t)

def rrect(x, y, w, h, r):
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    c.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    c.close_path()

M = 90
text(M, 150, cfg.get("kicker", "SRE PRACTICE"), CYAN, "Bold", 30)
text(M, 245, cfg["title1"], WHITE, "Bold", 82)
text(M, 345, cfg["title2"], WHITE, "Bold", 82)

# accent bar
lg = cairo.LinearGradient(M, 0, M + 260, 0)
lg.add_color_stop_rgb(0, *CYAN); lg.add_color_stop_rgb(0.5, *BLUE); lg.add_color_stop_rgb(1, *PURPLE)
c.set_source(lg); rrect(M, 385, 260, 8, 4); c.fill()

items = [(str(i+1), t) for i, t in enumerate(cfg["items"][:4])]
y0 = 450
STEP = 125 if len(items) <= 3 else 112
BH = 100 if len(items) <= 3 else 92
for i, (n, label) in enumerate(items):
    y = y0 + i * STEP
    c.set_source_rgba(1, 1, 1, 0.06); rrect(M, y, W - 2 * M, BH, 22); c.fill()
    c.set_source_rgba(*CYAN, 0.35); c.set_line_width(2); rrect(M, y, W - 2 * M, BH, 22); c.stroke()
    cg = cairo.LinearGradient(M + 30, y + 20, M + 90, y + 80)
    cg.add_color_stop_rgb(0, *BLUE); cg.add_color_stop_rgb(1, *PURPLE)
    c.set_source(cg); c.arc(M + 60, y + BH / 2, 30, 0, 2 * math.pi); c.fill()
    font("Bold", 34); ext = c.text_extents(n)
    c.set_source_rgb(*WHITE); c.move_to(M + 60 - ext[4] / 2, y + BH / 2 + 12); c.show_text(n)
    text(M + 115, y + BH / 2 + 13, label, WHITE, "Bold", 40)

ty = 905
if len(items) <= 3 and cfg.get("timeline", True):
    # backoff timeline
    ty = 905
    c.set_source_rgba(*MUTED, 0.5); c.set_line_width(3)
    c.move_to(M, ty); c.line_to(W - M, ty); c.stroke()
    random.seed(7)
    x = M + 20
    gaps = [70, 140, 280, 520]
    pts = [x]
    for gp in gaps:
        x += gp * random.uniform(0.85, 1.12)
        pts.append(x)
    for i, px in enumerate(pts):
        col = [CYAN, CYAN, BLUE, BLUE, PURPLE][i]
        c.set_source_rgb(*col); c.arc(px, ty, 15, 0, 2 * math.pi); c.fill()
text(M, (ty + 62) if len(items) <= 3 else 985, cfg["caption"], MUTED, "Regular", 30)

# footer
c.set_source_rgba(1, 1, 1, 0.12); c.rectangle(M, 1045, W - 2 * M, 2); c.fill()
text(M, 1105, "SUS Innolabs", WHITE, "Bold", 34)
font("Regular", 26); t = "Sustainable Utility Software"; ext = c.text_extents(t)
c.set_source_rgb(*MUTED); c.move_to(W - M - ext[4], 1103); c.show_text(t)

s.write_to_png(cfg["out"])
print("ok")
