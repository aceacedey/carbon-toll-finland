# ELIISA

{.quick}
**How would Finland's road fleet, its energy use and its greenhouse gases develop to 2050 if a given set of policies held?** ELIISA is VTT's road scenario model (2022), built on the methods of [ALIISA](aliisa.md){.explain}.

```{raw} html
<div class="blackbox">
  <div class="in"><strong>In</strong><br>fleet in traffic use · new registrations and imports by powertrain · removal rates · km per vehicle by age · energy use per km by manufacture year · biofuel obligation</div>
  <div class="arrow">→</div>
  <div class="box"><strong>ELIISA</strong><br>each year: fleet → km → energy → fuel blend → greenhouse gases, for every vehicle cohort, then summed</div>
  <div class="arrow">→</div>
  <div class="out"><strong>Out</strong><br>fleet, <a class="explain" href="vehicle-km.html">vehicle-km</a>, energy (fuel and electricity), litres of each fuel, CO₂ · CH₄ · N₂O per year, to 2050, per <a class="explain" href="wem-wam.html">scenario</a></div>
</div>
```

:::{dropdown} One record: a vehicle cohort
:open:

| Vehicle type | Powertrain | Year of manufacture | Vehicles in 2030 | km per vehicle | Energy per km |
|---|---|---|---|---|---|
| passenger car (M1) | petrol | 2015 | 1,000 *(synthetic)* | 10,000 *(synthetic)* | 2.0 MJ/km *(synthetic)* |

One row is **all vehicles of one type, powertrain and manufacture year** in Finland in one scenario year. It is national: not a trip, not a road and not a place. The model works through every combination and sums them (VTT Technology 413, printed p. 11).
:::

:::{dropdown} The yearly sequence (as documented)
1. **Fleet:** last year's fleet + new registrations + imports − removals. Removals follow an end-of-life age per vehicle type; sales by powertrain are expert estimates (p. 12).
2. **Kilometres:** km per vehicle depend on age; for cars also on powertrain group. Calibrated so that 2021 matches official statistics and the national kilometre forecast (p. 13).
3. **Energy:** energy per km depends on manufacture year (newer engines more efficient); calibrated to official 2021 road energy use. Electricity for battery-electric and plug-in kilometres (p. 13–14).
4. **Fuel blend:** biofuel set to the legal minimum of the [distribution obligation](../economics.md); litres of each fuel follow from energy ÷ the blend's heat value (p. 14).
5. **Greenhouse gases:** CO₂ from fossil fuel use; CH₄ and N₂O from km by Euro class and street type; GWP100 of 28 and 265; biogenic CO₂ excluded, as in the national inventory (pp. 14–15).
:::

:::{dropdown} Worked example for the cohort (synthetic)
Teaching values, not an ELIISA run:

| Step | Calculation | Result |
|---|---|---|
| Cohort kilometres | 1,000 cars × 10,000 km | **10,000,000 vehicle-km** |
| Energy | 10,000,000 km × 2.0 MJ/km | **20,000,000 MJ ≈ 5.6 GWh** |
| Fuel | 20,000,000 MJ ÷ 32 MJ/litre (assumed blend heat value) | **625,000 litres** |
| CO₂ (fossil part only) | litres × fossil share × kg CO₂/litre | depends on the blend: biogenic CO₂ is not counted |

Note the order: ELIISA computes **energy first, then litres**, because petrol, ethanol and HVO hold different energy per litre. The simple [LIISA](liisa.md){.explain} teaching example went the other way, from litres to energy.
:::

:::{dropdown} What changes if an input changes
- 10% fewer km per car, everything else fixed: 10% less energy, fuel and CO₂ for that cohort.
- More battery-electric sales: fewer combustion cohorts in later years; electricity rises, litres fall.
- A fuel price rise: **no direct effect**. ELIISA "does not contain any price-related variables"; price effects can only enter through km paths taken from economic models (printed p. 13; fuel tax left out of the study, p. 18).
:::

:::{dropdown} Boundary and assumptions
Direct energy use and exhaust greenhouse gases of vehicles in Finland, national level (regional use needs an allocation, as in the Helsinki study). Not life-cycle: fuel production, vehicle manufacture and electricity generation are outside, unlike the life-cycle factors used in GEMMAT ([emission factor](emission-factor.md){.explain}). Input data are open-source; release of the model code is not established.
:::

:::{dropdown} Check it
Markkanen, J., Lauhkonen, A., Niemi, J. (2023). VTT Technology 413, [printed pp. 11–15](https://sarjaweb.vtt.fi/pdf/technology/2023/T413.pdf#page=12).
:::
