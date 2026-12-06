# Mobile-phone travel data

{.quick}
**How many people travel between places, every day?** Operators and data companies estimate it from phones. <span class="access paid">commercial licence</span>

| | |
|---|---|
| **Producers used in MAPICO** | Locomizer; Telia Crowd Insights |
| **One row is** | an origin area, a destination area and a time window |
| **Example columns** | origin · destination · period · estimated people or trips (extrapolated) |
| **Coverage** | city regions, daily to monthly |

:::{dropdown} What it lacks, and how MAPICO fills it
No mode, route or CO₂. MAPICO routes every origin–destination pair by car, public transport and bike and applies life-cycle [emission factors](emission-factor.md){.explain}. Counts are extrapolated from a sample of devices.
:::
