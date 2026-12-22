#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Digest del 2026-12-21 — solo dati di curatela, logica comune in digest_lib.py.

Giornata completa, 07:07-13:55: giornata di poca attività. Un link TikTok
senza contesto (rumore), richiesta di aiuto in sede per confezionare, e
richiesta/conferma disponibilità di 2 prevendite.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from digest_lib import build_digest

DATE = "2026-12-21"

CURATED = {}

MEDIA_OVERRIDES = {}

TEXT_MERGES = [
    {
        "anchor_time": "10:43", "anchor_sender": "Antonio Sabatini",
        "type": "domanda",
        "text": (
            "Antonio Sabatini è in sede e chiede se qualcuno disponibile "
            "gli dà una mano a confezionare; Tina Giarrante risponde che "
            "lei non può."
        ),
        "members": [
            ["10:43", "Antonio Sabatini"], ["10:44", "Tina Giarrante"],
        ],
    },
    {
        "anchor_time": "13:50", "anchor_sender": "Ilenia Piccozzi",
        "type": "domanda",
        "text": (
            "Ilenia Piccozzi chiede se ci sono 2 prevendite disponibili; "
            "Alessandra Toracchio risponde di averle lei."
        ),
        "members": [
            ["13:50", "Ilenia Piccozzi"], ["13:55", "Alessandra Toracchio"],
        ],
    },
]

if __name__ == "__main__":
    build_digest(DATE, CURATED, MEDIA_OVERRIDES, text_merges=TEXT_MERGES)
