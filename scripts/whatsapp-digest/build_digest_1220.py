#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Digest del 2026-12-20 — solo dati di curatela, logica comune in digest_lib.py.

Giornata completa, 00:30-20:49. Giovanni Lima offre di prendere le 3 calze
avanzate tornando a San Benedetto, Serena gliele mette da parte; compleanno
di Antonella Profeta (auguri di gruppo); vocale di Dante Caniglia su calze
ritirate da Ugo; thread serale su calze fatte (121), caramelle da comprare
all'Eurospin e organizzazione di chi va/confeziona, più un sotto-thread
sulla disponibilità dell'ultima calza di Ugo.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from digest_lib import build_digest

DATE = "2026-12-20"

CURATED = {
    ("11:32", "Alessandra Toracchio"): ("info",
        "Oggi è il compleanno di Antonella Profeta, il gruppo si scambia "
        "auguri in chat."),
}

MEDIA_OVERRIDES = {}

AUDIO_CURATED = {
    ("2026-12-20", "12:50", "Dante Caniglia", "PTT-20261220-WA0002.opus"): ("info",
        "Dante Caniglia riferisce di aver ritirato le calze da Ugo, ma di "
        "essergliene servite altre 3-4 in più di quelle previste; chiede "
        "se chi ha un blocchetto può passargliene un'altra per "
        "ottimizzare."),
}

TEXT_MERGES = [
    {
        "anchor_time": "00:30", "anchor_sender": "Giovanni Lima",
        "type": "info",
        "text": (
            "Giovanni Lima si offre di prendere le 3 calze avanzate non "
            "appena torna a San Benedetto; Serena Di Stefano risponde che "
            "gli mette da parte le prevendite."
        ),
        "members": [
            ["00:30", "Giovanni Lima"], ["07:11", "Serena Di Stefano"],
        ],
    },
    {
        "anchor_time": "17:48", "anchor_sender": "Ilenia Piccozzi",
        "type": "info",
        "text": (
            "Ilenia Piccozzi invita chi è libero a raggiungerla per fare "
            "le calze; più tardi riferisce che ne hanno fatte 121 e, non "
            "potendo andare lei stessa domani mattina, chiede chi può "
            "passare a prendere le caramelle all'Eurospin (sono finite), "
            "segnalando che in sede è rimasto qualche soldino dalla "
            "volta scorsa per comprarle. Serena Di Stefano si offre per "
            "il pomeriggio; Antonio Sabatini si offre per domani mattina, "
            "proponendo di organizzarsi anche per confezionare se "
            "qualcuno è disponibile; Antonio Aceto non può andare domani "
            "mattina ma si offre per dopo cena; Costance Rossi non può."
        ),
        "members": [
            ["17:48", "Ilenia Piccozzi"], ["19:31", "Ilenia Piccozzi"],
            ["19:32", "Ilenia Piccozzi"], ["19:42", "Serena Di Stefano"],
            ["19:42", "Antonio Sabatini"], ["19:48", "Antonio Aceto"],
            ["19:49", "Costance Rossi"],
        ],
    },
    {
        "anchor_time": "19:58", "anchor_sender": "Dante Caniglia",
        "type": "domanda",
        "text": (
            "Dante Caniglia segnala che Ugo Trinchini non aveva "
            "disponibile l'ultima calza e chiede se qualcuno può "
            "dargliela; Serena Di Stefano ricorda di avere le prevendite "
            "al bar; Ugo Trinchini conferma che sarà in giro anche lui "
            "un'oretta dopo cena."
        ),
        "members": [
            ["19:58", "Dante Caniglia"], ["20:11", "Serena Di Stefano"],
            ["20:49", "Ugo Trinchini"],
        ],
    },
]

if __name__ == "__main__":
    build_digest(DATE, CURATED, MEDIA_OVERRIDES, audio_curated=AUDIO_CURATED,
                 text_merges=TEXT_MERGES)
