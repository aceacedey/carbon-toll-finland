# Traficom open vehicle data

{.quick}
**Which vehicles are in use in Finland, with what powertrain, how old, and how far have they driven?** <span class="access open">open · CC BY 4.0</span>

| | |
|---|---|
| **Producer** | Traficom (Finnish Transport and Communications Agency) |
| **One row is** | one vehicle in traffic use |
| **Example columns** | vehicle class · make · powertrain (*käyttövoima*) · first registration date · municipality of most likely user (*kunta*) · odometer reading at inspection (*matkamittarilukema*, km) · CO₂ g/km at type approval (mainly cars) |
| **Coverage** | all vehicles in traffic use, about 5.2 million rows; one snapshot per release |

:::{dropdown} Observed or estimated?
Observed register entries in **one snapshot**. The odometer reading is cumulative; one snapshot does not give annual kilometres. That needs two dated readings of the same vehicle and a reliable way to link them, divided by the time between them, plus treatment of vehicles entering and leaving the fleet. The open file has no registration plate and only the first ten characters of the vehicle identification number, so such linking is not established here. Official inspection-based mileage statistics are a separate product. The municipality is that of the most likely **user**, not where the vehicle drives. Type-approval CO₂ g/km is not on-road consumption.
:::

:::{dropdown} Which model step uses it
- [ELIISA](eliisa.md){.explain}: starting fleet (VTT Technology 413 cites Traficom open data).
- The Helsinki-region assessment (HSL 2023): fleet of the 15 municipalities.
- Inspection-based mileage feeds [LIIKE](liike.md){.explain} through Statistics Finland's transport statistics.
:::

:::{dropdown} Check it
[avoindata.fi: Ajoneuvojen avoin data](https://avoindata.fi/data/en/dataset/ajoneuvojen-avoin-data) · Traficom FAQ on the open data (24 Jan 2023).
:::
