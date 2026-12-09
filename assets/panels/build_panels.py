# Kiosk side panels: big team flower shapes running off the edges, like Ethan's banner and the
# Week 13 setup screenshot (Figma 1377:9355). 1 unit = 1 mm. Shapes are the team's own vectors.
# Run: python3 build_panels.py  -> panel-left.svg, panel-right.svg
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
SH = os.path.join(HERE, "..", "shapes")
W, H, BG = 600, 1900, "#F4F1EC"
# positions below were drawn for a 450 mm panel; x and size scale to the current width
SX = W / 450

def shape(name, cx, cy, d, rot=0):
    src = open(os.path.join(SH, name + ".svg")).read()
    vb = re.search(r'viewBox="([^"]+)"', src).group(1)
    inner = re.sub(r"^.*?<svg[^>]*>|</svg>\s*$", "", src, flags=re.S)
    cx, d = cx * SX, round(d * (1 + (SX - 1) * 0.6))
    x, y = cx - d / 2, cy - d / 2
    return (f'<g transform="rotate({rot} {cx} {cy})"><svg x="{x:.1f}" y="{y:.1f}" width="{d}" height="{d}" '
            f'viewBox="{vb}" overflow="visible">{inner}</svg></g>')

# (shape, centre x, centre y, diameter, rotation)
LEFT = [
    ("stage-01-discover",         110,  -20, 420, 0),
    ("pattern/blob-lavender",     400,  390, 400, -12),
    ("var-solara-bloom",           40,  720, 430, 0),
    ("pattern/blob-black",        430, 1030, 380, 20),
    ("var-helix-quatrefoil",       90, 1370, 460, 0),
    ("pattern/blob-magenta",      420, 1690, 360, -8),
    ("stage-04-follow-up",         60, 1960, 380, 0),
]
RIGHT = [
    ("pattern/tile-lavender-star", 350,  -10, 430, 0),
    ("pattern/blob-red",            30,  330, 380, 15),
    ("stage-01-discover",          420,  640, 440, 0),
    ("pattern/blob-lime",           40,  990, 400, -10),
    ("pattern/tile-solara-dots",   410, 1300, 420, 0),
    ("pattern/blob-lavender",       50, 1640, 390, 25),
    ("var-chroma-clover",          400, 1930, 380, 0),
]

def panel(items, out):
    body = "\n".join(shape(*it) for it in items)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}mm" height="{H}mm" viewBox="0 0 {W} {H}">\n'
           f'<rect width="{W}" height="{H}" fill="{BG}"/>\n<g clip-path="url(#c)">\n{body}\n</g>\n'
           f'<defs><clipPath id="c"><rect width="{W}" height="{H}"/></clipPath></defs>\n</svg>\n')
    open(os.path.join(HERE, out), "w").write(svg)
    print(out)

panel(LEFT, "panel-left.svg")
panel(RIGHT, "panel-right.svg")
