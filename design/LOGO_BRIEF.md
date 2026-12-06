# Logo brief: Carbon Toll · Finland

For a joint brainstorm by Claude and Codex, with Subhrasankha deciding. This folder is outside `docs/`, so nothing here is published on the website.

## The site

*Carbon Toll* is an independent personal research website by Subhrasankha Dey (not funded by MAPICO or Aalto University). It tells the story of transport emissions in Finland through three missing dimensions: **places** (where emissions start), **people** (who travels, who fits a carbon budget) and **prices** (who pays for carbon prices, fuel rules and road taxes). Name: *Carbon Toll* — a toll is what a journey costs (Dupuit's 1844 bridge toll started transport economics) and also the damage it does. Subtitle: "Travel-related carbon emissions in Finland: where they arise, who produces them, and who bears their cost."

## What the logo must say

One idea in one image: **a journey leaves carbon that lands somewhere and costs someone.** Travel → emissions → place → price.

## Constraints

- Simple, flat, readable at 32 px (browser tab) and at 120 px (site sidebar).
- Colours from the site's colour key: light red `#D64545` (harm to the environment), green `#2E8A66` (potential good), blue `#2F6FB2` (facts), purple `#7B4FB3` (research that can help); use two or three; must work on white and on Furo's dark theme.
- The site's picture icons (car, bus, tram, train, bike, walker, phone, home, building, CO2 cloud, exhaust, grid) come from GEMMAT Figure 1 (CC BY 4.0); the logo may borrow their line style.
- No text inside the mark (the site name is set beside it).
- Must not resemble the Aalto "A!" logo or the MAPICO logo (tree, route lines, bicycle wheel), since the project is independent.
- No stock imagery, no trademarked symbols, no generic leaf-and-cloud cliché unless it is clearly reinvented.
- Deliver as SVG (vector), square viewBox; the site expects `docs/_static/brand/logo.svg`.

## Starting directions (to be extended, combined or rejected)

| Idea | Image | Story it tells |
|---|---|---|
| Footprint pin | a map pin holding a footprint or tyre track | travel leaves a mark at a place |
| Trail to a price | a dotted route ending in a small coin or price tag | a trip has a carbon cost |
| Hexagon trail | a route crossing two or three hexagons, one filled | emissions mapped by place (H3 grid) |
| Toll gate | a toll barrier or toll booth over a road, with a CO2 cloud as the coin | travel pays a carbon toll at a place |
| Place tag | a luggage tag on a puff of CO2 | emissions located by place and traveller |

## Process

1. Claude and Codex each propose three to five concepts as rough SVG sketches, with one line on the story each tells.
2. Subhrasankha shortlists two.
3. Refine: colour, 32 px test, dark-theme test.
4. Save the final file as `docs/_static/brand/logo.svg` (it replaces the current placeholder); optionally add `html_favicon` in `docs/conf.py`.
