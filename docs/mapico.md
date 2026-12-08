(mapico-travel-emissions-trip-by-trip)=
# MAPICO: CO₂ from car and public-transport trips, by the neighbourhood where they start

```{image} _static/brand/mapico_banner.jpg
:alt: MAPICO banner: Mapping Commute Related Carbon Emissions with high spatial resolution
:width: 100%
:class: banner
```

{.msg}
We combine **phone data**, **routing** and **life-cycle emission factors** to estimate emissions by **neighbourhood** and **mode**.

## The GEMMAT method

[GEMMAT](explain/gemmat.md){.explain} starts with estimated numbers of trips between pairs of grid cells. The method uses travel-survey mode shares and modelled routes to estimate life-cycle CO₂ for each flow, then sums the estimates by the grid cell where the trips began. It covers trips by private car and by five public-transport modes: bus, tram, metro, train and ferry ([Dey, Marín-Flores and Tenkanen 2026, p. 7](https://doi.org/10.1016/j.scs.2026.107226)).

::::{grid} 1 2 3 3
:gutter: 2

:::{grid-item-card} ![](_static/icons/phone_fact.svg){.ico} 1 · Demand
:class-card: fact
trips between small areas, estimated from mobile-phone data
:::

:::{grid-item-card} ![](_static/icons/walker_fact.svg){.ico} 2 · Modes
:class-card: fact
car and public-transport shares from travel-survey data
:::

:::{grid-item-card} ![](_static/icons/bus_good.svg){.ico} 3 · Routes
:class-card: good
route distance by car and by public transport on the real network
:::

:::{grid-item-card} ![](_static/icons/exhaust_bad.svg){.ico} 4 · Emissions
:class-card: bad
life-cycle factors per passenger-km, for cars and for each public-transport mode; the factors of electric vehicles, trams, metro and trains use Finland's electricity mix
:::

:::{grid-item-card} ![](_static/icons/grid_research.svg){.ico} 5 · Map
:class-card: research
We assign each trip’s emissions to its H3 grid cell of origin and compare annual totals with municipal inventories. The inventories count emissions where vehicles drive.
:::
::::

{.next}
The emissions of each leg depend on its distance and on the factor of the vehicle that serves it: [how GEMMAT estimates emissions for a trip](mapico-emission-factors.md).

```{toctree}
:hidden:

Emissions for one trip <mapico-emission-factors>
```

## Results: two published papers and a preprint

::::{grid} 1 1 3 3
:gutter: 3

:::{grid-item-card} ![](_static/icons/car_bad.svg){.ico} Where · Helsinki Metropolitan Area
:class-card: bad
{.bignum}
over 50 ×

In the suburban periphery of the Helsinki Metropolitan Area, estimated CO₂ emissions from car trips were more than 50 times those from public transport. The highest totals lie 10–20 km from the centre, and high-emission clusters align with areas of high income and low job density (car and public transport only).

{.fine}
Dey, Marín-Flores, Tenkanen 2026, *Sustainable Cities and Society*
:::

:::{grid-item-card} ![](_static/icons/bike_good.svg){.ico} What a shift does · Otaniemi scenario
:class-card: good
{.bignum}
−9%

9% lower modelled commuting emissions when non-winter car trips under 5 km were replaced by e-bike trips, relative to the non-winter reference

{.fine}
Tenkanen, Chau, Dey 2024, *AGILE GIScience Series*
:::

:::{grid-item-card} ![](_static/icons/walker_good.svg){.ico} Who fits a 2030 carbon budget · four regions, preprint
:class-card: good
:link: carbon_budget
:link-type: doc
{.bignum}
38%

of 200,000+ users stay within budget even with a fully electric car; by bike, 98–100%

{.fine}
Marín-Flores, Dey, Zhang, Arcaute, Tenkanen 2026 · **see the carbon budget →**
:::
::::

## The Mobility Explorer

{.msg}
The Explorer shows modelled travel time, distance and life-cycle CO₂ for car and public transport in **five Finnish city regions**. Its cycling layers show distance and CO₂ in **four** regions.

```{raw} html
<div class="explorer-frame">
  <iframe src="https://mapico-site.a3s.fi/index.html" title="MAPICO Mobility Explorer" loading="lazy" referrerpolicy="no-referrer" allow="fullscreen"></iframe>
</div>
```

```{button-link} https://mapico-site.a3s.fi/index.html
:color: primary
:shadow:

{octicon}`globe` Open the Mobility Explorer in a new window
```

## Publications

| | Year | Publication | Status |
|---|---|---|---|
| [{octicon}`file`]{.research} | 2026 | Marín-Flores, C., **Dey, S.**, Zhang, X., Arcaute, E., Tenkanen, H. *Electrification fails to reconcile urban transport with 2030 climate targets.* [doi:10.5281/zenodo.23342365](https://doi.org/10.5281/zenodo.23342365) · notebook [doi:10.5281/zenodo.22945377](https://doi.org/10.5281/zenodo.22945377) | preprint; under review at *Nature Communications* |
| [{octicon}`check-circle`]{.good} | 2026 | **Dey, S.**, Marín-Flores, C., Tenkanen, H. *A methodological framework for microscale mapping of carbon emissions from daily multimodal travel: application to the Helsinki Metropolitan Area.* Sustainable Cities and Society 140, 107226. [doi:10.1016/j.scs.2026.107226](https://doi.org/10.1016/j.scs.2026.107226) | published, open access |
| [{octicon}`check-circle`]{.good} | 2024 | Tenkanen, H., Chau, N., **Dey, S.** *A data-driven approach for estimating travel-related carbon emissions with high spatial and temporal granularity.* AGILE GIScience Series 5, 45. [doi:10.5194/agile-giss-5-45-2024](https://doi.org/10.5194/agile-giss-5-45-2024) | published, open access |

## Open code and data

| | | |
|---|---|---|
| [{octicon}`code`]{.research} | **GEMMAT framework** | code of the published method · [github.com/AaltoGIS/GEMMAT-Framework](https://www.github.com/AaltoGIS/GEMMAT-Framework) |
| [{octicon}`globe`]{.research} | **Mobility Explorer** | [mapico-site.a3s.fi](https://mapico-site.a3s.fi/index.html) · data CC BY 4.0, code MIT |
| [{octicon}`tools`]{.research} | **In preparation** | the open data paper behind the Explorer; a paper on workplace-level mode-shift scenarios · [Ongoing and planned](ongoing.md) |

## Limits of the MAPICO estimates

- {octicon}`tag` no **costs** or **prices**: emissions only
- {octicon}`sync` no **behavioural response**: shifts are scenarios, not predictions

The map shows estimated life-cycle CO₂ from trips that start in each neighbourhood. The [carbon-budget study](carbon_budget.md) uses the same kind of estimate for a person’s week of travel.

## Credits for this research

| | | |
|---|---|---|
| {octicon}`person` | **Henrikki Tenkanen** | leads the GIST Lab and the MAPICO project; conceived the project, secured its funding and data; co-author of all three papers above |
| {octicon}`person` | **César Marín-Flores** | co-author of the GEMMAT paper (*Sustainable Cities and Society*, 2026); first author of the carbon-budget preprint |
| {octicon}`person` | **Ngoc Chau** | co-author of the 2024 AGILE paper |
| {octicon}`person` | **Subhrasankha Dey** | first author of the GEMMAT paper; co-author of the 2024 AGILE paper and the carbon-budget preprint |
| {octicon}`organization` | **Where** | GIST Lab, Department of Built Environment, School of Engineering, Aalto University |
| {octicon}`trophy` | **Funding** | Research Council of Finland, project MAPICO: Mapping Commute Related Carbon Emissions with high spatial resolution (grant 354342) |
| {octicon}`device-mobile` | **Mobile-phone data** | Locomizer; Telia Crowd Insights |
| {octicon}`server` | **Computing** | CSC – IT Center for Science; Geoportti research infrastructure |

::::{grid} 2 2 2 2
:gutter: 2
:class-container: logos

:::{grid-item}
```{image} _static/brand/aalto_logo.png
:alt: Aalto University logo
:width: 110px
```
:::

:::{grid-item}
```{image} _static/brand/mapico_logo.png
:alt: MAPICO logo
:width: 64px
```
:::
::::

A neighbourhood total on the map is a sum over journeys, and each journey is a sum over its legs. So the total begins with an estimate for each leg: its distance multiplied by the emissions assigned to one passenger-kilometre in the vehicle used.

{.next}
Next: [how GEMMAT estimates emissions for a trip](mapico-emission-factors.md)
