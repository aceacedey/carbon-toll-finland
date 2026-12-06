# GEMMAT

{.quick}
**How much CO₂ does daily travel from each neighbourhood cause, by mode?** GEMMAT is the method of our MAPICO work (Dey, Marín-Flores and Tenkanen 2026).

```{raw} html
<div class="blackbox">
  <div class="in"><strong>In</strong><br><a class="explain" href="phone-data.html">phone OD flows</a> on H3 hexagons · <a class="explain" href="network-data.html">GTFS, OpenStreetMap, Digiroad</a> · life-cycle <a class="explain" href="emission-factor.html">emission factors</a></div>
  <div class="arrow">→</div>
  <div class="box"><strong>GEMMAT</strong><br>route every OD pair by car and public transport, split trips by mode, multiply km by g CO₂/passenger-km</div>
  <div class="arrow">→</div>
  <div class="out"><strong>Out</strong><br>CO₂ per hexagon, mode and time window; checked against municipal inventories</div>
</div>
```

:::{dropdown} One record
| Origin hexagon | Destination hexagon | Time window | Travellers | Mode | Route km | CO₂ |
|---|---|---|---|---|---|---|
| H3 cell A | H3 cell B | weekday morning | from phone data | car or public transport | from routing | km × factor × travellers |

One row is **people travelling between two small areas**, not a vehicle, a road or a whole municipality.
:::

:::{dropdown} Routing and factors, as published
- Public transport: GTFS timetables and the OpenStreetMap network with the r5r routing engine, departures in a one-hour window from 07:30.
- Car: the Digiroad network with empirical congestion, shortest-time paths with Dijkstra's algorithm (NetworkX).
- Factors: life-cycle g CO₂/passenger-km from the International Transport Forum tool (2020); separate factors for bus, tram, metro and train, route-specific for buses.
:::

:::{dropdown} Compared with the national models
[LIISA](liisa.md){.explain} and [ELIISA](eliisa.md){.explain} count driving by road category or vehicle cohort, without trips. GEMMAT adds origin, destination and mode, so that emissions can be located and attributed to travellers' areas. It does not model prices or behaviour; mode shifts are scenarios.
:::
