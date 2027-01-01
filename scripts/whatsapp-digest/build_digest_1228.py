#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Digest del 2026-12-28 — solo dati di curatela, logica comune in digest_lib.py.

Richieste di calze della Befana e convocazione della riunione del 29/12. I due
vocali (prevendita messa da parte per la madre di Dante) sono accorpati.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from digest_lib import build_digest

DATE = "2026-12-28"

SRC = "C:/temp/ComitatoFeste/Chat WhatsApp con Il branco dei pazzi 87"
EXPORT = "C:/temp/ComitatoFeste/Export"
PARSED_FULL = "C:/temp/whatsapp_parsed_full.json"

CURATED = {
    ("09:09", "Emilio Caniglia"): ("info",
        "Emilio Caniglia risponde a Serena Di Stefano che va benissimo: il "
        "problema dei bambini è solo per il Ragno, per ragioni che non gli "
        "sono comprensibili."),
    ("13:18", "Costantino Mariani"): ("info",
        "Costantino Mariani comunica che gli servono in totale 4 calze (le 2 "
        "già chieste più altre 2)."),
    ("16:10", "Emilio Caniglia"): ("decisione",
        "Riunione domani (29/12) alle 21 in sede per fare il punto su "
        "Capodanno e sulle calze della Befana e organizzare l'evento del 6 "
        "gennaio. Chi ha i blocchetti può riconsegnare le matrici; la "
        "rimanenza dovrebbe essere di 5 o 7 calze."),
}

TEXT_MERGES = [
    {
        "anchor_time": "11:21", "anchor_sender": "Alessandra Toracchio",
        "type": "domanda",
        "text": (
            "Alessandra Toracchio chiede se qualcuno ha ancora 2 calze della "
            "Befana disponibili, perché gliele stanno chiedendo."
        ),
        "members": [
            ["11:21", "Alessandra Toracchio"], ["11:39", "Alessandra Toracchio"],
        ],
    },
]

AUDIO_MERGES = [
    {
        "anchor_time": "13:30", "anchor_sender": "Dante Caniglia",
        "type": "info",
        "text": (
            "Dante Caniglia chiede a Serena Di Stefano se ha la calza per sua "
            "madre; Serena risponde che le ha messo da parte la prevendita "
            "(non la calza) e che può passare a prenderla."
        ),
        "members": ["PTT-20261228-WA0007.opus", "PTT-20261228-WA0008.opus"],
    },
]

MEDIA_OVERRIDES = {
    (DATE, "22:49", "Emilio Caniglia",
     "report comitato.xlsx - CAPODANNO 28.12 bis.pdf"):
        "Emilio Caniglia condivide il prospetto del Cenone di Capodanno "
        "aggiornato al 28/12: 207 adulti, 40 bambini sotto, 17 bambini sopra, "
        "3 seggioloni; acconti 4285€ e saldi 6230€, per un totale di 10515€ "
        "versati al Ragno (3820€ il 24/12, 1000€ il 26/12, 2470€ il 27/12, "
        "3225€ il 28/12).",
}

APPOINTMENTS = {
    ("16:10", "Emilio Caniglia"): {
        "date": "2026-12-29",
        "label": "Riunione del Comitato, ore 21 in sede — Capodanno, calze e "
                 "Befana",
    },
}

if __name__ == "__main__":
    build_digest(DATE, CURATED, MEDIA_OVERRIDES, text_merges=TEXT_MERGES,
                 audio_merges=AUDIO_MERGES, appointments=APPOINTMENTS,
                 src=SRC, export=EXPORT, parsed_full_path=PARSED_FULL)
