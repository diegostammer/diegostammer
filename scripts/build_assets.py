"""Generate the SVG assets used by the profile README.

Every image comes in a dark and a light variant; README.md picks one with
<picture> so it follows the viewer's GitHub theme.

Usage: python scripts/build_assets.py
"""

from __future__ import annotations

from dataclasses import dataclass
from html import escape
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"

SANS = "'Segoe UI', -apple-system, BlinkMacSystemFont, 'Helvetica Neue', Arial, sans-serif"
MONO = "'Cascadia Code', 'JetBrains Mono', SFMono-Regular, Consolas, 'Liberation Mono', monospace"


@dataclass(frozen=True)
class Theme:
    name: str
    bg_from: str
    bg_to: str
    grid: str
    title: str
    text: str
    muted: str
    line: str
    panel: str
    panel_stroke: str
    orange: str
    teal: str
    violet: str
    bronze: str
    silver: str
    gold: str


DARK = Theme(
    name="dark",
    bg_from="#0A0F1E",
    bg_to="#121B30",
    grid="#1C2742",
    title="#F4F6FB",
    text="#C9D2E3",
    muted="#7D8AA5",
    line="#2A3756",
    panel="#0F1729",
    panel_stroke="#22304F",
    orange="#FB8B3C",
    teal="#2DD4BF",
    violet="#A5B4FC",
    bronze="#C98A4B",
    silver="#B7C2D4",
    gold="#F2C14E",
)

LIGHT = Theme(
    name="light",
    bg_from="#FBFCFE",
    bg_to="#EEF2F9",
    grid="#DCE3EF",
    title="#0E1526",
    text="#38445E",
    muted="#6B7794",
    line="#C8D2E4",
    panel="#FFFFFF",
    panel_stroke="#D8DFEC",
    orange="#E8650F",
    teal="#0F9C8A",
    violet="#5B5FD6",
    bronze="#A8642A",
    silver="#7D8CA3",
    gold="#C99312",
)


def write(name: str, theme: Theme, svg: str) -> None:
    path = ASSETS / f"{name}-{theme.name}.svg"
    path.write_text(svg, encoding="utf-8", newline="\n")
    print(f"wrote {path.relative_to(ASSETS.parent)}")


def cylinder(x: float, y: float, w: float, h: float, fill: str, stroke: str, top: str) -> str:
    """A database cylinder whose top ellipse is centred on (x, y)."""
    rx, ry = w / 2, w / 7
    return (
        f'<path d="M{x - rx},{y} v{h} a{rx},{ry} 0 0 0 {w},0 v{-h}" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>'
        f'<path d="M{x - rx},{y + h / 2} a{rx},{ry} 0 0 0 {w},0" fill="none" stroke="{stroke}" stroke-width="1" opacity=".55"/>'
        f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{top}" stroke="{stroke}" stroke-width="1.5"/>'
    )


# --------------------------------------------------------------------------- banner

def banner(t: Theme) -> str:
    w, h = 1280, 340
    sources = [(812, 92, t.orange), (812, 170, t.teal), (812, 248, t.violet)]
    lake_x, lake_y = 1118, 112
    pipes = []
    packets = []
    for i, (sx, sy, color) in enumerate(sources):
        start = (sx + 34, sy + 14)
        end = (lake_x - 4, lake_y + 99 + i * 12)
        d = (
            f"M{start[0]},{start[1]} C{start[0] + 110},{start[1]} "
            f"{end[0] - 120},{end[1]} {end[0]},{end[1]}"
        )
        pipes.append(
            f'<path d="{d}" fill="none" stroke="{t.line}" stroke-width="2"/>'
            f'<path d="{d}" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" '
            f'stroke-dasharray="2 14" opacity=".9"><animate attributeName="stroke-dashoffset" '
            f'from="64" to="0" dur="{1.6 + i * 0.25:.2f}s" repeatCount="indefinite"/></path>'
        )
        for k in range(2):
            begin = f"{k * 1.9 + i * 0.6:.2f}s"
            packets.append(
                f'<circle r="4.5" fill="{color}" opacity="0">'
                f'<animateMotion dur="3.8s" begin="{begin}" repeatCount="indefinite" path="{d}" '
                f'keyPoints="0;1" keyTimes="0;1" calcMode="spline" keySplines=".45 0 .25 1"/>'
                f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.1;.85;1" '
                f'dur="3.8s" begin="{begin}" repeatCount="indefinite"/></circle>'
            )

    dbs = "".join(
        cylinder(sx, sy, 68, 42, t.panel, color, t.bg_to) for sx, sy, color in sources
    )

    layers = [("GOLD", t.gold), ("SILVER", t.silver), ("BRONZE", t.bronze)]
    promote = "".join(
        f'<path d="M{lake_x + 57},{lake_y + 48 + i * 46} v-6 m-5,5 l5,-6 l5,6" fill="none" '
        f'stroke="{t.muted}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">'
        f'<animate attributeName="opacity" values=".2;1;.2" dur="1.9s" begin="{(1 - i) * 0.5:.1f}s" '
        f'repeatCount="indefinite"/></path>'
        for i in range(2)
    )
    lake = [
        f'<rect x="{lake_x - 18}" y="{lake_y - 30}" width="150" height="196" rx="14" '
        f'fill="{t.panel}" stroke="{t.panel_stroke}" stroke-width="1.5"/>',
        f'<text x="{lake_x + 57}" y="{lake_y - 9}" text-anchor="middle" font-family="{MONO}" '
        f'font-size="11" letter-spacing="2" fill="{t.muted}">LAKEHOUSE</text>',
    ]
    for i, (label, color) in enumerate(layers):
        y = lake_y + 4 + i * 46
        lake.append(
            f'<rect x="{lake_x}" y="{y}" width="114" height="34" rx="7" fill="{color}" opacity=".14"/>'
            f'<rect x="{lake_x}" y="{y}" width="114" height="34" rx="7" fill="none" stroke="{color}" stroke-width="1.3"/>'
            f'<rect x="{lake_x}" y="{y}" width="4" height="34" rx="2" fill="{color}">'
            f'<animate attributeName="opacity" values=".35;1;.35" dur="3.8s" begin="{i * 0.6 + 1.6:.1f}s" '
            f'repeatCount="indefinite"/></rect>'
            f'<text x="{lake_x + 60}" y="{y + 22}" text-anchor="middle" font-family="{MONO}" '
            f'font-size="12" font-weight="600" letter-spacing="2.5" fill="{color}">{label}</text>'
        )

    chips = ["PostgreSQL", "SQL", "Python", "Spark", "AWS Glue", "Kubernetes"]
    chip_svg = []
    cx = 72
    for name in chips:
        cw = 18 + len(name) * 8.2
        chip_svg.append(
            f'<rect x="{cx}" y="236" width="{cw:.0f}" height="30" rx="15" fill="{t.panel}" '
            f'stroke="{t.panel_stroke}"/>'
            f'<text x="{cx + cw / 2:.1f}" y="256" text-anchor="middle" font-family="{MONO}" '
            f'font-size="13" fill="{t.text}">{name}</text>'
        )
        cx += cw + 10

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-labelledby="title desc">
<title id="title">Diego Stammer · Data Engineer &amp; Database Administrator</title>
<desc id="desc">Three databases stream records into the bronze, silver and gold layers of a lakehouse.</desc>
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{t.bg_from}"/><stop offset="1" stop-color="{t.bg_to}"/>
  </linearGradient>
  <pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse">
    <circle cx="1.5" cy="1.5" r="1.2" fill="{t.grid}"/>
  </pattern>
  <linearGradient id="fade" x1="0" x2="1">
    <stop offset="0" stop-color="{t.bg_from}" stop-opacity="1"/>
    <stop offset=".55" stop-color="{t.bg_from}" stop-opacity=".2"/>
    <stop offset="1" stop-color="{t.bg_from}" stop-opacity="0"/>
  </linearGradient>
  <linearGradient id="accent" x1="0" x2="1">
    <stop offset="0" stop-color="{t.orange}"/><stop offset=".5" stop-color="{t.teal}"/><stop offset="1" stop-color="{t.violet}"/>
  </linearGradient>
  <clipPath id="frame"><rect width="{w}" height="{h}" rx="22"/></clipPath>
</defs>
<g clip-path="url(#frame)">
  <rect width="{w}" height="{h}" fill="url(#bg)"/>
  <rect width="{w}" height="{h}" fill="url(#dots)"/>
  <rect width="760" height="{h}" fill="url(#fade)"/>
  <rect y="{h - 4}" width="{w}" height="4" fill="url(#accent)"/>

  <text x="72" y="96" font-family="{MONO}" font-size="14" letter-spacing="3" fill="{t.orange}">SELECT * FROM engineers WHERE name =</text>
  <text x="68" y="160" font-family="{SANS}" font-size="64" font-weight="700" letter-spacing="-1.5" fill="{t.title}">Diego Stammer</text>
  <text x="72" y="204" font-family="{SANS}" font-size="24" fill="{t.text}">Data Engineer <tspan fill="{t.muted}">·</tspan> Database Administrator</text>
  <rect x="72" y="214" width="2" height="0" fill="{t.orange}"/>
  {''.join(chip_svg)}

  {''.join(pipes)}
  {dbs}
  {''.join(lake)}
  {promote}
  {''.join(packets)}
</g>
</svg>
"""


# --------------------------------------------------------------------------- project cards

@dataclass(frozen=True)
class Project:
    slug: str
    name: str
    tagline: str
    lines: tuple[str, ...]
    stack: tuple[str, ...]
    status: str


def dude_logo(t: Theme, x: float, y: float) -> str:
    """DUDE's mascot: an orange database cylinder wearing sunglasses."""
    s = cylinder(x, y, 56, 46, t.orange, t.orange, "#FDBA74" if t.name == "dark" else "#F7A35C")
    lens = "#111827"
    s += (
        f'<rect x="{x - 21}" y="{y + 13}" width="18" height="10" rx="3" fill="{lens}"/>'
        f'<rect x="{x + 3}" y="{y + 13}" width="18" height="10" rx="3" fill="{lens}"/>'
        f'<rect x="{x - 4}" y="{y + 15}" width="8" height="2.5" fill="{lens}"/>'
        f'<path d="M{x - 9},{y + 33} q9,6 18,0" fill="none" stroke="{lens}" stroke-width="2.4" stroke-linecap="round"/>'
    )
    return s


def tutela_logo(t: Theme, x: float, y: float) -> str:
    """A shield, since 'tutela' means guardianship."""
    return (
        f'<path d="M{x},{y - 4} l28,10 v20 c0,18 -12,30 -28,37 c-16,-7 -28,-19 -28,-37 v-20 z" '
        f'fill="{t.teal}" opacity=".16" stroke="{t.teal}" stroke-width="2"/>'
        f'<path d="M{x - 11},{y + 31} l8,8 l15,-17" fill="none" stroke="{t.teal}" stroke-width="3.2" '
        f'stroke-linecap="round" stroke-linejoin="round"/>'
    )


def card(t: Theme, p: Project, logo: str, accent: str) -> str:
    w, h = 620, 272
    body = "".join(
        f'<text x="40" y="{148 + i * 24}" font-family="{SANS}" font-size="15.5" fill="{t.text}">{escape(line)}</text>'
        for i, line in enumerate(p.lines)
    )
    chips = []
    cx = 40
    for name in p.stack:
        cw = 16 + len(name) * 7.4
        chips.append(
            f'<rect x="{cx}" y="{h - 52}" width="{cw:.0f}" height="26" rx="13" fill="{t.bg_to}" stroke="{t.panel_stroke}"/>'
            f'<text x="{cx + cw / 2:.1f}" y="{h - 34}" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{t.muted}">{escape(name)}</text>'
        )
        cx += cw + 8
    sw = 26 + len(p.status) * 7.2
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{escape(p.name)}: {escape(p.tagline)}">
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{t.panel}"/><stop offset="1" stop-color="{t.bg_to}"/>
  </linearGradient>
</defs>
<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="18" fill="url(#bg)" stroke="{t.panel_stroke}" stroke-width="1.5"/>
<rect x="1" y="30" width="3" height="60" rx="1.5" fill="{accent}"/>
{logo}
<text x="40" y="66" font-family="{SANS}" font-size="30" font-weight="700" letter-spacing="-.5" fill="{t.title}">{escape(p.name)}</text>
<text x="40" y="96" font-family="{MONO}" font-size="13" letter-spacing=".5" fill="{accent}">{escape(p.tagline)}</text>
<rect x="{w - sw - 30}" y="42" width="{sw:.0f}" height="26" rx="13" fill="{accent}" opacity=".14"/>
<circle cx="{w - sw - 16}" cy="55" r="4" fill="{accent}"><animate attributeName="opacity" values="1;.25;1" dur="2s" repeatCount="indefinite"/></circle>
<text x="{w - sw / 2 - 22:.1f}" y="60" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{accent}">{escape(p.status)}</text>
<line x1="40" y1="118" x2="{w - 40}" y2="118" stroke="{t.panel_stroke}"/>
{body}
{''.join(chips)}
</svg>
"""


DUDE = Project(
    slug="dude",
    name="DUDE",
    tagline="DUDE Understands Database Engines",
    lines=(
        "Open-source database manager for Windows, macOS, Linux.",
        "PostgreSQL first, then MySQL/MariaDB, SQL Server, Oracle.",
        "Workspaces are plain folders you can share through Git.",
    ),
    stack=(".NET 10", "Avalonia", "PostgreSQL", "SQL"),
    status="in development",
)

TUTELA = Project(
    slug="tutela",
    name="Tutela",
    tagline="Database access gateway for AI agents and devs",
    lines=(
        "Security-first, Kubernetes-native database gateway.",
        "SSO in, short-lived tokens out, guardrails on every query.",
        "Tamper-evident audit trail sealed into WORM storage.",
    ),
    stack=("Kubernetes", "Helm", "PostgreSQL", "React"),
    status="in development",
)


# --------------------------------------------------------------------------- stack

STACK = (
    ("DATA", ("SQL", "PostgreSQL", "Python", "Apache Spark", "AWS Glue")),
    ("BUILD", ("C# / .NET", "Kubernetes", "Helm", "Docker", "Git", "GitHub Actions")),
)


def stack(t: Theme) -> str:
    w, row_h = 1280, 58
    h = 34 + row_h * len(STACK)
    rows = []
    for r, (label, items) in enumerate(STACK):
        y = 24 + r * row_h
        rows.append(
            f'<text x="40" y="{y + 25}" font-family="{MONO}" font-size="13" letter-spacing="3" fill="{t.orange}">{label}</text>'
        )
        cx = 150
        for name in items:
            cw = 26 + len(name) * 8.6
            rows.append(
                f'<rect x="{cx}" y="{y}" width="{cw:.0f}" height="38" rx="19" fill="{t.panel}" stroke="{t.panel_stroke}" stroke-width="1.3"/>'
                f'<text x="{cx + cw / 2:.1f}" y="{y + 24.5}" text-anchor="middle" font-family="{SANS}" font-size="15" fill="{t.text}">{escape(name)}</text>'
            )
            cx += cw + 12
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Tech stack">
<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="18" fill="{t.bg_to}" stroke="{t.panel_stroke}" stroke-width="1.5"/>
{''.join(rows)}
</svg>
"""


def main() -> None:
    ASSETS.mkdir(exist_ok=True)
    for t in (DARK, LIGHT):
        write("banner", t, banner(t))
        write("card-dude", t, card(t, DUDE, dude_logo(t, 560, 150), t.orange))
        write("card-tutela", t, card(t, TUTELA, tutela_logo(t, 560, 140), t.teal))
        write("stack", t, stack(t))


if __name__ == "__main__":
    main()
