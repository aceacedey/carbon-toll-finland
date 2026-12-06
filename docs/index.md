# Carbon Toll · Finland

{.msg}
Travel-related carbon emissions in **Finland**: where they arise, who produces them, and **who bears their cost**.

## Why travel emissions are an economic problem

Travel-related carbon emissions are an [external cost](explain/externality.md){.explain}: the traveller pays for the fuel, whereas the damage done by the carbon dioxide falls on other people (Pigou 1920). Transport and environmental economics has therefore studied these emissions in two complementary ways. First, [cost-benefit analysis](explain/cost-benefit.md){.explain} asks whether a project, such as a new tram line or a lower speed limit, is worth what it costs society. It values in euros the effects that can be priced, using agreed prices such as € per hour of travel time, € per accident and € per tonne of CO₂, compares the total benefits with the total costs, and considers the effects that cannot be priced alongside them (Dupuit 1844; Schroten et al. 2019). Second, [carbon pricing](explain/carbon-pricing.md){.explain} makes the emitter pay for the damage, either through a tax or through a capped emissions market such as the EU's [ETS2](explain/ets2.md){.explain}, which will cover road fuels from 2028 (European Commission 2026). The damage of one more tonne is called the [social cost of carbon](explain/social-cost-carbon.md){.explain} (Stern 2006); a related approach, cost-effectiveness analysis, compares measures by their cost per tonne of CO₂ avoided, so that an agreed target can be reached at the lowest cost.

## How Finland measures and forecasts them

In Finland, these emissions are counted and forecast with national models. The national emissions inventory, Finland's official yearly count, estimates the [vehicle-kilometres](explain/vehicle-km.md){.explain} that each type of vehicle drove on each type of road and the fuel sold, and converts them into emissions with [emission factors](explain/emission-factor.md){.explain}, the emissions per kilometre or per litre. Up to the 2025 submission, this was done with VTT's [LIISA](explain/liisa.md){.explain} and [LIPASTO](explain/lipasto.md){.explain}, and from the 2026 submission with Statistics Finland's [LIIKE](explain/liike.md){.explain} and [COPERT](explain/copert.md){.explain}. Scenario models such as VTT's [ELIISA](explain/eliisa.md){.explain} then project the vehicle fleet, its energy use and its greenhouse gases to 2050 under given policies (Markkanen et al. 2023; Statistics Finland 2026). However, these models work with totals, for example all passenger-car kilometres on main roads in one municipality, or all petrol cars built in one year. Hence, they do not show where the trips behind the emissions start, which travellers make them, or how the cost of a measure is shared between households and areas. Moreover, ELIISA contains no price-related variables (Markkanen et al. 2023, p. 13), and in the 2023 Helsinki-region study some national measures were allocated to the region by its share of vehicle-kilometres (Aittoniemi et al. 2023).

This gap matters now because Finland's main instruments for cutting transport emissions, such as fuel prices, the biofuel obligation and public transport, affect particular people in particular places. Finland aims to halve domestic transport emissions by 2030 from the 2005 level ([Ministry of Transport and Communications 2022](https://valtioneuvosto.fi/en/-/transport-emissions-can-be-halved-by-2030-through-national-and-eu-measures)), whereas transport emissions rose by about 0.4 million tonnes of CO₂-equivalent in 2024, mainly because less biofuel was blended into fuel ([Statistics Finland 2025](https://stat.fi/en/publication/cm193ucyn9cjn08w9tbxx6jdn)). Furthermore, ETS2 will add a carbon price to road fuel from 2028, and the EU has set up a Social Climate Fund because such a price is expected to fall unevenly on households ([European Commission, ETS2](https://climate.ec.europa.eu/eu-action/carbon-markets/ets2-buildings-road-transport-and-additional-sectors_en)).

## Four research questions

::::{grid} 1 1 2 2
:gutter: 3

:::{grid-item-card} ![](_static/icons/pin_research.svg){.ico} 1 · Where do travel emissions arise?
:class-card: research
:link: mapico
:link-type: doc
by neighbourhood, transport mode and trip, rather than by road category
:::

:::{grid-item-card} ![](_static/icons/walker_research.svg){.ico} 2 · Who can travel within a climate target?
:class-card: research
:link: carbon_budget
:link-type: doc
which travellers can meet their weekly needs within a 2030 carbon budget, and which cannot
:::

:::{grid-item-card} ![](_static/icons/euro_research.svg){.ico} 3 · Who bears the cost of carbon pricing?
:class-card: research
:link: unresolved
:link-type: doc
the cost of ETS2 and fuel rules per household and per area
:::

:::{grid-item-card} ![](_static/icons/bus_research.svg){.ico} 4 · Which measures cut most for their cost, where?
:class-card: research
:link: unresolved
:link-type: doc
mode shift, electrification and pricing compared place by place, in euros per tonne
:::
::::

## My research on these questions

To answer the first two questions, our MAPICO work at Aalto University estimates travel-related CO₂ trip by trip. [GEMMAT](explain/gemmat.md){.explain}, the hybrid bottom-up framework that we published in *Sustainable Cities and Society* (2026), combines origin–destination travel demand from Locomizer app-based mobile phone data, cross-checked with Telia mobile data, with life-cycle emission factors calibrated to Finland's energy mix. The trips are routed by mode, with r5r for public transport and the Digiroad network for cars, and the results are mapped at Uber H3 resolution 9. Building on these estimates, a carbon-budget framework developed with University College London tests whether each traveller can meet minimum weekly mobility needs within a Paris-aligned budget (Marín-Flores et al. 2026). However, neither study yet attaches costs or prices to the emissions it estimates. Thus, my next step is to link trip-level emissions with fuel costs, appraisal unit values and the ETS2 price, so that the cost of a measure can be compared by area and income group.

## Five Finnish city regions

::::{grid} 1 1 2 2
:gutter: 3

:::{grid-item}
```{image} _static/figs/finland_cities.jpg
:alt: Map of Finland with the five MAPICO city regions: Helsinki, Turku, Tampere, Jyväskylä and Oulu; all except Jyväskylä are also in the carbon-budget study.
:width: 100%
```
:::

:::{grid-item}
{.bignum}
5 city regions

Helsinki · Turku · Tampere · Jyväskylä · Oulu, and 13 more cities to come

- ![](_static/icons/pin_fact.svg){.ico} all five in the [Mobility Explorer](mapico.md)
- ![](_static/icons/walker_good.svg){.ico} four in the [carbon-budget study](carbon_budget.md)
- ![](_static/icons/grid_research.svg){.ico} every result on a fine hexagon grid
- ![](_static/icons/pin_research.svg){.ico} the other main cities: next areas of interest
:::
::::

## Pages of this site

::::{grid} 1 2 2 3
:gutter: 3

:::{grid-item-card} {octicon}`flame;1.6em` Why it matters: five problems in Finland
:class-card: bad
:link: motivation
:link-type: doc
each one needs to know where emissions arise and who bears the cost
:::

:::{grid-item-card} {octicon}`alert;1.6em` What planners need to know about travel emissions
:class-card: fact
:link: problem
:link-type: doc
what each data source sees, and what it misses
:::

:::{grid-item-card} {octicon}`history;1.6em` Finland's transport emissions policy, 1990–2028
:class-card: fact
:link: finland
:link-type: doc
targets, measures and results
:::

:::{grid-item-card} {octicon}`law;1.6em` How economics values and prices transport emissions
:class-card: fact
:link: economics
:link-type: doc
cost-benefit analysis and carbon pricing, with two worked examples
:::

:::{grid-item-card} {octicon}`cpu;1.6em` How Finland counts and forecasts transport emissions
:class-card: fact
:link: models
:link-type: doc
the national inventory and the scenario models, step by step
:::

:::{grid-item-card} {octicon}`database;1.6em` Data in a nutshell
:class-card: fact
:link: data
:link-type: doc
what data exist, who holds them, open or paid
:::

:::{grid-item-card} {octicon}`location;1.6em` MAPICO: travel emissions trip by trip
:class-card: research
:link: mapico
:link-type: doc
what we have published, in five Finnish city regions
:::

:::{grid-item-card} {octicon}`goal;1.6em` Can everyday travel fit a 2030 carbon budget?
:class-card: good
:link: carbon_budget
:link-type: doc
7 kg CO2e per person per week, tested by travel mode
:::

:::{grid-item-card} {octicon}`tools;1.6em` What we are building next
:class-card: research
:link: ongoing
:link-type: doc
ongoing and planned work, and which problem each answers
:::

:::{grid-item-card} {octicon}`question;1.6em` What is still open for planners
:class-card: research
:link: unresolved
:link-type: doc
four gaps between questions 3 and 4 and an answer
:::

:::{grid-item-card} {octicon}`goal;1.6em` Goal: emissions, costs and people in one picture
:class-card: research
:link: goal
:link-type: doc
where this research is heading
:::
::::

## Colours and pop-up explanations

The cards and icons on every page use one colour key, so that a reader can tell at a glance whether a statement describes a problem, a possible improvement, an established fact or an open research task:

```{include} _legend.md
```

Words marked with ⓘ, such as [LIISA](explain/liisa.md){.explain}, open a short explanation of a model, a dataset or a term, with its inputs, outputs, units and sources; closing it returns you to the same place.

::::{grid} 2 2 2 2
:gutter: 2
:class-container: logos

:::{grid-item}
```{image} _static/brand/aalto_logo.png
:alt: Aalto University logo
:width: 120px
:target: credits.html
```
:::

:::{grid-item}
```{image} _static/brand/mapico_logo.png
:alt: MAPICO logo
:width: 72px
:target: mapico.html
```
:::
::::

{.fine}
*Carbon Toll · Finland* is an independent personal project. The [MAPICO](mapico.md) and [carbon-budget](carbon_budget.md) pages show joint research done at Aalto University, credited on those pages.

{.fine}
Subhrasankha Dey · postdoctoral researcher, GIST Lab, Department of Built Environment, Aalto University · December 2026 · [References](references.md) · [Credits](credits.md)

{.next}
Next: [five problems that make these questions urgent in Finland](motivation.md).

```{toctree}
:hidden:
:maxdepth: 1

Why it matters <motivation>
The data problem <problem>
Finland so far <finland>
The economics <economics>
The models <models>
Data in a nutshell <data>
MAPICO <mapico>
The carbon budget <carbon_budget>
Ongoing and planned <ongoing>
Still open <unresolved>
Goal <goal>
References <references>
Explanations <explain/index>
Credits <credits>
Licence <licence>
```
