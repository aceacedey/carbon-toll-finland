"""Teaching figures for the transport-pricing pages of Carbon Toll · Finland.

Each figure is written as an HTML snippet (a <figure> with an inline SVG) that a page
includes with ```{raw} html / :file:```. Inline SVG lets the figures use the site's
light and dark colour classes from site.css (car, pump, road, p-fact, bar-bad, ...).
Run:  python claude_figures.py   (writes the *.html snippets beside this script)
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

CAR_BODY = ("M1 12V6.2Q1 4.5 2.2 3.4L4.3 1.5Q5.4 .4 7.1 .4H17.4Q19 .4 20.1 1.4L25.3 6.2 32.3 7.1"
            "Q35 7.5 35 9.9V12Q35 13 34 13H2Q1 13 1 12Z")
CAR_WIN = "M4.5 5.6V3.6Q4.5 2 6.1 2H11.2V5.6ZM12.8 2H17.2Q18.2 2 18.9 2.6L22.2 5.6H12.8ZM32 8.3H35V10.4H32ZM1 7.3H2.2V9.7H1Z"


def car(x, y, s=1.0):
    """The site's right-facing passenger car; (x, y) is its top-left corner, 36 x 16 units at s=1."""
    return (f'<g transform="translate({x} {y}) scale({s})" class="car"><path class="body" d="{CAR_BODY}"/>'
            f'<path class="win" d="{CAR_WIN}"/><circle class="wheel" cx="9" cy="13" r="3"/>'
            f'<circle class="wheel" cx="27" cy="13" r="3"/></g>')


def pump(x, y, s=1.0):
    """The site's fuel pump, 20 x 20 units at s=1."""
    return (f'<g transform="translate({x} {y}) scale({s})" class="pump"><rect x="0" y="0" width="13" height="20" rx="2"/>'
            f'<rect class="win" x="2.5" y="3" width="8" height="5" rx="1"/>'
            f'<path d="M13 6h2.5q1.5 0 1.5 1.5V15q0 1.5 1.5 1.5T20 15V5" fill="none" stroke-width="1.8" class="hose"/></g>')


def clock(cx, cy, r):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" class="paper"/>'
            f'<path class="ink-l" d="M{cx} {cy}V{cy - r * 0.62}M{cx} {cy}L{cx + r * 0.48} {cy + r * 0.28}"/>')


def road(x, y, w, h):
    lanes = "".join(f'<line x1="{x0}" y1="{y + h / 2}" x2="{x0 + 12}" y2="{y + h / 2}" class="lane"/>'
                    for x0 in range(int(x) + 6, int(x + w) - 12, 24))
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" class="road"/>{lanes}'


def charging_point(x, y_top, y_road_top, y_road_bottom):
    """A post with a sign, and a dashed line across the road: the marked point."""
    return (f'<line x1="{x}" y1="{y_road_top - 2}" x2="{x}" y2="{y_road_bottom + 2}" class="border" stroke-dasharray="4 3"/>'
            f'<line x1="{x + 8}" y1="{y_top + 16}" x2="{x + 8}" y2="{y_road_top}" class="border"/>'
            f'<rect x="{x - 2}" y="{y_top}" width="20" height="17" rx="3" class="p-fact"/>'
            f'<text x="{x + 8}" y="{y_top + 13}" font-size="12" text-anchor="middle" font-weight="700" class="t-fact">€</text>')


def house(x, y, s=1.0, cls="bld"):
    return f'<path class="{cls}" transform="translate({x} {y}) scale({s})" d="M0 17V7.5L8.5 0L17 7.5V17Z"/>'


def arrow_down(x, y1, y2):
    return (f'<g class="arr"><line x1="{x}" y1="{y1}" x2="{x}" y2="{y2 - 6}" stroke-width="2"/>'
            f'<path d="M{x} {y2}L{x + 4.5} {y2 - 8}L{x - 4.5} {y2 - 8}Z"/></g>')


def t(x, y, s, size=12, anchor="start", bold=False, cls=None):
    b = ' font-weight="700"' if bold else ""
    c = f' class="{cls}"' if cls else ""
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}"{b}{c}>{s}</text>'


def figure(fid, vb_h, title, desc, body, caption, mini=False):
    cls = "fig mini" if mini else "fig"
    return (f'<figure class="fig-wrap">\n<svg class="{cls}" viewBox="0 0 360 {vb_h}" role="img" '
            f'aria-labelledby="{fid}-t {fid}-d" xmlns="http://www.w3.org/2000/svg"><title id="{fid}-t">{title}</title>'
            f'<desc id="{fid}-d">{desc}</desc>{body}</svg>\n<figcaption>{caption}</figcaption>\n</figure>\n')


# ---------------------------------------------------------------- 1. what triggers each charge
def charge_triggers():
    b = []
    # panel A: congestion charge
    b.append('<rect x="4" y="4" width="352" height="142" rx="10" class="p-neutral"/>')
    b.append(t(14, 24, "Congestion charge: crossing a point at a time", 12.5, bold=True))
    b.append(road(14, 66, 332, 30))
    b.append(charging_point(206, 34, 66, 96))
    b.append(car(128, 70, 1.35))
    b.append(clock(264, 46, 13))
    b.append(t(14, 118, "<tspan font-weight=\"700\">where:</tspan> the marked charging point", 12))
    b.append(t(14, 136, "<tspan font-weight=\"700\">when:</tspan> the time of day it is crossed", 12))
    # panel B: carbon tax on fuel
    b.append('<rect x="4" y="156" width="352" height="142" rx="10" class="p-neutral"/>')
    b.append(t(14, 176, "Carbon tax on fuel: the litres bought", 12.5, bold=True))
    b.append(road(14, 218, 332, 30))
    b.append(car(128, 222, 1.35))
    b.append(pump(184, 186, 1.6))
    b.append(t(14, 270, "<tspan font-weight=\"700\">how much:</tspan> litres of fuel bought", 12))
    b.append(t(14, 288, "<tspan font-weight=\"700\">what kind:</tspan> CO₂ released per litre", 12))
    return figure(
        "fchg", 302, "What each transport charge depends on",
        "Two scenes with the same car. In the first, the car crosses a dashed line at a charging point beside a clock: "
        "a congestion charge depends on where the car crosses and at what time. In the second, the car stands at a fuel "
        "pump: a carbon tax on fuel depends on how many litres are bought and how much CO2 each litre releases.",
        "".join(b),
        "The congestion charge follows where and when the car crosses a charging point. The carbon tax follows how many "
        "litres it buys and the CO₂ in each litre. Suppose a rush-hour trip and a night-time trip use the same amount of "
        "fuel: the carbon tax is the same, but the congestion charge can still differ by time of day.")


def charge_cue():
    b = ['<rect x="4" y="4" width="172" height="78" rx="10" class="p-neutral"/>',
         '<rect x="184" y="4" width="172" height="78" rx="10" class="p-neutral"/>',
         road(12, 30, 156, 20), charging_point(104, 10, 30, 50), car(48, 32, 1.05), clock(146, 18, 9),
         t(90, 72, "place and time", 12, "middle", True),
         road(192, 30, 156, 20), car(228, 32, 1.05), pump(276, 14, 1.2),
         t(270, 72, "litres and CO₂", 12, "middle", True)]
    return figure(
        "fcue", 86, "Two triggers for a transport charge",
        "Left: a car crossing a charging point beside a clock, labelled place and time. Right: the same car at a fuel "
        "pump, labelled litres and CO2.",
        "".join(b),
        "A charge on a road crossing and a tax on the carbon in fuel react to different things. "
        "<a href=\"road-pricing.html\">The road-pricing page</a> explains both.", mini=False)


# ---------------------------------------------------------------- 3. two sites, then the operation
def two_sites():
    b = []
    for i, (x0, name, where, l1, l2, trips, bar_w) in enumerate([
        (4, "Site A", "beside a station", "shorter trips", "more by train, bus, bike",
         [(78, 54, "b"), (96, 92, "b"), (70, 118, "a")], 40),
        (184, "Site B", "at the urban edge", "longer trips", "most by car",
         [(150, 46, "a"), (160, 90, "a"), (138, 122, "b")], 126)]):
        b.append(f'<rect x="{x0}" y="4" width="172" height="196" rx="10" class="p-neutral"/>')
        b.append(t(x0 + 10, 23, f"{name}", 12.5, bold=True))
        b.append(t(x0 + 10, 39, where, 11.5, cls="t-mute"))
        hx, hy = x0 + 12, 78
        for dx, dy, k in trips:
            ex = x0 + dx
            b.append(f'<path class="trip-{k}" d="M{hx + 17} {hy + 9}L{ex} {dy}"/>')
            b.append(f'<circle cx="{ex}" cy="{dy}" r="3.2" class="pt"/>')
        b.append(house(hx, hy, 1.0))
        b.append(t(x0 + 10, 146, l1, 12))
        b.append(t(x0 + 10, 162, l2, 12))
        b.append(t(x0 + 10, 180, "tonnes of CO₂ a year", 11.5, cls="t-mute"))
        b.append(f'<rect x="{x0 + 10}" y="185" width="{bar_w}" height="9" rx="2" class="bar-bad"/>')
    # legend
    b.append('<path class="trip-a" d="M14 214H34"/>' + t(40, 218, "car", 11.5))
    b.append('<path class="trip-b" d="M82 214H102"/>' + t(108, 218, "train, bus, bike or walk", 11.5))
    b.append(arrow_down(180, 224, 240))
    # the operation
    b.append('<rect x="4" y="242" width="352" height="78" rx="10" class="p-res"/>')
    b.append(t(14, 261, "For each site, the same operation", 12.5, bold=True, cls="t-res"))
    b.append('<rect x="14" y="270" width="96" height="40" rx="6" class="paper"/>')
    b.append(t(62, 287, "tonnes CO₂", 12, "middle", True) + t(62, 302, "per year", 11.5, "middle"))
    b.append(t(121, 295, "×", 16, "middle", True))
    b.append('<rect x="132" y="270" width="104" height="40" rx="6" class="paper"/>')
    b.append(t(184, 287, "€ per tonne", 12, "middle", True) + t(184, 302, "unit value", 11.5, "middle"))
    b.append(t(247, 295, "=", 16, "middle", True))
    b.append('<rect x="258" y="270" width="88" height="40" rx="6" class="paper"/>')
    b.append(t(302, 287, "€ per year", 12, "middle", True) + t(302, 302, "in appraisal", 11.5, "middle"))
    return figure(
        "fsites", 324, "Two proposed sites for the same homes, and how their travel CO2 would be valued",
        "Two panels. Site A lies beside a station: trips from its homes are shorter and more of them are by train, bus or "
        "bike, so its bar of estimated tonnes of CO2 a year is short. Site B lies at the urban edge: trips are longer and "
        "most are by car, so its bar is long. Below, the same operation for each site: tonnes of CO2 per year times euros "
        "per tonne, the appraisal unit value, equals euros per year in the appraisal.",
        "".join(b),
        "The routes and modes available from a site decide how far its residents travel and by what, and so its "
        "estimated tonnes of CO₂ a year. Both sites are valued with the same euros per tonne, so the difference in euros "
        "follows the difference in tonnes. The bars show direction only; the worked example below puts numbers on it.")


# ---------------------------------------------------------------- 3b. what a municipal pilot would test
def pilot():
    b = ['<rect x="4" y="4" width="352" height="26" rx="8" class="p-res"/>',
         t(180, 22, "Planned pilot · not yet carried out", 12.5, "middle", True, "t-res")]
    steps = [
        ("1 · Compare candidate sites", "travel CO₂ of two sites for the same homes"),
        ("2 · Check the estimates", "against travel observed in comparable areas"),
        ("3 · Ask the planners", "did it change the choice, or point to a measure?"),
    ]
    y = 40
    for i, (h, s) in enumerate(steps):
        b.append(f'<rect x="4" y="{y}" width="352" height="50" rx="10" class="p-neutral"/>')
        if i == 0:
            b.append(house(18, y + 16, 0.9) + house(40, y + 16, 0.9))
        elif i == 1:
            b.append(f'<rect x="18" y="{y + 26}" width="9" height="12" class="bar-fact"/>'
                     f'<rect x="30" y="{y + 18}" width="9" height="20" class="bar-fact"/>'
                     f'<path class="ink-l" d="M44 {y + 28}l5 5 9 -11"/>')
        else:
            b.append(t(38, y + 34, "?", 22, "middle", True, "t-res"))
        b.append(t(72, y + 21, h, 12.5, bold=True))
        b.append(t(72, y + 38, s, 11.5))
        if i < 2:
            b.append(arrow_down(180, y + 50, y + 60))
        y += 60
    return figure(
        "fpilot", 222, "What a municipal pilot would test",
        "Planned work, not yet carried out. Three steps. One: compare the estimated travel CO2 of two candidate sites for "
        "the same homes. Two: check the estimates against observed travel from comparable built areas. Three: ask the "
        "planners whether the comparison changed their choice or pointed to a measure worth appraising.",
        "".join(b),
        "A pilot would test two things that the published method does not yet show: whether estimates for unbuilt sites "
        "match travel observed in comparable areas, and whether the comparison changes a real planning decision.")


if __name__ == "__main__":
    for name, fn in [("fig_charge_triggers", charge_triggers), ("fig_charge_cue", charge_cue),
                     ("fig_two_sites", two_sites), ("fig_pilot", pilot)]:
        (OUT / f"{name}.html").write_text(fn(), encoding="utf-8")
        print("wrote", name)


# ---------------------------------------------------------------- 2. Finland and Sweden, by what is charged
def ico(inner):
    return (f'<svg class="fig cmp-ico" viewBox="0 0 40 28" aria-hidden="true" '
            f'xmlns="http://www.w3.org/2000/svg">{inner}</svg>')


ICONS = {
    "reg": ico('<rect x="3" y="3" width="20" height="22" rx="2" class="paper"/>'
               '<path class="ink-l" d="M7 9H19M7 14H19M7 19H14"/>' + car(18, 13, 0.6)),
    "year": ico('<rect x="5" y="5" width="26" height="20" rx="2" class="paper"/>'
                '<path class="ink-l" d="M5 11H31M11 2V7M25 2V7M10 16H14M17 16H21M24 16H28M10 20H14"/>'),
    "fuel": ico(pump(10, 4, 1.05)),
    "cross": ico('<line x1="12" y1="2" x2="12" y2="26" class="border" stroke-dasharray="3 2.5"/>'
                 + clock(28, 14, 9)),
}

ROWS = [
    ("reg", "First registration",
     "Car tax, one-time; the rate depends on rated CO₂, and is 0% for battery-electric cars",
     "Climate bonus for new low-emission cars, July 2018 to 8 November 2022"),
    ("year", "Each year of ownership",
     "Vehicle tax: a basic tax and, where it applies, a driving-power tax; raised for electric cars in 2026",
     "Vehicle tax, higher for the first three years on new high-emission cars (malus, from July 2018)"),
    ("fuel", "Fuel",
     "Excise with energy and CO₂ components (carbon tax since 1990). <em>Distribution obligation</em>: a share of the energy supplied",
     "Carbon tax since 1991. <em>Reduction obligation</em>: a cut in life-cycle emissions, 10% from 1 July 2025"),
    ("cross", "A timed road crossing",
     "No road-use charge in operation under the EU Eurovignette rules (Government, August 2025)",
     "Congestion tax in Stockholm (2007) and Gothenburg (2013)"),
]


def comparison_table():
    rows = "".join(
        f'<tr><th scope="row">{ICONS[k]}<span>{label}</span></th>'
        f'<td data-c="Finland">{fi}</td><td data-c="Sweden">{se}</td></tr>' for k, label, fi, se in ROWS)
    return ('<div class="cmp-wrap">\n<table class="cmp" aria-describedby="cmp-cap">'
            '<thead><tr><th scope="col">Charged on</th><th scope="col">Finland</th><th scope="col">Sweden</th></tr></thead>'
            f'<tbody>{rows}</tbody></table>\n<p class="fine" id="cmp-cap">What each country charges, by the thing that '
            'triggers the charge. Dates and sources are in the timelines below.</p>\n</div>\n')


if __name__ == "__main__":
    (OUT / "fig_fi_se_compare.html").write_text(comparison_table(), encoding="utf-8")
    print("wrote fig_fi_se_compare")


# ---------------------------------------------------------------- P2. Swedish estimates on one scale
def sweden_bars():
    sc = 14  # drawing units per percentage point, same for all four bars
    b = []
    y = 4
    for head, rows in [("Combined reform", [("Andersson 2019", 10.9), ("Yu 2024, without Denmark", 12.9)]),
                       ("Carbon tax alone", [("Andersson 2019", 6.3), ("Yu 2024, without Denmark", 7.7)])]:
        b.append(f'<rect x="4" y="{y}" width="352" height="108" rx="10" class="p-neutral"/>')
        b.append(t(14, y + 24, head, 14, bold=True))
        yy = y + 38
        for lab, v in rows:
            b.append(t(14, yy + 12, lab, 11.5, cls="t-mute"))
            b.append(f'<rect x="14" y="{yy + 17}" width="{v * sc:.1f}" height="14" rx="3" class="bar-fact"/>')
            b.append(t(14 + v * sc + 6, yy + 29, f"{v}%".replace(".", "."), 12.5, bold=True))
            yy += 34
        y += 118
    # rows above: second row offset
    return figure(
        "fswe", 238, "Estimated fall in Swedish transport CO2 per person, 1990–2005",
        "Two panels on one scale. Combined reform: Andersson 2019 estimates 10.9 per cent; Yu 2024, with a comparison "
        "that leaves out Denmark, 12.9 per cent. Carbon tax alone: Andersson 6.3 per cent and Yu 7.7 per cent.",
        "".join(b),
        "Estimated falls in transport CO₂ per person in Sweden over 1990–2005, against a constructed comparison of "
        "countries, not observed traffic counts. The combined-reform estimates cover the carbon tax and the extension of "
        "VAT to fuel; the carbon-tax-alone estimates use additional modelling. Yu's alternative comparison leaves out "
        "Denmark. All bars use one scale.")


# ---------------------------------------------------------------- P2. capitalisation: one concrete chain
def capitalisation_fig():
    b = []
    labels = [("1 · A metro station is planned", "near a home"),
              ("2 · A shorter journey is expected", "from that home"),
              ("3 · Offers for the home can change", "what a buyer is willing to pay")]
    for i, (h, s) in enumerate(labels):
        y = 4 + i * 60
        b.append(f'<rect x="4" y="{y}" width="352" height="48" rx="10" class="{"p-fact" if i == 2 else "p-neutral"}"/>')
        if i == 0:
            b.append(house(16, y + 15, 1.0))
            b.append(f'<circle cx="52" cy="{y + 24}" r="10" class="paper"/>' + t(52, y + 28.5, "M", 12, "middle", True))
        elif i == 1:
            b.append(house(16, y + 15, 1.0))
            b.append(f'<path class="trip-b" d="M36 {y + 26}H44"/>')
            b.append(f'<circle cx="54" cy="{y + 24}" r="10" class="paper"/>' + t(54, y + 28.5, "M", 12, "middle", True))
        else:
            b.append(f'<path class="paper" d="M16 {y + 16}H40L50 {y + 24}L40 {y + 32}H16Z"/>'
                     f'<circle cx="21" cy="{y + 24}" r="2" class="pt"/>' + t(33, y + 28.5, "€", 11.5, "middle", True))
        b.append(t(74, y + 21, h, 12.5, bold=True, cls="t-fact" if i == 2 else None))
        b.append(t(74, y + 38, s, 11.5))
        if i < 2:
            b.append(arrow_down(180, y + 48, y + 60))
    return figure(
        "fcap", 172, "A possible chain from a planned station to a home's price",
        "Three steps. A metro station is planned near a home. A shorter journey is expected from that home. Offers for the "
        "home can change, because of what a buyer is willing to pay.",
        "".join(b),
        "A possible chain, not a measured one. A price study observes sale prices and estimates the combined effect of "
        "everything a project changes near the stations.", mini=True)


if __name__ == "__main__":
    (OUT / "fig_sweden_bars.html").write_text(sweden_bars(), encoding="utf-8")
    (OUT / "fig_capitalisation.html").write_text(capitalisation_fig(), encoding="utf-8")
    print("wrote P2 figures")
