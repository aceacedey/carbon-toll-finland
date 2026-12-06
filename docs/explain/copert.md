# COPERT

{.quick}
**How much fuel do these vehicles use, and what do they emit, given how and where they drive?** COPERT (COmputer Programme to calculate Emissions from Road Transport) is the European calculator for that question.

```{raw} html
<div class="blackbox">
  <div class="in"><strong>You supply</strong><br>vehicle groups (type, fuel, Euro standard) · how many · <a class="explain" href="vehicle-km.html">vehicle-km</a> per group · share of urban, rural, motorway driving · speeds · temperature</div>
  <div class="arrow">→</div>
  <div class="box"><strong>COPERT</strong><br>built-in factor functions that depend on speed, technology and conditions</div>
  <div class="arrow">→</div>
  <div class="out"><strong>Out</strong><br>fuel use and emissions by vehicle group, area and year</div>
</div>
```

:::{dropdown} One input group (synthetic)
:open:

| Vehicle group | Cars | km per car per year | Driving | Urban / rural / motorway |
|---|---|---|---|---|
| petrol cars, one Euro standard | 100 | 10,000 | **1,000,000 vehicle-km/year** | e.g. 40% / 40% / 20% |

Here COPERT **estimates** litres per 100 km from the conditions. In the [LIISA](liisa.md){.explain} example, 5 litres/100 km was a teaching assumption instead.
:::

:::{dropdown} Where the inputs come from
- Fleet by group and age: vehicle registers. <span class="access open">public in parts</span> → [Traficom open vehicle data](vehicle-data.md){.explain}
- Kilometres: Finland's official inputs include inspection-based mileage and traffic counts. → [traffic counts](traffic-counts.md){.explain}
- The software is distributed under a licence agreement with restrictions; JRC lists it as free software. Fees and rights depend on the version and use: <span class="access unknown">check current terms</span>. EMISIA's data products and services are separate.
- The exact assembled official input files: <span class="access unknown">access not established</span>

Source: Statistics Finland 2026, pp. 119–120; COPERT licence agreement.
:::

:::{dropdown} How Finland uses it
- In the **2026 inventory submission**, Statistics Finland ran COPERT **5.8.1** inside [LIIKE](liike.md){.explain} for road years **2017–2024**.
- Earlier, VTT used COPERT III results among the sources for LIISA's factors. These are two different uses.

Sources: Statistics Finland 2026, section 3.2.5; Mäkelä and Auvinen 2012, p. 43.
:::

:::{dropdown} Check it
[JRC model description](https://web.jrc.ec.europa.eu/policy-model-inventory/explore/models/model-copert/) · [software licence](https://www.copert.emisia.com/mediawiki/License_Agreement) · [Finland inventory 2026, p. 120](https://unfccc.int/sites/default/files/resource/FI_NID_UNFCCC_BTR2_2024_2026-04-15.pdf#page=120)
:::
