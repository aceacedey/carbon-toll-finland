# Data in a nutshell

{.msg}
The transport estimates on this site draw on **four kinds of data**: how much people travel, in what vehicles, what each km emits, and who the people are. Some are **open**, some need **permission**, some must be **bought**.

{.legend}
[open]{.access .open} free to download and reuse · [permission]{.access .permit} released on request, with conditions · [paid]{.access .paid} commercial or chargeable licence · [not established]{.access .unknown} access unclear

Click any dataset for what one row means, its columns and units, and which model uses it.

## 1 · Activity: how much travel, where

::::{grid} 1 1 2 2
:gutter: 3

:::{grid-item-card} ![](_static/icons/car_fact.svg){.ico} Traffic counts
:class-card: fact
one row = one counting station, hour, vehicle class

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

[open]{.access .open} reports · [permission]{.access .permit} microdata → [HLT](explain/travel-survey.md){.explain}
:::

:::{grid-item-card} ![](_static/icons/phone_fact.svg){.ico} Mobile-phone data
:class-card: fact
one row = origin area × destination area × time window: people or trips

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
In this table, only MAPICO has a **people** column: the documented fleet and inventory models do not themselves give trip origins and destinations or who pays. GEMMAT estimates emissions from trip demand, routes and emission factors, and the published analysis then compares these estimates with area income and job density (Dey, Marín-Flores and Tenkanen 2026). What a household spends on fuel is the open quantity, with the data needs listed below.

## Data still needed

::::{grid} 1 1 2 2
:gutter: 3

:::{grid-item-card} ![](_static/icons/car_research.svg){.ico} Linked, dated odometer readings
:class-card: research
annual km per vehicle, allocated to the user's municipality and powertrain → with consumption, fossil share, a carbon price and a pass-through assumption: fuel and ETS2 cost by area of residence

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

**Who:** Statistics Finland research access; the basis for a Social Climate Fund map
:::
::::

{.fine}
Access shown as checked on 6 December 2026 from the producers' pages and the documents on this site; licence terms change, so check before use.

{.next}
Next: [what MAPICO built from these data](mapico.md).
