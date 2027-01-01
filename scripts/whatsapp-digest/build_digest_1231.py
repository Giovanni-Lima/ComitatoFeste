#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Digest del 2026-12-31 — solo dati di curatela, logica comune in digest_lib.py.

Giorno del Cenone di Capodanno: ultimo prospetto, piantina dei tavoli e
indicazioni per accogliere gli ospiti. Vocali, battute e brindisi scartati.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from digest_lib import build_digest

DATE = "2026-12-31"

SRC = "C:/temp/ComitatoFeste/Chat WhatsApp con Il branco dei pazzi 87"
EXPORT = "C:/temp/ComitatoFeste/Export"
PARSED_FULL = "C:/temp/whatsapp_parsed_full.json"

CURATED = {
    ("16:22", "Emilio Caniglia"): ("info",
        "Emilio Caniglia dà appuntamento per le 19:30-20:00 al Ragno a chi "
        "partecipa al Cenone: Gianvito ha chiesto di accogliere le persone, "
        "mettendosi all'ingresso e indirizzandole ai tavoli con la piantina."),
}

MEDIA_OVERRIDES = {
    (DATE, "14:43", "Emilio Caniglia",
     "report comitato.xlsx - CAPODANNO 31.12.pdf"):
        "Emilio Caniglia condivide il prospetto del Cenone di Capodanno "
        "aggiornato al 31/12: 196 adulti, 41 bambini sotto, 17 bambini sopra, "
        "4 seggioloni (un tavolo annullato); acconti 5460€ e saldi 14230€, "
        "per un totale di 19690€ versati al Ragno (ultimo versamento 1750€ il "
        "31/12). Indicati a parte 635€ di quote pagate a Gianvito.",
    (DATE, "16:18", "Emilio Caniglia", "piantina tavoli.jpg"):
        "Piantina della sala del Cenone di Capodanno: tavoli numerati fino al "
        "21 ai lati e al centro, un tavolo lungo in fondo e l'ingresso.",
}

TEXT_MERGES = [
    {
        "anchor_time": "10:18", "anchor_sender": "Antonio Aceto",
        "type": "info",
        "text": (
            "Antonio Aceto ha i soldi di Innocenza e chiede a chi portarli; "
            "Emanuele Sciarra risponde di sentirsi con Emilio."
        ),
        "members": [
            ["10:18", "Antonio Aceto"], ["10:22", "Emanuele Sciarra"],
        ],
    },
]

AUDIO_CURATED = {
    (DATE, t, sender, "PTT-20261231-WA%s.opus" % n): ("rumore", "")
    for t, sender, n in (
        ("16:19", "Costantino Mariani", "0016"),
        ("16:20", "Elvis Ippoliti", "0017"),
        ("16:23", "Elvis Ippoliti", "0018"),
        ("16:24", "Costantino Mariani", "0019"),
        ("16:24", "Costantino Mariani", "0020"),
        ("16:42", "Costantino Mariani", "0021"),
    )
}


def _skip(time_, fname):
    return fname == "IMG-20261231-WA0029.jpg"  # brindisi di auguri


if __name__ == "__main__":
    build_digest(DATE, CURATED, MEDIA_OVERRIDES, extra_skip_media=_skip,
                 extra_skip_label="foto di soli auguri",
                 text_merges=TEXT_MERGES, audio_curated=AUDIO_CURATED,
                 src=SRC, export=EXPORT, parsed_full_path=PARSED_FULL)
