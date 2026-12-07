# cold start

{.quick}
**Why can a car burn more fuel in its first kilometres?** A cold start is the start of a combustion engine that is below its operating temperature. While the engine warms up, it can use more fuel. The 2011 version of VTT's [LIISA](liisa.md){.explain} model treated the start and the drive until the coolant reached +60 °C as **cold use**, and it assumed that this took 1–3 km ([Mäkelä and Auvinen 2012, printed p. 22](https://publications.vtt.fi/julkaisut/muut/2012/VTT-R-03246-12.pdf#page=23)).

**Pre-heating** means warming the engine before the start, for example with an electric block heater, which uses mains electricity. LIISA 2011 therefore gave different values to three kinds of start.

```{raw} html
<figure class="fig-wrap">
<svg class="fig" viewBox="0 0 360 212" role="img" aria-labelledby="fcold-t fcold-d" xmlns="http://www.w3.org/2000/svg"><title id="fcold-t">Extra fuel per start of a petrol car in LIISA 2011, by kind of start</title><desc id="fcold-d">Three bars. A winter start without pre-heating at minus 10 degrees adds 0.14 litres of petrol and 92 grams of carbon monoxide. A pre-heated winter start at 0 degrees adds 0.09 litres and 54 grams. A summer start at plus 20 degrees adds 0.07 litres and 9 grams.</desc><rect x="4" y="4" width="352" height="204" rx="10" class="p-neutral"/><text x="14" y="25" font-size="13.5" text-anchor="start" font-weight="700">Added by one start, petrol car (LIISA 2011)</text><text x="14" y="52" font-size="12.5" text-anchor="start">Winter start, no pre-heating, −10 °C</text><rect x="14" y="58" width="200" height="20" class="seg1"/><text x="222" y="73" font-size="12.5" text-anchor="start" font-weight="700">0.14 L</text><text x="274" y="73" font-size="11.5" text-anchor="start" class="t-mute">CO 92 g</text><text x="14" y="102" font-size="12.5" text-anchor="start">Winter start, pre-heated, 0 °C</text><rect x="14" y="108" width="128.6" height="20" class="seg1"/><text x="150.6" y="123" font-size="12.5" text-anchor="start" font-weight="700">0.09 L</text><text x="202.6" y="123" font-size="11.5" text-anchor="start" class="t-mute">CO 54 g</text><text x="14" y="152" font-size="12.5" text-anchor="start">Summer start, +20 °C</text><rect x="14" y="158" width="100" height="20" class="seg1"/><text x="122" y="173" font-size="12.5" text-anchor="start" font-weight="700">0.07 L</text><text x="174" y="173" font-size="11.5" text-anchor="start" class="t-mute">CO 9 g</text><text x="14" y="198" font-size="11.5" text-anchor="start" class="t-mute">L = litres of petrol · CO = carbon monoxide</text></svg>
<figcaption>The values that LIISA 2011 assigned to one start of a petrol passenger car (<a href="https://publications.vtt.fi/julkaisut/muut/2012/VTT-R-03246-12.pdf#page=62">Mäkelä and Auvinen 2012, Appendix E, printed p. 61</a>). In this table the fuel doubles from a summer start to a winter start without pre-heating, whereas the carbon monoxide increases about tenfold. The values date from the 2011 model, so the figure shows the method and not the emissions of today's cars.</figcaption>
</figure>
```

A start at normal summer temperature is also a cold start for the engine, although its extra emissions are considerably smaller than in frost ([printed p. 40](https://publications.vtt.fi/julkaisut/muut/2012/VTT-R-03246-12.pdf#page=41)).

During warm-up the exhaust is also cleaned less effectively. A catalytic converter is the device that removes pollutants from the exhaust. In the LIISA report, the converter took 0.5–3 minutes of driving to work effectively, depending on its technology and the driving conditions. Until then, a car with a converter emitted almost as much as a car without one (printed p. 40).

**How the models count it:** LIISA 2011 multiplied the number of starts at each temperature by the extra emission per start ([printed p. 40](https://publications.vtt.fi/julkaisut/muut/2012/VTT-R-03246-12.pdf#page=41)). For the emissions during warm-up, which it calls cold operation, [COPERT](copert.md){.explain} can use monthly averages of the daily minimum and maximum air temperatures, together with the average trip length ([JRC model description](https://web.jrc.ec.europa.eu/policy-model-inventory/explore/models/model-copert/)).

The page [Do road transport emissions differ between winter and summer?](../seasons.md) shows how the extra fuel per start changes the CO₂ of a short petrol-car trip.

{.fine}
Read more: [Laurikko 2001, VTT's tests of 61 petrol and 25 diesel cars at −7 °C (in Finnish, English abstract)](https://publications.vtt.fi/julkaisut/muut/2001/M2T9907-2.pdf#page=4) · [Wikipedia: Cold start (automotive)](https://en.wikipedia.org/wiki/Cold_start_(automotive))
