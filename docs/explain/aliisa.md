# ALIISA

{.quick}
**VTT's earlier road fleet scenario model, an Excel model** that simulated CO₂ of cars, vans and heavy vehicles to 2050 from assumptions on fuel consumption and kilometres. VTT's 2015 study describes it as a sub-model of [LIISA](liisa.md){.explain} (Nylund et al. 2015, printed p. 10).

```{raw} html
<figure class="fig-wrap">
<svg class="fig" viewBox="0 0 360 138" role="img" aria-labelledby="forder-t forder-d" xmlns="http://www.w3.org/2000/svg"><title id="forder-t">ALIISA starts from litres; ELIISA starts from energy</title><desc id="forder-d">ALIISA: kilometres times litres per kilometre give litres, then energy and CO2. ELIISA: kilometres times energy per kilometre give energy, then litres using the fuel blend, then CO2.</desc><rect x="4" y="4" width="352" height="52" rx="10" class="p-neutral"/><text x="14" y="24" font-size="13" text-anchor="start" font-weight="700">ALIISA (earlier)</text><text x="14" y="44" font-size="12.5" text-anchor="start">km × litres per km → litres → energy, CO₂</text><rect x="4" y="64" width="352" height="70" rx="10" class="p-fact"/><text x="14" y="84" font-size="13" text-anchor="start" font-weight="700" class="t-fact">ELIISA (2022)</text><text x="14" y="104" font-size="12.5" text-anchor="start">km × energy per km → energy →</text><text x="14" y="122" font-size="12.5" text-anchor="start">litres (by fuel blend) → CO₂</text></svg>
<figcaption>The order of the calculation, as documented in VTT Technology 413, printed pp. 11–14.</figcaption>
</figure>
```

- Used for the 2015 study of a 40% cut by 2030 (with [VATTAGE](vattage.md){.explain}) and for road inputs to [TIMES-VTT](times-vtt.md){.explain} in 2021.
- Succeeded by [ELIISA](eliisa.md){.explain}: VTT considered ALIISA's method "a good foundation" for the new model, which was built in a Python environment using open-source data (VTT Technology 413, printed p. 11).

{.fine}
Read more: [VTT Technology 413 (Markkanen et al. 2023)](https://sarjaweb.vtt.fi/pdf/technology/2023/T413.pdf#page=12)
