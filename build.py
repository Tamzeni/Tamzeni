"""Writes monder.pcap and draws the hero images in art/ from its bytes. Run: python3 build.py"""
import base64
from html import escape
from pathlib import Path

import packet as wire

ROOT = Path(__file__).parent
PACKET, SPANS = wire.build()
STEP = 2.2  # seconds each field stays marked
CYCLE = STEP * len(SPANS)
RED = len(SPANS) - 2  # the Ferrari line is marked in racing red
NAME, FIRST, LAST = 3, 4, len(SPANS) - 1  # spans: three headers, the name, the skills, the trailer

THEMES = {
    "light": dict(ink="#1f2328", muted="#59636e", faint="#a4adb6", rule="#d1d9e0", page="#ffffff", mark="#ffe27a", on="#1f2328"),
    "dark": dict(ink="#f0f6fc", muted="#9198a1", faint="#5b636d", rule="#30363d", page="#0d1117", mark="#ffd84d", on="#14110a"),
}


def font(name):
    return base64.b64encode((ROOT / "src" / name).read_bytes()).decode()


SANS, MONO = font("geist.woff2"), font("geist-mono.woff2")


def text(x, y, value, cls, size):
    return f'<text x="{x:g}" y="{y:g}" class="{cls}" font-size="{size}">{escape(value)}</text>'


def marked(i, rects, texts):
    """The highlighter for field i: its rectangles, and its text again in the colour that reads on them."""
    return f'<g class="mark{" red" if i == RED else ""}" style="animation-delay:{1.4 + i * STEP:.1f}s">{"".join(rects)}<g class="on">{"".join(texts)}</g></g>'


def dump(x0, y0, per_row, size, leading):
    """The bytes as a hex dump. Returns the plain drawing and, per field, its highlight parts."""
    ch = size * 0.6
    gap = ch if per_row == 16 else 0  # the usual split after eight bytes
    hex_x = lambda c: x0 + (6 + c * 3) * ch + (gap if c >= 8 else 0)
    asc_x = lambda c: x0 + (6 + per_row * 3 + 1 + c) * ch + gap
    out, parts = "", [([], []) for _ in SPANS]
    for row in range(0, len(PACKET), per_row):
        y = y0 + row // per_row * leading
        chunk = PACKET[row:row + per_row]
        cells = text(x0, y, f"{row:04x}", "mono faint", size)
        for c, byte in enumerate(chunk):
            header = not SPANS[2][3] <= row + c < SPANS[LAST][2]
            printable = 32 <= byte < 127
            cells += text(hex_x(c), y, f"{byte:02x}", "mono " + ("muted" if header else "ink"), size)
            cells += text(asc_x(c), y, chr(byte) if printable else "·", "mono " + ("ink" if printable and not header else "faint"), size)
        out += f'<g class="row" style="animation-delay:{row / per_row * .035:.2f}s">{cells}</g>'
        for (rects, texts), (_, _, start, end) in zip(parts, SPANS):
            a, b = max(start, row) - row, min(end, row + len(chunk)) - row
            if a >= b:
                continue
            top, h = y - leading * .5 - size * .36, leading - 1
            rects.append(f'<rect x="{hex_x(a)-3:.1f}" y="{top:.1f}" width="{hex_x(b-1)+2*ch-hex_x(a)+6:.1f}" height="{h}" rx="3"/>')
            rects.append(f'<rect x="{asc_x(a)-1:.1f}" y="{top:.1f}" width="{(b-a)*ch+2:.1f}" height="{h}" rx="3"/>')
            for c in range(a, b):
                texts.append(text(hex_x(c), y, f"{chunk[c]:02x}", "mono", size))
                texts.append(text(asc_x(c), y, chr(chunk[c]) if 32 <= chunk[c] < 127 else "·", "mono", size))
    return out, parts


def headline(parts):
    """The headline. It lights up together with the bytes it comes from."""
    parts[NAME][0].append('<rect x="-8" y="6" width="262" height="70" rx="6"/>')
    parts[NAME][1].append(text(-4, 64, "Monder", "name", 72))
    return text(-4, 64, "Monder", "name", 72)


def field(parts, i, x, y, w, size=17):
    label, value, *_ = SPANS[i]
    parts[i][0].append(f'<rect x="{x-8}" y="{y-15}" width="{w}" height="{size*2+7}" rx="4"/>')
    drawn = [(x, y, label, "sans muted", 12.5), (x, y + size + 3, value, "sans strong ink", size)]
    parts[i][1].extend(text(a, b, t, c.replace(" muted", "").replace(" ink", ""), s) for a, b, t, c, s in drawn)
    return "".join(text(*d) for d in drawn)


def header(parts, i, x, y, w):
    label, value, *_ = SPANS[i]
    line = f"{label}, {value}" if value else label
    parts[i][0].append(f'<rect x="{x-8}" y="{y-14.5}" width="{w}" height="20" rx="4"/>')
    parts[i][1].append(text(x, y, line, "sans", 13))
    return text(x, y, line, "sans muted", 13)


def wide():
    w, h = 860, 724
    rows, parts = dump(0, 192, 16, 13.5, 21)
    out = headline(parts) + text(0, 104, "I build software. My background is in security.", "sans muted", 21)
    out += f'<path d="M0 134H{w}M604 148V716" class="rule"/>'
    out += text(0, 160, f"monder.pcap, one packet, {len(PACKET)} bytes", "sans muted", 13) + text(628, 160, "Decoded", "sans muted", 13)
    for i in range(3):
        out += header(parts, i, 628, 192 + i * 21, 240)
    for n, i in enumerate(range(FIRST, LAST)):
        out += field(parts, i, 628, 267 + n * 46.5, 240)
    out += header(parts, LAST, 628, 700, 240)
    return out + rows + "".join(marked(i, *p) for i, p in enumerate(parts)), w, h


def tall():
    w, h = 400, 1004
    rows, parts = dump(0, 470, 12, 12, 16)
    out = headline(parts) + text(0, 100, "I build software.", "sans muted", 20) + text(0, 125, "My background is in security.", "sans muted", 20)
    out += f'<path d="M0 150H{w}M0 414H{w}" class="rule"/>'
    for n, i in enumerate(range(FIRST, LAST)):
        out += field(parts, i, n % 2 * 200, 178 + n // 2 * 48, 200, 17)
    out += text(0, 440, f"The same, as one packet of {len(PACKET)} bytes", "sans muted", 14)
    out += header(parts, LAST, 0, 990, 240)
    return out + rows + "".join(marked(i, *p) for i, p in enumerate(parts)), w, h


def svg(layout, theme):
    body, w, h = layout()
    c = THEMES[theme]
    on = 100 / len(SPANS)
    # When GitHub's own theme is set by hand, it rewrites every source with "prefers-color-scheme: dark" to match always. The
    # phone source is written without that space, so it is left alone and desktops keep the wide image. It can then differ
    # from the page's theme, so the phone images bring their own background.
    back = f'<rect x="-8" width="{w+16}" height="{h}" fill="{c["page"]}"/>' if layout is tall else ""
    css = f"""
@font-face{{font-family:S;src:url(data:font/woff2;base64,{SANS}) format("woff2");font-weight:100 900}}
@font-face{{font-family:M;src:url(data:font/woff2;base64,{MONO}) format("woff2");font-weight:100 900}}
.sans,.name{{font-family:S,system-ui,sans-serif}}.mono{{font-family:M,ui-monospace,monospace;font-variant-ligatures:none}}
.name{{font-weight:600;letter-spacing:-3.500px;fill:{c['ink']}}}.strong{{font-weight:500}}
svg .on .name{{fill:{c['on']}}}
.ink{{fill:{c['ink']}}}.muted{{fill:{c['muted']}}}.faint{{fill:{c['faint']}}}.rule{{stroke:{c['rule']}}}
.mark{{opacity:0;animation:mark {CYCLE:g}s linear infinite}}.mark rect{{fill:{c['mark']}}}.on text{{fill:{c['on']}}}
.red rect{{fill:#d40000}}.red .on text{{fill:#fff}}
.row{{animation:row .4s ease-out backwards}}
@keyframes row{{from{{opacity:0}}}}
@keyframes mark{{0%{{opacity:0}}{on*.08:.2f}%,{on*.96:.2f}%{{opacity:1}}{on*1.04:.2f}%,100%{{opacity:0}}}}
@media (prefers-reduced-motion:reduce){{.row,.mark{{animation:none}}}}"""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-8 0 {w+16} {h}" width="{w+16}" height="{h}">'
            f"<title>Monder, decoded from a network packet</title><style>{css}</style>{back}{body}</svg>\n")


if __name__ == "__main__":
    (ROOT / "monder.pcap").write_bytes(wire.pcap(PACKET))
    for name, layout in (("wide", wide), ("tall", tall)):
        for theme in THEMES:
            out = ROOT / "art" / f"packet-{name}-{theme}.svg"
            out.write_text(svg(layout, theme))
            print(out.name, f"{out.stat().st_size // 1024} KB")
