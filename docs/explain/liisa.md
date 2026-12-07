# LIISA

{.quick}
**How much fuel did road traffic burn, and how much did it emit, in each Finnish municipality and in Finland, each year?** LIISA was VTT's road calculation model for that question.

```{raw} html
<figure class="fig-wrap">
<svg class="fig" viewBox="0 0 360 348" role="img" aria-labelledby="fliisa-t fliisa-d" xmlns="http://www.w3.org/2000/svg"><title id="fliisa-t">LIISA turns rows of aggregate driving into yearly fuel and emissions</title><desc id="fliisa-d">Top: four cars on one road category in Alajärvi; all passenger cars there together make one input row of 8,390 vehicle-km per day, with no trip origins, destinations or travellers. Middle: LIISA has two branches. The fuel consumed, times a factor per kilogram of fuel, gives CO2 and sulphur dioxide; the kilometres driven, times a factor per kilometre, give the other exhaust emissions. Finland's fuel total is matched to the fuel sold. Bottom: outputs are litres, energy, CO2 and other gases per year, by vehicle class and municipality.</desc><rect x="4" y="4" width="352" height="132" rx="10" class="p-neutral"/><text x="14" y="24" font-size="13.5" text-anchor="start" font-weight="700">One input row: a sum of driving</text><rect x="14" y="34" width="332" height="34" rx="6" class="road"/><line x1="20" y1="51" x2="340" y2="51" class="lane" stroke-dasharray="10 8"/><g transform="translate(30 37) scale(0.95)" class="car"><path class="body" d="M1 12V6.2Q1 4.5 2.2 3.4L4.3 1.5Q5.4 .4 7.1 .4H17.4Q19 .4 20.1 1.4L25.3 6.2 32.3 7.1Q35 7.5 35 9.9V12Q35 13 34 13H2Q1 13 1 12Z"/><path class="win" d="M4.5 5.6V3.6Q4.5 2 6.1 2H11.2V5.6ZM12.8 2H17.2Q18.2 2 18.9 2.6L22.2 5.6H12.8ZM32 8.3H35V10.4H32ZM1 7.3H2.2V9.7H1Z"/><circle class="wheel" cx="9" cy="13" r="3"/><circle class="wheel" cx="27" cy="13" r="3"/></g><g transform="translate(104 51) scale(0.95)" class="car"><path class="body" d="M1 12V6.2Q1 4.5 2.2 3.4L4.3 1.5Q5.4 .4 7.1 .4H17.4Q19 .4 20.1 1.4L25.3 6.2 32.3 7.1Q35 7.5 35 9.9V12Q35 13 34 13H2Q1 13 1 12Z"/><path class="win" d="M4.5 5.6V3.6Q4.5 2 6.1 2H11.2V5.6ZM12.8 2H17.2Q18.2 2 18.9 2.6L22.2 5.6H12.8ZM32 8.3H35V10.4H32ZM1 7.3H2.2V9.7H1Z"/><circle class="wheel" cx="9" cy="13" r="3"/><circle class="wheel" cx="27" cy="13" r="3"/></g><g transform="translate(184 37) scale(0.95)" class="car"><path class="body" d="M1 12V6.2Q1 4.5 2.2 3.4L4.3 1.5Q5.4 .4 7.1 .4H17.4Q19 .4 20.1 1.4L25.3 6.2 32.3 7.1Q35 7.5 35 9.9V12Q35 13 34 13H2Q1 13 1 12Z"/><path class="win" d="M4.5 5.6V3.6Q4.5 2 6.1 2H11.2V5.6ZM12.8 2H17.2Q18.2 2 18.9 2.6L22.2 5.6H12.8ZM32 8.3H35V10.4H32ZM1 7.3H2.2V9.7H1Z"/><circle class="wheel" cx="9" cy="13" r="3"/><circle class="wheel" cx="27" cy="13" r="3"/></g><g transform="translate(266 51) scale(0.95)" class="car"><path class="body" d="M1 12V6.2Q1 4.5 2.2 3.4L4.3 1.5Q5.4 .4 7.1 .4H17.4Q19 .4 20.1 1.4L25.3 6.2 32.3 7.1Q35 7.5 35 9.9V12Q35 13 34 13H2Q1 13 1 12Z"/><path class="win" d="M4.5 5.6V3.6Q4.5 2 6.1 2H11.2V5.6ZM12.8 2H17.2Q18.2 2 18.9 2.6L22.2 5.6H12.8ZM32 8.3H35V10.4H32ZM1 7.3H2.2V9.7H1Z"/><circle class="wheel" cx="9" cy="13" r="3"/><circle class="wheel" cx="27" cy="13" r="3"/></g><text x="14" y="86" font-size="12.5" text-anchor="start" class="t-mute">Alajärvi · main roads · built-up · 80 km/h</text><text x="14" y="106" font-size="12.5" text-anchor="start" font-weight="700">passenger cars together: 8,390 vehicle-km/day</text><text x="14" y="125" font-size="12.5" text-anchor="start" class="t-mute">no trip origins, destinations or travellers</text><g class="arr"><line x1="180" y1="138" x2="180.0" y2="152.0" stroke-width="2"/><path d="M180 158L184.5 150.0L175.5 150.0Z"/></g><rect x="4" y="160" width="352" height="96" rx="10" class="p-fact"/><g transform="translate(16 174) scale(1.0)" class="pump"><rect x="0" y="0" width="13" height="20" rx="2"/><rect class="win" x="2.5" y="3" width="8" height="5" rx="1"/><path d="M13 6h2.5q1.5 0 1.5 1.5V15q0 1.5 1.5 1.5T20 15V5" fill="none" stroke-width="1.8" class="hose"/></g><text x="180" y="180" font-size="14" text-anchor="middle" font-weight="700" class="t-fact">LIISA (VTT)</text><text x="180" y="199" font-size="12.5" text-anchor="middle">km × litres per km → fuel</text><text x="180" y="216" font-size="12.5" text-anchor="middle">fuel × factor per kg of fuel → CO₂, SO₂</text><text x="180" y="233" font-size="12.5" text-anchor="middle">km × factor per km → other exhaust gases</text><text x="180" y="250" font-size="12" text-anchor="middle" class="t-mute">Finland's fuel total matched to fuel sold</text><g transform="translate(0 18)"><g class="arr"><line x1="180" y1="240" x2="180.0" y2="254.0" stroke-width="2"/><path d="M180 260L184.5 252.0L175.5 252.0Z"/></g><rect x="4" y="262" width="352" height="64" rx="10" class="p-bad"/><g transform="translate(16 274) scale(1.0)" class="pump"><rect x="0" y="0" width="13" height="20" rx="2"/><rect class="win" x="2.5" y="3" width="8" height="5" rx="1"/><path d="M13 6h2.5q1.5 0 1.5 1.5V15q0 1.5 1.5 1.5T20 15V5" fill="none" stroke-width="1.8" class="hose"/></g><text x="42" y="290" font-size="12.5" text-anchor="start">fuel: litres, energy</text><g transform="translate(196 272) scale(0.95)" class="cloud"><circle cx="7" cy="11" r="6"/><circle cx="14" cy="7" r="7"/><circle cx="21" cy="11" r="6"/><rect x="7" y="10" width="14" height="7"/></g><text x="226" y="290" font-size="12.5" text-anchor="start">CO₂, other gases</text><text x="180" y="316" font-size="12" text-anchor="middle" class="t-mute">per year, by vehicle class and municipality</text></g></svg>
<figcaption>The input row reports daily passenger-car kilometres in Alajärvi in 2011 (Mäkelä and Auvinen 2012, printed pp. 10–12).</figcaption>
</figure>
```

LIISA was the **road part** of the wider [LIPASTO](lipasto.md){.explain} system. It calculated CO₂ and sulphur dioxide from the fuel consumed, and the other exhaust emissions from the kilometres driven ([Mäkelä and Auvinen 2012, English summary](https://publications.vtt.fi/julkaisut/muut/2012/VTT-R-03246-12.pdf#page=3)).

:::{dropdown} Input fields of this row
| Municipality | Road category | Setting | Speed limit | Vehicle class | Driving |
|---|---|---|---|---|---|
| Alajärvi | main roads | built-up area | 80 km/h | passenger cars | **8,390 vehicle-km/day** |

Source: Mäkelä and Auvinen 2012, printed pp. 10–12.
:::

:::{dropdown} Worked example: kilometres → litres → energy → CO₂
Suppose cars drive **1,000,000 vehicle-km a year** and use **5 litres per 100 km**. Each litre of petrol provides **32 MJ** and releases **2.3 kg CO₂** when burned.

```{raw} html
<figure class="fig-wrap">
<svg class="fig" viewBox="0 0 360 222" role="img" aria-labelledby="funits-t funits-d" xmlns="http://www.w3.org/2000/svg"><title id="funits-t">One quantity of fuel gives both an energy and a mass of CO2</title><desc id="funits-d">50,000 litres from 1,000,000 vehicle-km at 5 litres per 100 km branch into fuel energy, 1,600,000 MJ or about 0.444 GWh, and exhaust CO2, 115 tonnes; with two people on board that is 57.5 g CO2 per passenger-km.</desc><rect x="40" y="4" width="280" height="52" rx="10" class="p-neutral"/><g transform="translate(52 16) scale(1.1)" class="pump"><rect x="0" y="0" width="13" height="20" rx="2"/><rect class="win" x="2.5" y="3" width="8" height="5" rx="1"/><path d="M13 6h2.5q1.5 0 1.5 1.5V15q0 1.5 1.5 1.5T20 15V5" fill="none" stroke-width="1.8" class="hose"/></g><text x="196" y="24" font-size="12.5" text-anchor="middle">1,000,000 vehicle-km × 5 L/100 km</text><text x="196" y="46" font-size="14" text-anchor="middle" font-weight="700">= 50,000 litres</text><g class="arr"><line x1="140" y1="58" x2="101.2" y2="80.9" stroke-width="2"/><path d="M96 84L105.2 83.8L100.6 76.1Z"/></g><g class="arr"><line x1="240" y1="58" x2="261.8" y2="79.8" stroke-width="2"/><path d="M266 84L263.5 75.2L257.2 81.5Z"/></g><rect x="4" y="86" width="172" height="92" rx="10" class="p-fact"/><g transform="translate(14 96) scale(1.0)" class="bolt"><path d="M9 0 1 12H7L5 22 14 8H8Z"/></g><text x="98" y="106" font-size="13.5" text-anchor="middle" font-weight="700" class="t-fact">Fuel energy</text><text x="90" y="128" font-size="12.5" text-anchor="middle">50,000 L × 32 MJ/L</text><text x="90" y="148" font-size="12.5" text-anchor="middle" font-weight="700">= 1,600,000 MJ</text><text x="90" y="168" font-size="12.5" text-anchor="middle" font-weight="700">≈ 0.444 GWh</text><rect x="184" y="86" width="172" height="92" rx="10" class="p-bad"/><g transform="translate(190 94) scale(0.9)" class="cloud"><circle cx="7" cy="11" r="6"/><circle cx="14" cy="7" r="7"/><circle cx="21" cy="11" r="6"/><rect x="7" y="10" width="14" height="7"/></g><text x="280" y="106" font-size="13.5" text-anchor="middle" font-weight="700" class="t-bad">Exhaust CO₂</text><text x="270" y="128" font-size="12.5" text-anchor="middle">50,000 L × 2.3 kg/L</text><text x="270" y="148" font-size="12.5" text-anchor="middle" font-weight="700">= 115 tonnes</text><text x="354" y="198" font-size="12" text-anchor="end" class="t-mute">÷ 2,000,000 passenger-km (2 on board)</text><text x="354" y="216" font-size="12.5" text-anchor="end" font-weight="700" class="t-mute">= 57.5 g CO₂ per passenger-km</text></svg>
<figcaption>Both energy and CO₂ follow from the same litres.</figcaption>
</figure>
```

| Step | Calculation | Result |
|---|---|---|
| Fuel | 1,000,000 km × 5 L ÷ 100 km | **50,000 litres/year** |
| Fuel energy | 50,000 L × 32 MJ/L | **1,600,000 MJ/year** |
| Same energy in kWh | 1,600,000 ÷ 3.6 | **444,444 kWh ≈ 0.444 GWh** ([GWh, not GW](energy-power.md){.explain}) |
| CO₂ | 50,000 L × 2.3 kg/L | **115,000 kg = 115 t/year** |
| Per passenger (2 on board) | 115,000,000 g ÷ 2,000,000 [passenger-km](passenger-km.md){.explain} | **57.5 g CO₂/passenger-km** |

The example calculates fuel use for the stated distance. LIISA also adjusted its national fuel-use estimates to match national fuel sales.
:::

:::{dropdown} More detail: inputs, sensitivity, boundary and vintage
**Inputs**

- Road traffic volumes from counts and road statistics; street driving estimated for municipalities. <span class="access open">public in parts</span>
- Vehicle fleet and mileage. <span class="access open">public in parts</span> → [Traficom open vehicle data](vehicle-data.md){.explain}
- Emission factors from Finnish measurements and other sources; COPERT III results were among them (p. 43). → [emission factor](emission-factor.md){.explain}
- National fuel sales as a fixed total. → [fuel reconciliation](fuel-reconciliation.md){.explain}
- The exact historical input files: <span class="access unknown">access not established</span>

Source: Mäkelä and Auvinen 2012, pp. 24–25, 43.

**If an input changes**

- Twice the driving, same consumption and factors: twice the litres and twice the CO₂.
- A lower consumption per km (newer cars): fewer litres and less CO₂ for the same driving.
- National fuel sales are fixed: more driving in one municipality changes **how fuel is shared** between areas and vehicles, not the national fuel total.

**Boundary:** Exhaust from road vehicles **driven in Finland** (territorial), in the year counted. Fuel production, vehicle manufacture and infrastructure are outside. Results are where vehicles drove, not where travellers live.

**Vintage:** LIISA produced the road part of Finland's inventory up to the **2025 submission**. In the **2026 submission** its results are kept for road years **1990–2016**, and [LIIKE](liike.md){.explain} with [COPERT](copert.md){.explain} recalculated the road series from 2017 (Statistics Finland 2026, printed pp. 107 and 119).
:::

{.fine}
Read more: [Mäkelä and Auvinen 2012, LIISA 2011, VTT-R-03246-12](https://publications.vtt.fi/julkaisut/muut/2012/VTT-R-03246-12.pdf#page=11)
