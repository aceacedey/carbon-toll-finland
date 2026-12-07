# LIPASTO

{.quick}
**How much energy did Finland's transport use and how much did it emit, by mode, and what does one kilometre emit?** LIPASTO was VTT's system for both questions.

```{raw} html
<figure class="fig-wrap">
<svg class="fig" viewBox="0 0 360 366" role="img" aria-labelledby="fnest-t fnest-d" xmlns="http://www.w3.org/2000/svg"><title id="fnest-t">LIPASTO: an annual inventory, made of LIISA for road and other modal models, and a separate unit database</title><desc id="fnest-d">LIPASTO, VTT's transport emission system, has two branches. The annual inventory gives totals per year and is made of LIISA for road, RAILI for rail, MEERI for waterborne transport, TYKO for working machines and ILMI for air, historical. Its outputs are litres, energy, tonnes of CO2 and other emissions per year, for Finland and areas. The unit database gives energy and emissions per vehicle-km, passenger-km or tonne-km, for footprints and life-cycle studies.</desc><rect x="4" y="4" width="352" height="358" rx="12" class="p-fact"/><text x="16" y="27" font-size="14" font-weight="700" class="t-fact">LIPASTO · VTT transport emission system</text><rect x="14" y="38" width="332" height="196" rx="9" class="p-neutral"/><text x="24" y="59" font-size="12.5" font-weight="700">Annual inventory: totals per year</text><a href="liisa.html" class="explain"><rect x="24" y="70" width="120" height="110" rx="8" style="fill:var(--c-fact)"/><text x="84" y="122" font-size="17" font-weight="700" text-anchor="middle" class="t-on">LIISA</text><text x="84" y="142" font-size="12.5" text-anchor="middle" class="t-on">road</text></a><rect x="154" y="70" width="182" height="24" rx="6" class="p-fact"/><text x="245" y="87" font-size="12" text-anchor="middle">RAILI · rail</text><rect x="154" y="99" width="182" height="24" rx="6" class="p-fact"/><text x="245" y="116" font-size="12" text-anchor="middle">MEERI · waterborne</text><rect x="154" y="128" width="182" height="24" rx="6" class="p-fact"/><text x="245" y="145" font-size="12" text-anchor="middle">TYKO · working machines</text><rect x="154" y="157" width="182" height="24" rx="6" class="p-fact"/><text x="245" y="174" font-size="12" text-anchor="middle">ILMI · air (historical)</text><text x="24" y="203" font-size="12">out: litres, energy, tonnes of CO₂ and other</text><text x="24" y="220" font-size="12">emissions, per year, Finland and areas</text><rect x="14" y="244" width="332" height="108" rx="9" class="p-neutral"/><text x="24" y="265" font-size="12.5" font-weight="700">Unit database: per unit of travel</text><text x="24" y="285" font-size="12">per vehicle-km · per passenger-km · per tonne-km</text><text x="24" y="305" font-size="12">e.g. g CO₂ per passenger-km</text><text x="24" y="325" font-size="12">for footprints and life-cycle studies</text><text x="24" y="343" font-size="11.5" class="t-mute">a separate branch from the annual inventory</text></svg>
<figcaption>LIISA calculated the road part of LIPASTO's annual inventory. The unit database was a separate branch. Click LIISA to open it; the other models: <a class="explain" href="modal-models.html">RAILI, MEERI, TYKO and ILMI</a>.</figcaption>
</figure>
```

**Example (synthetic):** the same cars give two kinds of result: an **annual total** of 115 t CO₂ a year, and a **unit factor** of 57.5 g CO₂ per passenger-km with two people on board. See the worked example in [LIISA](liisa.md){.explain}.

:::{dropdown} More detail: inputs, outputs, boundary and vintage
- **In:** for each mode, the amount of travel and transport (vehicle-km, and for unit factors passenger-km or tonne-km), vehicles and their consumption, and emission factors. For road, these came through [LIISA](liisa.md){.explain}.
- **Out (inventory):** annual energy use and emissions by mode, for Finland and areas.
- **Out (unit database):** energy and emissions per [vehicle-km](vehicle-km.md){.explain}, [passenger-km](passenger-km.md){.explain} or [tonne-km](tonne-km.md){.explain}, freely published.

Source: Mäkelä and Auvinen 2009, printed pp. 134–137.

**Boundary:** The 2009 figures cover **vehicle operation**; for electric rail, electricity production is included. A full life-cycle comparison also needs fuel production, vehicle manufacture and infrastructure (Mäkelä and Auvinen 2009, pp. 135, 137–139).

**Vintage:** first version LIPASTO 96 (1997). From Finland's **2026 submission**, the national inventory uses [LIIKE](liike.md){.explain} instead of VTT's LIPASTO models (Statistics Finland 2026, printed p. 107).
:::

{.fine}
Read more: [Mäkelä and Auvinen 2009, LIPASTO unit emission database, VTT Symposium 262](https://publications.vtt.fi/pdf/symposiums/2009/S262.pdf#page=136)
