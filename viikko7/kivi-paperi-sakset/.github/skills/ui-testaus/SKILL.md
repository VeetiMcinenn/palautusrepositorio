---
name: ui-testaus
description: 'Testaa kivi-paperi-sakset-sovelluksen web-käyttöliittymän oikealla selaimella Playwright MCP:n avulla. Käytä aina kun käyttöliittymää (app.py, templates/) on muutettu, kun pyydetään tarkistamaan toimiiko sovellus tai käyttöliittymä, tai ennen kuin muutos ilmoitetaan valmiiksi.'
---

# Käyttöliittymän testaus selaimella

1. Käynnistä sovellus taustalle projektin juuressa: `uv run python src/app.py`.
   Sovellus toimii osoitteessa http://localhost:5001 (ei porttia 5000).
2. Testaa **selaimella Playwright MCP -palvelimen työkaluilla** (`browser_navigate`, `browser_click`,
   `browser_snapshot` ...). Älä testaa pelkästään curlilla tai lukemalla koodia.
3. Testaa jokainen pelimoodi etusivulta valiten:
   - **Ihminen vs. ihminen** (`#moodi-a`): molemmat siirrot valitaan, tarkista pistetilanne ja tasapelit.
   - **Ihminen vs. tekoäly** (`#moodi-b`): tarkista, että tietokoneen siirto näytetään ja pisteet päivittyvät.
   - **Ihminen vs. parannettu tekoäly** (`#moodi-c`): pelaa useampi kierros.
4. Testaa erityistilanteet:
   - pelin päättyminen: peli loppuu vasta, kun toisella on vähintään 3 voittoa **ja** 2 voiton johto
     (esim. 3-2 ei vielä lopeta, 4-2 lopettaa); voittaja näytetään eikä uusia siirtoja voi tehdä
   - virheellinen syöte: lomakkeen lähettäminen ilman siirtoa näyttää virheilmoituksen eikä muuta pisteitä
   - "Lopeta peli" palaa etusivulle
5. Sammuta sovellus lopuksi.

## Raportointi

Raportoi taulukkona jokainen testattu tilanne: pelimoodi, mitä tehtiin, odotettu tulos, todellinen tulos, OK/VIRHE.
Lopuksi yhteenveto ja mahdolliset löydetyt ongelmat (kuvakaappaus tai snapshot-ote mukaan).
