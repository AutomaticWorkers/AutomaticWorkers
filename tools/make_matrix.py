"""Generate animated Matrix 'digital rain' SVGs for the GitHub profile README.

Usage: python -I tools/make_matrix.py   (writes assets/matrix-header.svg, assets/matrix-footer.svg)
"""
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHARS = list("ｱｲｳｴｵｶｷｸｹｺｻｼｽｾｿﾀﾁﾂﾃﾄﾅﾆﾇﾈﾉﾊﾋﾌﾍﾎﾏﾐﾑﾒﾓﾔﾕﾖﾗﾘﾙﾚﾛﾜﾝ0123456789") + list("<>{}=+*:;$#")
FONT = "'MS Gothic','Hiragino Kaku Gothic Pro','Noto Sans Mono CJK JP','Courier New',monospace"


def rain(w, h, seed, step=18, fs=16, trail=(8, 22)):
    rnd = random.Random(seed)
    cols = []
    css = []
    for i, x in enumerate(range(6, w, step)):
        n = rnd.randint(*trail)
        dur = rnd.uniform(4.5, 11)
        delay = -rnd.uniform(0, dur)
        span = n * fs
        css.append(f"@keyframes f{i}{{from{{transform:translateY({-span}px)}}to{{transform:translateY({h + span}px)}}}}"
                   f".c{i}{{animation:f{i} {dur:.2f}s linear {delay:.2f}s infinite}}")
        glyphs = []
        for k in range(n):
            y = k * fs
            if k == n - 1:
                fill, op = "#D6FFE0", 1
            else:
                fill, op = "#00FF41", round(0.12 + 0.75 * (k / n), 2)
            ch = rnd.choice(CHARS)
            ch = {"<": "&lt;", ">": "&gt;"}.get(ch, ch)
            glyphs.append(f'<text x="{x}" y="{y}" fill="{fill}" fill-opacity="{op}">{ch}</text>')
        cols.append(f'<g class="c c{i}">{"".join(glyphs)}</g>')
    style = (
        f".c{{font-family:{FONT};font-size:{fs}px}}" + "".join(css)
    )
    return style, "".join(cols)


def uae_flag(x, y, w=36, h=18):
    s = h / 3
    return (f'<g transform="translate({x},{y})">'
            f'<rect width="{w}" height="{s}" fill="#00732F"/>'
            f'<rect y="{s}" width="{w}" height="{s}" fill="#FFFFFF"/>'
            f'<rect y="{2*s}" width="{w}" height="{s}" fill="#000000"/>'
            f'<rect width="{w*0.27:.1f}" height="{h}" fill="#FF0000"/>'
            f'<rect width="{w}" height="{h}" fill="none" stroke="#00FF41" stroke-opacity=".5"/></g>')


def header():
    w, h = 1000, 300
    style, cols = rain(w, h, seed=7)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<style>{style}
.t{{font-family:'Fira Code','Consolas','Courier New',monospace;fill:#00FF41;text-anchor:middle}}
.blink{{animation:blink 1s steps(1) infinite}}@keyframes blink{{50%{{opacity:0}}}}
.flick{{animation:flick 4s infinite}}@keyframes flick{{0%,92%,100%{{opacity:1}}94%{{opacity:.55}}96%{{opacity:1}}98%{{opacity:.7}}}}</style>
<defs>
<filter id="glow" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<radialGradient id="vig" cx="50%" cy="52%" r="55%"><stop offset="0" stop-color="#000" stop-opacity=".92"/><stop offset=".55" stop-color="#000" stop-opacity=".6"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>
</defs>
<rect width="{w}" height="{h}" fill="#000"/>
{cols}
<ellipse cx="{w/2}" cy="{h/2+4}" rx="430" ry="105" fill="url(#vig)"/>
<g class="flick" filter="url(#glow)">
<text class="t" x="{w/2}" y="148" font-size="56" font-weight="700" letter-spacing="4">ALEXANDR TOMILOV</text>
</g>
<text class="t" x="{w/2 - 22}" y="192" font-size="20" fill-opacity=".9">AI Engineer · IT Project Manager · Dubai</text>
{uae_flag(w/2 + 218, 177)}
<text class="t" x="{w/2}" y="232" font-size="15" fill-opacity=".75">&gt; wake up, recruiter... the matrix has you<tspan class="blink">_</tspan></text>
</svg>'''


def footer():
    w, h = 1000, 110
    style, cols = rain(w, h, seed=21, fs=14, step=16, trail=(4, 9))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<style>{style}</style>
<defs><linearGradient id="f" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0D1117" stop-opacity="1"/><stop offset=".45" stop-color="#0D1117" stop-opacity="0"/></linearGradient></defs>
<rect width="{w}" height="{h}" fill="#000"/>
{cols}
<rect width="{w}" height="{h}" fill="url(#f)"/>
</svg>'''


if __name__ == "__main__":
    out = ROOT / "assets"
    out.mkdir(exist_ok=True)
    (out / "matrix-header.svg").write_text(header(), encoding="utf-8")
    (out / "matrix-footer.svg").write_text(footer(), encoding="utf-8")
    for f in ("matrix-header.svg", "matrix-footer.svg"):
        print(f, (out / f).stat().st_size, "bytes")
