# LIPASTO

{.quick}
**How much energy did Finland's transport use and how much did it emit, by mode, and what does one kilometre emit?** LIPASTO was VTT's system for both questions.

```{raw} html
<figure class="nest">
<svg viewBox="0 0 640 300" role="img" aria-labelledby="nest-t" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;font-family:inherit">
  <title id="nest-t">LIPASTO contains an annual inventory, made of LIISA for road and other modal models, and a separate unit database</title>
  <rect x="4" y="4" width="632" height="292" rx="14" fill="#EBF2FB" stroke="#2F6FB2" stroke-width="2"/>
  <text x="20" y="32" font-size="20" font-weight="700" fill="#2F6FB2">LIPASTO · VTT transport emission system</text>
  <rect x="20" y="50" width="380" height="230" rx="10" fill="#fff" stroke="#9DB9DE"/>
  <text x="34" y="76" font-size="15" font-weight="700" fill="#12302A">Annual inventory: totals per year</text>
  <a href="liisa.html" class="explain"><rect x="34" y="90" width="170" height="80" rx="8" fill="#2F6FB2"/><text x="119" y="124" font-size="19" font-weight="700" fill="#fff" text-anchor="middle">LIISA</text><text x="119" y="148" font-size="13" fill="#fff" text-anchor="middle">road</text></a>
  <rect x="216" y="90" width="170" height="24" rx="6" fill="#DCE7F5"/><text x="301" y="107" font-size="13" text-anchor="middle" fill="#12302A">RAILI · rail</text>
  <rect x="216" y="118" width="170" height="24" rx="6" fill="#DCE7F5"/><text x="301" y="135" font-size="13" text-anchor="middle" fill="#12302A">MEERI · waterborne</text>
  <rect x="216" y="146" width="170" height="24" rx="6" fill="#DCE7F5"/><text x="301" y="163" font-size="13" text-anchor="middle" fill="#12302A">TYKO · working machines</text>
  <rect x="216" y="174" width="170" height="24" rx="6" fill="#DCE7F5"/><text x="301" y="191" font-size="13" text-anchor="middle" fill="#12302A">ILMI · air (early versions)</text>
  <text x="34" y="226" font-size="13" fill="#12302A">out: litres, energy, tonnes of CO₂ and other</text>
  <text x="34" y="244" font-size="13" fill="#12302A">emissions, per year, Finland and areas</text>
  <rect x="416" y="50" width="204" height="230" rx="10" fill="#fff" stroke="#9DB9DE"/>
  <text x="430" y="76" font-size="15" font-weight="700" fill="#12302A">Unit database</text>
  <text x="430" y="104" font-size="13" fill="#12302A">per vehicle-km</text>
  <text x="430" y="126" font-size="13" fill="#12302A">per passenger-km</text>
  <text x="430" y="148" font-size="13" fill="#12302A">per tonne-km</text>
  <text x="430" y="182" font-size="13" fill="#12302A">e.g. g CO₂/passenger-km</text>
  <text x="430" y="200" font-size="13" fill="#12302A">for footprints and</text>
  <text x="430" y="218" font-size="13" fill="#12302A">life-cycle studies</text>
</svg>
<figcaption>LIISA calculated the road part of LIPASTO's annual inventory. The unit database was a separate branch. Click LIISA to open it; the other models: <a class="explain" href="modal-models.html">RAILI, MEERI, TYKO and ILMI</a>.</figcaption>
</figure>
```

:::{dropdown} What goes in and what comes out
- **In:** for each mode, the amount of travel and transport (vehicle-km, and for unit factors passenger-km or tonne-km), vehicles and their consumption, and emission factors. For road, these came through [LIISA](liisa.md){.explain}.
- **Out (inventory):** annual energy use and emissions by mode, for Finland and areas.
- **Out (unit database):** energy and emissions per [vehicle-km](vehicle-km.md){.explain}, [passenger-km](passenger-km.md){.explain} or [tonne-km](tonne-km.md){.explain}, freely published.

Source: Mäkelä and Auvinen 2009, printed pp. 134–137.
:::

:::{dropdown} Annual total versus unit factor (synthetic)
The same cars give two kinds of result. An **annual total**: 115 t CO₂/year. A **unit factor**: 57.5 g CO₂/passenger-km with two people on board. More occupants spread the same total over more passenger-km. See the worked example in [LIISA](liisa.md){.explain}.
:::

:::{dropdown} Boundary and assumptions
The 2009 figures cover **vehicle operation**; for electric rail, electricity production is included. A full life-cycle comparison also needs fuel production, vehicle manufacture and infrastructure (Mäkelä and Auvinen 2009, pp. 135, 137–139).
:::

:::{dropdown} Check it: sources and vintage
- Mäkelä, K., Auvinen, H. (2009). LIPASTO unit emission database. VTT Symposium 262, [pp. 134–142](https://publications.vtt.fi/pdf/symposiums/2009/S262.pdf#page=136).
- First version LIPASTO 96 (1997). From Finland's **2026 submission**, the national inventory uses [LIIKE](liike.md){.explain} instead of VTT's LIPASTO models.
:::
