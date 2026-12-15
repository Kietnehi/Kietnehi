"""Shared look of every panel: deep space, one warm light, one cool light."""
from pathlib import Path
import random

ASSETS = Path(__file__).resolve().parents[1] / "assets"
SANS = '"Geist","Inter",system-ui,-apple-system,"Segoe UI",sans-serif'
MONO = '"Geist Mono","JetBrains Mono",ui-monospace,SFMono-Regular,Menlo,monospace'
WARM, GOLD, COOL, VIOLET = "#ff8a3d", "#ffd08a", "#38bdf8", "#a371f7"
INK, BODY, MUTED, LINE = "#f5f7fc", "#cfd7e6", "#8d9ab5", "#26314d"
STILL = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
BASE = f".sans{{font-family:{SANS}}}.mono{{font-family:{MONO}}}"

K_WHITE = "M 379 210 C 378 212, 378 435, 380 436 C 380 436, 386 427, 393 417 C 412 388, 422 374, 444 350 L 452 341 452 276 C 452 227, 452 211, 451 210 C 449 208, 381 208, 379 210 M 618 335 C 539 341, 487 360, 443 396 C 421 415, 400 440, 384 466 L 378 475 378 487 C 378 494, 378 498, 379 499 C 381 501, 449 501, 451 499 C 451 498, 452 494, 453 490 C 458 459, 473 429, 495 405 C 524 375, 568 353, 624 340 C 639 336, 636 333, 618 335"
K_GOLD = "M 585 213 C 514 284, 465 335, 433 371 C 421 385, 422 385, 439 372 C 469 346, 506 329, 544 322 C 565 318, 577 314, 589 306 C 601 298, 689 211, 688 209 C 687 208, 673 208, 638 208 L 590 208 585 213 M 646 315 C 637 320, 632 331, 637 340 C 642 350, 653 354, 663 350 C 679 344, 679 322, 663 314 C 660 312, 650 313, 646 315"
K_WARM = "M 543 378 C 536 379, 523 386, 514 393 C 504 401, 495 410, 495 412 C 495 413, 514 433, 538 457 L 580 500 629 500 C 663 500, 677 500, 678 499 C 679 497, 563 383, 557 380 C 553 378, 548 377, 543 378"


def logo(cx, cy, size):
    """The K mark centred on (cx, cy), `size` units tall."""
    k = size / 293
    return (f'<g transform="translate({cx - 533 * k:.2f} {cy - 354.5 * k:.2f}) scale({k:.4f})" fill-rule="evenodd">'
            f'<path fill="{INK}" d="{K_WHITE}"/><path fill="#f9aa3f" d="{K_GOLD}"/><path fill="#f96c16" d="{K_WARM}"/></g>')


def glow(name, color, strength=.55):
    return (f'<radialGradient id="{name}"><stop offset="0" stop-color="{color}" stop-opacity="{strength}"/>'
            f'<stop offset=".45" stop-color="{color}" stop-opacity="{strength * .3:.3f}"/>'
            f'<stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient>')


def stars(width, height, count, seed, clear=(0, 0, 0, 0)):
    """Twinkling dots; the same seed always gives the same sky. `clear` (x1, y1, x2, y2) stays empty for text."""
    rng = random.Random(seed)
    out = []
    for _ in range(count):
        r, x, y = rng.choice((.8, .8, 1.1, 1.1, 1.6, 2.2)), rng.uniform(8, width - 8), rng.uniform(8, height - 8)
        if clear[0] < x < clear[2] and clear[1] < y < clear[3]:
            continue
        out.append(f'<circle class="tw" style="animation-delay:-{rng.uniform(0, 5):.1f}s" cx="{x:.0f}" '
                   f'cy="{y:.0f}" r="{r}" fill="{rng.choice((INK, INK, GOLD, "#a5d8ff"))}"/>')
    return "".join(out)


STAR_CSS = ".tw{animation:tw 5s ease-in-out infinite}@keyframes tw{0%,100%{opacity:.75}50%{opacity:.12}}"
SKY = '<linearGradient id="sky" x1="0" y1="0" x2=".55" y2="1"><stop offset="0" stop-color="#070b17"/><stop offset=".6" stop-color="#0f1226"/><stop offset="1" stop-color="#1c1226"/></linearGradient>'


def save(name, svg):
    (ASSETS / f"{name}.svg").write_text(svg, encoding="utf-8")
