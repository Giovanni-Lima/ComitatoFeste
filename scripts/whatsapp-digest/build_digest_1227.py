#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Digest del 2026-12-27 — solo dati di curatela, logica comune in digest_lib.py.

Giorno dopo la Tombolata: complimenti ed esultanze (rumore, scartati), conferma
di 25 calze e bilancio della serata scritto da Emilio Caniglia.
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

MEDIA_OVERRIDES = {}

if __name__ == "__main__":
    build_digest(DATE, CURATED, MEDIA_OVERRIDES,
                 src=SRC, export=EXPORT, parsed_full_path=PARSED_FULL)
