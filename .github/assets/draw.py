"""README drawings for orca-warp-theme, in the telchine drawing-sheet style (github.com/telchine/.github).

python3 draw.py <Geist.woff2> <GeistMono.woff2> writes the SVGs and, with Chrome on macOS, 2x PNGs.
Colours come from terminal/warp-dark.json and the terminal text is set in the plugin's own Hack.
"""
import base64, json, os, subprocess, sys, tempfile

BG, INK = "#1b3a82", "#ffffff"
SANS = "'Geist', system-ui, sans-serif"
MONO = "'Geist Mono', ui-monospace, monospace"
HACK = "'Hack', ui-monospace, monospace"
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
C = json.load(open(os.path.join(ROOT, "terminal", "warp-dark.json")))["terminal"]
NAMES = ["black", "red", "green", "yellow", "blue", "magenta", "cyan", "white"]


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def t(x, y, s, size=13, font=MONO, weight=500, anchor="start", op=1, ls=0, fill=INK):
    return (f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'fill-opacity="{op}" text-anchor="{anchor}" letter-spacing="{ls}">{s}</text>')


def line(x1, y1, x2, y2, w=1.5, op=1, dash=None, arrows=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    m = "".join(f' marker-{e}="url(#ar)"' for e in arrows.split() if e)
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{INK}" stroke-width="{w}" stroke-opacity="{op}"{d}{m}/>'


def label_gap(x, y, s, size=11, w=None):
    w = w or len(s) * size * 0.62 + 16
    return f'<rect x="{x - w / 2}" y="{y - size}" width="{w}" height="{size + 8}" fill="{BG}"/>' + t(x, y + 2, s, size, anchor="middle", ls=1.6)


CENTRE = "24 7 4 7"


def sheet(W, H, cols, rows):
    defs = ('<defs><pattern id="g" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="#fff" stroke-opacity="0.08" stroke-width="1"/></pattern>'
            '<pattern id="h" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><path d="M0 0V10" stroke="#fff" stroke-width="2" stroke-opacity="0.75"/></pattern>'
            '<marker id="ar" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 1L10 5L0 9Z" fill="#fff"/></marker>'
            '<path id="lab" d="M 104 300 A 186 186 0 0 0 476 300"/></defs>')
    b = [defs, f'<rect width="{W}" height="{H}" fill="{BG}"/><rect width="{W}" height="{H}" fill="url(#g)"/>']
    b.append(f'<rect x="20" y="20" width="{W - 40}" height="{H - 40}" fill="none" stroke="#fff" stroke-width="2.5"/>')
    b.append(f'<rect x="36" y="36" width="{W - 72}" height="{H - 72}" fill="none" stroke="#fff" stroke-width="1" stroke-opacity="0.8"/>')
    for i in range(cols):
        x0 = 36 + i * (W - 72) / cols
        if i:
            b += [line(x0, 20, x0, 36), line(x0, H - 36, x0, H - 20)]
        cx = x0 + (W - 72) / cols / 2
        b += [t(cx, 32, str(i + 1), 10, anchor="middle", op=0.8), t(cx, H - 24, str(i + 1), 10, anchor="middle", op=0.8)]
    for i, L in enumerate("ABCD"[:rows]):
        y0 = 36 + i * (H - 72) / rows
        if i:
            b += [line(20, y0, 36, y0), line(W - 36, y0, W - 20, y0)]
        cy = y0 + (H - 72) / rows / 2 + 4
        b += [t(28, cy, L, 10, anchor="middle", op=0.8), t(W - 28, cy, L, 10, anchor="middle", op=0.8)]
    return b


def title_block(b, x0, y0, x1, y1, title, dwg, sheet_no):
    b.append(f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="{BG}" stroke="#fff" stroke-width="1.5"/>')
    b += [line(x0, y0 + 62, x1, y0 + 62, 1), line(x0 + 116, y0 + 62, x0 + 116, y1, 1), line(x0 + 180, y0 + 62, x0 + 180, y1, 1)]
    b.append(t(x0 + 10, y0 + 18, "TITLE", 9, op=0.7, ls=1.5))
    b.append(t(x0 + 10, y0 + 48, title, 24, SANS, 600, ls=-0.8))
    b.append(t(x1 - 10, y0 + 18, "telchine/orca-warp-theme", 9, anchor="end", op=0.7, ls=0.5))
    for xx, lab, val in ((x0 + 10, "DWG. NO.", dwg), (x0 + 126, "SCALE", "1:1"), (x0 + 190, "SHEET", sheet_no)):
        b.append(t(xx, y0 + 78, lab, 9, op=0.7, ls=1.5))
        b.append(t(xx, y0 + 100, val, 13))


def svg(W, H, b):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{"".join(b)}</svg>'


def banner():
    W, H = 1200, 600
    b = sheet(W, H, 6, 3)
    CX, CY = 290, 300
    b.append(t(64, 84, "FIG. 1 · THE PALETTE", 11, op=0.75, ls=2.4))
    b += [f'<circle cx="{CX}" cy="{CY}" r="212" fill="none" stroke="#fff" stroke-width="5"/>',
          f'<circle cx="{CX}" cy="{CY}" r="196" fill="none" stroke="#fff" stroke-width="1" stroke-opacity="0.6"/>']
    # the sixteen colours, drafted as a ring of segments: normal outside, bright inside
    import math
    for ring, (r0, r1, pre) in enumerate(((140, 168, ""), (110, 136, "bright"))):
        for i, n in enumerate(NAMES):
            key = pre + n.capitalize() if pre else n
            a0, a1 = math.radians(-90 + i * 45 + 1.4), math.radians(-90 + (i + 1) * 45 - 1.4)
            p = lambda r, a: f"{CX + r * math.cos(a):.2f} {CY + r * math.sin(a):.2f}"
            d = f"M {p(r1, a0)} A {r1} {r1} 0 0 1 {p(r1, a1)} L {p(r0, a1)} A {r0} {r0} 0 0 0 {p(r0, a0)} Z"
            b.append(f'<path d="{d}" fill="{C[key]}" stroke="#fff" stroke-width="1.5"/>')
    # the window, drafted in the middle
    wx, wy, ww, wh = CX - 70, CY - 52, 140, 104
    b.append(f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="8" fill="{C["background"]}" stroke="#fff" stroke-width="2.5"/>')
    b.append(line(wx, wy + 20, wx + ww, wy + 20, 1.5))
    for i in range(3):
        b.append(f'<circle cx="{wx + 14 + i * 13}" cy="{wy + 10}" r="3.6" fill="none" stroke="#fff" stroke-width="1.3"/>')
    b.append(t(wx + 14, wy + 50, "❯", 20, HACK, 700, fill=C["green"]))
    b.append(f'<rect x="{wx + 36}" y="{wy + 34}" width="11" height="20" fill="{C["cursor"]}"/>')
    b.append(t(wx + 14, wy + 80, "hack 13", 13, HACK, 400, fill=C["foreground"], op=0.85))
    b += [line(CX - 200, CY, CX - 74, CY, 1, 0.7, CENTRE), line(CX + 74, CY, CX + 200, CY, 1, 0.7, CENTRE)]
    b.append(f'<text font-family="{MONO}" font-size="13" font-weight="500" fill="#fff" letter-spacing="5"><textPath href="#lab" startOffset="50%" text-anchor="middle">16 COLOURS · 1 FONT</textPath></text>')

    X = 640
    b.append(t(X, 112, "DWG. TEL-WT · FIG. 1", 12, op=0.75, ls=2.4))
    b.append(t(X - 3, 196, "warp theme", 76, SANS, 600, ls=-3))
    b += [line(X, 218, X, 242, 1.2, 0.8), line(X + 400, 218, X + 400, 242, 1.2, 0.8)]
    b.append(line(X, 232, X + 400, 232, 1.2, 1, None, "start end"))
    b.append(label_gap(X + 200, 235, "ORCA PLUGIN", 11, 124))
    for i, s in enumerate(["Warp's default Dark colours and its Hack", "font, for Orca's terminal. Measured from", "Warp itself, not guessed."]):
        b.append(t(X, 288 + i * 27, s, 18, SANS, 400, op=0.92))
    b.append(t(X, 410, "NOTES", 11, op=0.75, ls=2.4))
    b.append(line(X, 418, X + 230, 418, 1, 0.6))
    for i, s in enumerate(["1. INSTALL THE PLUGIN.", "2. PICK WARP DARK.", "3. PICK HACK, 13 PT.", "4. KEEP WORKING."]):
        b.append(t(X, 440 + i * 21, s.replace(" ", "&#160;"), 12.5, op=0.95, ls=0.6))
    title_block(b, 900, 440, W - 36, H - 36, "warp theme", "TEL-WT", "1 OF 3")
    return svg(W, H, b)


# a terminal session, as (colour key or None, bold, text) runs per line
P = [("cyan", 1, "~/orca-warp-theme"), (None, 0, " "), ("magenta", 0, "git:(main)"), (None, 0, " "), ("green", 1, "❯"), (None, 0, " ")]
SESSION = [
    P + [(None, 0, "git log --oneline --graph -4")],
    [("red", 0, "*"), (None, 0, " "), ("yellow", 0, "6be189f"), (None, 0, " ("), ("brightCyan", 1, "HEAD -> "), ("green", 1, "main"), (None, 0, ", "), ("red", 1, "origin/main"), (None, 0, ") Warp Dark and Hack")],
    [("red", 0, "*"), (None, 0, " "), ("yellow", 0, "a41c0d2"), (None, 0, " Measure the palette from Warp")],
    [("red", 0, "*"), (None, 0, " "), ("yellow", 0, "1f9e7b5"), (None, 0, " "), ("brightYellow", 1, "(tag: v0.1.0)"), (None, 0, " Bundle the four Hack faces")],
    [],
    P + [(None, 0, "git diff --stat")],
    [(None, 0, " README.md                 | 42 "), ("green", 0, "++++++++++++++"), ("red", 0, "-----")],
    [(None, 0, " terminal/warp-dark.json   |  4 "), ("green", 0, "++"), ("red", 0, "--")],
    [(None, 0, " 2 files changed, "), ("green", 0, "30 insertions(+)"), (None, 0, ", "), ("red", 0, "16 deletions(-)")],
    [],
    P + [(None, 0, "ls")],
    [("blue", 1, ".github/"), (None, 0, "  "), ("blue", 1, "fonts/"), (None, 0, "  "), ("blue", 1, "terminal/"), (None, 0, "  LICENSE  README.md  "), ("yellow", 0, "orca-plugin.json")],
    [],
    P + [(None, 0, "npm test")],
    [(None, 0, " "), ("green", 1, "✓"), (None, 0, " every colour is a hex")],
    [(None, 0, " "), ("green", 1, "✓"), (None, 0, " four faces load")],
    [(None, 0, " "), ("red", 1, "✗"), (None, 0, " guessed colours match Warp "), ("brightRed", 1, "expected #c13d2c, got #ff0000")],
    [],
    P,
]
SELECT = (1, 38, 56)  # line, first column, last column


def terminal(b, x, y, fs=14):
    cw, lh, pad = fs * 0.602, fs * 1.5, 18
    cols = 74
    w, h = cols * cw + 2 * pad, len(SESSION) * lh + 2 * pad + 30
    b.append(f'<rect x="{x + 10}" y="{y + 14}" width="{w}" height="{h}" rx="10" fill="#0d1b3d" fill-opacity="0.55"/>')
    b.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{C["background"]}" stroke="#fff" stroke-width="2"/>')
    b.append(f'<line x1="{x}" y1="{y + 30}" x2="{x + w}" y2="{y + 30}" stroke="#ffffff" stroke-opacity="0.08"/>')
    for i, col in enumerate(("#ff5f57", "#febc2e", "#28c840")):
        b.append(f'<circle cx="{x + 18 + i * 18}" cy="{y + 15}" r="5.5" fill="{col}"/>')
    b.append(t(x + w / 2, y + 19.5, "orca-warp-theme · zsh", 11.5, SANS, 500, anchor="middle", fill=C["foreground"], op=0.55))
    ox, oy = x + pad, y + 30 + pad
    ln, c0, c1 = SELECT
    b.append(f'<rect x="{ox + c0 * cw}" y="{oy + ln * lh}" width="{(c1 - c0) * cw}" height="{lh}" fill="{C["selectionBackground"]}"/>')
    for i, runs in enumerate(SESSION):
        col, spans = 0, []
        for key, bold, s in runs:
            fill = C[key] if key else C["foreground"]
            spans.append(f'<tspan x="{ox + col * cw:.2f}" fill="{fill}" font-weight="{700 if bold else 400}">{esc(s)}</tspan>')
            col += len(s)
        if spans:
            b.append(f'<text y="{oy + i * lh + lh * 0.72:.2f}" font-family="{HACK}" font-size="{fs}" xml:space="preserve">{"".join(spans)}</text>')
        if i == len(SESSION) - 1:
            cx = ox + col * cw
            b.append(f'<rect x="{cx}" y="{oy + i * lh + 2}" width="{cw}" height="{lh - 4}" fill="{C["cursor"]}"/>')
    return w, h, cw, lh, ox, oy


def screen():
    W, H = 1200, 680
    b = sheet(W, H, 6, 3)
    b.append(t(64, 84, "FIG. 2 · A SESSION IN WARP DARK", 11, op=0.75, ls=2.4))
    x, y = 72, 112
    w, h, cw, lh, ox, oy = terminal(b, x, y)
    X = x + w + 44

    ex = x + w + 14

    def row_end(i):
        return ox + sum(len(r[2]) for r in SESSION[i]) * cw

    def callout(row, ty, label, value, px=None):
        py = oy + row * lh + lh / 2
        px = px if px is not None else row_end(row) + 10
        b.append(f'<circle cx="{px}" cy="{py}" r="3.5" fill="#fff"/>')
        b.append(f'<path d="M {px} {py} L {ex} {py} L {X - 20} {ty - 5} L {X - 8} {ty - 5}" fill="none" stroke="#fff" stroke-width="1.2" stroke-opacity="0.85"/>')
        b.append(f'<rect x="{X}" y="{ty - 16}" width="22" height="22" fill="{value}" stroke="#fff" stroke-width="1.5"/>')
        b.append(t(X + 32, ty - 6, label, 10, op=0.75, ls=1.8))
        b.append(t(X + 32, ty + 9, value, 14, HACK, 400))

    callout(1, 170, "SELECTION", C["selectionBackground"])
    callout(2, 236, "TEXT", C["foreground"])
    callout(4, 302, "BACKGROUND", C["background"], ox + 20 * cw)
    callout(16, 404, "BRIGHT RED", C["brightRed"])
    callout(18, 470, "CURSOR", C["cursor"], row_end(18) + cw + 10)

    yd = y + h + 26
    b += [line(x, y + h + 8, x, yd + 10, 1.2, 0.8), line(x + w, y + h + 8, x + w, yd + 10, 1.2, 0.8)]
    b.append(line(x, yd, x + w, yd, 1.2, 1, None, "start end"))
    b.append(label_gap(x + w / 2, yd - 3, "HACK · 74 COLUMNS", 10.5, 170))
    title_block(b, 900, H - 36 - 124, W - 36, H - 36, "warp theme", "TEL-WT", "2 OF 3")
    return svg(W, H, b)


def palette():
    W, H = 1200, 470
    b = sheet(W, H, 6, 2)
    b.append(t(64, 84, "FIG. 3 · ANSI PALETTE", 11, op=0.75, ls=2.4))
    x0, sw, gap, sh = 150, 112, 8, 78
    for r, (label, pre) in enumerate((("NORMAL", ""), ("BRIGHT", "bright"))):
        yy = 128 + r * (sh + 52)
        b.append(t(x0 - 18, yy + sh / 2 + 4, label, 10.5, anchor="end", op=0.75, ls=2))
        for i, n in enumerate(NAMES):
            key = pre + n.capitalize() if pre else n
            xx = x0 + i * (sw + gap)
            ink = "#121212" if n in ("white",) or (n in ("green", "yellow", "cyan") and not pre) else "#ffffff"
            b.append(f'<rect x="{xx}" y="{yy}" width="{sw}" height="{sh}" fill="{C[key]}" stroke="#fff" stroke-width="1.5"/>')
            b.append(t(xx + 10, yy + 20, str(i + 8 * r), 10, HACK, 700, fill=ink, op=0.8))
            b.append(t(xx + 10, yy + sh - 12, C[key], 13, HACK, 400, fill=ink))
            if r == 0:
                b.append(t(xx + sw / 2, yy - 12, n.upper(), 10, anchor="middle", op=0.8, ls=1.8))
    yy = 128 + 2 * (sh + 52) - 4
    b.append(line(x0, yy - 18, x0 + 8 * sw + 7 * gap, yy - 18, 1, 0.5, CENTRE))
    for i, (label, key) in enumerate((("BACKGROUND", "background"), ("TEXT", "foreground"), ("CURSOR", "cursor"), ("SELECTION", "selectionBackground"))):
        xx = x0 + i * 2 * (sw + gap)
        b.append(f'<rect x="{xx}" y="{yy}" width="34" height="34" fill="{C[key]}" stroke="#fff" stroke-width="1.5"/>')
        b.append(t(xx + 46, yy + 12, label, 10, op=0.75, ls=1.8))
        b.append(t(xx + 46, yy + 30, C[key], 14, HACK, 400))
    return svg(W, H, b)


def render(name, content, fonts):
    path = os.path.join(HERE, f"{name}.svg")
    open(path, "w").write(content)
    chrome = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    if not fonts or not os.path.exists(chrome):
        return
    W, H = (int(v) for v in content.split('width="', 1)[1].split('" height="', 1)[0:1] + [content.split('" height="', 1)[1].split('"', 1)[0]])
    faces = [("Geist", fonts[0], "100 900", "normal"), ("Geist Mono", fonts[1], "100 900", "normal")]
    for f, wt, st in (("regular", "400", "normal"), ("bold", "700", "normal"), ("italic", "400", "italic"), ("bolditalic", "700", "italic")):
        faces.append(("Hack", os.path.join(ROOT, "fonts", f"hack-{f}.woff2"), wt, st))
    face = "".join(f"@font-face{{font-family:'{fam}';src:url(data:font/woff2;base64,{base64.b64encode(open(f, 'rb').read()).decode()}) format('woff2');font-weight:{wt};font-style:{st}}}"
                   for fam, f, wt, st in faces)
    with tempfile.TemporaryDirectory() as d:
        html = os.path.join(d, "p.html")
        open(html, "w").write(f"<!DOCTYPE html><meta charset=utf-8><style>{face}html,body{{margin:0;background:{BG}}}svg{{display:block}}</style>{content}")
        subprocess.run([chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--window-size={W},{H}", "--force-device-scale-factor=2",
                        "--virtual-time-budget=2000", f"--screenshot={os.path.join(HERE, name + '.png')}", "file://" + html], check=True, capture_output=True)


if __name__ == "__main__":
    fonts = sys.argv[1:3]
    render("banner", banner(), fonts)
    render("terminal", screen(), fonts)
    render("palette", palette(), fonts)
