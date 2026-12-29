"""Generate the ASCII banner and terminal-style pinned-repo cards.

Run: python scripts/make_pin_cards.py  (writes banner.svg and pins/*.svg)
Edit PINS below when you change your pinned repos.
"""
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
FONT = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
BG, BORDER, MUTED, TEXT = "#0d1117", "#30363d", "#7d8590", "#c9d1d9"

LANG_COLORS = {"TypeScript": "#3178c6", "Rust": "#dea584", "Python": "#3572A5"}

PINS = [
    ("ZeroGravity", "TypeScript", "", None),
    ("phobic", "Rust",
     "A coding agent that runs entirely on your own computer, as a desktop app "
     "and in the terminal. Open models, a refusal switch, and protection that "
     "doesn't depend on the model.", None),
    ("libertas", "Python", "", None),
    ("MailShark", "TypeScript", "", None),
    ("Citadel", "Python", "", None),
    ("SeatRelay", "TypeScript", "", "HirthikBalaji/Bharath-Build-2026-First-Commit"),
]

# 5x7 pixel font for the LED-matrix banner
PIXELS = {
    "J": ["..###", "...#.", "...#.", "...#.", "#..#.", "#..#.", ".##.."],
    "Y": ["#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."],
    "O": [".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "T": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
    "H": ["#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "I": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "#####"],
    "R": ["####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"],
}


def wrap(text, width):
    lines, cur = [], ""
    for word in text.split():
        if len(cur) + len(word) + 1 > width:
            lines.append(cur)
            cur = word
        else:
            cur = f"{cur} {word}".strip()
    if cur:
        lines.append(cur)
    return lines


def banner():
    word, cell, gap, pad = "JYOTHIR", 14, 2, 1  # pad = blank columns around text
    cols = len(word) * 6 - 1 + pad * 2
    rows = 7 + pad * 2
    mx, my = 40, 36
    w = cols * cell + mx * 2
    h = rows * cell + my * 2 + 30
    off, on = [], []
    for r in range(rows):
        for c in range(cols):
            lit = False
            tr, tc = r - pad, c - pad
            if 0 <= tr < 7 and 0 <= tc and tc % 6 < 5:
                ch = tc // 6
                if ch < len(word):
                    lit = PIXELS[word[ch]][tr][tc % 6] == "#"
            x, y = mx + c * cell, my + r * cell
            sz = cell - gap
            rect = f'<rect x="{x}" y="{y}" width="{sz}" height="{sz}" rx="3"/>'
            (on if lit else off).append(rect)
    cy = h - 26
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="{FONT}">
<defs>
<linearGradient id="g" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{w}" y2="0">
<stop offset="0" stop-color="#3fb950"/><stop offset="0.55" stop-color="#22d3ee"/><stop offset="1" stop-color="#a371f7"/>
</linearGradient>
<filter id="glow" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>
<rect width="{w}" height="{h}" rx="14" fill="{BG}"/>
<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="14" fill="none" stroke="{BORDER}"/>
<g fill="#161b22">{"".join(off)}</g>
<g fill="url(#g)" filter="url(#glow)">{"".join(on)}
<animate attributeName="opacity" values="1;0.82;1" dur="3s" repeatCount="indefinite"/></g>
<text x="{mx}" y="{cy}" font-size="14"><tspan fill="#3fb950">jyothir@github</tspan><tspan fill="{MUTED}">:~$ </tspan><tspan fill="{TEXT}">cat readme.txt</tspan></text>
<rect x="{mx + 268}" y="{cy - 12}" width="8" height="15" fill="{TEXT}"><animate attributeName="opacity" values="1;1;0;0" dur="1s" repeatCount="indefinite"/></rect>
</svg>'''


def card(name, lang, desc, fork):
    w, h = 400, 168
    color = LANG_COLORS.get(lang, MUTED)
    body = wrap(desc, 52)[:4] if desc else ["// no description. the code speaks for itself."]
    body_color = TEXT if desc else MUTED
    lines = ""
    y = 82
    if fork:
        lines += f'<text x="18" y="{y - 18}" fill="{MUTED}" font-size="11">⑂ forked from {escape(fork)}</text>'
    for ln in body:
        lines += f'<text x="18" y="{y}" fill="{body_color}" font-size="12">{escape(ln)}</text>'
        y += 17
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="{FONT}">
<rect width="{w}" height="{h}" rx="10" fill="{BG}"/>
<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="10" fill="none" stroke="{BORDER}"/>
<line x1="0" y1="28" x2="{w}" y2="28" stroke="{BORDER}"/>
<circle cx="16" cy="14" r="4.5" fill="#ff5f56"/><circle cx="30" cy="14" r="4.5" fill="#ffbd2e"/><circle cx="44" cy="14" r="4.5" fill="#27c93f"/>
<text x="{w/2}" y="18" fill="{MUTED}" font-size="11" text-anchor="middle">~/repos/{escape(name)}</text>
<text x="18" y="52" font-size="15" font-weight="700"><tspan fill="#3fb950">❯ </tspan><tspan fill="#58a6ff">{escape(name)}</tspan></text>
{lines}
<circle cx="24" cy="{h-18}" r="5" fill="{color}"/>
<text x="34" y="{h-14}" fill="{MUTED}" font-size="11">{lang}</text>
<rect x="{w-84}" y="{h-32}" width="70" height="24" rx="6" fill="#238636" stroke="#2ea043"/><text x="{w-49}" y="{h-16}" fill="#ffffff" font-size="12" font-weight="600" text-anchor="middle">Open ↗</text>
</svg>'''


def prompt(cmd, w=420):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="34" viewBox="0 0 {w} 34" font-family="{FONT}">
<rect width="{w}" height="34" rx="6" fill="{BG}"/>
<text x="12" y="22" font-size="14"><tspan fill="#3fb950">jyothir@github</tspan><tspan fill="{MUTED}">:~$ </tspan><tspan fill="{TEXT}">{escape(cmd)}</tspan><tspan fill="{TEXT}"> ▌<animate attributeName="opacity" values="1;1;0;0" dur="1s" repeatCount="indefinite"/></tspan></text>
</svg>'''


if __name__ == "__main__":
    (ROOT / "pins" / "prompt-pinned.svg").write_text(prompt("ls ~/repos --pinned"), encoding="utf-8")
    (ROOT / "pins" / "prompt-latest.svg").write_text(prompt("git log -1 --all-repos"), encoding="utf-8")
    out = ROOT / "pins"
    out.mkdir(exist_ok=True)
    for p in PINS:
        (out / f"{p[0]}.svg").write_text(card(*p), encoding="utf-8")
    print("wrote", len(PINS), "cards")
