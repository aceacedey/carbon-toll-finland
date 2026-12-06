# Road network and timetables

{.quick}
**Which routes exist, and when do buses and trains run?** <span class="access open">open</span>

| Dataset | One row is | Example columns | Licence |
|---|---|---|---|
| OpenStreetMap | one road or path segment | geometry · road type · speed limit · allowed modes | ODbL |
| GTFS timetables (HSL, Fintraffic and others) | one scheduled stop time of one trip | route · stop · arrival and departure time | open data |
| Digiroad (Finnish Transport Infrastructure Agency) | one road link | geometry · functional class · speed limit · direction | open data |

Routing on these turns an origin–destination pair into a route length in km and a travel time, per mode. In [GEMMAT](gemmat.md){.explain}, public transport is routed on GTFS and OpenStreetMap with r5r, and cars on Digiroad.
