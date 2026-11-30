"""Builds the SVG graphics used by the profile README.

Edit the text in HEADER, PROJECTS, STACK or LINKS below, then run:

    python3 scripts/build_assets.py

Every file in assets/ is regenerated, in a light and a dark version (the README picks
the one that matches the visitor's GitHub theme). No dependencies beyond Python 3.

Brand icons are the official logo shapes from Simple Icons (CC0), stored in
scripts/brand-icons.json and drawn in one colour. To add one, copy its path from
https://simpleicons.org into that file under its slug.
"""

import json
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ICONS = json.loads((ROOT / "scripts" / "brand-icons.json").read_text())

SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Helvetica Neue',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"

# Black and white only. "panel" is the quiet surface for cards; "poster" is the
# inverted block used once, for the header.
THEMES = {
    "light": {
        "panel": {"bg": "#EFEFEA", "ink": "#0E0E0D", "mute": "#4E4E48", "dim": "#77776F", "line": "#CBCBC3"},
        "poster": {"bg": "#0E0E0D", "ink": "#F4F4EF", "mute": "#B4B4AC", "dim": "#8B8B83", "line": "#33332F"},
    },
    "dark": {
        "panel": {"bg": "#171716", "ink": "#F2F2EC", "mute": "#B6B6AE", "dim": "#8A8A82", "line": "#34342F"},
        "poster": {"bg": "#F2F2EC", "ink": "#0E0E0D", "mute": "#4E4E48", "dim": "#77776F", "line": "#C9C9C1"},
    },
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
# Header
# ---------------------------------------------------------------------------

HEADER = {
    "kicker": "SENIOR FULL-STACK & MOBILE ENGINEER",
    "place": "KIGALI, RWANDA · UTC+2",
    "name": ("Kwitonda", "Sam Divin"),
    "line": "From the first screen to the database behind it.",
    "facts": [
        ("NOW", "Lead Frontend & Mobile, Integospaces"),
        ("ALSO", "COO, Qerious Labs LTD"),
        ("BUILDING SINCE", "2022"),
    ],
    "status": "Open to work",
}


def header(c: dict) -> str:
    w, h = 1200, 580
    xs = [60, 470, 760]
    facts = "".join(
        f'<text class="mono lab" x="{x}" y="506">{t(label)}</text>'
        f'<text class="sans val" x="{x}" y="538">{t(value)}</text>'
        for x, (label, value) in zip(xs, HEADER["facts"])
    )
    first, second = HEADER["name"]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc">
<title id="title">Kwitonda Sam Divin</title>
<desc id="desc">Senior full-stack and mobile engineer in Kigali, Rwanda. From the first screen to the database behind it. Lead Frontend and Mobile at Integospaces, COO at Qerious Labs LTD. Building since 2022. Open to work.</desc>
<style>
.sans{{font-family:{SANS}}}
.mono{{font-family:{MONO}}}
.kicker{{font-size:16px;letter-spacing:2.6px;fill:{c['dim']}}}
.name{{font-size:138px;font-weight:800;letter-spacing:-6px;fill:{c['ink']}}}
.line{{font-size:27px;font-weight:500;fill:{c['mute']}}}
.lab{{font-size:14px;letter-spacing:2.2px;fill:{c['dim']}}}
.val{{font-size:20px;font-weight:600;fill:{c['ink']}}}
.rise{{animation:rise .95s cubic-bezier(.2,.7,.2,1) both}}
.d1{{animation-delay:.1s}}.d2{{animation-delay:.24s}}.d3{{animation-delay:.42s}}
@keyframes rise{{from{{opacity:0;transform:translateY(30px)}}to{{opacity:1;transform:none}}}}
.rule{{transform-origin:60px 0;animation:draw 1.2s .3s cubic-bezier(.2,.7,.2,1) both}}
@keyframes draw{{from{{transform:scaleX(0)}}to{{transform:scaleX(1)}}}}
.blink{{animation:blink 1.8s steps(1,end) infinite}}
@keyframes blink{{50%{{opacity:.15}}}}
{REDUCED_MOTION}
</style>
<rect width="{w}" height="{h}" fill="{c['bg']}"/>
<text class="mono kicker" x="60" y="76">{t(HEADER['kicker'])}</text>
<text class="mono kicker" x="1140" y="76" text-anchor="end">{t(HEADER['place'])}</text>
<text class="sans name rise" x="52" y="232">{t(first)}</text>
<text class="sans name rise d1" x="248" y="368">{t(second)}</text>
<text class="sans line rise d2" x="60" y="430">{t(HEADER['line'])}</text>
<rect class="rule" x="60" y="468" width="1080" height="1.5" fill="{c['line']}"/>
<g class="rise d3">
{facts}
<text class="mono lab" x="960" y="506">STATUS</text>
<rect class="blink" x="960" y="523" width="15" height="15" fill="{c['ink']}"/>
<text class="sans val" x="986" y="538">{t(HEADER['status'])}</text>
</g>
</svg>
"""


# ---------------------------------------------------------------------------
# A slow band of the tools in daily use
# ---------------------------------------------------------------------------

BAND = [
    ("typescript", "TypeScript"), ("nextdotjs", "Next.js"), ("react", "React"), ("nestjs", "NestJS"),
    ("postgresql", "PostgreSQL"), ("expo", "Expo"), ("flutter", "Flutter"), ("gsap", "GSAP"),
    ("tailwindcss", "Tailwind CSS"), ("nodedotjs", "Node.js"), ("redis", "Redis"), ("prisma", "Prisma"),
    ("docker", "Docker"), ("threedotjs", "Three.js"),
]


def band(c: dict) -> str:
    w, h = 1200, 96
    items, x = [], 0
    for slug, name in BAND:
        items.append(
            icon(slug, x, 35, 26, c["ink"])
            + f'<text x="{x + 40}" y="55" font-family="{SANS}" font-size="20" font-weight="600" fill="{c["ink"]}">{t(name)}</text>'
        )
        x += 40 + len(name) * 12.5 + 72
    total = round(x)
    row = "".join(items)
    names = ", ".join(name for _, name in BAND)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Tools in daily use: {t(names)}">
<style>
.drift{{animation:drift 80s linear infinite}}
@keyframes drift{{to{{transform:translateX(-{total}px)}}}}
{REDUCED_MOTION}
</style>
<defs>
<linearGradient id="l" x1="0" x2="1"><stop offset="0" stop-color="{c['bg']}"/><stop offset="1" stop-color="{c['bg']}" stop-opacity="0"/></linearGradient>
<linearGradient id="r" x1="0" x2="1"><stop offset="0" stop-color="{c['bg']}" stop-opacity="0"/><stop offset="1" stop-color="{c['bg']}"/></linearGradient>
</defs>
<rect width="{w}" height="{h}" fill="{c['bg']}"/>
<g class="drift"><g transform="translate(60 0)">{row}</g><g transform="translate({60 + total} 0)">{row}</g></g>
<rect width="120" height="{h}" fill="url(#l)"/>
<rect x="{w - 120}" width="120" height="{h}" fill="url(#r)"/>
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
        "file": "work-ibimina",
        "field": "SAVINGS GROUPS · FINTECH",
        "name": "Ibimina",
        "text": "Shared, trustworthy records for Rwandan savings groups. One person writes, another confirms.",
        "facts": [("BUILT", "Website, web app, API, mobile app"), ("STATUS", "Live · ibimina.com")],
        "stack": [("nextdotjs", "Next.js"), ("nestjs", "NestJS"), ("postgresql", "PostgreSQL"), ("expo", "Expo")],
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


def work(p: dict, index: int, c: dict) -> str:
    w = 1200
    lines = wrap(p["text"], 54)
    text = "".join(
        f'<text x="60" y="{214 + i * 34}" font-family="{SANS}" font-size="24" fill="{c["mute"]}">{t(line)}</text>'
        for i, line in enumerate(lines)
    )
    # The rule and the stack row sit below the text, however many lines it takes.
    rule = max(288, 214 + (len(lines) - 1) * 34 + 44)
    h = rule + 84
    facts = "".join(
        f'<text x="1140" y="{118 + i * 76}" text-anchor="end" font-family="{MONO}" font-size="14" letter-spacing="2.2" fill="{c["dim"]}">{t(label)}</text>'
        f'<text x="1140" y="{148 + i * 76}" text-anchor="end" font-family="{SANS}" font-size="21" font-weight="600" fill="{c["ink"]}">{t(value)}</text>'
        for i, (label, value) in enumerate(p["facts"])
    )
    stack = "".join(
        icon(slug, 60 + i * 210, rule + 28, 24, c["ink"])
        + f'<text x="{60 + i * 210 + 36}" y="{rule + 47}" font-family="{SANS}" font-size="19" font-weight="600" fill="{c["ink"]}">{t(name)}</text>'
        for i, (slug, name) in enumerate(p["stack"])
    )
    size = 76 if len(p["name"]) <= 12 else 62
    alt = f'{p["name"]}. {p["text"]} ' + ". ".join(f"{label.title()}: {value}" for label, value in p["facts"]) + ". Stack: " + ", ".join(name for _, name in p["stack"]) + "."
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{t(alt)}">
<rect width="{w}" height="{h}" fill="{c['bg']}"/>
<text x="60" y="66" font-family="{MONO}" font-size="14" letter-spacing="2.2" fill="{c['dim']}">{index:02d} / {len(PROJECTS):02d}  ·  {t(p['field'])}</text>
<text x="56" y="160" font-family="{SANS}" font-size="{size}" font-weight="800" letter-spacing="-2.6" fill="{c['ink']}">{t(p['name'])}</text>
{text}
{facts}
<rect x="60" y="{rule}" width="1080" height="1.5" fill="{c['line']}"/>
{stack}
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
    w, row, top = 1200, 132, 0
    h = top + row * len(STACK)
    rows = []
    for r, (label, tools) in enumerate(STACK):
        y = top + r * row
        if r:
            rows.append(f'<rect x="60" y="{y}" width="1080" height="1.5" fill="{c["line"]}"/>')
        rows.append(f'<text x="60" y="{y + 72}" font-family="{MONO}" font-size="15" letter-spacing="2.4" fill="{c["dim"]}">{t(label)}</text>')
        for i, (slug, name) in enumerate(tools):
            cx = 300 + i * 150 + 60
            if slug:
                rows.append(icon(slug, cx - 17, y + 30, 34, c["ink"]))
            else:
                rows.append(f'<text x="{cx}" y="{y + 56}" text-anchor="middle" font-family="{MONO}" font-size="19" font-weight="700" letter-spacing="1" fill="{c["ink"]}">{t(name.upper())}</text>')
            rows.append(f'<text x="{cx}" y="{y + 98}" text-anchor="middle" font-family="{SANS}" font-size="17" font-weight="500" fill="{c["mute"]}">{t(name)}</text>')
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
    ("btn-linkedin", "linkedin", "LinkedIn"),
    ("btn-upwork", "upwork", "Upwork"),
    ("btn-x", "x", "X"),
    ("btn-instagram", "instagram", "Instagram"),
]


def button(slug: str, label: str, c: dict, inverse: dict) -> str:
    w, h = 280, 72
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{t(label)}">
<rect width="{w}" height="{h}" fill="{c['bg']}"/>
<rect width="{h}" height="{h}" fill="{inverse['bg']}"/>
{icon(slug, 23, 23, 26, inverse['ink'])}
<text x="{h + 24}" y="44" font-family="{SANS}" font-size="21" font-weight="600" fill="{c['ink']}">{t(label)}</text>
</svg>
"""


def main() -> None:
    ASSETS.mkdir(exist_ok=True)
    for old in ASSETS.glob("*.svg"):
        old.unlink()
    count = 0
    for theme, tones in THEMES.items():
        panel, poster = tones["panel"], tones["poster"]
        files = {"header": header(poster), "band": band(panel), "stack": stack(panel)}
        for i, p in enumerate(PROJECTS, start=1):
            files[p["file"]] = work(p, i, panel)
        for file, slug, label in LINKS:
            files[file] = button(slug, label, panel, poster)
        for name, svg in files.items():
            (ASSETS / f"{name}-{theme}.svg").write_text(svg)
            count += 1
    print(f"Wrote {count} files to {ASSETS}")


if __name__ == "__main__":
    main()
