"""Build Kietnehi's animated contribution card from the public GitHub calendar."""

import calendar
import re
from datetime import date, timedelta
from html.parser import HTMLParser
from pathlib import Path
from urllib.request import urlopen
from xml.etree import ElementTree as ET

ASSETS = Path(__file__).resolve().parents[1] / "assets"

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


THEMES = {
    "dark": ("#141413", "#262524", "#f5f5f4", "#d6d3d1", "#a8a29e",
             ["#262524", "#63391f", "#9e5022", "#d96a23", "#fb923c"]),
    "light": ("#ffffff", "#e7e5e4", "#1c1917", "#44403c", "#736c67",
              ["#e7e5e4", "#fed7aa", "#fdba74", "#fb923c", "#ea580c"]),
}


# A snake walks the heatmap column by column and eats it; each cell grows back later.
SNAKE, LEAD, TICK = 6, 3, .11


def snake_css(days, heat):
    columns = (days[0][0].isoweekday() % 7 + len(days) + 6) // 7
    step = 792 / (columns - 1)
    total = LEAD + columns * 7 + LEAD + SNAKE
    path = [(0, -2 * step - 20, 0)]
    for column in range(columns):
        first, last = (6, 0) if column % 2 else (0, 6)
        start = LEAD + column * 7
        path += [(start, column * step, first * 15), (start + 6, column * step, last * 15)]
    path.append((total, 792 + 80, path[-1][2]))
    frames = "".join(f"{at / total:.3%}{{transform:translate({x:.1f}px,{y}px)}}" for at, x, y in path)
    time = total * TICK
    css = f"@keyframes crawl{{{frames}}}.snake{{animation:crawl {time:.2f}s linear infinite backwards}}"
    for level in range(1, 5):
        css += (f"@keyframes e{level}{{0%,45%{{fill:{heat[0]}}}55%,100%{{fill:{heat[level]}}}}}"
                f".c{level}{{animation:e{level} {time:.2f}s linear infinite}}")
    return css


# The line draws itself, the dots pop as it passes, then both hold until the next round.
CHART_CSS = (
    ".line{stroke-dasharray:100 100;animation:draw 10s linear infinite}"
    "@keyframes draw{0%{stroke-dashoffset:100}32%,100%{stroke-dashoffset:0}}"
    ".area{animation:area 10s ease-out infinite}@keyframes area{0%,26%{opacity:0}40%,100%{opacity:.14}}"
    ".dot{transform-box:fill-box;transform-origin:center;animation:dot 10s ease-out infinite backwards}"
    "@keyframes dot{0%{transform:scale(0)}3%{transform:scale(1.7)}6%,66%{transform:scale(1)}68%,100%{transform:scale(0)}}"
)


def render(days, theme):
    surface, border, ink, body, muted, heat = THEMES[theme]
    svg = ET.Element("svg", xmlns="http://www.w3.org/2000/svg", width="846", height="452",
                     viewBox="0 0 846 452", role="img")
    ET.SubElement(svg, "title").text = "Kietnehi · GitHub activity"
    ET.SubElement(svg, "desc").text = (
        f"Daily contributions from {days[0][0]} through {days[-1][0]}. "
        "Heatmap of twelve months and a line chart of the last 31 days."
    )
    ET.SubElement(svg, "style").text = snake_css(days, heat) + CHART_CSS + (
        'text{font-family:"Geist","Inter",system-ui,-apple-system,"Segoe UI",sans-serif}'
        '@media (prefers-reduced-motion:reduce){*{animation:none!important}.snake{display:none}}'
    )

    def rect(x, y, w, h, fill, radius=0, **attrs):
        ET.SubElement(svg, "rect", x=str(x), y=str(y), width=str(w), height=str(h),
                      rx=str(radius), fill=fill, **attrs)

    def label(x, y, value, size=14, color=body, weight=400, anchor="start"):
        ET.SubElement(svg, "text", x=str(x), y=str(y), fill=color, **{
            "font-size": str(size), "font-weight": str(weight), "text-anchor": anchor,
        }).text = value

    rect(.5, .5, 845, 451, surface, 14, stroke=border)
    counts = [count for _, count in days]
    metrics = [(sum(counts), "Contributions · 12 months"),
               (sum(count > 0 for count in counts), "Active days · 12 months"),
               (max(counts), "Busiest day")]
    for i, (number, caption) in enumerate(metrics):
        x = 141 + i * 282
        unit = " days" if i == 1 else ""
        label(x, 40, f"{number:,}{unit}", 28, ink, 600, "middle")
        label(x, 63, caption, 14, muted, 400, "middle")
        if i:
            rect(i * 282, 21, 1, 44, border)

    offset = days[0][0].isoweekday() % 7
    columns = (offset + len(days) + 6) // 7
    step = 792 / (columns - 1)
    for i, (day, count) in enumerate(days):
        column, row = divmod(offset + i, 7)
        x = round(21 + column * step, 2)
        if day.day == 1 and column < columns - 1:
            label(x, 93, calendar.month_abbr[day.month], 13, muted)
        level = sum(count >= threshold for threshold in (1, 4, 10, 20))
        bite = {}
        if level:
            step_index = LEAD + column * 7 + (6 - row if column % 2 else row)
            bite = {"class": f"c{level}", "style": f"animation-delay:{step_index * TICK:.2f}s"}
        rect(x, 103 + row * 15, 12, 12, heat[level], 2.5, **bite)

    # Tail first, so the head is drawn on top.
    for i in reversed(range(SNAKE)):
        size = 14 - i * .9
        rect(20 + (14 - size) / 2, round(102 + (14 - size) / 2, 2), round(size, 2), round(size, 2),
             ink if i < 2 else body, 4, **{"class": "snake", "style": f"animation-delay:{i * TICK:.2f}s"})

    # Line chart of the last 31 days.
    recent = days[-31:]
    top, bottom = 262, 412
    peak = max(5, max(count for _, count in recent))
    label(21, 240, "Last 31 days", 15, ink, 600)
    label(825, 240, "contributions per day", 13, muted, 400, "end")
    for part in range(4):
        y = bottom - (bottom - top) * part / 3
        rect(52, round(y, 1), 773, 1, border)
        label(42, round(y + 5, 1), str(round(peak * part / 3)), 12, muted, 400, "end")
    points = [(round(52 + 773 * i / 30, 1), round(bottom - (bottom - top) * count / peak, 1))
              for i, (_, count) in enumerate(recent)]
    line = "M" + "L".join(f"{x} {y}" for x, y in points)
    ET.SubElement(svg, "path", d=f"{line}L825 {bottom}L52 {bottom}Z", fill=heat[4], **{"class": "area", "opacity": ".14"})
    ET.SubElement(svg, "path", d=line, fill="none", stroke=heat[4], pathLength="100", **{
        "class": "line", "stroke-width": "2.5", "stroke-linejoin": "round", "stroke-linecap": "round"})
    for i, (x, y) in enumerate(points):
        ET.SubElement(svg, "circle", cx=str(x), cy=str(y), r="3.5", fill=surface, stroke=heat[4], **{
            "class": "dot", "stroke-width": "2", "style": f"animation-delay:{i * .1:.1f}s"})
        if i % 5 == 0:
            day = recent[i][0]
            label(x, 434, f"{day.day} {calendar.month_abbr[day.month]}", 12, muted, 400,
                  "start" if i == 0 else "end" if i == 30 else "middle")
    ET.indent(svg)
    return ET.tostring(svg, encoding="utf-8") + b"\n"


def main():
    days = contributions()
    cards = {theme: render(days, theme) for theme in THEMES}
    for card in cards.values():
        ET.fromstring(card)
    for theme, card in cards.items():
        (ASSETS / f"activity-{theme}.svg").write_bytes(card)


if __name__ == "__main__":
    main()
