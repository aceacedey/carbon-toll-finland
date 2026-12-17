(my-plan-so-far)=
# My plan so far: the travel CO₂ of new homes, valued and compared

{.msg}
For each proposed housing development, I plan to estimate **the travel CO₂ its residents are likely to cause**, to value it with **Finland's official unit values**, and to compare it with **the measures that could cut it**. The estimate would be made at planning stage, from mobile-phone data aggregated by area.

The [comparison of Finland and Sweden](pricing/finland-sweden.md) ends with a gap that both countries share: neither a tax on fuel nor a congestion charge values the travel that the location of a home brings with it. This page sets out how I plan to estimate and value that travel.

(why-a-new-home-is-also-a-travel-decision)=
## Why the site of a new home matters for travel emissions

A housing development is a group of new homes planned on one site. Once the homes are built, their residents start their everyday trips from that site, so the choice of site also affects how far they travel and by which mode. For new buildings covered by Finland's Construction Act, a climate declaration reports the carbon footprint of the building and its site, and its boundary leaves out traffic related to the use of the building. I therefore want to estimate the **expected travel CO₂** of a site: the CO₂ that the everyday trips of its future residents would produce in a year, estimated before the homes are built.

```{raw} html
<figure class="fig-wrap">
<svg class="fig" viewBox="0 0 360 232" role="img" aria-labelledby="fplanb-t fplanb-d" xmlns="http://www.w3.org/2000/svg"><title id="fplanb-t">A new residential building: what Finland's climate declaration counts, and what it leaves out</title><desc id="fplanb-d">A block of flats beside two lists. Counted in the climate declaration: making the construction products, transport to the site and construction, replacing products over 50 years, the energy used in the building over 50 years, and demolition and waste treatment. Not counted: the residents' travel, because the decree leaves out traffic related to the use of the building. The plan on this page estimates that part.</desc><rect x="10" y="34" width="50" height="100" rx="2" class="bld"/><rect x="17" y="43" width="12" height="12" class="paper"/><rect x="41" y="43" width="12" height="12" class="paper"/><rect x="17" y="65" width="12" height="12" class="paper"/><rect x="41" y="65" width="12" height="12" class="paper"/><rect x="17" y="87" width="12" height="12" class="paper"/><rect x="41" y="87" width="12" height="12" class="paper"/><rect x="29" y="112" width="12" height="22" class="paper"/><rect x="72" y="4" width="284" height="130" rx="10" class="p-fact"/><text x="82" y="24" font-size="12.5" text-anchor="start" font-weight="700" class="t-fact">Counted in the climate declaration</text><text x="82" y="44" font-size="12" text-anchor="start">making the construction products</text><text x="82" y="63" font-size="12" text-anchor="start">transport to the site and construction</text><text x="82" y="82" font-size="12" text-anchor="start">replacing products over 50 years</text><text x="82" y="101" font-size="12" text-anchor="start">energy used in the building over 50 years</text><text x="82" y="120" font-size="12" text-anchor="start">demolition and waste treatment</text><g class="arr"><line x1="35" y1="138" x2="35" y2="152" stroke-width="2"/><path d="M35 158L39.5 150L30.5 150Z"/></g><rect x="4" y="162" width="352" height="66" rx="10" class="p-res"/><text x="14" y="182" font-size="12.5" text-anchor="start" font-weight="700" class="t-res">Not counted: the residents' travel</text><text x="14" y="201" font-size="12" text-anchor="start">The decree leaves out traffic related to the use</text><text x="14" y="218" font-size="12" text-anchor="start">of the building. My plan estimates this part.</text></svg>
<figcaption>The stages follow the decree on the climate declaration (1027/2024, sections 4, 6 and 11). The purple box is the part that this page is about.</figcaption>
</figure>
```

The declaration therefore covers the building, whereas the travel of its future residents is not part of it. I plan to estimate that travel for proposed housing sites before a site is chosen. In the sources I checked, I have not found a Finnish rule or study that estimates the expected travel CO₂ of a proposed housing development and values it at planning stage.

(the-plan)=
## The plan in three steps

Suppose the station site has shorter trips and a larger share by public transport or cycling, whereas trips from the edge site are longer and mostly by car. The drawing follows that assumption through the three steps below.

```{raw} html
:file: _static/pricing/fig_two_sites.html
```

::::{grid} 1 1 3 3
:gutter: 3

:::{grid-item-card} ![](_static/icons/pin_research.svg){.ico} 1 · Estimate
:class-card: research
the expected travel CO₂ of a site, in tonnes per resident per year, from the trips that start in the H3 hexagons around it ([GEMMAT](explain/gemmat.md){.explain}); the input is [mobile-phone flows between areas](explain/phone-data.md){.explain}, so no person is tracked
:::

:::{grid-item-card} ![](_static/icons/euro_research.svg){.ico} 2 · Value
:class-card: research
tonnes × Finland's [unit value](explain/unit-values.md){.explain} per tonne of CO₂, which is €280 for 2030 in 2022 prices; shown beside it, what [ETS2](explain/ets2.md){.explain} could add to the residents' fuel bills from 2028
:::

:::{grid-item-card} ![](_static/icons/bus_research.svg){.ico} 3 · Compare
:class-card: research
the measures that could cut the travel CO₂ near the site, such as public-transport service, cycling links, charging points and parking policy, in euros per tonne of CO₂ avoided
:::
::::

(one-worked-example)=
## One worked example: two sites for the same homes

Suppose a city can place homes for 1,000 residents on one of two sites. Suppose step 1 gives an expected travel CO₂ of 0.4 tonnes per resident per year at site A, which lies beside frequent public transport, and 1.2 tonnes at site B, from which most trips are made by car. Suppose also that two measures are possible at site B: a bus service that would cost €150,000 a year and avoid 300 tonnes, and a cycling link that would cost €60,000 a year and avoid 250 tonnes. All of these numbers are chosen for the example, and none of them is a MAPICO result. The value per tonne is Finland's unit value for emissions in 2030, €280 in 2022 prices ([Metsäranta et al. 2024, table 1, printed p. 13](https://www.doria.fi/bitstream/handle/10024/190638/vj_2024-81_978-952-405-232-0.pdf?sequence=5#page=13)).

```{raw} html
<figure class="fig-wrap">
<svg class="fig" viewBox="0 0 360 362" role="img" aria-labelledby="fplanx-t fplanx-d" xmlns="http://www.w3.org/2000/svg"><title id="fplanx-t">Two sites for the same homes, in three steps: estimate the tonnes, value them, compare measures</title><desc id="fplanx-d">Step 1, estimate: site A, 1,000 residents times 0.4 tonnes each gives 400 tonnes of CO2 a year; site B, 1,000 residents times 1.2 tonnes each gives 1,200 tonnes a year. Step 2, value: at 280 euros per tonne, site A comes to 112,000 euros a year and site B to 336,000 euros a year. Step 3, compare two measures at site B: a bus service at 150,000 euros a year divided by 300 tonnes avoided costs 500 euros per tonne; a cycling link at 60,000 euros a year divided by 250 tonnes avoided costs 240 euros per tonne. A dashed line marks the unit value of 280 euros per tonne. All numbers except the unit value are chosen for the example.</desc><rect x="4" y="4" width="352" height="112" rx="10" class="p-neutral"/><text x="14" y="23" font-size="13" text-anchor="start" font-weight="700">1 · Estimate: tonnes of CO₂ a year</text><path class="bld" d="M14 50V40.5L22.5 33L31 40.5V50Z"/><text x="38" y="46" font-size="12" text-anchor="start">Site A: 1,000 residents × 0.4 t each</text><rect x="38" y="53" width="76" height="12" rx="3" class="bar-bad"/><text x="120" y="64" font-size="12.5" text-anchor="start" font-weight="700">= 400 t</text><path class="bld" d="M14 92V82.5L22.5 75L31 82.5V92Z"/><text x="38" y="88" font-size="12" text-anchor="start">Site B: 1,000 residents × 1.2 t each</text><rect x="38" y="95" width="228" height="12" rx="3" class="bar-bad"/><text x="272" y="106" font-size="12.5" text-anchor="start" font-weight="700">= 1,200 t</text><g class="arr"><line x1="180" y1="118" x2="180" y2="126" stroke-width="2"/><path d="M180 132L184.5 124L175.5 124Z"/></g><rect x="4" y="134" width="352" height="86" rx="10" class="p-neutral"/><text x="14" y="153" font-size="13" text-anchor="start" font-weight="700">2 · Value: tonnes × €280 per tonne</text><text x="14" y="173" font-size="12" text-anchor="start">Site A: 400 t × €280 = <tspan font-weight="700">€112,000 a year</tspan></text><text x="14" y="192" font-size="12" text-anchor="start">Site B: 1,200 t × €280 = <tspan font-weight="700">€336,000 a year</tspan></text><text x="14" y="211" font-size="11.5" text-anchor="start" class="t-mute">€280: Finland's unit value for 2030, in 2022 prices</text><g class="arr"><line x1="180" y1="222" x2="180" y2="230" stroke-width="2"/><path d="M180 236L184.5 228L175.5 228Z"/></g><rect x="4" y="238" width="352" height="120" rx="10" class="p-res"/><text x="14" y="257" font-size="13" text-anchor="start" font-weight="700" class="t-res">3 · Compare: two measures at site B</text><text x="14" y="276" font-size="12" text-anchor="start">Bus service: €150,000 a year ÷ 300 t avoided</text><rect x="14" y="282" width="250" height="12" rx="3" class="bar-fact"/><text x="270" y="293" font-size="12.5" text-anchor="start" font-weight="700">= €500 / t</text><text x="14" y="312" font-size="12" text-anchor="start">Cycling link: €60,000 a year ÷ 250 t avoided</text><rect x="14" y="318" width="120" height="12" rx="3" class="bar-fact"/><text x="270" y="329" font-size="12.5" text-anchor="start" font-weight="700">= €240 / t</text><line x1="154" y1="279" x2="154" y2="297" class="border" stroke-dasharray="4 3"/><line x1="154" y1="315" x2="154" y2="336" class="border" stroke-dasharray="4 3"/><text x="154" y="349" font-size="11.5" text-anchor="middle" class="t-mute">dashed line: unit value, €280 per tonne</text></svg>
<figcaption>The residents, the tonnes per resident, and the costs and effects of the two measures are chosen for the example. €280 per tonne is Finland's unit value for 2030, in 2022 prices. "€ / t" stands for euros per tonne of CO₂ avoided.</figcaption>
</figure>
```

The same homes would bring 400 tonnes of travel CO₂ a year at site A and 1,200 tonnes at site B, so the choice of site is worth 800 × €280 = €224,000 a year in the appraisal. At site B, the cycling link would avoid a tonne for €240, which is less than the €280 at which the appraisal values that tonne, whereas the bus service would cost €500 per tonne. A complete appraisal would also value the travel time, safety and other effects of each measure, as the [speed-limit example](#is-a-measure-worth-doing-cost-benefit-analysis) shows, so the cost per tonne alone does not decide between them.

The unit value is a value used in an appraisal, and no resident pays it. What residents could pay from 2028 is the effect of ETS2 on the fuel price. Suppose a household at site B buys 1,000 litres of petrol a year. With the increase of 10.35 cents per litre from the [household example](#what-does-a-carbon-price-change-for-a-household-carbon-pricing), which assumes an allowance price of €45 per tonne and full pass-through, this household would pay 1,000 × €0.1035 ≈ €104 more a year before VAT.

(what-is-still-open)=
## What is still open

- {octicon}`people` **Who moves in.** Future residents may travel differently from the people who live near the site today, so an estimate from today's trips is a first approximation.
- {octicon}`package` **Travel is one part of a footprint.** In the Finnish studies cited in the table, households with lower emissions from driving or housing energy did not always have lower total footprints (Heinonen et al. 2013; Ottelin, Heinonen and Junnila 2015). The plan therefore reports travel CO₂ and does not rank sites by total footprint.
- {octicon}`tag` **Value and price side by side.** The unit value answers what a tonne is worth in an appraisal, and the ETS2 price answers what fuel suppliers are charged for it. I show both and do not add them.
- {octicon}`law` **Who would use the number.** Whether the estimate should inform the choice of site, the conditions of a plan or a payment by the developer is a decision for planners and lawmakers. I have not examined the legal basis for any of these uses.
- {octicon}`search` **Earlier work.** I have checked the sources listed on this page. A study or a rule that already does what the plan describes may exist outside them.

(plan-more)=
## More on the plan

```{toctree}
:maxdepth: 1

What already exists <plan/prior-work>
What each step needs <plan/step-needs>
Who could use the estimate <plan/business-model>
My first version <plan/first-version>
```

{.fine}
Sources: Decree 1027/2024; Metsäranta et al. 2024; Dey, Marín-Flores and Tenkanen 2026; Heinonen et al. 2013; Ottelin, Heinonen and Junnila 2015. The sources for earlier work are on [What already exists](plan/prior-work.md). [References](references.md).

{.next}
Next: [What already exists, part by part](plan/prior-work.md)
