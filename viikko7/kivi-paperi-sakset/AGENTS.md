# AGENTS.md

Kivi-paperi-sakset-peli, jolla on komentorivi- ja web-käyttöliittymä.

## Projekti

- Kyseessä on **uv-projekti**: riippuvuudet lisätään `uv add` (tai `uv add --dev`), ohjelmat ajetaan `uv run ...`. Älä käytä pip:iä.
- Lähdekoodi on hakemistossa `src/`, Robot Framework -testit hakemistossa `src/tests/`.
- Komentoriviversio: `uv run python src/index.py`
- Web-versio: `uv run python src/app.py` → http://localhost:5001
- Testit: käynnistä web-sovellus ja aja `uv run robot src/tests` (ks. `run_robot_tests.sh`)

## Säännöt

- Hyödynnä olemassa olevaa koodia mahdollisimman paljon. **Pelilogiikkaa ei saa toteuttaa uudelleen**:
  voittajan ratkaisee `Tuomari`, tietokoneen siirrot `Tekoaly`/`TekoalyParannettu`,
  ja pelioliot luodaan tehdasfunktiolla `pelitehdas.luo_peli`.
- Sovellus ei saa käyttää porttia 5000 (varattu Macissa). Käytä porttia 5001.
- Älä käynnistä Flaskia `debug=True`-asetuksella äläkä kovakoodaa salaisuuksia.
