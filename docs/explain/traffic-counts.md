# Automatic traffic counts

{.quick}
**How many vehicles pass a point on the main roads, by hour and vehicle type?** Automatic traffic measurement stations (LAM) count them. <span class="access open">open</span>

| | |
|---|---|
| **Producer** | Finnish Transport Infrastructure Agency; published through Fintraffic's Digitraffic service |
| **One row is** | one station, direction, time interval and vehicle class |
| **Example columns** | station id · time · direction · vehicle class · count (vehicles) · mean speed (km/h) |
| **Coverage** | some hundreds of points on the main road network, continuous |

:::{dropdown} Observed or estimated?
Counts are **observed at points**. Turning them into [vehicle-km](vehicle-km.md){.explain} for a whole network needs road lengths and an estimate for roads without counters.
:::

:::{dropdown} Which model step uses it
Road driving for [LIIKE](liike.md){.explain} (with inspection mileage) and road volumes behind [LIISA](liisa.md){.explain}.
:::
