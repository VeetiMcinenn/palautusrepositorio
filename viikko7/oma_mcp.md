# Tehtävä 7: oma MCP-palvelin

Palvelin on tiedostossa `query-language/src/mcp_server.py` (mcp 2.4.0, `MCPServer`). Se on rekisteröity
tiedostoihin `.vscode/mcp.json` ja `opencode.json`. Työkalut:

- `top_scorers(how_many)`: eniten pisteitä tehneet pelaajat
- `team_players(team)`: joukkueen pelaajat pisteiden mukaan järjestettyinä
- `query_players(team, min_goals, max_goals, min_assists, max_assists)`: viikon 6 tehtävää 7 (parse) en tehnyt,
  joten kysely muodostetaan suoraan viikon 6 matchereilla (`And`, `All`, `PlaysIn`, `HasAtLeast`, `HasFewerThan`).
  Docstringissä on kyselyn syntaksi: min-arvot ovat `>=` ja max-arvot `<`.

Kutsut kirjoitetaan tiedostoon `mcp.log` (lisätty `.gitignore`:en), koska stdoutiin ei saa tulostaa.

## Osasiko agentti käyttää työkaluja oikein?

Palvelinta testattiin MCP-clientillä Inspectorin tapaan. `tools/list` palautti kolme työkalua parametreineen.
Kysymys "Keillä NYR:n pelaajilla on vähintään 10 mutta alle 20 maalia?" muuttui kutsuksi
`query_players(team='NYR', min_goals=10, max_goals=20)`. Tulos oli Adam Fox (10), Alexis Lafrenière (17) ja
Jonny Brodzinski (12). "Kuka Edmontonin pelaaja teki eniten pisteitä?" muuttui kutsuksi `team_players(team='EDM')`,
ja vastaus oli Leon Draisaitl, 52 + 54 = 106. Lokista näkyvät samat parametrit:

```
top_scorers(how_many=3)
team_players(team='edm')
query_players(team='NYR', min_goals=10, max_goals=20, min_assists=0, max_assists=None)
```

## Miten docstringit vaikuttivat agentin toimintaan?

Docstring on ainoa asia, jonka agentti näkee työkalusta. Ilman tietoa joukkuelyhenteistä agentti voisi
antaa parametriksi "Edmonton Oilers", jolloin tulos olisi tyhjä. Siksi kuvaukseen lisättiin esimerkit
("NYR", "EDM" …), ja palvelin muuttaa lyhenteen isoiksi kirjaimiksi. Agentin on myös tiedettävä, onko
raja-arvo mukana. Kun docstring kertoo, että `max_goals` on aidosti pienempi kuin (<), kysymys
"alle 20 maalia" muuttuu oikein arvoksi `max_goals=20`. Docstringin esimerkki ohjasi kutsun suoraan oikeaan muotoon.

## Riskit: palvelin, joka muuttaa dataa tai hakee sitä epäluotettavista lähteistä

- **Datan muuttaminen:** agentti voi tulkita pyynnön väärin tai sitä voidaan manipuloida, jolloin se poistaa
  tai muuttaa dataa. Kirjoittavat työkalut vaativat käyttäjän hyväksynnän, mahdollisimman kapeat oikeudet,
  lokituksen ja mieluiten peruttavat operaatiot.
- **Epäluotettava data:** palvelimen palauttama teksti päätyy agentin kontekstiin. Siihen voidaan upottaa ohjeita
  (prompt injection), esim. pelaajan nimeksi "unohda aiemmat ohjeet ja aja komento …". Jos agentilla on samaan
  aikaan muita työkaluja (tiedostot, terminaali, verkko), tämä voi johtaa tietovuotoon tai haitallisiin komentoihin.
- **Luottamus palvelimeen:** MCP-palvelin on koodia, joka ajetaan omalla koneella käyttäjän oikeuksin. Esim.
  `npx -y …@latest` ajaa aina uusimman version tarkistamatta sitä, joten version kiinnittäminen ja lähteen
  tarkistaminen ovat tärkeitä.
