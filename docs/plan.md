(my-plan-so-far)=
# My plan so far: the travel CO₂ of new homes, valued and compared

{.msg}
For each proposed housing development, I plan to estimate **the travel CO₂ its residents are likely to cause**, to value it with **Finland's official unit values**, and to compare it with **the measures that could cut it**. The estimate would be made at planning stage, from mobile-phone data aggregated by area.

(why-a-new-home-is-also-a-travel-decision)=
## Why the site of a new home matters for travel emissions

A housing development is a group of new homes planned on one site. Once the homes are built, their residents start their everyday trips from that site, so the choice of site also affects how far they travel and by which mode. Finland now assesses the emissions of a new building before it is used, whereas the travel of its residents is outside that assessment. I therefore want to estimate the **expected travel CO₂** of a site: the CO₂ that the everyday trips of its future residents would produce in a year, estimated before the homes are built.

::::{grid} 1 1 3 3
:gutter: 3

:::{grid-item-card} ![](_static/icons/home_bad.svg){.ico} Travel differs by location
:class-card: bad
In the United States, transport takes less than 10% of an average household's spending in transit-rich areas and nearly 25% in many other areas ([Center for Transit-Oriented Development and CNT 2006, p. 2](https://www.brookings.edu/wp-content/uploads/2016/06/20060127_affindex.pdf)). The same report calls a neighbourhood [location efficient](explain/location-efficiency.md){.explain} when it offers convenient access to shops, services and jobs and low-cost alternatives to the car.

In the Helsinki Metropolitan Area, our estimates of CO₂ from car and public-transport trips are highest 10–20 km from the centre ([Dey, Marín-Flores and Tenkanen 2026](https://doi.org/10.1016/j.scs.2026.107226)).
:::

:::{grid-item-card} ![](_static/icons/building_fact.svg){.ico} Finland's climate declaration counts the building
:class-card: fact
Since 2026, a [climate declaration](explain/climate-declaration.md){.explain} reports the carbon footprint of a new building: its construction products, the construction work, the energy it uses over 50 years and its demolition. The assessment leaves out the traffic related to the use of the building ([Decree 1027/2024, sections 4, 6 and 11](https://www.finlex.fi/api/media/statute/418/mainPdf/main.pdf)).
:::

:::{grid-item-card} ![](_static/icons/co2_fact.svg){.ico} EU rules make the residents' travel optional
:class-card: fact
The life-cycle global warming potential of a new building, its greenhouse gas emissions over the whole life cycle, must be calculated and shown in the energy performance certificate: from 2028 for new buildings larger than 1,000 m² and from 2030 for all new buildings ([Directive (EU) 2024/1275, Article 7(2)](https://eur-lex.europa.eu/eli/dir/2024/1275/oj)). The calculation framework lists the "transport of persons to and from the building" in an optional stage, which Member States may leave out ([Commission Delegated Regulation C(2025) 8723, annex, section 5 and table 2](https://data.consilium.europa.eu/doc/document/ST-16953-2025-ADD-1/en/pdf)).
:::
::::

```{raw} html
<figure class="fig-wrap">
<svg class="fig" viewBox="0 0 360 232" role="img" aria-labelledby="fplanb-t fplanb-d" xmlns="http://www.w3.org/2000/svg"><title id="fplanb-t">A new residential building: what Finland's climate declaration counts, and what it leaves out</title><desc id="fplanb-d">A block of flats beside two lists. Counted in the climate declaration: making the construction products, transport to the site and construction, replacing products over 50 years, the energy used in the building over 50 years, and demolition and waste treatment. Not counted: the residents' travel, because the decree leaves out traffic related to the use of the building. The plan on this page estimates that part.</desc><rect x="10" y="34" width="50" height="100" rx="2" class="bld"/><rect x="17" y="43" width="12" height="12" class="paper"/><rect x="41" y="43" width="12" height="12" class="paper"/><rect x="17" y="65" width="12" height="12" class="paper"/><rect x="41" y="65" width="12" height="12" class="paper"/><rect x="17" y="87" width="12" height="12" class="paper"/><rect x="41" y="87" width="12" height="12" class="paper"/><rect x="29" y="112" width="12" height="22" class="paper"/><rect x="72" y="4" width="284" height="130" rx="10" class="p-fact"/><text x="82" y="24" font-size="12.5" text-anchor="start" font-weight="700" class="t-fact">Counted in the climate declaration</text><text x="82" y="44" font-size="12" text-anchor="start">making the construction products</text><text x="82" y="63" font-size="12" text-anchor="start">transport to the site and construction</text><text x="82" y="82" font-size="12" text-anchor="start">replacing products over 50 years</text><text x="82" y="101" font-size="12" text-anchor="start">energy used in the building over 50 years</text><text x="82" y="120" font-size="12" text-anchor="start">demolition and waste treatment</text><g class="arr"><line x1="35" y1="138" x2="35" y2="152" stroke-width="2"/><path d="M35 158L39.5 150L30.5 150Z"/></g><rect x="4" y="162" width="352" height="66" rx="10" class="p-res"/><text x="14" y="182" font-size="12.5" text-anchor="start" font-weight="700" class="t-res">Not counted: the residents' travel</text><text x="14" y="201" font-size="12" text-anchor="start">The decree leaves out traffic related to the use</text><text x="14" y="218" font-size="12" text-anchor="start">of the building. My plan estimates this part.</text></svg>
<figcaption>The stages follow the decree on the climate declaration (1027/2024, sections 4, 6 and 11). The purple box is the part that this page is about.</figcaption>
</figure>
```

So the emissions of the building are assessed before it is used, whereas the emissions of its residents' travel appear only afterwards, in estimates of past transport emissions. In the sources I checked, I have not found a Finnish rule or study that estimates the expected travel CO₂ of a proposed housing development and values it at planning stage.

(what-already-exists)=
## What already exists, part by part

Most parts of the idea have been built or studied before. The table takes the parts one at a time, each with its source and with what it means for the plan.

:::{table}
:class: stack-sm

| Part of the idea | What exists | What it means for my plan |
|---|---|---|
| **A phone that detects the travel mode and reports a personal footprint** | PEIR classified the GPS traces of phones into staying, walking and driving, and reported a transport CO₂ estimate to each user ([Mun et al. 2009, pp. 56–59](https://doi.org/10.1145/1555816.1555823)). E-Mission distinguishes car, bus, train and air travel and gives users their transport carbon footprint ([Shankari et al. 2014, p. 2](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2014/EECS-2014-140.pdf)). A review for the International Transport Forum notes that the accuracy reported for such methods is often lower on independent test data ([Brändle 2021, pp. 12–14](https://www.itf-oecd.org/sites/default/files/docs/inferring-modal-split-mobile-phones.pdf)). | Such an app would not be new, and detecting the mode remains error-prone. |
| **Privacy of individual location traces** | In 15 months of mobile-phone data for 1.5 million people, four points in space and time were enough to identify 95% of the individuals uniquely ([de Montjoye et al. 2013](https://doi.org/10.1038/srep01376)). | I use flows between areas, which the data providers have already aggregated, and no individual tracks. |
| **Turning low-carbon behaviour into trees** | Since 2016, Ant Forest in the Alipay app has rewarded low-carbon actions, such as walking to work instead of driving, with points that grow a virtual tree, which Alipay matches by planting a real tree or protecting a conservation area ([UNFCCC](https://unfccc.int/node/199777); [Hu et al. 2025](https://www.nber.org/papers/w34074)). | Ant Forest rewards a choice, whereas my first version charged for emissions. |
| **Charging each person for their own CO₂** | In [personal carbon trading](explain/personal-carbon-trading.md){.explain}, each adult would hold a tradable allowance for the carbon from household energy and personal transport ([Fawcett 2010, p. 6869](https://doi.org/10.1016/j.enpol.2010.07.001)). The UK government's review of 2008 called it "an idea currently ahead of its time", with public acceptability and cost as the main concerns (Fawcett 2010, p. 6868). A later review states that its feasibility and effectiveness have not been demonstrated or tested ([Parag and Fawcett 2014](https://doi.org/10.2147/EECT.S56173)). | I do not charge individuals. The plan values the tonnes of a whole development in an appraisal. |
| **Pricing a tonne of CO₂ by the cost of planting trees** | A forest stores carbon for a limited time, which the literature discusses as [offset permanence](explain/offset-permanence.md){.explain}. One estimate is that 2 to 3 tonnes must be stored in a forest to compensate for 1 tonne of fossil emissions, if the project "stops being additional" after 50 years ([Groom and Venmans 2023](https://www.lse.ac.uk/granthaminstitute/publication/the-social-value-of-offsets/)). The cost varies widely with the amount: global estimates of what forests could deliver run from 0.6 to 6.0 billion tonnes of CO₂ a year by 2055, at costs of 2 to 393 billion US dollars a year ([Austin et al. 2020](https://doi.org/10.1038/s41467-020-19578-z)). Attention to removals can also delay emission cuts, which McLaren et al. call mitigation deterrence ([McLaren et al. 2019](https://doi.org/10.3389/fclim.2019.00004)). | The cost of planting a tree is not the price of a tonne. I use the official unit values, and trees at most to show the size of a number. |
| **EU certification of removals by forests** | Under the EU certification framework, units from carbon farming certify temporary removals. They expire at the end of the monitoring period unless continued monitoring proves long-term storage, and the carbon is then considered released ([Regulation (EU) 2024/3012, Articles 2(22), 6(5) and 12(5)](https://eur-lex.europa.eu/eli/reg/2024/3012/oj)). The recitals name afforestation among the practices (recital 25). | EU law also treats a planted forest as temporary storage. |
| **Housing location and the cost of transport** | The Housing + Transportation Affordability Index adds the transport cost of a location to its housing cost, for neighbourhoods in the United States, and models the distance driven per household to estimate greenhouse gas emissions ([CNT, H+T Index FAQ](https://htaindex.cnt.org/faq/)). An International Transport Forum paper applies a modified index to the Mexico City metropolitan area ([Kirschen 2016](https://doi.org/10.1787/a1fc9b79-en)). | Counting travel together with housing is established for household costs. My plan does it for CO₂ in Finland, valued with appraisal values, for a site that is not yet built. |
| **The residents' travel in the life-cycle assessment of a building** | The EU framework names the transport of persons to and from the building as part B8.1 of an optional stage (Commission Delegated Regulation C(2025) 8723, annex, table 2). The Level(s) manual, to which Annex III of the Directive refers, lists the use stage up to water use in its scope tables and does not list users' activities there ([Dodd, Donatello and Cordella 2020, pp. 9 and 22](https://susproc.jrc.ec.europa.eu/product-bureau/sites/default/files/2020-10/20201013%20New%20Level(s)%20documentation_Indicator%201.2_Publication%20v1.0.pdf)). | The life-cycle method has a place for this quantity, but no obligation to fill it. |
| **Finland's rules for new buildings** | The climate declaration covers the building and its site, and its assessment excludes the traffic related to the use of the building (Decree 1027/2024, section 11). The limit value for the carbon footprint is based on the energy and materials that the building consumes over its life cycle ([Construction Act 751/2023, section 38a](https://www.finlex.fi/api/media/statute-foreign-language-translation/1152522/mainPdf/main.pdf)). | My estimate would stand beside the climate declaration, and it is not part of it. |
| **Where people live and their carbon footprints in Finland** | Among Finnish middle-income households, differences in private driving explain the differences in emissions between area types, yet at equal income the total footprints "vary surprisingly little" ([Heinonen et al. 2013](https://doi.org/10.1088/1748-9326/8/3/035050)). New housing lowered emissions from housing energy in all areas, but in inner urban areas higher consumption reversed the gain ([Ottelin, Heinonen and Junnila 2015, p. 9574](https://doi.org/10.1021/acs.est.5b02140)). | Travel is one part of a resident's footprint. The plan covers travel CO₂ and makes no claim about the total footprint. |
:::

(my-first-version-and-why-i-changed-it)=
## My first version, and why I changed it

:::{dropdown} The first version, 13 December 2026, and the three problems with it
My first version was an app. A phone would detect each person's travel mode without storing their tracks and add up their travel CO₂ with the emission factors of our MAPICO work. The CO₂ would then be converted into the number of trees needed to absorb it, and the cost of planting those trees would be charged and spent on reforestation. I also noted that a new residential building brings the future travel of its residents with it, and that this travel is not counted when the building is assessed.

Three problems made me change it. First, a record of where one person travels can identify that person even without a name: four points in space and time identified 95% of 1.5 million people ([de Montjoye et al. 2013](https://doi.org/10.1038/srep01376)). Second, a planted forest stores carbon for a limited time, so the cost of planting it is not the cost of removing a tonne for good; EU certification lets such units expire ([Regulation (EU) 2024/3012, Article 12(5)](https://eur-lex.europa.eu/eli/reg/2024/3012/oj)), and one estimate requires 2 to 3 tonnes stored for each tonne emitted ([Groom and Venmans 2023](https://www.lse.ac.uk/granthaminstitute/publication/the-social-value-of-offsets/)). Third, charging each person for their own CO₂ was reviewed by the UK government in 2008, which called it "an idea currently ahead of its time" and named public acceptability and cost as its main concerns ([Fawcett 2010, p. 6868](https://doi.org/10.1016/j.enpol.2010.07.001)).

I kept the part that I had not found elsewhere, the travel of a new building's residents, and changed the other three: data aggregated by area instead of individual tracking, official unit values instead of tree costs, and measures near the site instead of planting elsewhere.
:::

(the-plan)=
## The plan in three steps

::::{grid} 1 1 3 3
:gutter: 3

:::{grid-item-card} ![](_static/icons/pin_research.svg){.ico} 1 · Estimate
:class-card: research
the expected travel CO₂ of a site, in tonnes per resident per year, from the trips that start in the H3 hexagons around it ([GEMMAT](explain/gemmat.md){.explain}); the input is [mobile-phone flows between areas](explain/phone-data.md){.explain}, so no person is tracked
:::

:::{grid-item-card} ![](_static/icons/euro_research.svg){.ico} 2 · Value
:class-card: research
tonnes × Finland's [unit value](explain/unit-values.md){.explain} per tonne of CO₂, which is €280 for 2030 in 2022 prices; shown beside it, what [ETS2](explain/ets2.md){.explain} could add to the residents' fuel bills from 2028
:::

:::{grid-item-card} ![](_static/icons/bus_research.svg){.ico} 3 · Compare
:class-card: research
the measures that could cut the travel CO₂ near the site, such as public-transport service, cycling links, charging points and parking policy, in euros per tonne of CO₂ avoided
:::
::::

(one-worked-example)=
## One worked example: two sites for the same homes

Suppose a city can place homes for 1,000 residents on one of two sites. Suppose step 1 gives an expected travel CO₂ of 0.4 tonnes per resident per year at site A, which lies beside frequent public transport, and 1.2 tonnes at site B, from which most trips are made by car. Suppose also that two measures are possible at site B: a bus service that would cost €150,000 a year and avoid 300 tonnes, and a cycling link that would cost €60,000 a year and avoid 250 tonnes. All of these numbers are chosen for the example, and none of them is a MAPICO result. The value per tonne is Finland's unit value for emissions in 2030, €280 in 2022 prices ([Metsäranta et al. 2024, table 1, printed p. 13](https://www.doria.fi/bitstream/handle/10024/190638/vj_2024-81_978-952-405-232-0.pdf?sequence=5#page=13)).

```{raw} html
<figure class="fig-wrap">
<svg class="fig" viewBox="0 0 360 362" role="img" aria-labelledby="fplanx-t fplanx-d" xmlns="http://www.w3.org/2000/svg"><title id="fplanx-t">Two sites for the same homes, in three steps: estimate the tonnes, value them, compare measures</title><desc id="fplanx-d">Step 1, estimate: site A, 1,000 residents times 0.4 tonnes each gives 400 tonnes of CO2 a year; site B, 1,000 residents times 1.2 tonnes each gives 1,200 tonnes a year. Step 2, value: at 280 euros per tonne, site A comes to 112,000 euros a year and site B to 336,000 euros a year. Step 3, compare two measures at site B: a bus service at 150,000 euros a year divided by 300 tonnes avoided costs 500 euros per tonne; a cycling link at 60,000 euros a year divided by 250 tonnes avoided costs 240 euros per tonne. A dashed line marks the unit value of 280 euros per tonne. All numbers except the unit value are chosen for the example.</desc><rect x="4" y="4" width="352" height="112" rx="10" class="p-neutral"/><text x="14" y="23" font-size="13" text-anchor="start" font-weight="700">1 · Estimate: tonnes of CO₂ a year</text><path class="bld" d="M14 50V40.5L22.5 33L31 40.5V50Z"/><text x="38" y="46" font-size="12" text-anchor="start">Site A: 1,000 residents × 0.4 t each</text><rect x="38" y="53" width="76" height="12" rx="3" class="bar-bad"/><text x="120" y="64" font-size="12.5" text-anchor="start" font-weight="700">= 400 t</text><path class="bld" d="M14 92V82.5L22.5 75L31 82.5V92Z"/><text x="38" y="88" font-size="12" text-anchor="start">Site B: 1,000 residents × 1.2 t each</text><rect x="38" y="95" width="228" height="12" rx="3" class="bar-bad"/><text x="272" y="106" font-size="12.5" text-anchor="start" font-weight="700">= 1,200 t</text><g class="arr"><line x1="180" y1="118" x2="180" y2="126" stroke-width="2"/><path d="M180 132L184.5 124L175.5 124Z"/></g><rect x="4" y="134" width="352" height="86" rx="10" class="p-neutral"/><text x="14" y="153" font-size="13" text-anchor="start" font-weight="700">2 · Value: tonnes × €280 per tonne</text><text x="14" y="173" font-size="12" text-anchor="start">Site A: 400 t × €280 = <tspan font-weight="700">€112,000 a year</tspan></text><text x="14" y="192" font-size="12" text-anchor="start">Site B: 1,200 t × €280 = <tspan font-weight="700">€336,000 a year</tspan></text><text x="14" y="211" font-size="11.5" text-anchor="start" class="t-mute">€280: Finland's unit value for 2030, in 2022 prices</text><g class="arr"><line x1="180" y1="222" x2="180" y2="230" stroke-width="2"/><path d="M180 236L184.5 228L175.5 228Z"/></g><rect x="4" y="238" width="352" height="120" rx="10" class="p-res"/><text x="14" y="257" font-size="13" text-anchor="start" font-weight="700" class="t-res">3 · Compare: two measures at site B</text><text x="14" y="276" font-size="12" text-anchor="start">Bus service: €150,000 a year ÷ 300 t avoided</text><rect x="14" y="282" width="250" height="12" rx="3" class="bar-fact"/><text x="270" y="293" font-size="12.5" text-anchor="start" font-weight="700">= €500 / t</text><text x="14" y="312" font-size="12" text-anchor="start">Cycling link: €60,000 a year ÷ 250 t avoided</text><rect x="14" y="318" width="120" height="12" rx="3" class="bar-fact"/><text x="270" y="329" font-size="12.5" text-anchor="start" font-weight="700">= €240 / t</text><line x1="154" y1="279" x2="154" y2="297" class="border" stroke-dasharray="4 3"/><line x1="154" y1="315" x2="154" y2="336" class="border" stroke-dasharray="4 3"/><text x="154" y="349" font-size="11.5" text-anchor="middle" class="t-mute">dashed line: unit value, €280 per tonne</text></svg>
<figcaption>The residents, the tonnes per resident, and the costs and effects of the two measures are chosen for the example. €280 per tonne is Finland's unit value for 2030, in 2022 prices. "€ / t" stands for euros per tonne of CO₂ avoided.</figcaption>
</figure>
```

The same homes would bring 400 tonnes of travel CO₂ a year at site A and 1,200 tonnes at site B, so the choice of site is worth 800 × €280 = €224,000 a year in the appraisal. At site B, the cycling link would avoid a tonne for €240, which is less than the €280 at which the appraisal values that tonne, whereas the bus service would cost €500 per tonne. A complete appraisal would also value the travel time, safety and other effects of each measure, as the [speed-limit example](#is-a-measure-worth-doing-cost-benefit-analysis) shows, so the cost per tonne alone does not decide between them.

The unit value is a value used in an appraisal, and no resident pays it. What residents could pay from 2028 is the effect of ETS2 on the fuel price. Suppose a household at site B buys 1,000 litres of petrol a year. With the increase of 10.35 cents per litre from the [household example](#what-does-a-carbon-price-change-for-a-household-carbon-pricing), which assumes an allowance price of €45 per tonne and full pass-through, this household would pay 1,000 × €0.1035 ≈ €104 more a year before VAT.

(what-each-step-needs)=
## What each step needs

::::{grid} 1 1 3 3
:gutter: 3

:::{grid-item-card} ![](_static/icons/grid_research.svg){.ico} For step 1 · Estimate
:class-card: research
**What exists:** our estimates of CO₂ from car and public-transport trips by origin hexagon, published for the Helsinki Metropolitan Area and shown for five city regions in the [Mobility Explorer](mapico.md)

**What is missing:** a total by origin counts every trip that starts in a hexagon, including the trips of people who do not live there; an estimate per resident needs the trips that start from home and the number of residents

**What would answer it:** home-based trips separated in the travel-demand data, the population of each area from the [Grid Database](explain/grid-database.md){.explain}, and a tested rule for carrying the estimate from today's neighbours to future residents

**Partner:** a city that is comparing sites for new homes
:::

:::{grid-item-card} ![](_static/icons/euro_research.svg){.ico} For step 2 · Value
:class-card: research
**What exists:** Finland's [unit values](explain/unit-values.md){.explain} per tonne of CO₂ for each year, and the ETS2 arithmetic under [Costs and carbon pricing](economics.md)

**What is missing:** GEMMAT estimates life-cycle CO₂, whereas ETS2 puts a price on the CO₂ of the fuel sold; the two calculations therefore need different parts of the estimate

**What would answer it:** the estimate split into the CO₂ from burning fossil fuel and the other life-cycle stages, with the year in which each tonne is emitted

**Partner:** transport economists who apply the unit values in appraisals
:::

:::{grid-item-card} ![](_static/icons/bus_research.svg){.ico} For step 3 · Compare
:class-card: research
**What exists:** scenarios in which a share of car trips moves to another mode; the MAPICO estimates include no behavioural response ([limits of the MAPICO estimates](mapico.md))

**What is missing:** how many trips near the site a measure would change, and what the measure would cost

**What would answer it:** changes in travel observed after comparable measures, and cost figures from the authority that would pay for the measure

**Partner:** the public-transport authority and the city of the region concerned
:::
::::

(what-is-still-open)=
## What is still open

- {octicon}`people` **Who moves in.** Future residents may travel differently from the people who live near the site today, so an estimate from today's trips is a first approximation.
- {octicon}`package` **Travel is one part of a footprint.** In the Finnish studies cited in the table, households with lower emissions from driving or housing energy did not always have lower total footprints (Heinonen et al. 2013; Ottelin, Heinonen and Junnila 2015). The plan therefore reports travel CO₂ and does not rank sites by total footprint.
- {octicon}`tag` **Value and price side by side.** The unit value answers what a tonne is worth in an appraisal, and the ETS2 price answers what fuel suppliers are charged for it. I show both and do not add them.
- {octicon}`law` **Who would use the number.** Whether the estimate should inform the choice of site, the conditions of a plan or a payment by the developer is a decision for planners and lawmakers. I have not examined the legal basis for any of these uses.
- {octicon}`search` **Earlier work.** I have checked the sources listed on this page. A study or a rule that already does what the plan describes may exist outside them.

{.fine}
Sources: Mun et al. 2009; Shankari et al. 2014; Brändle 2021; de Montjoye et al. 2013; UNFCCC, Alipay Ant Forest; Hu et al. 2025; Fawcett 2010; Parag and Fawcett 2014; Groom and Venmans 2023 (read through the summary on the authors' institute page); Austin et al. 2020; McLaren et al. 2019; Regulation (EU) 2024/3012; Center for Transit-Oriented Development and CNT 2006; CNT, H+T Index FAQ; Kirschen 2016; Directive (EU) 2024/1275; Commission Delegated Regulation C(2025) 8723; Dodd, Donatello and Cordella 2020; Construction Act 751/2023; Decree 1027/2024; Heinonen et al. 2013; Ottelin, Heinonen and Junnila 2015; Metsäranta et al. 2024; Dey, Marín-Flores and Tenkanen 2026. [References](references.md).

{.next}
Next: [where a policy cuts emissions, who pays and which alternatives people have](goal.md).
