#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Digest del 2026-12-24 — solo dati di curatela, logica comune in digest_lib.py.

Giornata fino alle 17:55 (ultimo messaggio nell'export disponibile, vigilia di
Natale): seguito sulla sistemazione della sala della sera prima; compleanno di
Costance Rossi (auguri di gruppo); seguito sul buono del distributore di
Pescina (chiuso anche ieri); il giro di Daniele Cannelor con l'annuncio della
Tombolata e il regalo/carta non ancora consegnato ad Antonella Profeta; Cesare
Raglione che deve ancora consegnare un buono suo e di sua sorella. Nessun
importo in euro esplicito in giornata (niente da registrare in Cassa).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from digest_lib import build_digest

DATE = "2026-12-24"

CURATED = {
    ("08:33", "Valentina D'Arcadia"): ("info",
        "Oggi è il compleanno di Costance Rossi, il gruppo si scambia auguri "
        "in chat."),
    ("15:52", "Cesare Raglione"): ("info",
        "Cesare Raglione comunica che deve ancora consegnare il buono suo e "
        "quello di sua sorella."),
}

MEDIA_OVERRIDES = {}

TEXT_MERGES = [
    {
        "anchor_time": "08:20", "anchor_sender": "Serena Di Stefano",
        "type": "domanda",
        "text": (
            "Serena Di Stefano chiede a che ora hanno finito di sistemare "
            "la sala ieri sera; Ilenia Piccozzi risponde che hanno finito "
            "verso le 22:30."
        ),
        "members": [
            ["08:20", "Serena Di Stefano"], ["08:23", "Ilenia Piccozzi"],
        ],
    },
    {
        "anchor_time": "12:05", "anchor_sender": "Antonio Aceto",
        "type": "domanda",
        "text": (
            "Antonio Aceto chiede se qualcuno ha ritirato il buono al "
            "distributore di Pescina; Costance Rossi risponde che anche "
            "ieri lo ha trovato chiuso."
        ),
        "members": [
            ["12:05", "Antonio Aceto"], ["12:51", "Costance Rossi"],
        ],
    },
    {
        "anchor_time": "13:28", "anchor_sender": "Emilio Caniglia",
        "type": "domanda",
        "text": (
            "Emilio Caniglia chiede se è passato Daniele Cannelor con "
            "l'annuncio e se ha fatto gli auguri a Costance oltre ad "
            "annunciare la Tombolata; Luca Cicchelli conferma il passaggio "
            "davanti casa sua ma dice di aver sentito solo l'annuncio della "
            "Tombolata. Antonio Aceto riferisce che, secondo Salvatore, è "
            "passato Andrea, il marito di Antonella. Antonella Profeta "
            "precisa che a loro non è stata consegnata la carta/bustina "
            "regalo: lo aveva già segnalato il 17, quando Paolo le aveva "
            "detto di non averla disponibile e di ripassare sabato a "
            "mezzogiorno. Alessandra Simonetti e Antonella Profeta "
            "confermano di aver sentito l'annuncio passare anche da loro."
        ),
        "members": [
            ["13:28", "Emilio Caniglia"], ["13:29", "Luca Cicchelli"],
            ["13:31", "Emilio Caniglia"], ["13:35", "Luca Cicchelli"],
            ["13:50", "Antonio Aceto"], ["14:09", "Antonella Profeta"],
            ["14:10", "Antonella Profeta"], ["14:35", "Alessandra Simonetti"],
            ["14:40", "Antonella Profeta"],
        ],
    },
]

if __name__ == "__main__":
    build_digest(DATE, CURATED, MEDIA_OVERRIDES, text_merges=TEXT_MERGES)
