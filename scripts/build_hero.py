"""Build the banner and the open-source cards."""
from html import escape

from theme import *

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
    ("kaggle-cli", "Kaggle CLI", "#1262", "Pinned versions fetch the right output"),
    ("nnunet", "nnU-Net", "#3098", "Training works without Triton"),
    ("vieneu-pronunciation", "VieNeu-TTS", "#231", "Custom pronunciation in v3 Turbo"),
    ("vieneu-cloning", "VieNeu-TTS", "#230 #232", "Safer voice cloning, clearer install"),
]
CX, CY = 905, 232  # centre of the core


def typing(x, y, size):
    """Letters are separate clip steps: a window widens over the phrase, the cursor sits on its edge."""
    css, svg = [], []
    slot, advance = 100 / len(PHRASES), size * .605
    for i, phrase in enumerate(PHRASES):
        count, width = len(phrase), len(phrase) * advance
        start, end = i * slot, (i + 1) * slot
        typed, held, gone = start + slot * .36, start + slot * .85, start + slot * .97
        before = "" if i == 0 else f"0%,{start - .01:.2f}%{{opacity:0}}"
        after = "" if i == len(PHRASES) - 1 else f"{end:.2f}%,100%{{opacity:0}}"
        steps = f"animation-timing-function:steps({count})"
        css.append(
            f"@keyframes s{i}{{{before}{start:.2f}%,{end - .01:.2f}%{{opacity:1}}{after}}}"
            f"@keyframes t{i}{{0%,{start:.2f}%{{transform:translateX({-width:.0f}px);{steps}}}"
            f"{typed:.2f}%,{held:.2f}%{{transform:translateX(0);{steps}}}{gone:.2f}%,100%{{transform:translateX({-width:.0f}px)}}}}"
            f".s{i}{{opacity:{int(i == 0)};animation:s{i} 22s step-end infinite}}.t{i}{{animation:t{i} 22s infinite}}")
        svg.append(
            f'<clipPath id="w{i}"><rect class="t{i}" x="{x}" y="{y - size}" width="{width:.0f}" height="{size * 1.5:.0f}"/></clipPath>'
            f'<g class="s{i}"><text class="mono" clip-path="url(#w{i})" x="{x}" y="{y}" font-size="{size}" fill="{BODY}" '
            f'textLength="{width:.0f}">{escape(phrase)}</text>'
            f'<g class="t{i}"><rect class="blink" x="{x + width + 4:.0f}" y="{y - size * .82:.0f}" width="{size * .5:.0f}" '
            f'height="{size * 1.05:.0f}" fill="{WARM}"/></g></g>')
    return "".join(css), "".join(svg)


def floor(horizon, width, height):
    """Perspective grid that rolls towards the reader."""
    deep = height - horizon
    out = [f'<g stroke="{WARM}" stroke-width="1.4" fill="none">']
    for i in range(-16, 17):
        out.append(f'<path d="M{width / 2 + i * 26} {horizon}L{width / 2 + i * 150} {height}" opacity="{.5 - abs(i) * .018:.2f}"/>')
    for i in range(9):
        out.append(f'<path class="roll" style="animation-delay:{-i * .8:.1f}s" d="M0 {horizon}H{width}"/>')
    return "".join(out) + "</g>", f"@keyframes roll{{0%{{transform:translateY(0);opacity:.05}}100%{{transform:translateY({deep}px);opacity:.75}}}}.roll{{animation:roll 7.2s cubic-bezier(.55,0,1,.45) infinite}}"


def ring(rx, ry, tilt, color, period, bodies):
    """One tilted orbit. x and y swing on sine easing a quarter turn apart, which traces the ellipse."""
    out = [f'<g transform="translate({CX} {CY}) rotate({tilt})"><ellipse rx="{rx}" ry="{ry}" fill="none" stroke="{color}" stroke-opacity=".5" stroke-width="1.6"/>'
           f'<ellipse class="dashrun" rx="{rx}" ry="{ry}" fill="none" stroke="{color}" stroke-width="3.4" stroke-linecap="round" pathLength="100" style="animation-duration:{period}s"/>']
    for k in range(bodies):
        at = period * k / bodies
        out.append(f'<g style="animation:ox{rx} {period / 2}s {SINE} {-at:.2f}s infinite alternate"><g style="animation:oy{rx} {period / 2}s {SINE} {-at - period / 4:.2f}s infinite alternate">'
                   f'<circle r="20" fill="url(#g{color[1:]})"/><circle r="5.5" fill="{INK}"/></g></g>')
    css = (f"@keyframes ox{rx}{{from{{transform:translateX({-rx}px)}}to{{transform:translateX({rx}px)}}}}"
           f"@keyframes oy{rx}{{from{{transform:translateY({-ry}px)}}to{{transform:translateY({ry}px)}}}}")
    return "".join(out) + "</g>", css


SINE = "cubic-bezier(.37,0,.63,1)"


def hero():
    width, height, horizon = 1200, 600, 452
    type_css, typed = typing(64, 372, 30)
    ground, ground_css = floor(horizon, width, height)
    rings = [ring(262, 74, -20, WARM, 12, 2), ring(232, 92, 38, COOL, 9, 2), ring(286, 60, 84, VIOLET, 15, 1)]
    name = 'x="58" y="268" font-size="150" font-weight="800" textLength="560" lengthAdjust="spacingAndGlyphs"'
    depth = "".join(f'<text class="sans" {name} transform="translate({d} {d})" fill="#7a2f0c" opacity="{1 - d * .085:.2f}">Phu Kiet</text>' for d in range(9, 0, -1))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img">
<title>Phu Kiet</title><desc>Deep learning for computer vision. The K logo is a glowing core that data streams flow into, above a moving horizon.</desc>
<defs>{SKY}{glow("g" + WARM[1:], WARM, .9)}{glow("g" + COOL[1:], COOL, .9)}{glow("g" + VIOLET[1:], VIOLET, .9)}{glow("nw", WARM, .5)}{glow("nc", COOL, .3)}{glow("nv", VIOLET, .38)}
<linearGradient id="name" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff"/><stop offset=".5" stop-color="{GOLD}"/><stop offset="1" stop-color="{WARM}"/></linearGradient>
<linearGradient id="haze" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{WARM}" stop-opacity="0"/><stop offset="1" stop-color="{WARM}" stop-opacity=".5"/></linearGradient>
<linearGradient id="edge"><stop offset="0" stop-color="{WARM}" stop-opacity="0"/><stop offset=".5" stop-color="#fff1dc"/><stop offset="1" stop-color="{WARM}" stop-opacity="0"/></linearGradient>
<linearGradient id="shine"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#150f20"/><stop offset="1" stop-color="#2a1218"/></linearGradient>
<clipPath id="card"><rect width="{width}" height="{height}" rx="26"/></clipPath>
<mask id="sweep"><rect class="sheen" x="-260" y="100" width="220" height="230" fill="url(#shine)" transform="skewX(-18)"/></mask></defs>
<style>{BASE}{STAR_CSS}{type_css}{ground_css}{"".join(c for _, c in rings)}
.blink{{animation:blink 1s step-end infinite}}@keyframes blink{{50%{{opacity:0}}}}
.dashrun{{stroke-dasharray:16 84;animation:orbit 9s linear infinite}}@keyframes orbit{{to{{stroke-dashoffset:-100}}}}
.halo{{transform-origin:{CX}px {CY}px;animation:halo 4s ease-in-out infinite}}@keyframes halo{{50%{{transform:scale(1.16)}}}}
.wave{{transform-origin:{CX}px {CY}px;animation:wave 4.5s ease-out infinite}}@keyframes wave{{0%{{transform:scale(.45);opacity:.9}}100%{{transform:scale(2);opacity:0}}}}
.float{{animation:float 5s {SINE} infinite alternate}}@keyframes float{{from{{transform:translateY(-7px)}}to{{transform:translateY(7px)}}}}
.lock{{transform-origin:{CX}px {CY}px;animation:lock 3s ease-in-out infinite}}@keyframes lock{{50%{{transform:scale(1.07)}}}}
.sheen{{animation:sheen 6s ease-in-out infinite}}@keyframes sheen{{0%,20%{{translate:0}}75%,100%{{translate:1080px}}}}
.drift{{animation:drift 14s {SINE} infinite alternate}}@keyframes drift{{to{{transform:translate(70px,26px)}}}}
.meteor{{stroke-dasharray:60 800;stroke-dashoffset:60;animation:meteor 8s ease-in infinite}}@keyframes meteor{{0%,70%{{stroke-dashoffset:60}}92%,100%{{stroke-dashoffset:-800}}}}
{STILL}</style>
<g clip-path="url(#card)"><rect width="{width}" height="{height}" fill="url(#sky)"/>
<g class="drift"><ellipse cx="180" cy="90" rx="430" ry="300" fill="url(#nc)"/><ellipse cx="600" cy="420" rx="560" ry="260" fill="url(#nv)"/></g>
{stars(width, horizon, 150, 12, (50, 76, 690, 390))}
<g stroke="#fff" stroke-width="2.4" stroke-linecap="round"><path class="meteor" d="M420 -20L-60 320"/><path class="meteor" style="animation-delay:-3.4s" d="M1180 -30L640 350"/></g>
<rect y="{horizon - 130}" width="{width}" height="130" fill="url(#haze)"/><rect y="{horizon}" width="{width}" height="{height - horizon}" fill="url(#fade)"/>
{ground}<rect y="{horizon - 2}" width="{width}" height="4" fill="url(#edge)"/>
<circle class="halo" cx="{CX}" cy="{CY}" r="330" fill="url(#nw)"/>
<circle class="wave" cx="{CX}" cy="{CY}" r="150" fill="none" stroke="{GOLD}" stroke-width="2"/><circle class="wave" style="animation-delay:-2.2s" cx="{CX}" cy="{CY}" r="150" fill="none" stroke="{WARM}" stroke-width="2"/>
{"".join(s for s, _ in rings)}
<g class="float">{logo(CX, CY, 176)}</g>
<g class="lock" fill="none" stroke="{GOLD}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"><path d="M{CX - 128} {CY - 80}v-38h38M{CX + 90} {CY - 118}h38v38M{CX - 128} {CY + 80}v38h38M{CX + 90} {CY + 118}h38v-38"/></g>
<text class="mono" x="66" y="104" font-size="22" font-weight="600" letter-spacing="3" fill="{COOL}">SAIGON UNIVERSITY · HO CHI MINH CITY</text>
{depth}<text class="sans" {name} fill="url(#name)">Phu Kiet</text><text class="sans" {name} fill="#fff" mask="url(#sweep)">Phu Kiet</text>
{typed}</g>
<rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="25" fill="none" stroke="{LINE}" stroke-width="2"/>
</svg>
'''


def pull(title, ref, what, order):
    beat = f"{order * .7 - 3.5:.1f}s"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="420" height="142" viewBox="-5 -5 420 142" role="img">
<title>{escape(title)} {escape(ref)} merged</title><desc>{escape(what)}.</desc>
<defs>{SKY}{glow("g", VIOLET, .75)}{glow("h", WARM, .22)}<linearGradient id="b" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="{VIOLET}"/><stop offset=".5" stop-color="{LINE}"/><stop offset="1" stop-color="{WARM}"/></linearGradient><clipPath id="c"><rect width="410" height="132" rx="16"/></clipPath></defs>
<style>{BASE}{STAR_CSS}.run{{stroke-dasharray:22 98;stroke-dashoffset:22;animation:run 3.5s linear {beat} infinite}}@keyframes run{{to{{stroke-dashoffset:-98}}}}
.hit{{transform-origin:52px 36px;animation:hit 3.5s ease-out {beat} infinite}}@keyframes hit{{0%,70%{{transform:scale(.4);opacity:0}}76%{{transform:scale(.6);opacity:1}}100%{{transform:scale(1.5);opacity:0}}}}{STILL}</style>
<g clip-path="url(#c)"><rect width="410" height="132" fill="url(#sky)"/><circle cx="52" cy="40" r="120" fill="url(#g)" opacity=".55"/><circle cx="400" cy="130" r="170" fill="url(#h)"/>{stars(410, 132, 26, order + 3, (100, 20, 400, 120))}</g>
<rect x=".7" y=".7" width="408.6" height="130.6" rx="15.5" fill="none" stroke="url(#b)" stroke-width="1.4"/>
<g fill="none" stroke-width="3" stroke-linecap="round"><path stroke="#39456a" d="M52 122V24"/><path stroke="#39456a" d="M52 108C52 86 82 92 82 72S52 58 52 36"/><path class="run" pathLength="100" stroke="{GOLD}" stroke-width="4" d="M52 108C52 86 82 92 82 72S52 58 52 36"/></g>
<circle cx="52" cy="108" r="6.5" fill="#0f1226" stroke="{MUTED}" stroke-width="2.4"/><circle cx="82" cy="72" r="6.5" fill="#0f1226" stroke="{WARM}" stroke-width="2.4"/>
<circle class="hit" cx="52" cy="36" r="34" fill="url(#g)" opacity="0"/><circle cx="52" cy="36" r="10" fill="{VIOLET}"/><path d="M47.500 36.500l3.200 3.200 6-6.600" fill="none" stroke="#fff" stroke-width="2.200" stroke-linecap="round" stroke-linejoin="round"/>
<text class="sans" x="110" y="47" font-size="23" font-weight="700" fill="{INK}">{escape(title)}</text>
<text class="sans" x="110" y="74" font-size="15" fill="{BODY}">{escape(what)}</text>
<rect x="110" y="90" width="72" height="23" rx="11.500" fill="{VIOLET}"/><text class="sans" x="146" y="106" text-anchor="middle" font-size="13" font-weight="700" fill="#140b2a">Merged</text><text class="mono" x="192" y="106.500" font-size="14" fill="{MUTED}">{escape(ref)}</text>
</svg>
'''


if __name__ == "__main__":
    save("hero", hero())
    for order, (slug, title, ref, what) in enumerate(PULLS):
        save(f"pr-{slug}", pull(title, ref, what, order))
