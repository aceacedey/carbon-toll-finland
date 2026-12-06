# What our results answer, and what is still open

{.msg}
The four questions on the [start page](index.md), after the results: the first two have **first answers under stated conditions**; for the last two, this page lists **what still has to be estimated**.

## The four questions, after the results

::::{grid} 1 1 2 2
:gutter: 3

:::{grid-item-card} ![](_static/icons/pin_fact.svg){.ico} 1 · Where do travel emissions arise?
:class-card: fact
**First answer.** The published GEMMAT analysis maps car and public-transport CO₂ by origin on H3 hexagons in the Helsinki Metropolitan Area, from phone-based travel demand (Dey, Marín-Flores and Tenkanen 2026).

**Conditions:** car and public transport only; one region in the published paper; the [Mobility Explorer](mapico.md) extends the estimates to five city regions, and their data paper is in preparation.
:::

:::{grid-item-card} ![](_static/icons/walker_fact.svg){.ico} 2 · Who can travel within a climate target?
:class-card: fact
**First answer.** In four city regions, fewer than 6% of users meet their weekly needs within 7 kg CO₂e by petrol or diesel car, 38% by electric car and 61–70% by public transport ([carbon budget](carbon_budget.md)).

**Conditions:** a preprint; modelled weekly itineraries inferred from phone records; one weekly benchmark.
:::

:::{grid-item-card} ![](_static/icons/euro_research.svg){.ico} 3 · Who bears the cost of carbon pricing?
:class-card: research
**Still to estimate:** the fossil fuel used for each area's trips, the ETS2 allowance price, how far suppliers pass it on to pump prices, and the income of the areas where the trips start.
:::

:::{grid-item-card} ![](_static/icons/bus_research.svg){.ico} 4 · Which measures cut most for their cost, where?
:class-card: research
**Still to estimate:** what named measures change in the trips made from particular places, what the measures cost, and their effects on time, safety and CO₂ valued with appraisal [unit values](explain/unit-values.md){.explain}.
:::
::::

## What each open question needs

::::{grid} 1 1 2 2
:gutter: 3

:::{grid-item-card} {octicon}`people;1.6em` For question 3 · Who pays, and where?
:class-card: research
**What is missing:** ETS2 raises fuel prices from 2028; costs per household and neighbourhood are not measured in the sources used on this site

**Why planners care:** the Social Climate Fund and local compensation need to know who is affected

**What would answer it:** fossil fuel use behind each trip → covered CO₂ × allowance price × pass-through, allocated to areas and income groups by a stated rule
:::

:::{grid-item-card} {octicon}`tag;1.6em` For questions 3 and 4 · How do people respond to price?
:class-card: research
**What is missing:** in the 2023 method, ELIISA takes mileage as an input and contains no price-related variables, so a response to prices has to be estimated elsewhere (Markkanen et al. 2023, printed pp. 13 and 18)

**Why planners care:** ETS2 is a price instrument

**What would answer it:** elasticities by trip type and area, entered into scenario models as mileage paths
:::

:::{grid-item-card} {octicon}`location;1.6em` For question 4 · What does a measure do here?
:class-card: research
**What is missing:** in the 2023 Helsinki-region study, some national measures were allocated to the region by its share of vehicle-km (Aittoniemi et al. 2023)

**Why planners care:** cycle lanes, transit and charging are placed street by street

**What would answer it:** trip-level demand as a model input where a measure acts on particular places
:::

:::{grid-item-card} {octicon}`law;1.6em` For question 4 · Is it worth it, here?
:class-card: research
**What is missing:** the emission scenarios and the appraisals cited on this site come from separate studies; could policy scenarios be linked to appraisal values and local costs?

**Why planners care:** budgets need € per tonne and co-benefits (health, time, safety)

**What would answer it:** unit values attached to scenario results, measure by measure and place by place
:::
::::

## How a household's ETS2 cost could be estimated

Question 3 needs the fossil fuel behind each household's trips. The arithmetic itself is simple; the missing part is knowing who uses how many litres, and where.

```{raw} html
<figure class="fig-wrap">
<svg class="fig" viewBox="0 0 360 226" role="img" aria-labelledby="flitre-t flitre-d" xmlns="http://www.w3.org/2000/svg"><title id="flitre-t">From one litre of petrol to a household's yearly ETS2 cost</title><desc id="flitre-d">One litre of fossil petrol emits 2.3 kg CO2; at an assumed 45 euros per tonne with full pass-through that adds about 10 cents. A household using 500 litres a year pays about 52 euros more; one using 1,500 litres pays about 155 euros more.</desc><rect x="4" y="4" width="352" height="74" rx="10" class="p-neutral"/><g transform="translate(14 18) scale(1.1)" class="pump"><rect x="0" y="0" width="13" height="20" rx="2"/><rect class="win" x="2.5" y="3" width="8" height="5" rx="1"/><path d="M13 6h2.5q1.5 0 1.5 1.5V15q0 1.5 1.5 1.5T20 15V5" fill="none" stroke-width="1.8" class="hose"/></g><text x="44" y="26" font-size="12.5" text-anchor="start" font-weight="700">1 L fossil petrol</text><g class="arr"><line x1="152" y1="22" x2="164.0" y2="22.0" stroke-width="2"/><path d="M170 22L162.0 17.5L162.0 26.5Z"/></g><g transform="translate(176 10) scale(0.75)" class="cloud"><circle cx="7" cy="11" r="6"/><circle cx="14" cy="7" r="7"/><circle cx="21" cy="11" r="6"/><rect x="7" y="10" width="14" height="7"/></g><text x="200" y="26" font-size="12.5" text-anchor="start" font-weight="700" class="t-bad">2.3 kg CO₂</text><g class="arr"><line x1="276" y1="22" x2="286.0" y2="22.0" stroke-width="2"/><path d="M292 22L284.0 17.5L284.0 26.5Z"/></g><text x="352" y="26" font-size="12.5" text-anchor="end" font-weight="700">≈ €0.10</text><text x="14" y="50" font-size="12" text-anchor="start" class="t-mute">at €45 per tonne, with full pass-through:</text><text x="14" y="67" font-size="12" text-anchor="start" class="t-mute">45 × 0.0023 t ≈ €0.10 per litre</text><rect x="4" y="92" width="352" height="52" rx="10" class="p-neutral"/><text x="14" y="112" font-size="12.5" text-anchor="start" font-weight="700">Household A: 500 L a year</text><text x="14" y="132" font-size="12.5" text-anchor="start" class="t-bad">1.15 t CO₂ × €45 ≈ €52 a year</text><rect x="305.4" y="100" width="46.6" height="12" rx="3" class="bar-bad"/><rect x="4" y="152" width="352" height="52" rx="10" class="p-neutral"/><text x="14" y="172" font-size="12.5" text-anchor="start" font-weight="700">Household B: 1,500 L a year</text><text x="14" y="192" font-size="12.5" text-anchor="start" class="t-bad">3.45 t CO₂ × €45 ≈ €155 a year</text><rect x="212.3" y="160" width="139.7" height="12" rx="3" class="bar-bad"/><text x="180" y="220" font-size="11.5" text-anchor="middle" class="t-mute">Same fuel, price and pass-through; only the litres differ.</text></svg>
<figcaption>Illustrative: €45 per tonne (2020 prices) is the ETS2 trigger level, not a forecast; full pass-through assumed. See the economics page for the steps.</figcaption>
</figure>
```

{.fine}
The limits on price response and place are stated in VTT's own reports (Markkanen et al. 2023, printed pp. 13 and 18; Aittoniemi et al. 2023). The items on costs and appraisal are my reading of the documents listed in [References](references.md); I have not found a Finnish study that answers them at neighbourhood scale.

{.next}
Next: [what we are building next, and which question each piece serves](ongoing.md).
