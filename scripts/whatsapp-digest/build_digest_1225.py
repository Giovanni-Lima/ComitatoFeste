#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Digest del 2026-12-25 — solo dati di curatela, logica comune in digest_lib.py.

Giorno di Natale: quasi tutta la giornata è un lungo scambio di auguri
(rumore, scartato) e due cartoline generiche di auguri (immagini scartate via
extra_skip_media). Due punti rilevanti: Ugo Trinchini annuncia l'arrivo di
10 kg di dolci natalizi offerti dalla dolciaria Cerasani, da distribuire per
la Tombolata/Befana (foto delle scatole allegata); Serena Di Stefano segnala
che Casa Idea le ha portato dei bicchieri da 35€ (da registrare in Cassa in
curatela separata). In chiusura di giornata si organizza l'orario di ritrovo
del giorno dopo (26/12) alla sede, senza un orario univoco confermato.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from digest_lib import build_digest

DATE = "2026-12-25"

SRC = "C:/temp/ComitatoFeste/Chat WhatsApp con Il branco dei pazzi 87"
EXPORT = "C:/temp/ComitatoFeste/Export"
PARSED_FULL = "C:/temp/whatsapp_parsed_full.json"

CURATED = {
    ("13:25", "Ugo Trinchini"): ("proposta",
        "Ugo Trinchini comunica che sono arrivati 10 kg di dolci natalizi "
        "offerti dalla dolciaria Cerasani (foto delle scatole allegata) e "
        "chiede se distribuirli per la Tombolata, lasciandone un po' per la "
        "Befana."),
    ("16:48", "Serena Di Stefano"): ("info",
        "Serena Di Stefano comunica che Casa Idea le ha portato dei "
        "bicchieri del valore di 35€."),
}

MEDIA_OVERRIDES = {
    (DATE, "13:24", "Ugo Trinchini", "IMG-20261225-WA0013.jpg"):
        "Due scatole di biscotti natalizi: omini di pan di zenzero "
        "decorati con glassa bianca, e biscottini a forma di alberello "
        "ricoperti di glassa e codette colorate.",
}

_SKIP_FILES = {
    "IMG-20261225-WA0008.jpg",  # cartolina generica "Buon Natale"
    "IMG-20261225-WA0011.jpg",  # cartolina generica "25 Dicembre Buon Natale"
}


def _skip(time_, fname):
    return fname in _SKIP_FILES


TEXT_MERGES = [
    {
        "anchor_time": "22:11", "anchor_sender": "Serena Di Stefano",
        "type": "proposta",
        "text": (
            "Serena Di Stefano chiede per che ora ci si vede domani (26/12); "
            "Costance Rossi propone le 14:45 (\"tre meno un quarto\"), "
            "confermando che l'appuntamento è alla sede; Ilenia Piccozzi "
            "dice che arriverà per le 17:00, Valentina D'Arcadia per le "
            "16:00 — l'orario esatto resta da confermare."
        ),
        "members": [
            ["22:11", "Serena Di Stefano"], ["22:28", "Costance Rossi"],
            ["22:35", "Serena Di Stefano"], ["22:50", "Ilenia Piccozzi"],
            ["23:19", "Valentina D'Arcadia"],
        ],
    },
]

if __name__ == "__main__":
    build_digest(DATE, CURATED, MEDIA_OVERRIDES, extra_skip_media=_skip,
                 extra_skip_label="cartoline generiche di auguri",
                 text_merges=TEXT_MERGES,
                 src=SRC, export=EXPORT, parsed_full_path=PARSED_FULL)
