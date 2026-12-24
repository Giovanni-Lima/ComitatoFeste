#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Digest del 2026-12-23 — solo dati di curatela, logica comune in digest_lib.py.

Giornata completa, 04:40-21:17. Panche da portare per "Zio Gianfranco"; invito
di Don Enzo con gli orari delle celebrazioni liturgiche natalizie; organizzazione
del buffet della tombola (dolce/salato) e donazione Conad di panettoni/pandori;
domanda sulle locandine; vocale di Dante Caniglia che sprona a sponsorizzare di
più la Tombolata; calze pronte; appuntamento serale in sede per andare a
sistemare la sala a San Cipriano, con relativa logistica (sedie, scatoloni,
tavolino, cassa, spago per il tabellone).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from digest_lib import build_digest

DATE = "2026-12-23"

CURATED = {
    ("08:35", "Emilio Caniglia"): ("info",
        "Emilio Caniglia condivide un invito di Don Enzo con gli orari delle "
        "celebrazioni liturgiche natalizie di Natale e inizio anno."),
    ("11:33", "Antonio Aceto"): ("domanda",
        "Antonio Aceto chiede se le locandine della Tombolata sono state "
        "appese nei locali."),
    ("12:58", "Costance Rossi"): ("info",
        "Costance Rossi segnala che il distributore a Pescina è chiuso e "
        "chiede, a chi ci passa, di ritirare comunque il buono."),
    ("13:36", "Ugo Trinchini"): ("info",
        "Ugo Trinchini comunica che in giornata ricevono un'offerta di dolci "
        "dalla dolciaria."),
    ("14:25", "Emilio Caniglia"): ("info",
        "Emilio Caniglia ricorda che, come da accordi della sera precedente, "
        "ci si vede in sede tra le 20:30 e le 20:45 per poi andare a San "
        "Cipriano a sistemare la sala."),
    ("20:35", "Serena Di Stefano"): ("domanda",
        "Serena Di Stefano chiede di essere avvisata quando gli altri sono "
        "arrivati in sede."),
    ("20:45", "Costantino Mariani"): ("info",
        "Costantino Mariani comunica che sta aspettando il cambio turno e "
        "che li raggiunge appena può."),
}

MEDIA_OVERRIDES = {
    ("2026-12-23", "08:35", "Emilio Caniglia", "IMG-20261223-WA0001.jpg"):
        "Locandina della Parrocchia San Benedetto Abate con gli orari delle "
        "celebrazioni liturgiche natalizie: Messa vespertina e Messa della "
        "Notte il 24 dicembre, Messa dell'Aurora e Messa del Giorno il 25, "
        "Festa della Sacra Famiglia il 27, Te Deum di ringraziamento il 31, "
        "Solennità di Maria Madre di Dio l'1 gennaio, Messe il 3 gennaio ed "
        "Epifania il 6 gennaio.",
    ("2026-12-23", "12:05", "Costance Rossi", "IMG-20261223-WA0005.jpg"):
        "Panettoni e pandori Bauli e una busta Conad nel bagagliaio di "
        "un'auto: la donazione di 5 panettoni, 5 pandori, caramelle per "
        "bambini, kinder, 2 crostate e palloncini offerta dal Conad.",
}

AUDIO_CURATED = {
    ("2026-12-23", "11:52", "Dante Caniglia", "PTT-20261223-WA0004.opus"): ("proposta",
        "Dante Caniglia ritiene che la Tombolata sia sottovalutata e che "
        "vada sponsorizzata di più per vendere più cartelle, sottolineando "
        "che i premi messi in palio sono eccezionali e mai visti prima."),
    ("2026-12-23", "20:26", "Alessandra Toracchio", "PTT-20261223-WA0008.opus"): ("info",
        "Alessandra Toracchio segnala che in sede restano da prendere gli "
        "scatoloni per l'immondizia e il tavolino quadrato prestato da Ugo "
        "Trinchini; propone di portarlo per farci stare anche Alessandro "
        "(che resterà alla cassa) insieme alla cassa stessa, vuota, oppure "
        "di portare direttamente la cassa il 26, chiedendo pareri."),
    ("2026-12-23", "21:17", "Alessandra Toracchio", "PTT-20261223-WA0009.opus"): ("domanda",
        "Alessandra Toracchio chiede con urgenza lo spago per appendere il "
        "tabellone del tombolone."),
}

TEXT_MERGES = [
    {
        "anchor_time": "04:40", "anchor_sender": "Antonio Aceto",
        "type": "domanda",
        "text": (
            "Antonio Aceto chiede quando \"Zio Gianfranco\" porterà le "
            "panche; Alessandra Simonetti risponde che gli ha detto di "
            "portarle in serata e che comunque lo richiama come "
            "promemoria."
        ),
        "members": [
            ["04:40", "Antonio Aceto"], ["07:56", "Alessandra Simonetti"],
        ],
    },
    {
        "anchor_time": "11:29", "anchor_sender": "Barbara Rizio",
        "type": "domanda",
        "text": (
            "Barbara Rizio chiede se per il buffet della tombola serva "
            "portare dolce o salato; Antonio Aceto risponde entrambi. "
            "Costance Rossi comunica che il Conad ha donato 5 panettoni, 5 "
            "pandori, caramelle per bambini, kinder, 2 crostate e "
            "palloncini; Serena Di Stefano aggiunge che loro portano solo "
            "panettoni e pandori, non salato. Barbara propone comunque di "
            "fare 2 torte salate e i rustici; Emilio Caniglia la rassicura "
            "di non preoccuparsi."
        ),
        "members": [
            ["11:29", "Barbara Rizio"], ["11:31", "Antonio Aceto"],
            ["12:16", "Costance Rossi"], ["12:16", "Elvis Ippoliti"],
            ["12:18", "Alessandra Toracchio"], ["12:19", "Serena Di Stefano"],
            ["12:14", "Barbara Rizio"], ["12:26", "Emilio Caniglia"],
        ],
    },
    {
        "anchor_time": "18:28", "anchor_sender": "Costantino Mariani",
        "type": "domanda",
        "text": (
            "Costantino Mariani chiede se ci sono una quarantina di calze "
            "pronte; Ilenia Piccozzi conferma."
        ),
        "members": [
            ["18:28", "Costantino Mariani"], ["18:29", "Ilenia Piccozzi"],
        ],
    },
    {
        "anchor_time": "19:21", "anchor_sender": "Costance Rossi",
        "type": "info",
        "text": (
            "Costance Rossi riporta che da Annamaria si può scendere già "
            "dalle 8:15, che vanno tirate fuori alcune sedie di cui non si "
            "conosce il proprietario e che serve dare una scopata, "
            "rimandando lo straccio a dopo la tombolata; comunica inoltre "
            "che dalle 20:15 inizia a scaricare le cose dalla macchina, "
            "dando appuntamento giù. Valentina D'Arcadia conferma che verrà "
            "anche lei; Cesare Raglione non è sicuro di riuscire a "
            "esserci."
        ),
        "members": [
            ["19:21", "Costance Rossi"], ["19:22", "Costance Rossi"],
            ["19:35", "Valentina D'Arcadia"], ["20:19", "Cesare Raglione"],
        ],
    },
]

if __name__ == "__main__":
    build_digest(DATE, CURATED, MEDIA_OVERRIDES, audio_curated=AUDIO_CURATED,
                 text_merges=TEXT_MERGES)
