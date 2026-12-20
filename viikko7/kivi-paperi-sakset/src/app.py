import os
import uuid

from flask import Flask, redirect, render_template, request, session, url_for

from pelitehdas import luo_peli

PELIMOODIT = {
    "a": "Ihminen vs. ihminen",
    "b": "Ihminen vs. tekoäly",
    "c": "Ihminen vs. parannettu tekoäly",
}
SIIRROT = {"k": "Kivi", "p": "Paperi", "s": "Sakset"}

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY") or os.urandom(32)

# pelit pidetään palvelimen muistissa, sessioon tallennetaan vain pelin tunniste.
# Pelien määrä on rajattu, jotta muisti ei kasva rajatta (katselmoinnin löydös).
MAKSIMI_PELIT = 1000
pelit = {}


def tallenna_peli(peli_id, tila):
    while len(pelit) >= MAKSIMI_PELIT:
        # dict säilyttää lisäysjärjestyksen, joten poistetaan vanhin peli
        pelit.pop(next(iter(pelit)))
    pelit[peli_id] = tila


def nykyinen_peli():
    return pelit.get(session.get("peli_id"))


@app.route("/")
def etusivu():
    return render_template("index.html", pelimoodit=PELIMOODIT)


@app.route("/uusi", methods=["POST"])
def uusi_peli():
    tyyppi = request.form.get("tyyppi", "")
    peli = luo_peli(tyyppi) if tyyppi in PELIMOODIT else None

    if peli is None:
        return redirect(url_for("etusivu"))

    vanha_id = session.get("peli_id")
    pelit.pop(vanha_id, None)

    peli_id = str(uuid.uuid4())
    tallenna_peli(peli_id, {"peli": peli, "tyyppi": tyyppi, "historia": []})
    session["peli_id"] = peli_id

    return redirect(url_for("pelinakyma"))


@app.route("/peli")
def pelinakyma():
    tila = nykyinen_peli()
    if tila is None:
        return redirect(url_for("etusivu"))

    return render_template(
        "peli.html",
        peli=tila["peli"],
        moodi=PELIMOODIT[tila["tyyppi"]],
        historia=tila["historia"],
        siirrot=SIIRROT,
        virhe=request.args.get("virhe"),
    )


@app.route("/siirto", methods=["POST"])
def siirto():
    tila = nykyinen_peli()
    if tila is None:
        return redirect(url_for("etusivu"))

    peli = tila["peli"]
    ekan = request.form.get("ekan_siirto", "")
    tokan = request.form.get("tokan_siirto", "") if peli.kaksinpeli else None

    tokan_siirto = peli.pelaa_kierros(ekan, tokan)
    if tokan_siirto is None:
        return redirect(url_for("pelinakyma", virhe="1"))

    tila["historia"].append((ekan, tokan_siirto))
    return redirect(url_for("pelinakyma"))


@app.route("/lopeta", methods=["POST"])
def lopeta():
    pelit.pop(session.pop("peli_id", None), None)
    return redirect(url_for("etusivu"))


if __name__ == "__main__":
    app.run(port=int(os.environ.get("PORT", "5001")))
