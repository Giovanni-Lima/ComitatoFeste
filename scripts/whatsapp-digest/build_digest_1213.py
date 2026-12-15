#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Digest del 2026-12-13 — solo dati di curatela, logica comune in digest_lib.py.

Finestra 15:50-22:39 (primo messaggio del giorno nell'export). Festa di
Santa Lucia a Magliano de' Marsi (Emidio ospite, messa delle 18 con don
Enzo) e pubblicazione delle locandine di menù/tombolata; si decide di
aggiungere un iPhone come primo premio della tombolata. Nessuna
menzione di Giovanni Lima.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from digest_lib import build_digest

DATE = "2026-12-13"

CURATED = {}

MEDIA_OVERRIDES = {
    (DATE, "16:30", "Emidio Cerasani", "IMG-20261213-WA0009.jpg"):
        "Locandina della festa della Patrona Santa Lucia V. e M. a "
        "Magliano de' Marsi (13 dicembre): messe delle 8, 11 e 18 "
        "(quest'ultima presieduta da don Enzo Massotti), a seguire "
        "accensione dell'albero di Natale; il Comitato Classe 1977 "
        "sarà presente con uno stand e offrirà i fuochi pirotecnici.",
}

_skip_files = {
    "IMG-20261213-WA0007.jpg",  # foto di un costume da Grinch/Babbo Natale in un negozio, battute non seguite da decisioni
    "IMG-20261213-WA0008.jpg",  # selfie scherzoso ("prova menù di capodanno"), non un vero menù
    "IMG-20261213-WA0011.jpg",  # selfie personale a cena, non legato al suggerimento sul premio (riportato nel testo)
}


def _skip(time_, fname):
    return fname in _skip_files


TEXT_MERGES = [
    {
        "anchor_time": "16:29", "anchor_sender": "Emilio Caniglia",
        "type": "info",
        "text": (
            "Emilio ricorda che alle 18 c'è la messa celebrata da don "
            "Enzo a Magliano, ospite di Emidio per la festa di Santa "
            "Lucia; sempre alle 18 Chiara pubblicherà la locandina del "
            "menù di Capodanno, e alle 19 quella della Tombolata. "
            "Emidio conferma ed estende l'invito a chi vuole "
            "raggiungerlo a Magliano."
        ),
        "members": [
            ["16:29", "Emilio Caniglia"], ["16:31", "Emidio Cerasani"],
        ],
    },
    {
        "anchor_time": "19:26", "anchor_sender": "Luca Cicchelli",
        "type": "proposta",
        "text": (
            "Vincenzo Lacasasanta suggerisce di indicare come primo "
            "premio della Tombolata un iPhone; Luca è d'accordo e "
            "chiede se anche i membri della Classe 87 possano "
            "giocare, o se sia riservato ai soli tavoli prenotati. "
            "Chiara accetta di aggiungerlo e chiede le specifiche; "
            "Emilio risponde: iPhone 17e da 256GB, scherzando che "
            "quest'anno si alza l'asticella dei premi (niente più "
            "patate e carote) e propone un post a parte per gli altri "
            "premi della Tombolata."
        ),
        "members": [
            ["19:26", "Luca Cicchelli"], ["20:26", "Chiara Gargano"],
            ["20:27", "Chiara Gargano"], ["22:34", "Emilio Caniglia"],
            ["22:37", "Emilio Caniglia"], ["22:39", "Emilio Caniglia"],
        ],
    },
]

if __name__ == "__main__":
    build_digest(DATE, CURATED, MEDIA_OVERRIDES, extra_skip_media=_skip,
                 extra_skip_label="foto non significative/doppioni scartati",
                 text_merges=TEXT_MERGES)
