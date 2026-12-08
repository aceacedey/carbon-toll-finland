# LIIKE

{.quick}
**What did Finland's transport emit, for the official inventory?** LIIKE is Statistics Finland's transport energy and emission calculation system. From the **2026 submission** it replaced VTT's [LIPASTO](lipasto.md){.explain} models.

```{raw} html
<figure class="fig-wrap">
<svg class="fig" viewBox="0 0 360 162" role="img" aria-labelledby="fliike-t fliike-d" xmlns="http://www.w3.org/2000/svg"><title id="fliike-t">Which model produced which road years in Finland's 2026 inventory submission</title><desc id="fliike-d">A time bar from 1990 to 2024. Road years 1990 to 2016 keep LIISA results; road years 2017 to 2024 were recalculated with COPERT 5.8.1 inside LIIKE. Up to the 2025 submission, VTT's LIPASTO models produced the whole series.</desc><text x="180" y="18" font-size="13.5" text-anchor="middle" font-weight="700">Road years in the 2026 inventory submission</text><rect x="10" y="30" width="262.3" height="26" rx="5" class="p-neutral"/><rect x="272.3" y="30" width="77.7" height="26" rx="5" class="p-fact"/><text x="10" y="72" font-size="12" text-anchor="start" class="t-mute">1990</text><text x="272.2857142857143" y="72" font-size="12" text-anchor="middle" class="t-mute">2017</text><text x="350" y="72" font-size="12" text-anchor="end" class="t-mute">2024</text><text x="10" y="96" font-size="12.5" text-anchor="start" font-weight="700">1990–2016: LIISA results kept (VTT)</text><text x="10" y="116" font-size="12.5" text-anchor="start" font-weight="700" class="t-fact">2017–2024: COPERT 5.8.1 inside LIIKE</text><text x="10" y="138" font-size="12" text-anchor="start" class="t-mute">Up to the 2025 submission, VTT's LIPASTO</text><text x="10" y="155" font-size="12" text-anchor="start" class="t-mute">models, with LIISA for road, made the series.</text></svg>
<figcaption>Reporting vintage: the 2026 submission (Statistics Finland 2026, printed pp. 107 and 119).</figcaption>
</figure>
```

| Mode | Model inside LIIKE | Years |
|---|---|---|
| Road | [COPERT](copert.md){.explain} 5.8.1 | from 2017 (earlier years: [LIISA](liisa.md){.explain}) |
| Rail | LIIKE railway model | from 2020 (earlier years: VTT's RAILI) |
| Domestic navigation | LIIKE navigation model | 2024 |

**Output, for road:** yearly estimates of road emissions for the inventory. For the road years from 2017, Statistics Finland calculates them with [COPERT](copert.md){.explain} inside LIIKE: road CO₂ comes from fuel quantities with country-specific factors, and the fuel use that COPERT calculates is adjusted to the total fuel use in the energy statistics ([Statistics Finland 2026, printed p. 119](https://unfccc.int/sites/default/files/resource/FI_NID_UNFCCC_BTR2_2024_2026-04-15.pdf#page=120)).

**Road inputs:** driving by vehicle group from Statistics Finland's transport statistics, which rest on vehicle inspection mileage ([Traficom data](vehicle-data.md){.explain}) and [traffic counts](traffic-counts.md){.explain}. The 2017 start marks the recalculated series, not Finland's first use of COPERT.

{.fine}
Read more: [Statistics Finland 2026, National Inventory Document, printed p. 107 (the change of system)](https://unfccc.int/sites/default/files/resource/FI_NID_UNFCCC_BTR2_2024_2026-04-15.pdf#page=108) · [printed p. 119 (road methods)](https://unfccc.int/sites/default/files/resource/FI_NID_UNFCCC_BTR2_2024_2026-04-15.pdf#page=120)
