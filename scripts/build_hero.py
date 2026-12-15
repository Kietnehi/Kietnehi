"""Build the animated banner and the open-source cards (dark and light)."""
from pathlib import Path
from xml.sax.saxutils import escape

ASSETS = Path(__file__).resolve().parents[1] / "assets"
SANS = '"Geist","Inter",system-ui,-apple-system,"Segoe UI",sans-serif'
MONO = '"Geist Mono","JetBrains Mono",ui-monospace,SFMono-Regular,Menlo,monospace'
THEMES = {
    "dark": dict(surface="#141413", inset="#1c1b19", border="#262524", strong="#3a3836", text="#f5f5f4",
                 body="#d6d3d1", muted="#a8a29e", accent="#fb923c", accent_text="#fdba74", deep="#9e5022"),
    "light": dict(surface="#ffffff", inset="#f5f5f4", border="#e7e5e4", strong="#d6d3d1", text="#1c1917",
                  body="#44403c", muted="#736c67", accent="#ea580c", accent_text="#c2410c", deep="#fdba74"),
}
# Typed one after another in the banner.
PHRASES = [
    "Deep learning for computer vision",
    "Full-stack developer @ IGS Group",
    "IT student @ Saigon University",
    "Open-source contributor",
    "Top 32/220, HackAIThon 2026",
]
# slug, title, reference line, what changed
PULLS = [
    ("kaggle-cli", "Kaggle CLI", "PR #1262 merged", "Pinned versions fetch the right output"),
    ("nnunet", "nnU-Net", "PR #3098 merged", "Training works without Triton"),
    ("vieneu-pronunciation", "VieNeu-TTS", "PR #231 merged", "Custom pronunciation in v3 Turbo"),
    ("vieneu-cloning", "VieNeu-TTS", "PRs #230 #232 merged", "Safer voice cloning, clearer install"),
]
K_STEM = "M 379 210 C 378 212, 378 435, 380 436 C 380 436, 386 427, 393 417 C 412 388, 422 374, 444 350 L 452 341 452 276 C 452 227, 452 211, 451 210 C 449 208, 381 208, 379 210 M 618 335 C 539 341, 487 360, 443 396 C 421 415, 400 440, 384 466 L 378 475 378 487 C 378 494, 378 498, 379 499 C 381 501, 449 501, 451 499 C 451 498, 452 494, 453 490 C 458 459, 473 429, 495 405 C 524 375, 568 353, 624 340 C 639 336, 636 333, 618 335"
K_ARM = "M 585 213 C 514 284, 465 335, 433 371 C 421 385, 422 385, 439 372 C 469 346, 506 329, 544 322 C 565 318, 577 314, 589 306 C 601 298, 689 211, 688 209 C 687 208, 673 208, 638 208 L 590 208 585 213"
K_DOT = "M 646 315 C 637 320, 632 331, 637 340 C 642 350, 653 354, 663 350 C 679 344, 679 322, 663 314 C 660 312, 650 313, 646 315"
K_LEG = "M 543 378 C 536 379, 523 386, 514 393 C 504 401, 495 410, 495 412 C 495 413, 514 433, 538 457 L 580 500 629 500 C 663 500, 677 500, 678 499 C 679 497, 563 383, 557 380 C 553 378, 548 377, 543 378"
STILL = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"


def typing():
    """Each phrase is uncovered by a surface-coloured block that steps right, cursor on its edge."""
    css, svg = [], []
    slot = 100 / len(PHRASES)
    for i, phrase in enumerate(PHRASES):
        count, width = len(phrase), len(phrase) * 11.6
        start = i * slot
        typed, held, gone = start + slot * .36, start + slot * .84, start + slot * .97
        end = start + slot
        before = "" if i == 0 else f"0%,{start - .01:.2f}%{{opacity:0}}"
        after = "" if i == len(PHRASES) - 1 else f"{end:.2f}%,100%{{opacity:0}}"
        css.append(f"@keyframes show{i}{{{before}{start:.2f}%,{end - .01:.2f}%{{opacity:1}}{after}}}")
        css.append(
            f"@keyframes type{i}{{0%,{start:.2f}%{{transform:translateX(0);animation-timing-function:steps({count})}}"
            f"{typed:.2f}%,{held:.2f}%{{transform:translateX({width:.1f}px);animation-timing-function:steps({count})}}"
            f"{gone:.2f}%,100%{{transform:translateX(0)}}}}")
        css.append(f".s{i}{{opacity:{int(i == 0)};animation:show{i} 22s step-end infinite}}"
                   f".t{i}{{transform:translateX({width:.1f}px);animation:type{i} 22s infinite}}")
        svg.append(f'<g class="s{i}"><text class="mono" x="48" y="194" font-size="19" fill="BODY" '
                   f'textLength="{width:.1f}">{escape(phrase)}</text>'
                   f'<g class="t{i}"><rect x="48" y="174" width="400" height="28" fill="SURFACE"/>'
                   f'<rect class="blink" x="50" y="176" width="9" height="22" fill="ACCENT"/></g></g>')
    return "".join(css), "\n".join(svg)


def network():
    layers = [(470, (72, 124, 176, 228)), (526, (48, 99, 150, 201, 252)), (580, (94, 150, 206))]
    edges = [(x1, a, x2, b) for (x1, ys), (x2, zs) in zip(layers, layers[1:]) for a in ys for b in zs]
    edges += [(580, y, 624, 150) for y in layers[-1][1]]
    out = ['<g stroke="STRONG" stroke-width="1">']
    out += [f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}"/>' for a, b, c, d in edges]
    out.append('</g><g fill="none" stroke="ACCENT" stroke-width="2.2" stroke-linecap="round">')
    routes = [(0, 1, 0), (1, 0, 1), (2, 3, 2), (3, 2, 1), (0, 2, 2), (3, 4, 2), (1, 3, 0), (2, 1, 1)]
    for i, (a, b, c) in enumerate(routes):
        pts = [(470, layers[0][1][a]), (526, layers[1][1][b]), (580, layers[2][1][c]), (624, 150)]
        out.append(f'<polyline class="flow" style="animation-delay:{i * .35 - 2.8:.2f}s" pathLength="100" points="'
                   + " ".join(f"{x},{y}" for x, y in pts) + '"/>')
    out.append("</g>")
    for i, (x, ys) in enumerate(layers):
        for j, y in enumerate(ys):
            out.append(f'<circle class="node" style="animation-delay:{i * .5 + j * .35 - 3:.2f}s" cx="{x}" cy="{y}" r="6" '
                       'fill="SURFACE" stroke="MUTED" stroke-width="1.6"/>')
    return "\n".join(out)


def pixels():
    out = []
    for col in range(24):
        for row in range(3):
            delay = (col * .11 + row * .23 + (col * 7 + row * 5) % 6 * .13) - 4
            out.append(f'<rect class="px" style="animation-delay:{delay:.2f}s" x="{48 + col * 16}" y="{220 + row * 16}" '
                       'width="12" height="12" rx="2.5" fill="INSET"/>')
    return "\n".join(out)


def paint(svg, theme):
    for name, value in (("ACCENTTEXT", "accent_text"), ("ACCENT", "accent"), ("SURFACE", "surface"), ("INSET", "inset"),
                        ("STRONG", "strong"), ("BORDER", "border"), ("MUTED", "muted"), ("BODY", "body"),
                        ("DEEP", "deep"), ("INK", "text")):
        svg = svg.replace(name, THEMES[theme][value])
    return svg


def hero():
    css, typed = typing()
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="846" height="300" viewBox="0 0 846 300" role="img">
<title>Phu Kiet</title>
<desc>Deep learning for computer vision. A small neural network feeds a detector that scans the K logo.</desc>
<style>.sans{{font-family:{SANS}}}.mono{{font-family:{MONO}}}
.blink{{animation:blink 1s step-end infinite}}@keyframes blink{{50%{{opacity:0}}}}
.flow{{stroke-dasharray:14 106;stroke-dashoffset:14;animation:flow 2.8s linear infinite}}@keyframes flow{{to{{stroke-dashoffset:-106}}}}
.node{{animation:node 2.8s ease-in-out infinite}}@keyframes node{{0%,45%,100%{{fill:SURFACE;stroke:MUTED}}18%{{fill:ACCENT;stroke:ACCENT}}}}
.px{{animation:px 4s ease-in-out infinite}}@keyframes px{{0%,60%,100%{{fill:INSET}}20%{{fill:DEEP}}32%{{fill:ACCENT}}}}
.trace{{stroke-dasharray:70 330;animation:trace 5s linear infinite}}@keyframes trace{{to{{stroke-dashoffset:-400}}}}
.beam{{stroke-dasharray:9 91;animation:beam 7s linear infinite}}@keyframes beam{{to{{stroke-dashoffset:-100}}}}
.scan{{animation:scan 3.6s ease-in-out infinite alternate}}@keyframes scan{{from{{transform:translateY(0)}}to{{transform:translateY(158px)}}}}
.lock{{transform-origin:718px 156px;animation:lock 3.6s ease-in-out infinite}}@keyframes lock{{0%,100%{{transform:scale(1)}}50%{{transform:scale(1.06)}}}}
.ball{{animation:ball 1.8s ease-in-out infinite}}@keyframes ball{{50%{{transform:translate(0,-34px)}}}}
.arm{{animation:arm 3.6s ease-in-out infinite}}@keyframes arm{{50%{{transform:translate(10px,-10px)}}}}
.leg{{animation:leg 3.6s ease-in-out infinite}}@keyframes leg{{50%{{transform:translate(10px,10px)}}}}
{css}{STILL}</style>
<rect x="1" y="1" width="844" height="298" rx="14" fill="SURFACE" stroke="BORDER"/>
<rect class="beam" x="1" y="1" width="844" height="298" rx="14" fill="none" stroke="ACCENT" stroke-width="2" stroke-linecap="round" pathLength="100"/>
<text class="mono" x="48" y="62" font-size="17" fill="MUTED" textLength="376">Saigon University · Ho Chi Minh City</text>
<text class="sans" x="46" y="142" font-size="76" font-weight="650" fill="INK" textLength="292" lengthAdjust="spacingAndGlyphs">Phu Kiet</text>
<text class="sans trace" x="46" y="142" font-size="76" font-weight="650" fill="none" stroke="ACCENT" stroke-width="2" textLength="292" lengthAdjust="spacingAndGlyphs">Phu Kiet</text>
{typed}
{pixels()}
{network()}
<rect x="624" y="66" width="188" height="180" rx="10" fill="INSET"/>
<g transform="translate(472.8 -7.1) scale(.46)" fill-rule="evenodd">
<path fill="INK" d="{K_STEM}"/><path class="arm" fill="#f9aa3f" d="{K_ARM}"/><path class="ball" fill="#f9aa3f" d="{K_DOT}"/><path class="leg" fill="#f96c16" d="{K_LEG}"/></g>
<g class="scan"><rect x="624" y="76" width="188" height="2.5" fill="ACCENT"/><rect x="624" y="64" width="188" height="12" fill="ACCENT" opacity=".13"/></g>
<g class="lock" fill="none" stroke="ACCENT" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round">
<path d="M620 92V62H650M786 62H816V92M620 220V250H650M786 250H816V220"/></g>
<rect x="624" y="24" width="112" height="26" rx="6" fill="ACCENT"/><text class="mono" x="634" y="42.5" font-size="17" font-weight="600" fill="SURFACE" textLength="92">kietnehi</text>
</svg>
'''


def pull(title, ref, what, order):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="420" height="122" viewBox="-5 -5 420 122" role="img">
<title>{escape(title)}</title><desc>{escape(ref)}. {escape(what)}.</desc>
<style>.sans{{font-family:{SANS}}}.mono{{font-family:{MONO}}}
.flow{{stroke-dasharray:22 98;stroke-dashoffset:22;animation:flow 3s linear {order * .5 - 3:.1f}s infinite}}@keyframes flow{{to{{stroke-dashoffset:-98}}}}
.hit{{transform-origin:40px 26px;animation:hit 3s ease-out {order * .5 - 3:.1f}s infinite}}@keyframes hit{{0%,72%{{transform:scale(1);opacity:0}}76%{{transform:scale(1);opacity:.7}}100%{{transform:scale(2.3);opacity:0}}}}
{STILL}</style>
<rect x=".5" y=".5" width="409" height="111" rx="14" fill="SURFACE" stroke="BORDER"/>
<g fill="none" stroke-width="2.4" stroke-linecap="round"><path stroke="STRONG" d="M40 94V18"/><path stroke="STRONG" d="M40 88C40 70 62 74 62 58S40 46 40 26"/>
<path class="flow" pathLength="100" stroke="ACCENT" stroke-width="3" d="M40 88C40 70 62 74 62 58S40 46 40 26"/></g>
<circle cx="40" cy="88" r="5.5" fill="SURFACE" stroke="MUTED" stroke-width="2"/><circle cx="62" cy="58" r="5.5" fill="SURFACE" stroke="MUTED" stroke-width="2"/>
<circle class="hit" cx="40" cy="26" r="7" fill="none" stroke="ACCENT" stroke-width="2" opacity="0"/><circle cx="40" cy="26" r="7" fill="ACCENT"/>
<text class="sans" x="88" y="38" font-size="20" font-weight="600" fill="INK">{escape(title)}</text>
<text class="sans" x="88" y="63" font-size="15" fill="BODY">{escape(what)}</text>
<text class="mono" x="88" y="90" font-size="13" fill="ACCENTTEXT">{escape(ref)}</text>
</svg>
'''


def main():
    graphics = {"hero": hero()}
    for order, (slug, title, ref, what) in enumerate(PULLS):
        graphics[f"pr-{slug}"] = pull(title, ref, what, order)
    for name, svg in graphics.items():
        for theme in THEMES:
            (ASSETS / f"{name}-{theme}.svg").write_text(paint(svg, theme), encoding="utf-8")


if __name__ == "__main__":
    main()
