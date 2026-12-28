#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Digest del 2026-12-27 — solo dati di curatela, logica comune in digest_lib.py.

Giorno dopo la Tombolata: complimenti ed esultanze (rumore, scartati), conferma
di 25 calze, bilancio della serata scritto da Emilio Caniglia e, a tarda sera,
prospetto di Capodanno (PDF) con le correzioni ai tavoli.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from digest_lib import build_digest

DATE = "2026-12-27"

SRC = "C:/temp/ComitatoFeste/Chat WhatsApp con Il branco dei pazzi 87"
EXPORT = "C:/temp/ComitatoFeste/Export"
PARSED_FULL = "C:/temp/whatsapp_parsed_full.json"

CURATED = {
    ("09:14", "Emilio Caniglia"): ("info",
        "Emilio Caniglia conferma le sue 25 calze della Befana."),
    ("09:55", "Emilio Caniglia"): ("info",
        "Bilancio della Tombolata di Emilio Caniglia: i 200 pennarelli "
        "comprati per segnare i numeri non sono bastati, le persone presenti "
        "erano sicuramente più di 200 (forse 250-300) e in 2 ore sono state "
        "vendute 1800 cartelle; premi in quantità, buffet con panettoni, "
        "pandori e dolci, acqua, Coca-Cola e spumante. Per Capodanno la sala "
        "è già sold out e per la Befana sono già state vendute 1000 calze "
        "prima di Natale. Prima della fine dell'anno si dovrà fare una "
        "riunione su calze, Capodanno e Befana, e procedere con la "
        "costituzione formale del Comitato."),
}

MEDIA_OVERRIDES = {
    (DATE, "23:02", "Emilio Caniglia", "report comitato.xlsx - CAPODANNO.pdf"):
        "Emilio Caniglia condivide il prospetto del Cenone di Capodanno: "
        "tavoli e coperti (totali: 212 adulti, 40 bambini sotto, 10 bambini "
        "sopra, 3 seggioloni), acconti 4285€ e saldi 3005€, per un totale di "
        "7290€ versati al Ragno (3820€ il 24/12, 1000€ il 26/12, 2470€ il "
        "27/12).",
}

TEXT_MERGES = [
    {
        "anchor_time": "23:16", "anchor_sender": "Serena Di Stefano",
        "type": "info",
        "text": (
            "Correzioni al prospetto di Capodanno: Serena Di Stefano segnala "
            "due errori al suo tavolo (sono 8 adulti e 2 bambini sotto) e "
            "Antonio Aceto ne segnala al tavolo di Innocenza (7 adulti e 5 "
            "bambini, tutti sopra). Emilio Caniglia spera che il Ragno non "
            "faccia storie per i bambini sopra."
        ),
        "members": [
            ["23:16", "Serena Di Stefano"], ["23:17", "Serena Di Stefano"],
            ["23:26", "Serena Di Stefano"], ["23:33", "Antonio Aceto"],
            ["23:41", "Emilio Caniglia"],
        ],
    },
    {
        "anchor_time": "23:56", "anchor_sender": "Serena Di Stefano",
        "type": "info",
        "text": (
            "Serena Di Stefano dice che domattina chiamerà Emilio Caniglia per "
            "spiegargli l'errore, e che non vede perché il Ragno dovrebbe fare "
            "storie se ci sono esigenze che i bambini stiano vicino ai genitori."
        ),
        "members": [
            ["23:56", "Serena Di Stefano"], ["23:57", "Serena Di Stefano"],
        ],
    },
]

if __name__ == "__main__":
    build_digest(DATE, CURATED, MEDIA_OVERRIDES, text_merges=TEXT_MERGES,
                 src=SRC, export=EXPORT, parsed_full_path=PARSED_FULL)
