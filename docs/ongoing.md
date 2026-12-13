# What we are building next

{.msg}
Two of the four questions are still open: who bears the cost of carbon pricing, and which measures cut most for their cost. The [Mobility Explorer](mapico.md) already shows modelled travel distances and emissions in five Finnish city regions, whereas the accompanying data paper and the methods below are not yet published.

::::{grid} 1 1 2 2
:gutter: 3

:::{grid-item-card} ![](_static/icons/grid_research.svg){.ico} Open travel-emission data
:class-card: research
{octicon}`tools` **in preparation** · data paper

- origin–destination travel and CO₂ for **five Finnish city regions**
- by car, public transport and bike, on H3 hexagons
- the data behind the public [Mobility Explorer](https://mapico-site.a3s.fi/index.html)

{.fine}
Would help answer question 1 for five city regions: CO₂ from car and public-transport trips, by origin
:::

:::{grid-item-card} ![](_static/icons/bus_good.svg){.ico} Where commuters could switch
:class-card: research
{octicon}`tools` **in preparation** · first-author paper

- **workplace-level** CO₂ accounting
- scenarios: car → public transport, car → bike
- five city regions

{.fine}
The scenarios would estimate where switching commute trips could cut CO₂.
:::

:::{grid-item-card} {octicon}`cpu;1.6em` Emissions where trip data are unavailable
:class-card: research
{octicon}`beaker` **exploratory** · method trial

- test whether features of places (place embeddings) can predict hexagon emissions

{.fine}
The trial asks whether neighbourhood characteristics can help estimate emissions where phone-based travel estimates are unavailable.
:::

:::{grid-item-card} {octicon}`device-mobile;1.6em` Travel modes where phone traces are available
:class-card: research
{octicon}`beaker` **exploratory** · method trial

- test whether travel mode can be detected from phone traces

{.fine}
The trial asks whether phone traces can distinguish which mode someone used for a trip.
:::

:::{grid-item-card} {octicon}`light-bulb;1.6em` Who pays, where
:class-card: research
{octicon}`light-bulb` **planned**

- covered fossil CO₂ × ETS2 allowance price × assumed pass-through, per household
- by neighbourhood and income group
- unit values for time, health and CO₂ per measure

{.fine}
These estimates would help compare household fuel costs and the costs and benefits of measures across neighbourhoods.
:::
::::

{.next}
Next: [my plan so far: the travel CO₂ of new homes, valued and compared](plan.md).
