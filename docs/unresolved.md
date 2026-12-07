# What our results answer, and what is still open

{.msg}
Our studies estimate emissions from trips that start in each neighbourhood and test whether weekly travel fits within a carbon budget. Of the [four questions we are working on](index.md), two remain open. We still need to estimate who pays more for fuel and where measures can reduce emissions for a given cost.

## The four questions, after the results

::::{grid} 1 1 2 2
:gutter: 3

:::{grid-item-card} ![](_static/icons/pin_fact.svg){.ico} 1 · How much CO₂ is associated with trips from each neighbourhood?
:class-card: fact
**First answer.** The published GEMMAT analysis maps car and public-transport CO₂ by origin on H3 hexagons in the Helsinki Metropolitan Area, from phone-based travel demand (Dey, Marín-Flores and Tenkanen 2026).

**Conditions:** car and public transport only; one region in the published paper; the [Mobility Explorer](mapico.md) extends the estimates to five city regions, and their data paper is in preparation.
:::

:::{grid-item-card} ![](_static/icons/walker_fact.svg){.ico} 2 · Who can travel within a climate target?
:class-card: fact
**First answer.** In four city regions, fewer than 6% of users meet their weekly needs within 7 kg CO₂e by petrol or diesel car, 38% by electric car and 61–70% by public transport ([carbon budget](carbon_budget.md)).

**Conditions:** a preprint; modelled weekly itineraries inferred from phone records; one weekly benchmark.
:::

:::{grid-item-card} ![](_static/icons/euro_research.svg){.ico} 3 · Who bears the cost of carbon pricing?
:class-card: research
**Still to estimate:** the fossil fuel used for each area's trips, the ETS2 allowance price, how far suppliers pass it on to pump prices, and the income of the areas where the trips start.
:::

:::{grid-item-card} ![](_static/icons/bus_research.svg){.ico} 4 · Which measures cut most for their cost, where?
:class-card: research
**Still to estimate:** what named measures change in the trips made from particular places, what the measures cost, and their effects on time, safety and CO₂ valued with appraisal [unit values](explain/unit-values.md){.explain}.
:::
::::

## What each open question needs

The items on costs and appraisal are my reading of the documents listed in [References](references.md); I have not found a Finnish study that answers them at neighbourhood scale.

::::{grid} 1 1 2 2
:gutter: 3

:::{grid-item-card} {octicon}`people;1.6em` For question 3 · Who pays, and where?
:class-card: research
**What exists:** estimates of pass-through for Finland's 2012 rise of the carbon tax on diesel: about 80% on average, and higher in the lowest-income and the most rural areas than in the highest-income and the most urban ones (Harju et al. 2022, table 5)

**What is missing:** from 2028 ETS2 puts an additional cost on fuel suppliers, and the sources used on this site do not give how much of it reaches each household and neighbourhood

**Why planners care:** the Social Climate Fund and local compensation need to know who is affected

**What would answer it:** the litres of each fuel that households buy and the increase in price per litre they would face under ETS2, and a rule for assigning households to areas and income groups
:::

:::{grid-item-card} {octicon}`tag;1.6em` For questions 3 and 4 · How do people respond to price?
:class-card: research
**What exists:** ELIISA has no price variable; the effect of energy prices can be entered through the average kilometres driven each year, taken from an economic model (Markkanen et al. 2023, printed p. 13), and the 2022 scenarios entered the EU emissions trading for transport fuels as lower car and van mileage (Markkanen 2022, p. 21)

**What is missing:** annual kilometres driven at different fuel prices, by trip type and area

**Why planners care:** To estimate how much ETS2 could cut road emissions, planners need to know how much people might drive at different fuel prices.

**What would answer it:** elasticities by trip type and area, entered into scenario models as kilometres driven each year
:::

:::{grid-item-card} {octicon}`location;1.6em` For question 4 · What does a measure do here?
:class-card: research
**What exists:** a regional fleet as model input, and the allocation of some national measures by the region's share of vehicle-km (Aittoniemi et al. 2023, printed pp. 17 and 23)

**What could be added:** where the trips affected by a measure start and end

**Why planners care:** cycle lanes, public-transport services and charging sites are placed street by street

**What would answer it:** estimated numbers of trips that start or end near a proposed cycle lane, public-transport service or charging site
:::

:::{grid-item-card} {octicon}`law;1.6em` For question 4 · Is it worth it, here?
:class-card: research
**What exists:** VTT notes that the results of single-policy impact assessments can be used as input data for sector-level scenarios (Markkanen et al. 2023, printed p. 9)

**What could be added:** unit values and local costs attached to scenario results

**Why planners care:** planners need to compare the cost per tonne of CO₂ avoided and the effects on health, travel time and safety

**What would answer it:** unit values attached to scenario results, measure by measure and place by place
:::
::::

## How a household's ETS2 cost could be estimated

A household's added annual spending is, for each fuel, the litres it buys in a year times the ETS2-related increase in price per litre, as long as its purchases stay the same. The price increase rests on assumptions about the allowance price and about how much suppliers pass on, whereas comparing households requires their fuel purchases or an estimate of their fuel use. The [worked example under Costs and carbon pricing](#what-does-a-carbon-price-change-for-a-household-carbon-pricing) shows the three steps for two households.

{.next}
Next: [our work on travel data, commuting alternatives and household costs](ongoing.md).
