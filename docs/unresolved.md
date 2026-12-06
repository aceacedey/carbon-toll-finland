# What is still open for planners

{.msg}
Questions 1 and 2 on [the start page](index.md) have first answers from MAPICO; questions 3 and 4, **who bears the cost** and **which measures cut most for their cost**, remain open. Four gaps stand between them and an answer.

::::{grid} 1 1 2 2
:gutter: 3

:::{grid-item-card} {octicon}`people;1.6em` A · Who pays, and where?
:class-card: research
**Gap:** ETS2 raises fuel prices from 2028; costs per household and neighbourhood are not measured

**Why planners care:** the Social Climate Fund and local compensation need targets

**What would answer it:** fossil fuel use behind each trip → covered CO₂ × permit price × pass-through, allocated to areas and income groups by a stated rule
:::

:::{grid-item-card} {octicon}`tag;1.6em` B · Will people respond to price?
:class-card: research
**Gap:** the national road model has no price variables

**Why planners care:** ETS2 is a price instrument

**What would answer it:** elasticities by trip type and area, linked to scenario models
:::

:::{grid-item-card} {octicon}`location;1.6em` C · What does a measure do here?
:class-card: research
**Gap:** in the 2023 Helsinki-region study, some national measures were allocated to the region by its share of vehicle-km

**Why planners care:** cycle lanes, transit and charging are placed street by street

**What would answer it:** trip-level demand as a model input where a measure acts on particular places
:::

:::{grid-item-card} {octicon}`law;1.6em` D · Is it worth it?
:class-card: research
**Gap:** costs and benefits are assessed case by case, apart from emission scenarios

**Why planners care:** budgets need € per tonne and co-benefits (health, time, safety)

**What would answer it:** unit values attached to scenario results, measure by measure
:::
::::

## How a household's ETS2 cost could be estimated

Gap A needs the fossil fuel behind each household's trips. The arithmetic itself is simple; the missing part is knowing who uses how many litres, and where.

```{raw} html
<figure class="fig-wrap">
<svg class="fig" viewBox="0 0 360 226" role="img" aria-labelledby="flitre-t flitre-d" xmlns="http://www.w3.org/2000/svg"><title id="flitre-t">From one litre of petrol to a household's yearly ETS2 cost</title><desc id="flitre-d">One litre of fossil petrol emits 2.3 kg CO2; at an assumed 45 euros per tonne with full pass-through that adds about 10 cents. A household using 500 litres a year pays about 52 euros more; one using 1,500 litres pays about 155 euros more.</desc><rect x="4" y="4" width="352" height="74" rx="10" class="p-neutral"/><g transform="translate(14 18) scale(1.1)" class="pump"><rect x="0" y="0" width="13" height="20" rx="2"/><rect class="win" x="2.5" y="3" width="8" height="5" rx="1"/><path d="M13 6h2.5q1.5 0 1.5 1.5V15q0 1.5 1.5 1.5T20 15V5" fill="none" stroke-width="1.8" class="hose"/></g><text x="44" y="26" font-size="12.5" text-anchor="start" font-weight="700">1 L fossil petrol</text><g class="arr"><line x1="152" y1="22" x2="164.0" y2="22.0" stroke-width="2"/><path d="M170 22L162.0 17.5L162.0 26.5Z"/></g><g transform="translate(176 10) scale(0.75)" class="cloud"><circle cx="7" cy="11" r="6"/><circle cx="14" cy="7" r="7"/><circle cx="21" cy="11" r="6"/><rect x="7" y="10" width="14" height="7"/></g><text x="200" y="26" font-size="12.5" text-anchor="start" font-weight="700" class="t-bad">2.3 kg CO₂</text><g class="arr"><line x1="276" y1="22" x2="286.0" y2="22.0" stroke-width="2"/><path d="M292 22L284.0 17.5L284.0 26.5Z"/></g><text x="352" y="26" font-size="12.5" text-anchor="end" font-weight="700">≈ €0.10</text><text x="14" y="50" font-size="12" text-anchor="start" class="t-mute">at €45 per tonne, with full pass-through:</text><text x="14" y="67" font-size="12" text-anchor="start" class="t-mute">45 × 0.0023 t ≈ €0.10 per litre</text><rect x="4" y="92" width="352" height="52" rx="10" class="p-neutral"/><text x="14" y="112" font-size="12.5" text-anchor="start" font-weight="700">Household A: 500 L a year</text><text x="14" y="132" font-size="12.5" text-anchor="start" class="t-bad">1.15 t CO₂ × €45 ≈ €52 a year</text><rect x="305.4" y="100" width="46.6" height="12" rx="3" class="bar-bad"/><rect x="4" y="152" width="352" height="52" rx="10" class="p-neutral"/><text x="14" y="172" font-size="12.5" text-anchor="start" font-weight="700">Household B: 1,500 L a year</text><text x="14" y="192" font-size="12.5" text-anchor="start" class="t-bad">3.45 t CO₂ × €45 ≈ €155 a year</text><rect x="212.3" y="160" width="139.7" height="12" rx="3" class="bar-bad"/><text x="180" y="220" font-size="11.5" text-anchor="middle" class="t-mute">Same fuel, price and pass-through; only the litres differ.</text></svg>
<figcaption>Illustrative: €45 per tonne (2020 prices) is the ETS2 trigger level, not a forecast; full pass-through assumed. See the economics page for the steps.</figcaption>
</figure>
```

{.bignum}
Totals → places → people → costs

{.fine}
Gaps B and C are stated by VTT's own reports (Markkanen et al. 2023, printed p. 13; Aittoniemi et al. 2023). Gaps A and D are my reading of the documents listed in [References](references.md); I have not found a Finnish study that answers them at neighbourhood scale.

{.next}
Next: [what I want to do about it](goal.md).
