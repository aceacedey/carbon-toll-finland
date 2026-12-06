# How Finland counts and forecasts transport emissions

{.msg}
Two lines of models: one **counts** what happened, one **forecasts** what a policy would do. Click any name for what goes in, what happens inside and what comes out.

## Counting: from kilometres to tonnes

```{raw} html
<figure class="flow">
<svg viewBox="0 0 860 150" role="img" aria-labelledby="flow-t" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;font-family:inherit">
  <title id="flow-t">Worked example: 1,000,000 vehicle-km at 5 litres per 100 km gives 50,000 litres, 0.444 GWh of fuel energy and 115 tonnes of CO2, or 57.5 g per passenger-km with two on board</title>
  <g font-size="13" text-anchor="middle">
    <rect x="4" y="34" width="130" height="70" rx="10" fill="#EBF2FB" stroke="#B2CCEA"/>
    <text x="69" y="62" font-weight="700" fill="#2F6FB2">1,000,000</text><text x="69" y="82" fill="#12302A">vehicle-km/year</text>
    <text x="172" y="64" font-size="12" fill="#6B7A75">× 5 L</text><text x="172" y="80" font-size="12" fill="#6B7A75">/100 km</text>
    <rect x="210" y="34" width="120" height="70" rx="10" fill="#EBF2FB" stroke="#B2CCEA"/>
    <text x="270" y="62" font-weight="700" fill="#2F6FB2">50,000</text><text x="270" y="82" fill="#12302A">litres/year</text>
    <text x="368" y="36" font-size="12" fill="#6B7A75">× 32 MJ/L</text><text x="368" y="112" font-size="12" fill="#6B7A75">× 2.3 kg/L</text>
    <rect x="406" y="4" width="150" height="56" rx="10" fill="#EBF2FB" stroke="#B2CCEA"/>
    <text x="481" y="28" font-weight="700" fill="#2F6FB2">0.444 GWh</text><text x="481" y="47" fill="#12302A">fuel energy</text>
    <rect x="406" y="74" width="150" height="56" rx="10" fill="#FDEFEF" stroke="#F0B4B4"/>
    <text x="481" y="98" font-weight="700" fill="#D64545">115 t CO₂</text><text x="481" y="117" fill="#12302A">per year</text>
    <text x="623" y="98" font-size="12" fill="#6B7A75">÷ 2,000,000</text><text x="623" y="114" font-size="12" fill="#6B7A75">passenger-km</text>
    <rect x="690" y="74" width="160" height="56" rx="10" fill="#FDEFEF" stroke="#F0B4B4"/>
    <text x="770" y="98" font-weight="700" fill="#D64545">57.5 g</text><text x="770" y="117" fill="#12302A">CO₂/passenger-km</text>
  </g>
  <text x="4" y="146" font-size="11" fill="#6B7A75">Synthetic teaching values; two people on board. Units only, not a model run.</text>
</svg>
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
| [{octicon}`sync`]{.fact} | Add them in [300 random orders](explain/random-orders.md){.explain} | each measure's share of an overlapping cut |
| [{octicon}`graph`]{.fact} | Compare [WEM and WAM](explain/wem-wam.md){.explain} | existing vs additional measures |

{.bignum}
Helsinki region in 2040 vs 2005: −59% (WEM), −82% (WAM)

{.fine}
VTT for HSL (2023), printed p. 22; results of [scenarios, not predictions](explain/scenario.md){.explain}.

## Limits of the national models

::::{grid} 1 1 2 2
:gutter: 3

:::{grid-item-card} {octicon}`tag;1.4em` No price response
:class-card: research
ELIISA "does not contain any price-related variables"; fuel taxation left out
:::

:::{grid-item-card} {octicon}`location;1.4em` Place by mileage shares (one study)
:class-card: research
in the 2023 Helsinki-region study, some national measures were allocated by the region's share of [vehicle-km](explain/vehicle-km.md){.explain} (Aittoniemi et al. 2023)
:::
::::

{.fine}
Sources: Mäkelä and Auvinen 2009, 2012; Nylund et al. 2015; Markkanen 2022; Markkanen, Lauhkonen and Niemi 2023 (VTT Technology 413, printed p. 13); Aittoniemi et al. 2023 (HSL 1/2023); Markkanen and Aittoniemi 2025; Statistics Finland 2026. [All explanations](explain/index.md) · [References](references.md).

{.next}
Next: [the data behind these models](data.md).
