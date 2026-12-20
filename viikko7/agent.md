# Tehtävä 5: web-käyttöliittymä agentin avulla

Agenttina oli Claude Code (Hermes-työpöytäsovellus), ei Copilot tai OpenCode. Projektiin tehtiin silti
sekä VS Coden prompt-tiedosto (`.github/prompts/katselmointi.prompt.md`) että OpenCoden komento
(`.opencode/commands/katselmointi.md`). Ohjetiedosto on `kivi-paperi-sakset/AGENTS.md`.

Vaiheet ja commitit:

1. `kivi-paperi-sakset-original` (tehtävien 3–4 jälkeinen tilanne) ja `AGENTS.md`
2. Flask-käyttöliittymä (`src/app.py`, `src/templates/`), joka käyttää pelioliota `pelitehdas.luo_peli`-funktion kautta
3. Robot Framework -testit (`src/tests/`, `run_robot_tests.sh`)
4. Peli päättyy viiteen voittoon
5. Oma muutos: kierroshistoria
6. Peli päättyy vasta, kun toisella on vähintään 3 voittoa ja 2 voiton johto. Testit päivitettiin.
7. Katselmointi ja yhden löydöksen korjaus

## Päätyikö agentti toimivaan ratkaisuun, ja miten varmistuin siitä?

Kyllä. Robot-testit (`bash run_robot_tests.sh`) menevät läpi (12/12), ja sovellus on testattu
selaimella (Playwright MCP, ks. mcp.md) kaikissa kolmessa pelimoodissa. Komentoriviversio (`uv run python src/index.py`) toimii edelleen.

## Kuinka paljon agenttia piti ohjata?

Vähän. Tärkein ohje oli `AGENTS.md`:n sääntö, ettei pelilogiikkaa saa toteuttaa uudelleen. Sen vuoksi
web-versio kutsuu samaa `Tuomari`- ja tekoälykoodia kuin komentoriviversio. Pelin päättymisehto lisättiin
yhteen paikkaan, `Tuomari.peli_paattynyt()`-metodiin. Portiksi valittiin 5001.

## Kuinka hyviä agentin tekemät testit olivat?

Testit kattavat kaikki pelimoodit, voittajan, tasapelit, virheellisen syötteen, kierroshistorian ja lopetusehdot.
Myös rajatapaukset ovat mukana: 3–2 ei vielä lopeta peliä, eikä 4–2-johto riitä toiselle pelaajalle ennen 3–5:tä.
Yksikkötestejä esim. `Tuomari`-luokalle ei ole, vaan kaikki testaus tapahtuu selaimen kautta.

## Onko koodi ymmärrettävää, ja miten agentti muutti aiempaa koodia?

Koodi on lyhyttä ja luettavaa. Agentti siirsi `Tuomari`-olion pelin attribuutiksi ja lisäsi
`KiviPaperiSakset`-luokkaan metodin `pelaa_kierros`, jotta web-versio voi pelata kierroksen kerrallaan.
Lisäksi `kaksinpeli`-ominaisuus kertoo, kysytäänkö toisen pelaajan siirto lomakkeella.

## Oliko tehtävän muutos helppo tehdä?

Oli. Koska päättymisehto on vain `Tuomari`-luokassa, 3 voittoa + 2 voiton johto -sääntö oli muutaman rivin muutos.
Sen jälkeen piti päivittää vain testit.

## Noudattiko agentti prompt-tiedoston ohjeita?

Prompt-tiedosto vaatii, että agentti listaa kaikki tiedostot, käy jokaisen läpi, ei muuta tiedostoja ja
raportoi kolme näkökulmaa omissa osioissaan (tiedosto, rivit ja korjausehdotus). Katselmointi tehtiin näiden ohjeiden mukaan: ensin listattiin
kaikki 14 lähdekoodi- ja testitiedostoa, ja jokainen luettiin kokonaan. Prompt-tiedostoa ei tarvinnut muuttaa.
Agentin oma ajo kannattaa silti tarkistaa: käykö se oikeasti kaikki tiedostot läpi eikä vain `git diff`iä?

## Mitä katselmointi löysi?

- **Suunnittelu:** `KiviPaperiSakset` sisältää sekä konsolipelin (`input`/`print`) että web-kierroksen
  (`pelaa_kierros`). Ehdotus: erottaa I/O omaksi luokakseen. Aiheellinen, mutta ei kriittinen.
- **Testit:** `Tuomari`-luokalle ei ole yksikkötestejä, ja parannettua tekoälyä testataan vain yhdellä kierroksella. Aiheellinen.
- **Tietoturva:** `debug=True` ei ole käytössä, eikä kovakoodattuja salaisuuksia ole (`SECRET_KEY` luetaan
  ympäristömuuttujasta tai arvotaan). Syötteet validoidaan (`tyyppi` ja siirrot). Löydös: `app.py`:n `pelit`-sanakirja
  kasvaa jokaisesta uudesta pelistä rajatta, mikä mahdollistaa muistin täyttämisen (DoS). **Korjattu:** pelien määrä
  on nyt rajattu (`MAKSIMI_PELIT`), ja vanhin peli poistetaan.

## Mitä opin?

Agentti toimii parhaiten, kun projektin rakenne on valmiiksi hyvä. Template method ja tehdasfunktio tekivät
web-käyttöliittymän lisäämisestä helppoa. Selkeä `AGENTS.md` ja tarkka katselmointiprompti estävät agenttia
ottamasta oikoteitä.
