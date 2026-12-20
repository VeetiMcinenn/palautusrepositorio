---
description: Katselmoi koko projektin koodin
agent: plan
---

Katselmoi tämän projektin (kivi-paperi-sakset) koodi ja testit ja raportoi löydökset.

## Työskentelytapa

1. Katselmointi kohdistuu **koko projektiin**. Älä rajaa sitä `git diff`iin tai viimeisimpiin muutoksiin.
2. Muodosta ensin luettelo projektin **kaikista** lähdekoodi- ja testitiedostoista
   (`src/**/*.py`, `src/templates/*.html`, `src/tests/*.robot`, `pyproject.toml`, `run_robot_tests.sh`)
   ja käy **jokainen** tiedosto läpi kokonaan.
3. Tee katselmointi itse. **Älä delegoi** sitä aliagentille.
4. **Älä muuta mitään tiedostoja** katselmoinnin aikana. Pelkkä lukeminen ja raportointi.

## Tarkasteltavat näkökulmat

1. **Suunnitteluperiaatteet (kurssimateriaalin osa 4):** toisteisuus (DRY), turhat ja konkreettiset riippuvuudet,
   single responsibility, koheesio, rajapintaan ohjelmointi, template method -mallin ja tehdasfunktion käyttö.
2. **Testien kattavuus ja laatu:** mitkä pelimoodit, voitto-/lopetusehdot ja virhetilanteet on testattu ja mitkä puuttuvat,
   ovatko testit luettavia ja toisistaan riippumattomia.
3. **Tietoturva:** käynnistetäänkö Flask `debug=True`-asetuksella, onko koodissa kovakoodattuja salaisuuksia,
   validoidaanko käyttäjän syöte (lomakkeet, URL-parametrit), muistin kasvu / palvelunesto.

## Raportin muoto

- Jokainen näkökulma omassa osiossaan (`## Suunnitteluperiaatteet`, `## Testit`, `## Tietoturva`).
- Jos jostain näkökulmasta ei löydy huomautettavaa, kerro se **perusteluineen**.
- Jokaisesta löydöksestä: **tiedosto ja rivit**, kuvaus ongelmasta ja **korjausehdotus**.
- Raportin lopussa osio `## Läpikäydyt tiedostot`, jossa luetellaan kaikki läpikäydyt tiedostot.
