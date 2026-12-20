# Tehtävä 6: MCP ja skillsit

Agenttina oli Claude Code (Hermes). Playwright MCP määriteltiin projektiin sekä VS Codelle
(`kivi-paperi-sakset/.vscode/mcp.json`) että OpenCodelle (`kivi-paperi-sakset/opencode.json`).
Skills on tiedostoissa `.github/skills/ui-testaus/SKILL.md` ja `.opencode/skills/ui-testaus/SKILL.md`.

## Miten Playwright MCP -palvelimen käyttö sujui, ja löysikö agentti ongelmia?

Palvelin (`npx -y @playwright/mcp@latest --browser chromium`) käynnistyi ja tarjosi 25 työkalua, esim.
`browser_navigate`, `browser_snapshot` ja `browser_click`. Alussa oli kaksi ongelmaa:

- Selain ei auennut, koska Playwrightin selain puuttui. Korjaus: `npx @playwright/mcp install-browser chrome-for-testing`.
- Uudessa versiossa `browser_click` ottaa elementin viitteen parametrina `target` (ei `ref`), ja viitteet ovat muotoa `f1e10`.

Agentti pelasi selaimella yhden pelin jokaisessa pelimoodissa:

| Pelimoodi | Tulos | Päättyi? |
|---|---|---|
| Ihminen vs. ihminen (kivi vs. sakset) | 3 - 0 | kyllä, voittaja ensimmäinen |
| Ihminen vs. tekoäly (aina kivi) | 3 - 3 (8 kierrosta) | ei, koska kummallakaan ei ole kahden voiton johtoa, kuten pitääkin |
| Ihminen vs. parannettu tekoäly (aina kivi) | 0 - 3 | kyllä, voittaja toinen (tekoäly oppi pelaamaan paperia) |
| Virheellinen syöte (ei siirtoa) | 0 - 0 | virheilmoitus näkyi |

Käyttöliittymä toimi odotetusti. Ainoa löydös oli selaimen konsolin virhe (`/favicon.ico` 404),
jota Robot-testit eivät huomanneet. Se korjattiin lisäämällä `base.html`:ään inline-favicon. Uusi
ajo vahvisti, että konsolissa ei ole enää virheitä.

## Ottiko agentti skillsin käyttöön ilman erillistä pyyntöä?

Kuvaus kertoo sekä sen, mitä skills tekee, että milloin sitä käytetään: "Käytä aina kun käyttöliittymää
(app.py, templates/) on muutettu, kun pyydetään tarkistamaan toimiiko sovellus … tai ennen kuin muutos
ilmoitetaan valmiiksi". Lyhyt kuvaus, kuten "UI-testausohjeet", ei kerro agentille, milloin skills pitää ladata.
Kun kuvauksessa mainitaan muutettavat tiedostot ja tyypilliset pyynnöt, skills latautuu myös silloin, kun
käyttäjä pyytää vain "tarkista että sovellus toimii". Favicon-muutoksen jälkeen testi tehtiin skillsin ohjeiden
mukaan selaimella.

## Milloin käyttäisin skillsiä, prompt-tiedostoa ja ohjetiedostoa?

- **Ohjetiedosto (AGENTS.md):** asiat, joita tarvitaan joka pyynnössä, kuten projektin tyyppi (uv), komennot,
  portti ja säännöt (esim. pelilogiikkaa ei kirjoiteta uudelleen). Tiedosto on aina kontekstissa, joten sen on oltava lyhyt.
- **Prompt-tiedosto/komento:** toistuva työnkulku, jonka käyttäjä käynnistää itse, esim. `/katselmointi`.
- **Skills:** pidempi ohje, jota tarvitaan vain tietyissä tilanteissa (esim. käyttöliittymän testaus selaimella).
  Agentti lataa sen itse kuvauksen perusteella, joten se ei kuluta kontekstia silloin, kun sitä ei tarvita.
