# Road network and timetables

{.quick}
**Which routes exist, and when do buses and trains run?** Three open datasets answer it: <span class="access open">open</span>

- **OpenStreetMap:** roads and paths with road type, speed limit and allowed modes (ODbL licence)
- **GTFS timetables** (HSL, Fintraffic and others): every scheduled stop time of every trip
- **Digiroad** (Finnish Transport Infrastructure Agency): Finland's official road links, with class, speed limit and direction

**Use:** A routing model uses these datasets to estimate the distance and travel time from an origin to a destination for each mode. In [GEMMAT](gemmat.md){.explain}, public transport is routed on GTFS and OpenStreetMap with r5r, and cars on Digiroad.

{.fine}
Read more: [Wikipedia: OpenStreetMap](https://en.wikipedia.org/wiki/OpenStreetMap) · [GTFS](https://en.wikipedia.org/wiki/GTFS) · [r5r routing engine](https://github.com/ipea/r5r)
