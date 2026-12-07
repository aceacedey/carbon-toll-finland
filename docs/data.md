# Data in a nutshell

{.msg}
Traffic counts show how many vehicles pass a point. Travel surveys record how far people travel, which modes they use and why they make each trip. To estimate transport emissions, a model combines such travel activity with vehicle information and emission factors. To compare outcomes between areas or estimate household costs, analysts also need information about who lives there or who buys the fuel. Access conditions differ by dataset.

## 1 · Activity: how much travel, where

::::{grid} 1 1 2 2
:gutter: 3

:::{grid-item-card} ![](_static/icons/car_fact.svg){.ico} Traffic counts
:class-card: fact
one row = the hourly count at one station for one vehicle class

```{raw} html
<svg class="fig mini" viewBox="0 0 320 72" role="img" aria-labelledby="fdcount-t fdcount-d" xmlns="http://www.w3.org/2000/svg"><title id="fdcount-t">A traffic count records vehicles passing one point</title><desc id="fdcount-d">One lane of a road with two cars and a truck driving to the right, past a marked counting point. An arrow shows the direction of travel.</desc><rect x="0" y="27" width="320" height="22" class="road"/><g transform="translate(22 30) scale(0.9)" class="car"><path class="body" d="M1 12V6.2Q1 4.5 2.2 3.4L4.3 1.5Q5.4 .4 7.1 .4H17.4Q19 .4 20.1 1.4L25.3 6.2 32.3 7.1Q35 7.5 35 9.9V12Q35 13 34 13H2Q1 13 1 12Z"/><path class="win" d="M4.5 5.6V3.6Q4.5 2 6.1 2H11.2V5.6ZM12.8 2H17.2Q18.2 2 18.9 2.6L22.2 5.6H12.8ZM32 8.3H35V10.4H32ZM1 7.3H2.2V9.7H1Z"/><circle class="wheel" cx="9" cy="13" r="3"/><circle class="wheel" cx="27" cy="13" r="3"/></g><g transform="translate(104 30) scale(0.9)" class="car"><path class="body" d="M1 12V6.2Q1 4.5 2.2 3.4L4.3 1.5Q5.4 .4 7.1 .4H17.4Q19 .4 20.1 1.4L25.3 6.2 32.3 7.1Q35 7.5 35 9.9V12Q35 13 34 13H2Q1 13 1 12Z"/><path class="win" d="M4.5 5.6V3.6Q4.5 2 6.1 2H11.2V5.6ZM12.8 2H17.2Q18.2 2 18.9 2.6L22.2 5.6H12.8ZM32 8.3H35V10.4H32ZM1 7.3H2.2V9.7H1Z"/><circle class="wheel" cx="9" cy="13" r="3"/><circle class="wheel" cx="27" cy="13" r="3"/></g><g transform="translate(232 25) scale(0.8)"><rect class="paper" x="0" y="0" width="44" height="23" rx="2"/><g class="car"><path class="body" d="M47 8H57L66 16V23H47Z"/><path class="win" d="M49.5 10H56.2L61.8 15H49.5Z"/><circle class="wheel" cx="10" cy="24" r="3.4"/><circle class="wheel" cx="33" cy="24" r="3.4"/><circle class="wheel" cx="57" cy="24" r="3.4"/></g></g><path class="ink-l" stroke-dasharray="4 3" d="M196 20V56"/><path class="ink" d="M196 22L191 13H201Z"/><g class="arr"><line x1="206" y1="15" x2="234" y2="15" stroke-width="2"/><path d="M240 15L232 10.5L232 19.5Z"/></g><text x="196" y="68" font-size="11.5" text-anchor="middle" class="t-mute">counting point</text></svg>
```

[open]{.access .open} → [Automatic traffic counts](explain/traffic-counts.md){.explain}
:::

:::{grid-item-card} ![](_static/icons/building_fact.svg){.ico} Fuel sales
:class-card: fact
one row = one fuel, one year, all Finland

[open]{.access .open} → [National fuel sales](explain/fuel-sales.md){.explain}
:::

:::{grid-item-card} ![](_static/icons/walker_fact.svg){.ico} Travel survey
:class-card: fact
one row = one trip of one respondent: mode, purpose, km

```{raw} html
<svg class="fig mini" viewBox="0 0 320 72" role="img" aria-labelledby="fdsurvey-t fdsurvey-d" xmlns="http://www.w3.org/2000/svg"><title id="fdsurvey-t">A travel survey records the trips that one person reports</title><desc id="fdsurvey-d">One person next to a trip diary. The diary page lists one trip with its mode, bus, and its purpose, work.</desc><g transform="translate(56 16) scale(2.2)" class="person"><circle cx="5" cy="3.2" r="3.2"/><path d="M0 16V10.5Q0 7.5 3 7.5H7Q10 7.5 10 10.5V16Z"/></g><g class="arr"><line x1="86" y1="36" x2="102" y2="36" stroke-width="2"/><path d="M108 36L100 31.5L100 40.5Z"/></g><rect class="paper" x="114" y="6" width="140" height="60" rx="3"/><text x="124" y="23" font-size="11.5" text-anchor="start" font-weight="700">Trip diary · trip 1</text><text x="124" y="41" font-size="11.5" text-anchor="start">mode: bus</text><text x="124" y="58" font-size="11.5" text-anchor="start">purpose: work</text></svg>
```

[open]{.access .open} reports · [permission]{.access .permit} microdata → [HLT](explain/travel-survey.md){.explain}
:::

:::{grid-item-card} ![](_static/icons/phone_fact.svg){.ico} Mobile-phone data
:class-card: fact
one row = the estimated number of people or trips between two areas in one time window

```{raw} html
<svg class="fig mini" viewBox="0 0 320 72" role="img" aria-labelledby="fdflow-t fdflow-d" xmlns="http://www.w3.org/2000/svg"><title id="fdflow-t">Phone data give an estimated number of trips between two areas</title><desc id="fdflow-d">Two areas, A and B, joined by an arrow from A to B. The arrow stands for the estimated number of trips from A to B in one time window.</desc><polygon class="hex" points="57.4,49.5 34,63 10.6,49.5 10.6,22.5 34,9 57.4,22.5"/><polygon class="hex" points="309.4,49.5 286,63 262.6,49.5 262.6,22.5 286,9 309.4,22.5"/><text x="34" y="41" font-size="13" text-anchor="middle" font-weight="700">A</text><text x="286" y="41" font-size="13" text-anchor="middle" font-weight="700">B</text><line x1="66" y1="36" x2="242" y2="36" class="trip-b"/><path class="t-fact" d="M254 36L240 28.5L240 43.5Z"/><text x="158" y="26" font-size="11.5" text-anchor="middle">estimated trips, A to B</text><text x="158" y="56" font-size="11.5" text-anchor="middle" class="t-mute">in one time window</text></svg>
```

[paid]{.access .paid} → [Mobile-phone travel data](explain/phone-data.md){.explain}
:::
::::

## 2 · Technology: which vehicles

::::{grid} 1 1 2 2
:gutter: 3

:::{grid-item-card} ![](_static/icons/car_good.svg){.ico} Vehicle register
:class-card: fact
one row = one vehicle in use: powertrain, age, user's municipality, cumulative **odometer reading**, type-approval CO₂ g/km

[open]{.access .open} CC BY 4.0, about 5.2 million rows → [Traficom open vehicle data](explain/vehicle-data.md){.explain}
:::

:::{grid-item-card} ![](_static/icons/bus_fact.svg){.ico} Network and timetables
:class-card: fact
one row = a road segment, or one stop time of one trip

[open]{.access .open} → [OpenStreetMap and GTFS](explain/network-data.md){.explain}
:::
::::

## 3 · Factors and values: what one unit emits, what it costs

::::{grid} 1 1 2 2
:gutter: 3

:::{grid-item-card} ![](_static/icons/co2_fact.svg){.ico} Emission factors
:class-card: fact
one row = g CO₂ per vehicle-, passenger- or tonne-km, or per litre

[open]{.access .open} LIPASTO, ITF · [not established]{.access .unknown} COPERT: licensed software, check current terms → [emission factor](explain/emission-factor.md){.explain}
:::

:::{grid-item-card} ![](_static/icons/euro_fact.svg){.ico} Appraisal unit values
:class-card: fact
one row = one effect and its € value: hour, accident, tonne CO₂

[open]{.access .open} → [unit values](explain/unit-values.md){.explain}
:::
::::

## 4 · People and money: who lives where, who pays

::::{grid} 1 1 2 2
:gutter: 3

:::{grid-item-card} ![](_static/icons/home_fact.svg){.ico} Grid statistics
:class-card: fact
one row = one 250 m or 1 km square: population, income, workplaces

[paid]{.access .paid} about €3,440 (1 km) or €4,800 (250 m) per basic-use licence → [Grid Database](explain/grid-database.md){.explain}
:::

:::{grid-item-card} ![](_static/icons/euro_research.svg){.ico} Household spending and income
:class-card: research
fuel and travel spending by household; incomes by person

[permission]{.access .permit} research access to registers and surveys; [not established]{.access .unknown} for this site
:::
::::

## How the data flow into the models

| Model | Activity | Technology | Factors | People |
|---|---|---|---|---|
| [LIISA](explain/liisa.md){.explain} (road series 1990–2016 in the 2026 inventory) | road volumes, fuel sales | fleet | Finnish factors | – |
| [LIIKE](explain/liike.md){.explain} + [COPERT](explain/copert.md){.explain} (from 2017) | traffic counts, inspection mileage | register by Euro class | COPERT | – |
| [ELIISA](explain/eliisa.md){.explain} scenarios | km per vehicle, calibrated to statistics | open register, sales assumptions | energy per km, fuel heat values | – |
| [GEMMAT](explain/gemmat.md){.explain} (MAPICO) | phone OD flows | GTFS, OSM, Digiroad | life-cycle factors | travellers by origin and destination |

{.res}
GEMMAT uses estimated trip counts between pairs of grid cells. The published analysis then compares the emissions estimates with area income and job density (Dey, Marín-Flores and Tenkanen 2026).

## Data still needed

::::{grid} 1 1 2 2
:gutter: 3

:::{grid-item-card} ![](_static/icons/car_research.svg){.ico} Linked, dated odometer readings
:class-card: research
Two dated readings give an estimate of a vehicle's annual distance. With fuel use per kilometre, the fossil share and an assumed increase in the pump price, the added fuel cost of each vehicle could be estimated and summed by the registered user's municipality and powertrain.

**Who:** open snapshots describe the fleet; linked, dated inspection records or official mileage statistics would be needed (Traficom, Statistics Finland); access not established here
:::

:::{grid-item-card} ![](_static/icons/phone_research.svg){.ico} Phone flows with mode and purpose
:class-card: research
origin–destination by mode, purpose and time

**Who:** operators and data companies could sell; agencies could buy jointly
:::

:::{grid-item-card} ![](_static/icons/bus_research.svg){.ico} Ticket and charging records
:class-card: research
public-transport validations; electric-vehicle charging sessions

**Who:** transport authorities and charge-point operators, by agreement
:::

:::{grid-item-card} ![](_static/icons/euro_research.svg){.ico} Fuel spending by place and income
:class-card: research
household spending linked to home grid square and income

**Who:** Statistics Finland provides data for research under its access conditions. Household spending by area and income could help identify where Social Climate Fund support is needed.
:::
::::

{.legend}
[open]{.access .open} free to download and reuse · [permission]{.access .permit} released on request, with conditions · [paid]{.access .paid} commercial or chargeable licence · [not established]{.access .unknown} access unclear · as checked on 6 December 2026

{.next}
Next: [how MAPICO combines trip counts, routes and emission factors](mapico.md).
