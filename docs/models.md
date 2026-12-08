(how-finland-counts-and-forecasts-transport-emissions)=
# How Finland estimates and projects transport emissions

{.msg}
The [speed-limit appraisal](economics.md) estimated how much less CO₂ cars and vans would emit on the selected roads under a lower limit. The national inventory and the scenario models answer two other questions. The inventory estimates how much fuel road vehicles used and how much they emitted in past years, whereas scenario models estimate how fuel use and emissions could change under proposed policies. Road transport accounted for 95% of the emissions of domestic transport in 2024 ([Statistics Finland 2026, printed p. 106](https://unfccc.int/sites/default/files/resource/FI_NID_UNFCCC_BTR2_2024_2026-04-15.pdf#page=107)), so the examples here focus on road transport. For the inventory, Statistics Finland uses vehicle activity, fuel-sales statistics and emission factors.

(counting-from-kilometres-to-tonnes)=
## Estimating past emissions: from kilometres to tonnes

```{raw} html
<figure class="fig-wrap">
<svg class="fig" viewBox="0 0 360 222" role="img" aria-labelledby="funitsmm-t funitsmm-d" xmlns="http://www.w3.org/2000/svg"><title id="funitsmm-t">One quantity of fuel gives both an energy and a mass of CO2</title><desc id="funitsmm-d">50,000 litres from 1,000,000 vehicle-km at 5 litres per 100 km branch into fuel energy, 1,600,000 MJ or about 0.444 GWh, and exhaust CO2, 115 tonnes; with two people on board that is 57.5 g CO2 per passenger-km.</desc><rect x="40" y="4" width="280" height="52" rx="10" class="p-neutral"/><g transform="translate(52 16) scale(1.1)" class="pump"><rect x="0" y="0" width="13" height="20" rx="2"/><rect class="win" x="2.5" y="3" width="8" height="5" rx="1"/><path d="M13 6h2.5q1.5 0 1.5 1.5V15q0 1.5 1.5 1.5T20 15V5" fill="none" stroke-width="1.8" class="hose"/></g><text x="196" y="24" font-size="12.5" text-anchor="middle">1,000,000 vehicle-km × 5 L/100 km</text><text x="196" y="46" font-size="14" text-anchor="middle" font-weight="700">= 50,000 litres</text><g class="arr"><line x1="140" y1="58" x2="101.2" y2="80.9" stroke-width="2"/><path d="M96 84L105.2 83.8L100.6 76.1Z"/></g><g class="arr"><line x1="240" y1="58" x2="261.8" y2="79.8" stroke-width="2"/><path d="M266 84L263.5 75.2L257.2 81.5Z"/></g><rect x="4" y="86" width="172" height="92" rx="10" class="p-fact"/><g transform="translate(14 96) scale(1.0)" class="bolt"><path d="M9 0 1 12H7L5 22 14 8H8Z"/></g><text x="98" y="106" font-size="13.5" text-anchor="middle" font-weight="700" class="t-fact">Fuel energy</text><text x="90" y="128" font-size="12.5" text-anchor="middle">50,000 L × 32 MJ/L</text><text x="90" y="148" font-size="12.5" text-anchor="middle" font-weight="700">= 1,600,000 MJ</text><text x="90" y="168" font-size="12.5" text-anchor="middle" font-weight="700">≈ 0.444 GWh</text><rect x="184" y="86" width="172" height="92" rx="10" class="p-bad"/><g transform="translate(190 94) scale(0.9)" class="cloud"><circle cx="7" cy="11" r="6"/><circle cx="14" cy="7" r="7"/><circle cx="21" cy="11" r="6"/><rect x="7" y="10" width="14" height="7"/></g><text x="280" y="106" font-size="13.5" text-anchor="middle" font-weight="700" class="t-bad">Exhaust CO₂</text><text x="270" y="128" font-size="12.5" text-anchor="middle">50,000 L × 2.3 kg/L</text><text x="270" y="148" font-size="12.5" text-anchor="middle" font-weight="700">= 115 tonnes</text><text x="354" y="198" font-size="12" text-anchor="end" class="t-mute">÷ 2,000,000 passenger-km (2 on board)</text><text x="354" y="216" font-size="12.5" text-anchor="end" font-weight="700" class="t-mute">= 57.5 g CO₂ per passenger-km</text></svg>
<figcaption>Suppose cars travel 1,000,000 vehicle-km, use 5 litres per 100 km and carry two people each.</figcaption>
</figure>
```

::::{grid} 1 1 3 3
:gutter: 3

:::{grid-item-card} ![](_static/icons/car_fact.svg){.ico} [LIISA](explain/liisa.md){.explain}
:class-card: fact
VTT · road, by municipality · kept for road years **1990–2016** in the 2026 inventory series
:::

:::{grid-item-card} ![](_static/icons/building_fact.svg){.ico} [LIPASTO](explain/lipasto.md){.explain}
:class-card: fact
VTT · all modes; LIISA was its road part · unit factors per km
:::

:::{grid-item-card} ![](_static/icons/grid_fact.svg){.ico} [LIIKE](explain/liike.md){.explain} + [COPERT](explain/copert.md){.explain}
:class-card: fact
Statistics Finland · inventory from the **2026 submission** (LIPASTO models used until the 2025 submission); recalculated road series from **2017**
:::
::::

## Test a policy scenario

::::{grid} 1 1 2 2
:gutter: 3

:::{grid-item-card} ![](_static/icons/bus_fact.svg){.ico} [ELIISA](explain/eliisa.md){.explain}
:class-card: fact
VTT, 2022 · vehicle cohorts → km → energy → fuel blend → GHG, to 2050 · open-source input data
:::

:::{grid-item-card} {octicon}`graph;1.6em` Related models and studies
:class-card: fact
2015: fleet model [ALIISA](explain/aliisa.md){.explain} + economy model [VATTAGE](explain/vattage.md){.explain} · 2021: road inputs to [TIMES-VTT](explain/times-vtt.md){.explain} · 2025: the [KEITO](explain/keito.md){.explain} strategy scenarios
:::
::::

| | Step | Example |
|---|---|---|
| [{octicon}`list-unordered`]{.fact} | List measures | obligation, purchase subsidy, remote work |
| [{octicon}`gear`]{.fact} | Change model inputs | fleet, vehicle-km or fuel use |
| [{octicon}`sync`]{.fact} | Add them in [300 random orders](explain/random-orders.md){.explain} (VTT's 2022 study for Traficom) | report each measure's mean effect, with a 95% confidence interval |
| [{octicon}`graph`]{.fact} | Compare [WEM and WAM](explain/wem-wam.md){.explain} | with existing measures (WEM) vs with additional measures (WAM) |

{.bignum}
Helsinki-region road transport, 2040 vs 2005: −59% with existing measures (WEM), −82% with additional measures (WAM)

{.fine}
VTT for HSL (2023), printed p. 22; results of [scenarios, not predictions](explain/scenario.md){.explain}.

(limits-of-the-national-models)=
## How prices and regions enter the scenarios

::::{grid} 1 1 2 2
:gutter: 3

:::{grid-item-card} {octicon}`tag;1.4em` Prices, as kilometres driven each year
:class-card: research
ELIISA "does not contain any price-related variables". An economic model can therefore supply the average kilometres driven each year at the assumed fuel prices, and ELIISA uses these distances to estimate fuel use and emissions (VTT Technology 413, printed p. 13). In that report, the cost of driving entered only through the national kilometre projection and was the same in every scenario, so a change in energy prices did not change driving in the results (printed pp. 40–41). In the 2022 scenarios, VTT represented emissions trading for transport fuels as lower car and van mileage (Markkanen 2022, p. 21).
:::

:::{grid-item-card} {octicon}`location;1.4em` Regions, as a regional fleet
:class-card: research
ELIISA can take a regional fleet as input (printed p. 11). In the 2023 Helsinki-region study the fleet was regional and several measures were allocated by the region's share of [vehicle-km](explain/vehicle-km.md){.explain} or vehicles (Aittoniemi et al. 2023, printed pp. 17 and 23)
:::
::::

Trip counts and modelled route distances from our [MAPICO](mapico.md) work could help refine estimates of how far vehicles are driven in each region. We have yet to test this approach. Estimating household fuel use would require data on individual households.

Finland publishes its inventory as annual totals, and the published ELIISA scenarios give annual estimates. These annual figures leave open how much emissions vary between winter and summer.

{.fine}
Sources: Mäkelä and Auvinen 2009, 2012; Nylund et al. 2015; Markkanen 2022; Markkanen, Lauhkonen and Niemi 2023 (VTT Technology 413, printed p. 13); Aittoniemi et al. 2023 (HSL 1/2023); Markkanen and Aittoniemi 2025; Statistics Finland 2026. [All explanations](explain/index.md) · [References](references.md).

{.next}
Next: [do road transport emissions differ between winter and summer?](seasons.md)
