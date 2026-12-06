# How economics values and prices transport emissions

{.msg}
Economics handles transport emissions with two established tools, **cost-benefit analysis** and **carbon pricing**; Finland uses both.

## One litre of petrol: who pays for its CO₂?

::::{grid} 1 1 3 3
:gutter: 3

:::{grid-item-card} ![](_static/icons/exhaust_bad.svg){.ico} Burn 1 litre
:class-card: bad
about **2.3 kg CO2**
:::

:::{grid-item-card} ![](_static/icons/euro_fact.svg){.ico} The driver pays
:class-card: fact
for the fuel
:::

:::{grid-item-card} ![](_static/icons/co2_bad.svg){.ico} Others pay
:class-card: bad
for the climate damage: an [externality](explain/externality.md){.explain}
:::
::::

## Cost-benefit analysis and carbon pricing

::::{grid} 1 1 2 2
:gutter: 3

:::{grid-item-card} {octicon}`checklist;1.6em` [Cost-benefit analysis](explain/cost-benefit.md){.explain}
:class-card: fact
**Is a change worth what it costs society?**

- 1844, Dupuit: users' gain above the toll, the [consumer surplus](explain/consumer-surplus.md){.explain}
- all benefits − all costs, in €, discounted
- [unit values](explain/unit-values.md){.explain}: € per hour, accident, tonne CO2
:::

:::{grid-item-card} {octicon}`tag;1.6em` [Carbon pricing](explain/carbon-pricing.md){.explain}
:class-card: fact
**How can the emitter be made to pay for the damage?**

- 1920, Pigou: a **carbon tax** equal to the external cost; fixes the price
- 1968, Dales: **cap-and-trade**, a fixed total of traded permits; fixes the quantity
- from 2028: [ETS2](explain/ets2.md){.explain} for road fuels in the EU
:::
::::

## Worked example 1 · carbon inside a Finnish CBA

VTT assessed a 90 km/h summer limit on 304 km of road, with the transport agency's 2022 unit values.

| Effect | € million | Kind |
|---|---|---|
| {octicon}`shield-check` Safety | +2.4 | each year |
| {octicon}`clock` Travel time | −1.8 | each year |
| {octicon}`cloud` CO2 | +0.06 | each year |
| {octicon}`unmute` Noise | +0.03 | each year |
| {octicon}`tools` Implementation | −0.3 | once |
| **Sum, first year** | 2.4 − 1.8 + 0.06 + 0.03 − 0.3 = **+0.39** | |

{.fine}
Here + is a gain to society. The report counts **changes in costs**, so the same total appears there as −€0.39 M (a saving). Implementation is paid once, the other effects recur each year; the sum is not a discounted lifetime value. Source: Malin, Mesimäki and Aittoniemi 2023, Väylävirasto 58/2023, part 2, printed p. 15, table 7; [unit values](explain/unit-values.md){.explain} of 2022.

{.bignum}
CO2 ≈ 2% of the benefits (0.06 of 2.49)

## Worked example 2 · a €45 carbon price on a litre

| Step | Value |
|---|---|
| Assumed carbon price | €45 per tonne, illustrative |
| Assumed pass-through | full: the whole carbon cost reaches the pump price |
| CO2 per litre | 2.3 kg = 0.0023 t (fossil petrol, no bio share) |
| Added cost | 45 × 0.0023 ≈ **€0.10 per litre** |

{.fine}
€45 per tonne (in 2020 prices, adjusted for inflation) is the level above which extra ETS2 permits are released: a trigger, not a cap and not a forecast of the market price.

## How the question changed, 1844–2028

```{figure} _static/figs/economics_chain.png
:alt: Six boxes: cost-benefit analysis from 1844, carbon pricing from 1920, standard unit values, the social cost of carbon, the Finnish speed-limit appraisal of 2023, and the open question of who pays ETS2 costs, and where, from 2028.
:width: 100%

Economics first appraised changes with cost-benefit analysis, then priced the damage; from 2028 the question is who pays, and where.
```

::::{grid} 1 1 3 3
:gutter: 3

:::{grid-item-card} {octicon}`globe;1.4em` [Social cost of carbon](explain/social-cost-carbon.md){.explain}
:class-card: fact
damage of one more tonne; depends on the **discount rate** (Stern 2006)
:::

:::{grid-item-card} {octicon}`goal;1.4em` Cost-effectiveness
:class-card: good
after Paris 2015: € per tonne avoided, the cheapest way to reach the target
:::

:::{grid-item-card} {octicon}`people;1.4em` Fairness
:class-card: research
[ETS2](explain/ets2.md){.explain} and the Social Climate Fund: who bears the price?
:::
::::

## Terms, with their Finnish names

[externality](explain/externality.md){.explain} · *ulkoisvaikutus*
: a cost one person's choice puts on others, unpaid

[cost-benefit analysis](explain/cost-benefit.md){.explain} · *hankearviointi*
: all benefits and costs to society in money, discounted

[unit value](explain/unit-values.md){.explain} · *yksikköarvo*
: agreed € value per hour, accident or tonne

elasticity · *jousto*
: the per cent change in demand for a 1% change in price; smaller in the short run (Goodwin et al. 2004)

distribution obligation · *jakeluvelvoite*
: minimum biofuel share that fuel sellers must blend

{.fine}
Sources: Dupuit 1844; Pigou 1920; Dales 1968; Stern 2006; Goodwin et al. 2004; Schroten et al. 2019; Malin et al. 2023; European Commission 2026. 2.3 kg CO2 per litre of petrol is a general figure from fuel chemistry. [References](references.md).

{.next}
Next: [how Finland's models count and forecast](models.md).
