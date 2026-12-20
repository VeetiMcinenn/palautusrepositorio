# Reflektio: tekoälyn käyttö ohjelmistokehityksessä

Kurssin alussa käytin tekoälyä lähinnä kysymyksiin ja yksittäisten koodinpätkien kirjoittamiseen. Kurssin edetessä siirryin työskentelemään agentin kanssa: annoin sille koko tehtävän, tiedostorakenteen ja toivotun commit-historian ja tarkistin lopputuloksen jälkikäteen. Viikon 7 tehtävissä tämä näkyi selvimmin. Agentti hoiti kivi-paperi-sakset-harjoituksen, Git-harjoitukset ja commit-aikataulun, ja minun roolini siirtyi tekemisestä tarkistamiseen. Sama muutos näkyi myöhemmin omissa projekteissani, kuten tenttiin valmistautumisen materiaalipaketissa ja Second Brain -sovelluksessa, joissa käytin agenttia työn suurena osana.

## Missä tekoäly auttoi ja missä se haittasi

Tekoäly auttoi eniten toistuvissa ja mekaanisissa töissä: testipohjien kirjoittamisessa, rakenteen pystyttämisessä, komentosarjojen tekemisessä ja virheilmoitusten selittämisessä.
Käytin myös Hermes-harnessiin varustettua Claude-agenttia, jolla pyöräytin itselleni kertauskorttisovelluksen, sekä opiskelusuunnitelman omaan käyttööni. Tämä suoraviivaisti omaa tenttiin kertaamista. Haitta tuli siitä, että koodi näytti usein valmiilta ennen kuin sen oikeellisuus oli tarkistettu. Agentin ehdottamat ratkaisut menivät läpi testien, mutta reunatapaukset ja virheenkäsittely jäivät välillä huomaamatta. Lisäksi huomasin, että kun ratkaisu tulee valmiina, oman ymmärryksen rakentaminen jää helposti pois. Tästä syntyy riski, että en pysty arvioimaan tuotosta, jos joudun tekemään saman itse.

## Tärkeimmät käytänteet agentteja käytettäessä

Mielestäni tärkeimpiä ovat:

- **Selkeät vaatimukset.** Agentti tekee sen, mitä pyydetään, joten epämääräinen pyyntö tuottaa epämääräisen tuloksen.
- **Automaattiset testit ja CI.** Ne ovat ainoa halpa tapa tarkistaa agentin työ jälkikäteen.
- **Pienet commitit ja versionhallinta.** Pieni muutos on helppo katselmoida ja tarvittaessa perua.
- **Katselmointi.** Kukaan ei saa mergetä koodia, jota ei ole luettu.
- **Salaisuuksien varominen.** Avaimia tai tunnuksia ei pidä antaa mallille eikä tallentaa repositorioon.

Harness engineeringin ajatus sopii tähän: kun agentti tekee virheen, kannattaa korjata myös ympäristöä, esimerkiksi ohjetiedostoa tai testiä, jotta virhe ei toistu.

Hyväksiluin miniprojektin, joten en ole sopinut pelisäännöistä minkään tiimin kanssa.

Tekoäly ei poista tarvetta ohjelmistotuotannon osaamiselle, vaan korostaa sitä. Vaatimusten muotoilu, testaus, versionhallinta, katselmointi ja hyvä suunnittelu erottavat onnistuneen agenttien käytön epäonnistuneesta. Tutkimustulokset tekoälyn tuottavuusvaikutuksista ovat ristiriitaisia ja vanhenevat nopeasti, joten omat havainnot ja huolellinen tarkistaminen ovat luotettavampi mittari.