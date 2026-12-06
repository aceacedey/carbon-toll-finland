# LIISA

{.quick}
**How much fuel did road traffic burn, and how much did it emit, in each Finnish municipality and in Finland, each year?** LIISA was VTT's road calculation model for that question.

```{raw} html
<div class="blackbox">
  <div class="in"><strong>In</strong><br>road driving in <a class="explain" href="vehicle-km.html">vehicle-km</a> by municipality, road type and vehicle class · fleet · <a class="explain" href="emission-factor.html">emission factors</a> · national fuel sales</div>
  <div class="arrow">→</div>
  <div class="box"><strong>LIISA</strong><br>km × litres per km → fuel; fuel × factors → emissions; totals matched to fuel sales</div>
  <div class="arrow">→</div>
  <div class="out"><strong>Out</strong><br>annual fuel (litres, energy) and emissions (CO₂, other gases) by vehicle class, municipality, province, Finland</div>
</div>
```

LIISA was the **road part** of the wider [LIPASTO](lipasto.md){.explain} system.

:::{dropdown} One input record: what a row means
:open:

| Municipality | Road category | Setting | Speed limit | Vehicle class | Driving |
|---|---|---|---|---|---|
| Alajärvi | main roads | built-up area | 80 km/h | passenger cars | **8,390 vehicle-km/day** |

One row is **all driving** by one vehicle class on one category of road in one municipality, as a daily average for the year. It is a sum, not a trip: it carries **no origin or destination** and no traveller.

Source: Mäkelä and Auvinen 2012, printed pp. 10–12.
:::

:::{dropdown} Where the inputs come from
- Road traffic volumes from counts and road statistics; street driving estimated for municipalities. <span class="access open">public in parts</span>
- Vehicle fleet and mileage. <span class="access open">public in parts</span> → [Traficom open vehicle data](vehicle-data.md){.explain}
- Emission factors from Finnish measurements and other sources; COPERT III results were among them (p. 43). → [emission factor](emission-factor.md){.explain}
- National fuel sales as a fixed total. → [fuel reconciliation](fuel-reconciliation.md){.explain}
- The exact historical input files: <span class="access unknown">access not established</span>

Source: Mäkelä and Auvinen 2012, pp. 24–25, 43.
:::

:::{dropdown} Worked example: kilometres → litres → energy → CO₂ (synthetic)
Teaching values, not a LIISA run: **1,000,000 vehicle-km/year**, **5 litres/100 km**, petrol **32 MJ/litre**, **2.3 kg CO₂/litre**.

| Step | Calculation | Result |
|---|---|---|
| Fuel | 1,000,000 km × 5 L ÷ 100 km | **50,000 litres/year** |
| Fuel energy | 50,000 L × 32 MJ/L | **1,600,000 MJ/year** |
| Same energy in kWh | 1,600,000 ÷ 3.6 | **444,444 kWh ≈ 0.444 GWh** ([GWh, not GW](energy-power.md){.explain}) |
| CO₂ | 50,000 L × 2.3 kg/L | **115,000 kg = 115 t/year** |
| Per passenger (2 on board) | 115,000,000 g ÷ 2,000,000 [passenger-km](passenger-km.md){.explain} | **57.5 g CO₂/passenger-km** |

The arithmetic shows the units. LIISA itself also matched its totals to national fuel sales.
:::

:::{dropdown} What changes if an input changes
- Twice the driving, same consumption and factors: twice the litres and twice the CO₂.
- A lower consumption per km (newer cars): fewer litres and less CO₂ for the same driving.
- National fuel sales are fixed: more driving in one municipality changes **how fuel is shared** between areas and vehicles, not the national fuel total.
:::

:::{dropdown} Boundary and assumptions
Exhaust from road vehicles **driven in Finland** (territorial), in the year counted. Fuel production, vehicle manufacture and infrastructure are outside. Results are where vehicles drove, not where travellers live.
:::

:::{dropdown} Check it: sources and vintage
- Mäkelä, K., Auvinen, H. (2012). *LIISA 2011*. VTT-R-03246-12, [pp. 10–12](https://publications.vtt.fi/julkaisut/muut/2012/VTT-R-03246-12.pdf#page=11), pp. 24–25, 43.
- VTT's LIPASTO models, LIISA among them, produced Finland's inventory up to the **2025 submission**. In the **2026 submission** LIISA results are kept for road years **1990–2016**, and [LIIKE](liike.md){.explain} with [COPERT](copert.md){.explain} recalculated the road series from 2017 (Statistics Finland 2026, section 3.2.5).
:::
