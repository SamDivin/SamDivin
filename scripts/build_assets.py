"""Builds the SVG graphics used by the profile README.

Edit the text in HEADER, BAND, PROJECTS, STACK or LINKS below, then run:

    python3 scripts/build_assets.py

Every file in assets/ is regenerated, in a light and a dark version (the README picks
the one that matches the visitor's GitHub theme). No dependencies beyond Python 3.

Visual language: a poster grid with black tags, rotated stickers, a squiggle, a
starburst and hard offset shadows, in black, white and one signal yellow, with blue
and pink as small accents.

Brand icons are the official logo shapes from Simple Icons (CC0), stored in
scripts/brand-icons.json and drawn in one colour. To add one, copy its path from
https://simpleicons.org into that file under its slug.
"""

import json
import math
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ICONS = json.loads((ROOT / "scripts" / "brand-icons.json").read_text())

DISPLAY = "'Arial Black','Archivo Black','Helvetica Neue',Arial,sans-serif"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Helvetica Neue',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"

YELLOW = "#FCE24F"
ON_YELLOW = "#0E0E0D"

THEMES = {
    "light": {"bg": "#FFFFFF", "ink": "#0E0E0D", "mute": "#46463F", "dim": "#74746C", "grid": "#0E0E0D",
              "blue": "#3B5BF5", "pink": "#F6CDEB"},
    "dark": {"bg": "#121211", "ink": "#F4F4EF", "mute": "#C2C2BA", "dim": "#8E8E86", "grid": "#5A5A54",
             "blue": "#7D93FF", "pink": "#E7B5DA"},
}

REDUCED_MOTION = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"


def t(value: str) -> str:
    return escape(value)


def icon(slug: str, x: float, y: float, size: float, fill: str) -> str:
    """A brand icon (24 x 24 artwork) drawn at x, y with the given size."""
    scale = size / 24
    return f'<path transform="translate({x:.1f} {y:.1f}) scale({scale:.4f})" fill="{fill}" d="{ICONS[slug]["d"]}"/>'


def wrap(text: str, limit: int) -> list[str]:
    lines, current = [], ""
    for word in text.split():
        if current and len(current) + 1 + len(word) > limit:
            lines.append(current)
            current = word
        else:
            current = f"{current} {word}".strip()
    return lines + [current] if current else lines


# ---------------------------------------------------------------------------
# Shapes from the poster kit
# ---------------------------------------------------------------------------

def starburst(cx: float, cy: float, r: float, fill: str, spikes: int = 22) -> str:
    pts = []
    for i in range(spikes * 2):
        rr = r if i % 2 == 0 else r * 0.62
        a = math.pi * i / spikes
        pts.append(f"{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}")
    return f'<polygon points="{" ".join(pts)}" fill="{fill}"/>'


def scallop(cx: float, cy: float, r: float, fill: str, bumps: int = 18) -> str:
    pts = []
    for i in range(360):
        a = math.radians(i)
        rr = r + r * 0.06 * math.cos(bumps * a)
        pts.append(f"{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}")
    return f'<polygon points="{" ".join(pts)}" fill="{fill}"/>'


def crosshair(cx: float, cy: float, c: dict, s: float = 18) -> str:
    return (f'<rect x="{cx - s / 2}" y="{cy - s / 2}" width="{s}" height="{s}" fill="{c["blue"]}"/>'
            f'<path d="M{cx - s * 1.6} {cy}H{cx + s * 1.6}M{cx} {cy - s * 1.6}V{cy + s * 1.6}" stroke="{c["ink"]}" stroke-width="2"/>')


LINE_ICONS = {
    "connect": '<circle cx="9" cy="8" r="3.6"/><path d="M2.5 20c0-3.9 2.9-6.4 6.5-6.4s6.5 2.5 6.5 6.4M19 8v6M16 11h6"/>',
    "hire": '<rect x="3" y="8" width="18" height="12" rx="1"/><path d="M9 8V5h6v3M3 13.5h18"/>',
    "chat": '<path d="M4 5h16v11h-9l-5 4v-4H4z"/><path d="M8 10.5h.01M12 10.5h.01M16 10.5h.01"/>',
    "like": '<path d="M12 20s-8-4.8-8-10.6A4.2 4.2 0 0 1 12 7.6a4.2 4.2 0 0 1 8 1.8C20 15.2 12 20 12 20z"/>',
    "code": '<path d="M8 7l-5 5 5 5M16 7l5 5-5 5M14 4l-4 16"/>',
}


def line_icon(name: str, cx: float, cy: float, size: float, color: str, weight: float = 2.2) -> str:
    """A simple outlined icon (24 x 24 artwork) centred on cx, cy."""
    scale = size / 24
    return (f'<g transform="translate({cx - size / 2:.1f} {cy - size / 2:.1f}) scale({scale:.4f})" fill="none" '
            f'stroke="{color}" stroke-width="{weight}" stroke-linecap="square" stroke-linejoin="miter">{LINE_ICONS[name]}</g>')


def xmark(cx: float, cy: float, size: float, color: str) -> str:
    h = size / 2
    return f'<path d="M{cx - h} {cy - h}L{cx + h} {cy + h}M{cx + h} {cy - h}L{cx - h} {cy + h}" stroke="{color}" stroke-width="{size * 0.2:.1f}"/>'


def ring_dot(cx: float, cy: float, r: float, c: dict) -> str:
    """The yellow disc with a blue ring and a hard ink shadow."""
    return (f'<circle cx="{cx - r * 0.12}" cy="{cy + r * 0.14}" r="{r}" fill="{c["ink"]}"/>'
            f'<circle cx="{cx + r * 0.06}" cy="{cy + r * 0.04}" r="{r}" fill="{YELLOW}"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{c["blue"]}" stroke-width="{max(2.5, r * 0.06):.1f}"/>')


SQUIGGLE = "M0 64C6 30 26 18 34 40S30 92 48 74S66 6 82 18S78 88 98 72S118 22 132 36S136 70 150 62"


def squiggle(x: float, y: float, scale: float, c: dict, cls: str = "", stroke: float = 13) -> str:
    w = stroke / scale
    return (f'<g transform="translate({x} {y}) scale({scale})" fill="none" stroke-linecap="round" stroke-linejoin="round">'
            f'<path d="{SQUIGGLE}" transform="translate(-5 7)" stroke="{c["ink"]}" stroke-width="{w:.1f}"/>'
            f'<path class="{cls}" d="{SQUIGGLE}" stroke="{c["blue"]}" stroke-width="{w:.1f}" pathLength="1"/>'
            f'</g>')


def sticker(x: float, y: float, text: str, size: float, angle: float, c: dict, cls: str = "") -> str:
    """A yellow label set at a slight angle, like a stuck-on tag."""
    w = len(text) * size * 0.78 + size * 1.6
    h = size * 2.1
    return (f'<g class="{cls}" transform="translate({x} {y}) rotate({angle})">'
            f'<rect x="0" y="0" width="{w:.0f}" height="{h:.0f}" fill="{YELLOW}" stroke="{c["ink"]}" stroke-width="2"/>'
            f'<text x="{w / 2:.0f}" y="{h * 0.68:.0f}" text-anchor="middle" font-family="{DISPLAY}" font-size="{size}" font-weight="900" letter-spacing="0.5" fill="{ON_YELLOW}">{t(text)}</text>'
            f'</g>')


def tag(x: float, y: float, text: str, size: float, c: dict, pad: float = 18) -> tuple[str, float]:
    """A solid ink block with text knocked out of it. Returns the markup and its width."""
    w = len(text) * size * 0.74 + pad * 2
    h = size * 2.2
    return (f'<rect x="{x}" y="{y}" width="{w:.0f}" height="{h:.0f}" fill="{c["ink"]}"/>'
            f'<text x="{x + pad}" y="{y + h * 0.68:.0f}" font-family="{DISPLAY}" font-size="{size}" font-weight="900" letter-spacing="0.6" fill="{c["bg"]}">{t(text)}</text>'), w


def card(w: float, h: float, c: dict, offset: float = 14) -> str:
    """A bordered card with a hard ink shadow down and to the right."""
    return (f'<rect x="{offset}" y="{offset}" width="{w - offset}" height="{h - offset}" fill="{c["ink"]}"/>'
            f'<rect x="1" y="1" width="{w - offset - 2}" height="{h - offset - 2}" fill="{c["bg"]}" stroke="{c["ink"]}" stroke-width="2"/>')


# ---------------------------------------------------------------------------
# Header
# ---------------------------------------------------------------------------

HEADER = {
    "side": "FULL-STACK · MOBILE",
    "tag": "SENIOR SOFTWARE ENGINEER",
    "name": ("KWITONDA", "SAM DIVIN"),
    "sticker": "OPEN TO WORK",
    "line": "From the first screen to the database behind it.",
    "facts": [
        ("NOW", "Lead Frontend & Mobile, Integospaces"),
        ("ALSO", "COO, Qerious Labs LTD"),
        ("SINCE", "2022"),
        ("BASED IN", "Kigali, Rwanda"),
    ],
}


def header(c: dict) -> str:
    w, h = 1200, 600
    gx, gy, cell, cols, rows = 110, 40, 100, 9, 4
    grid = []
    for i in range(cols + 1):
        grid.append(f'<path d="M{gx + i * cell} {gy}V{gy + rows * cell}" stroke="{c["grid"]}" stroke-width="1.5"/>')
    for j in range(rows + 1):
        grid.append(f'<path d="M{gx} {gy + j * cell}H{gx + cols * cell}" stroke="{c["grid"]}" stroke-width="1.5"/>')
    tag_svg, _ = tag(330, 82, HEADER["tag"], 19, c)
    first, second = HEADER["name"]
    xs = [60, 470, 760, 920]
    facts = "".join(
        f'<text x="{x}" y="520" font-family="{MONO}" font-size="13" letter-spacing="2.2" fill="{c["dim"]}">{t(label)}</text>'
        f'<text x="{x}" y="552" font-family="{SANS}" font-size="19" font-weight="700" fill="{c["ink"]}">{t(value)}</text>'
        for x, (label, value) in zip(xs, HEADER["facts"])
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc">
<title id="title">Kwitonda Sam Divin</title>
<desc id="desc">Senior full-stack and mobile engineer in Kigali, Rwanda. From the first screen to the database behind it. Lead Frontend and Mobile at Integospaces, COO at Qerious Labs LTD. Building since 2022. Open to work.</desc>
<style>
.rise{{animation:rise .9s cubic-bezier(.2,.7,.2,1) both}}
.d1{{animation-delay:.12s}}.d2{{animation-delay:.26s}}.d3{{animation-delay:.42s}}
@keyframes rise{{from{{opacity:0;transform:translateY(24px)}}to{{opacity:1;transform:none}}}}
.draw{{stroke-dasharray:1;animation:draw 1.6s .3s cubic-bezier(.6,.1,.2,1) both}}
@keyframes draw{{from{{stroke-dashoffset:1}}to{{stroke-dashoffset:0}}}}
.pop{{animation:pop .5s .9s cubic-bezier(.3,1.6,.5,1) both;transform-box:fill-box;transform-origin:center}}
@keyframes pop{{from{{opacity:0;scale:.6}}to{{opacity:1;scale:1}}}}
.spin{{transform-box:fill-box;transform-origin:center;animation:spin 24s linear infinite}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
{REDUCED_MOTION}
</style>
<rect width="{w}" height="{h}" fill="{c['bg']}"/>
{''.join(grid)}
<rect x="60" y="{gy}" width="50" height="{rows * cell}" fill="{c['ink']}"/>
<text transform="translate(93 {gy + rows * cell - 24}) rotate(-90)" font-family="{DISPLAY}" font-size="19" font-weight="900" letter-spacing="1.5" fill="{c['bg']}">{t(HEADER['side'])}</text>
<rect x="310.75" y="140.75" width="698.5" height="{gy + rows * cell - 140.75 - 0.75}" fill="{c['bg']}"/>
{squiggle(126, 162, 1.12, c, "draw")}
<rect x="110.75" y="340.75" width="98.5" height="98.5" fill="{YELLOW}"/>
<g class="spin">{starburst(160, 390, 40, c['bg'])}</g>
{crosshair(260, 390, c)}
<rect x="910.75" y="40.75" width="98.5" height="98.5" fill="{YELLOW}"/>
{line_icon('code', 960, 90, 54, '#2B47D9', 2.6)}
<g class="rise">{tag_svg}</g>
<text class="rise d1" x="330" y="246" font-family="{DISPLAY}" font-size="96" font-weight="900" letter-spacing="-1" fill="{c['ink']}">{t(first)}</text>
<text class="rise d1" x="330" y="346" font-family="{DISPLAY}" font-size="96" font-weight="900" letter-spacing="-1" fill="{c['ink']}">{t(second)}</text>
{sticker(730, 334, HEADER['sticker'], 20, -5, c, "pop")}
<text class="rise d2" x="334" y="428" font-family="{SANS}" font-size="24" font-weight="800" fill="{c['blue']}">{t(HEADER['line'])}</text>
<rect x="1040" y="226" width="106" height="106" fill="{c['pink']}"/>
{ring_dot(1108, 210, 52, c)}
<path d="M1050 60C1120 60 1150 90 1150 150" fill="none" stroke="{c['ink']}" stroke-width="2"/>
<rect x="1043" y="53" width="14" height="14" fill="{c['ink']}"/><rect x="1143" y="143" width="14" height="14" fill="{c['ink']}"/>
<path d="M1150 60V143" stroke="{c['ink']}" stroke-width="1.5"/><circle cx="1150" cy="60" r="5" fill="{c['ink']}"/>
{xmark(1070, 400, 22, c['ink'])}{xmark(1124, 400, 22, c['ink'])}
<path d="M60 482H1140" stroke="{c['ink']}" stroke-width="2"/>
<g class="rise d3">{facts}</g>
</svg>
"""


# ---------------------------------------------------------------------------
# A slow yellow band of the tools in daily use
# ---------------------------------------------------------------------------

BAND = [
    ("typescript", "TypeScript"), ("nextdotjs", "Next.js"), ("react", "React"), ("nestjs", "NestJS"),
    ("postgresql", "PostgreSQL"), ("expo", "Expo"), ("flutter", "Flutter"), ("gsap", "GSAP"),
    ("tailwindcss", "Tailwind CSS"), ("nodedotjs", "Node.js"), ("redis", "Redis"), ("prisma", "Prisma"),
    ("docker", "Docker"), ("threedotjs", "Three.js"),
]


def band(c: dict) -> str:
    w, h = 1200, 92
    items, x = [], 0
    for slug, name in BAND:
        items.append(
            icon(slug, x, 33, 26, ON_YELLOW)
            + f'<text x="{x + 38}" y="54" font-family="{DISPLAY}" font-size="19" font-weight="900" fill="{ON_YELLOW}">{t(name.upper())}</text>'
            + f'<rect x="{x + 38 + len(name) * 15 + 26}" y="42" width="9" height="9" fill="{ON_YELLOW}"/>'
        )
        x += 38 + len(name) * 15 + 64
    total = round(x)
    row = "".join(items)
    names = ", ".join(name for _, name in BAND)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Tools in daily use: {t(names)}">
<style>
.drift{{animation:drift 80s linear infinite}}
@keyframes drift{{to{{transform:translateX(-{total}px)}}}}
{REDUCED_MOTION}
</style>
<rect width="{w}" height="{h}" fill="{c['bg']}"/>
<rect x="1" y="10" width="{w - 2}" height="{h - 20}" fill="{YELLOW}" stroke="{c['ink']}" stroke-width="2"/>
<svg x="2" y="11" width="{w - 4}" height="{h - 22}" viewBox="2 11 {w - 4} {h - 22}">
<g class="drift"><g transform="translate(40 0)">{row}</g><g transform="translate({40 + total} 0)">{row}</g></g>
</svg>
</svg>
"""


# ---------------------------------------------------------------------------
# Selected work
# ---------------------------------------------------------------------------

PROJECTS = [
    {
        "file": "work-integospaces",
        "field": "COOPERATIVES · FINTECH",
        "name": "Integospaces",
        "text": "Digital infrastructure for modern cooperatives: members, savings, loans and governance in one place.",
        "facts": [("ROLE", "Lead Frontend & Mobile Engineer"), ("STATUS", "Live · integospaces.com")],
        "stack": [("nextdotjs", "Next.js"), ("nestjs", "NestJS"), ("postgresql", "PostgreSQL")],
    },
    {
        "file": "work-tapgura",
        "field": "E-COMMERCE · SAAS",
        "name": "TapGura",
        "text": "Multi-tenant commerce: anyone can open a store, and shoppers browse every store in one place.",
        "facts": [("BUILT", "Storefronts, admin, mobile app"), ("STATUS", "Private repository")],
        "stack": [("nestjs", "NestJS"), ("expo", "Expo"), ("redis", "Redis")],
    },
    {
        "file": "work-mojoo",
        "field": "PAYMENTS · REMITTANCE",
        "name": "Mojoo",
        "text": "Cross-border transfers: send money home and know it arrived.",
        "facts": [("BUILT", "Web app, API, mobile app"), ("STATUS", "Private repository")],
        "stack": [("nextdotjs", "Next.js"), ("nestjs", "NestJS"), ("flutter", "Flutter")],
    },
    {
        "file": "work-sawa",
        "field": "IDENTITY · TRUST",
        "name": "Sawa Trust Network",
        "text": "A consent-based trust passport with verifiable credentials and selective disclosure.",
        "facts": [("BUILT", "API and web app"), ("STATUS", "Private repository")],
        "stack": [("nestjs", "NestJS"), ("nextdotjs", "Next.js"), ("postgresql", "PostgreSQL")],
    },
    {
        "file": "work-carebraids",
        "field": "BRAND · WEBSITE",
        "name": "CareBraids",
        "text": "Brand website for braiding fibres made for healthier hair, with editorial layout and motion.",
        "facts": [("BUILT", "Brand website"), ("STATUS", "Public repository")],
        "stack": [("nextdotjs", "Next.js"), ("framer", "Framer Motion")],
    },
    {
        "file": "work-qeriouslabs",
        "field": "STUDIO · WEBSITE",
        "name": "Qerious Labs",
        "text": "Website for the AI-first product studio I help run.",
        "facts": [("BUILT", "Studio website"), ("STATUS", "Live · qeriouslabs.rw")],
        "stack": [("nextdotjs", "Next.js"), ("gsap", "GSAP"), ("threedotjs", "Three.js")],
    },
]


def work_mark(index: int, cx: float, cy: float, c: dict) -> str:
    """A different poster shape in each card's yellow corner cell."""
    marks = [
        lambda: starburst(cx, cy, 26, "#FFFFFF"),
        lambda: line_icon("code", cx, cy, 44, "#2B47D9", 2.6),
        lambda: xmark(cx, cy, 30, ON_YELLOW),
        lambda: f'<circle cx="{cx}" cy="{cy}" r="20" fill="none" stroke="#2B47D9" stroke-width="5"/>',
        lambda: scallop(cx, cy, 22, "#F6CDEB"),
        lambda: f'<rect x="{cx - 9}" y="{cy - 9}" width="18" height="18" fill="#2B47D9"/>'
                f'<path d="M{cx - 26} {cy}H{cx + 26}M{cx} {cy - 26}V{cy + 26}" stroke="{ON_YELLOW}" stroke-width="2.5"/>',
    ]
    return marks[(index - 1) % len(marks)]()


def work(p: dict, index: int, c: dict) -> str:
    w, off = 1200, 14
    lines = wrap(p["text"], 50)
    text = "".join(
        f'<text x="48" y="{258 + i * 34}" font-family="{SANS}" font-size="23" fill="{c["mute"]}">{t(line)}</text>'
        for i, line in enumerate(lines)
    )
    rule = max(330, 258 + (len(lines) - 1) * 34 + 48)
    h = rule + 92 + off
    tag_svg, _ = tag(166, 52, p["field"], 15, c)
    (l1, v1), (l2, v2) = p["facts"]
    facts = (
        f'<text x="790" y="190" font-family="{MONO}" font-size="13" letter-spacing="2.2" fill="{c["dim"]}">{t(l1)}</text>'
        f'<text x="790" y="220" font-family="{SANS}" font-size="20" font-weight="700" fill="{c["ink"]}">{t(v1)}</text>'
        f'<text x="790" y="272" font-family="{MONO}" font-size="13" letter-spacing="2.2" fill="{c["dim"]}">{t(l2)}</text>'
        + sticker(792, 286, v2.upper(), 14, -3, c)
    )
    cells = [f'<path d="M0 {rule}H{w - off - 2}" stroke="{c["ink"]}" stroke-width="2"/>']
    col = 250
    for i, (slug, name) in enumerate(p["stack"]):
        x0 = i * col
        if i:
            cells.append(f'<path d="M{x0} {rule}V{rule + 92}" stroke="{c["ink"]}" stroke-width="1.5"/>')
        cells.append(icon(slug, x0 + 48, rule + 33, 26, c["ink"]))
        cells.append(f'<text x="{x0 + 86}" y="{rule + 54}" font-family="{SANS}" font-size="19" font-weight="700" fill="{c["ink"]}">{t(name)}</text>')
    end = len(p["stack"]) * col
    cells.append(f'<path d="M{end} {rule}V{rule + 92}" stroke="{c["ink"]}" stroke-width="1.5"/>')
    corner_x, corner = w - off - 2 - 92, 92
    size = 64 if len(p["name"]) <= 12 else 50
    alt = f'{p["name"]}. {p["text"]} ' + ". ".join(f"{label.title()}: {value}" for label, value in p["facts"]) + ". Stack: " + ", ".join(name for _, name in p["stack"]) + "."
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{t(alt)}">
<rect width="{w}" height="{h}" fill="{c['bg']}"/>
{card(w, h, c, off)}
<text x="44" y="112" font-family="{DISPLAY}" font-size="74" font-weight="900" letter-spacing="-2" fill="{c['ink']}">{index:02d}</text>
{tag_svg}
<text x="168" y="112" font-family="{MONO}" font-size="13" letter-spacing="2.2" fill="{c['dim']}">{index:02d} / {len(PROJECTS):02d}</text>
<rect x="{corner_x - corner}" y="1" width="{corner}" height="{corner}" fill="none" stroke="{c['ink']}" stroke-width="1.5"/>
<rect x="{corner_x}" y="1" width="{corner}" height="{corner}" fill="{YELLOW}" stroke="{c['ink']}" stroke-width="1.5"/>
{work_mark(index, corner_x + corner / 2, 1 + corner / 2, c)}
{squiggle(corner_x - corner + 14, 22, 0.44, c, stroke=6)}
<text x="44" y="206" font-family="{DISPLAY}" font-size="{size}" font-weight="900" letter-spacing="-1.5" fill="{c['ink']}">{t(p['name'])}</text>
{text}
{facts}
{''.join(cells)}
</svg>
"""


# ---------------------------------------------------------------------------
# Stack
# ---------------------------------------------------------------------------

# (slug or None, name). A None slug draws the name only: there is no official icon.
STACK = [
    ("LANGUAGES", [("typescript", "TypeScript"), ("javascript", "JavaScript"), ("dart", "Dart"), (None, "SQL")]),
    ("WEB", [("nextdotjs", "Next.js"), ("react", "React"), ("tailwindcss", "Tailwind CSS"), ("radixui", "Radix UI"), ("shadcnui", "shadcn/ui"), ("vite", "Vite")]),
    ("MOTION", [("gsap", "GSAP"), ("framer", "Framer Motion"), ("threedotjs", "Three.js")]),
    ("MOBILE", [("react", "React Native"), ("expo", "Expo"), ("flutter", "Flutter")]),
    ("BACKEND", [("nestjs", "NestJS"), ("nodedotjs", "Node.js"), ("express", "Express"), ("socketdotio", "Socket.IO"), (None, "BullMQ")]),
    ("DATA", [("postgresql", "PostgreSQL"), ("prisma", "Prisma"), ("drizzle", "Drizzle ORM"), ("redis", "Redis"), ("firebase", "Firebase")]),
    ("QUALITY", [("jest", "Jest"), ("vitest", "Vitest"), ("zod", "Zod")]),
    ("DELIVERY", [("git", "Git"), ("github", "GitHub"), ("githubactions", "GitHub Actions"), ("docker", "Docker")]),
]


def stack(c: dict) -> str:
    w, off, row = 1200, 14, 124
    h = row * len(STACK) + off
    inner = w - off - 2
    rows = [card(w, h, c, off), f'<path d="M250 1V{h - off - 1}" stroke="{c["ink"]}" stroke-width="2"/>']
    for r, (label, tools) in enumerate(STACK):
        y = r * row
        if r:
            rows.append(f'<path d="M1 {y}H{inner}" stroke="{c["ink"]}" stroke-width="1.5"/>')
        if r % 2 == 0:
            rows.append(f'<rect x="2" y="{y + (1 if r else 2)}" width="247" height="{row - 2}" fill="{YELLOW}"/>')
            label_fill = ON_YELLOW
        else:
            label_fill = c["ink"]
        rows.append(f'<text x="34" y="{y + 70}" font-family="{DISPLAY}" font-size="19" font-weight="900" letter-spacing="1" fill="{label_fill}">{t(label)}</text>')
        for i, (slug, name) in enumerate(tools):
            cx = 250 + 76 + i * 148
            if slug:
                rows.append(icon(slug, cx - 17, y + 26, 34, c["ink"]))
            else:
                rows.append(f'<text x="{cx}" y="{y + 52}" text-anchor="middle" font-family="{DISPLAY}" font-size="19" font-weight="900" letter-spacing="1" fill="{c["ink"]}">{t(name.upper())}</text>')
            rows.append(f'<text x="{cx}" y="{y + 94}" text-anchor="middle" font-family="{SANS}" font-size="16" font-weight="600" fill="{c["mute"]}">{t(name)}</text>')
    rows.append(crosshair(inner - 46, 46, c, 14))
    alt = " ".join(f'{label.title()}: {", ".join(name for _, name in tools)}.' for label, tools in STACK)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{t(alt)}">
<rect width="{w}" height="{h}" fill="{c['bg']}"/>
{''.join(rows)}
</svg>
"""


# ---------------------------------------------------------------------------
# Contact buttons
# ---------------------------------------------------------------------------

LINKS = [
    ("btn-linkedin", "linkedin", "LinkedIn", "connect"),
    ("btn-upwork", "upwork", "Upwork", "hire"),
    ("btn-x", "x", "X", "chat"),
    ("btn-instagram", "instagram", "Instagram", "like"),
]


def button(slug: str, label: str, action: str, c: dict) -> str:
    w, h, off = 280, 80, 7
    box = h - off - 2
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{t(label)}">
<rect width="{w}" height="{h}" fill="{c['bg']}"/>
{card(w, h, c, off)}
<rect x="1" y="1" width="{box}" height="{box}" fill="{YELLOW}" stroke="{c['ink']}" stroke-width="2"/>
{icon(slug, 1 + box / 2 - 14, 1 + box / 2 - 14, 28, ON_YELLOW)}
<text x="{box + 22}" y="{h / 2 + 4}" font-family="{DISPLAY}" font-size="19" font-weight="900" letter-spacing="0.5" fill="{c['ink']}">{t(label.upper())}</text>
{line_icon(action, w - off - 28, h / 2 - 3, 20, c['ink'], 2.2)}
</svg>
"""


def main() -> None:
    ASSETS.mkdir(exist_ok=True)
    for old in ASSETS.glob("*.svg"):
        old.unlink()
    count = 0
    for theme, c in THEMES.items():
        files = {"header": header(c), "band": band(c), "stack": stack(c)}
        for i, p in enumerate(PROJECTS, start=1):
            files[p["file"]] = work(p, i, c)
        for file, slug, label, action in LINKS:
            files[file] = button(slug, label, action, c)
        for name, svg in files.items():
            (ASSETS / f"{name}-{theme}.svg").write_text(svg)
            count += 1
    print(f"Wrote {count} files to {ASSETS}")


if __name__ == "__main__":
    main()
