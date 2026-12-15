"""Build the contribution city (one tower per day) from the public GitHub calendar."""

import calendar
import re
from datetime import date, timedelta
from html.parser import HTMLParser
from urllib.request import urlopen

from theme import *


# The public profile calendar needs no token and never includes private activity.
class PublicCalendar(HTMLParser):
    def __init__(self):
        super().__init__()
        self.dates = {}
        self.counts = {}
        self.target = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "td" and "data-date" in attrs:
            self.dates[attrs["id"]] = date.fromisoformat(attrs["data-date"])
        if tag == "tool-tip":
            self.target = self.dates.get(attrs.get("for"))

    def handle_endtag(self, tag):
        if tag == "tool-tip":
            self.target = None

    def handle_data(self, data):
        if self.target is not None and data.strip():
            match = re.match(r"(No|[0-9,]+) contributions? on ", data.strip())
            if not match or self.target in self.counts:
                raise ValueError("Invalid public calendar entry")
            count = match[1]
            self.counts[self.target] = 0 if count == "No" else int(count.replace(",", ""))


def contributions():
    parser = PublicCalendar()
    with urlopen("https://github.com/users/Kietnehi/contributions", timeout=30) as response:
        parser.feed(response.read().decode())
    parser.close()
    days = sorted(parser.counts.items())
    if len(days) != len(parser.dates) or not 365 <= len(days) <= 372:
        raise ValueError("Incomplete public calendar")
    end = days[-1][0]
    if (end - days[0][0]).days != len(days) - 1:
        raise ValueError("Missing calendar dates")
    # GitHub pads the first week. Keep only the trailing twelve months.
    start = end.replace(year=end.year - 1, day=min(end.day, calendar.monthrange(
        end.year - 1, end.month)[1])) + timedelta(days=1)
    if days[0][0] > start:
        raise ValueError("Calendar too short")
    return [(day, count) for day, count in days if day >= start]


WIDTH, HEIGHT = 1200, 900
# Ground vectors of one week and one day, and the corner where the first week starts.
WEEK, DAY, ORIGIN = (18.6, 4.6), (-12.4, 11.2), (122, 222)
GAP = .84  # share of a cell the tower covers
# Top, right and front face for quiet to busy days.
FACES = [("#5b3a7d", "#33224d", "#452c63"), ("#b04a63", "#6b2b45", "#8c3a55"),
         ("#f0703a", "#963a1f", "#c4552b"), ("#ffd08a", "#c4632a", "#f08c3e")]


def level(count):
    return sum(count >= limit for limit in (4, 10, 20))


def city(days):
    offset = days[0][0].isoweekday() % 7
    a, b = (WEEK[0] * GAP, WEEK[1] * GAP), (DAY[0] * GAP, DAY[1] * GAP)
    ground, towers, months = [], [], []
    for i, (day, count) in enumerate(days):
        week, row = divmod(offset + i, 7)
        x, y = ORIGIN[0] + week * WEEK[0] + row * DAY[0], ORIGIN[1] + week * WEEK[1] + row * DAY[1]
        ground.append(f"M{x:.1f} {y:.1f}l{a[0]:.1f} {a[1]:.1f} {b[0]:.1f} {b[1]:.1f} {-a[0]:.1f} {-a[1]:.1f}z")
        if day.day == 1:
            mx, my = x - row * DAY[0] + 7.7 * DAY[0], y - row * DAY[1] + 7.7 * DAY[1]
            months.append(f'<text class="sans" x="{mx:.0f}" y="{my + 14:.0f}" font-size="19" fill="{MUTED}">{calendar.month_abbr[day.month]}</text>')
        if not count:
            continue
        # Square root keeps one huge day from flattening the rest.
        h = 8 + 15.500 * count ** .5
        top, right, front = FACES[level(count)]
        towers.append(
            f'<g class="t" style="transform-origin:{x:.0f}px {y + a[1] + b[1]:.0f}px;animation-delay:{week * .09 + row * .05 - 9:.2f}s">'
            f'<path fill="{front}" d="M{x + b[0]:.1f} {y + b[1]:.1f}l{a[0]:.1f} {a[1]:.1f}v{-h:.1f}l{-a[0]:.1f} {-a[1]:.1f}z"/>'
            f'<path fill="{right}" d="M{x + a[0]:.1f} {y + a[1]:.1f}l{b[0]:.1f} {b[1]:.1f}v{-h:.1f}l{-b[0]:.1f} {-b[1]:.1f}z"/>'
            f'<path fill="{top}" d="M{x:.1f} {y - h:.1f}l{a[0]:.1f} {a[1]:.1f} {b[0]:.1f} {b[1]:.1f} {-a[0]:.1f} {-a[1]:.1f}z"/></g>')
    return (week, row), f'<path d="{"".join(ground)}" fill="#1d2549" stroke="#3a477a" stroke-width=".6"/>{"".join(months)}{"".join(towers)}'


def chart(days):
    """Line chart of the last 31 days."""
    recent = days[-31:]
    left, right, top, bottom = 84, 1150, 690, 836
    peak = max(5, max(count for _, count in recent))
    out = [f'<text class="sans" x="50" y="654" font-size="25" font-weight="700" fill="{INK}">Last 31 days</text>']
    for part in range(3):
        y = bottom - (bottom - top) * part / 2
        out.append(f'<path d="M{left} {y:.0f}H{right}" stroke="{LINE}" stroke-width="1.4"/><text class="sans" x="{left - 14}" y="{y + 6:.0f}" text-anchor="end" font-size="18" fill="{MUTED}">{round(peak * part / 2)}</text>')
    points = [(left + (right - left) * i / 30, bottom - (bottom - top) * count / peak) for i, (_, count) in enumerate(recent)]
    line = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points)
    out.append(f'<path class="area" d="{line}L{right} {bottom}L{left} {bottom}z" fill="url(#area)"/>'
               f'<path d="{line}" fill="none" stroke="{WARM}" stroke-opacity=".25" stroke-width="12" stroke-linejoin="round" stroke-linecap="round" class="line" pathLength="100"/>'
               f'<path d="{line}" fill="none" stroke="url(#stroke)" stroke-width="4" stroke-linejoin="round" stroke-linecap="round" class="line" pathLength="100"/>')
    best = max(range(31), key=lambda i: recent[i][1])
    for i, (x, y) in enumerate(points):
        out.append(f'<circle class="dot" style="animation-delay:{i * .1:.1f}s" cx="{x:.1f}" cy="{y:.1f}" r="{7 if i == best else 4.500}" fill="#0f1226" stroke="{GOLD}" stroke-width="2.600"/>')
        if i % 6 == 0:
            day = recent[i][0]
            anchor = "start" if i == 0 else "end" if i == 30 else "middle"
            out.append(f'<text class="sans" x="{x:.0f}" y="872" text-anchor="{anchor}" font-size="18" fill="{MUTED}">{day.day} {calendar.month_abbr[day.month]}</text>')
    return "".join(out)


def render(days):
    counts = [count for _, count in days]
    _, towers = city(days)
    figures = "".join(
        f'<g transform="translate({x} {y})"><text class="sans" font-size="{size}" font-weight="800" fill="{fill}">{value}</text>'
        f'<text class="sans" y="{30 + size // 9}" font-size="21" fill="{BODY}">{label}</text></g>'
        for x, y, size, fill, value, label in (
            (50, 492, 92, "url(#num)", f"{sum(counts):,}", "contributions in the last 12 months"),
            (790, 92, 50, INK, sum(c > 0 for c in counts), "active days"),
            (985, 92, 50, INK, max(counts), "on the busiest day")))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}" role="img">
<title>Contribution activity</title><desc>{sum(counts):,} contributions from {days[0][0]} to {days[-1][0]}. One tower per day, taller and brighter on busy days, and a line chart of the last 31 days.</desc>
<defs>{SKY}{glow("warm", WARM, .4)}{glow("vio", VIOLET, .34)}{glow("cool", COOL, .22)}
<linearGradient id="num" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff"/><stop offset=".5" stop-color="{GOLD}"/><stop offset="1" stop-color="{WARM}"/></linearGradient>
<linearGradient id="stroke"><stop offset="0" stop-color="{VIOLET}"/><stop offset=".5" stop-color="{WARM}"/><stop offset="1" stop-color="{GOLD}"/></linearGradient>
<linearGradient id="area" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{WARM}" stop-opacity=".5"/><stop offset="1" stop-color="{WARM}" stop-opacity="0"/></linearGradient>
<clipPath id="card"><rect width="{WIDTH}" height="{HEIGHT}" rx="26"/></clipPath></defs>
<style>{BASE}{STAR_CSS}
.t{{animation:t 9s ease-in-out infinite}}@keyframes t{{0%,16%,100%{{transform:scaleY(1)}}8%{{transform:scaleY(1.45)}}}}
.line{{stroke-dasharray:100 100;animation:draw 10s linear infinite}}@keyframes draw{{0%{{stroke-dashoffset:100}}32%,100%{{stroke-dashoffset:0}}}}
.area{{animation:area 10s ease-out infinite}}@keyframes area{{0%,24%{{opacity:0}}42%,100%{{opacity:1}}}}
.dot{{transform-box:fill-box;transform-origin:center;animation:dot 10s ease-out infinite backwards}}@keyframes dot{{0%{{transform:scale(0)}}3%{{transform:scale(1.8)}}6%,66%{{transform:scale(1)}}68%,100%{{transform:scale(0)}}}}
{STILL}</style>
<g clip-path="url(#card)"><rect width="{WIDTH}" height="{HEIGHT}" fill="url(#sky)"/>
<ellipse cx="900" cy="400" rx="560" ry="330" fill="url(#warm)"/><ellipse cx="240" cy="230" rx="480" ry="300" fill="url(#vio)"/><ellipse cx="200" cy="860" rx="500" ry="260" fill="url(#cool)"/>
{stars(WIDTH, 560, 120, 8, (40, 400, 480, 540))}{towers}{figures}
<path d="M50 600H1150" stroke="{LINE}" stroke-width="1.6"/>{chart(days)}</g>
<rect x="1" y="1" width="{WIDTH - 2}" height="{HEIGHT - 2}" rx="25" fill="none" stroke="{LINE}" stroke-width="2"/>
</svg>
'''


if __name__ == "__main__":
    save("activity", render(contributions()))
