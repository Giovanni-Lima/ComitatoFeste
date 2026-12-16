#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Digest del 2026-12-16 — solo dati di curatela, logica comune in digest_lib.py.

Finestra 13:06-16:31 (export Dropbox delle 16:38, giornata ancora in
corso, nessun media). Passaggio di prevendite tra Gilda e Serena;
aggiornamento di Emilio su prenotazioni Capodanno/calze/Tombolata e
convocazione della riunione di venerdì 18/12 (anche con lo sparatore).
Nessuna menzione di Giovanni Lima.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from digest_lib import build_digest

DATE = "2026-12-16"

CURATED = {}

MEDIA_OVERRIDES = {}

TEXT_MERGES = [
    {
        "anchor_time": "13:06", "anchor_sender": "Gilda Di Iulio",
        "type": "info",
        "text": (
            "Gilda chiede due prevendite (calze); Serena le ha al bar "
            "e le dice di andare a prendersele. Gilda passerà a fine "
            "turno di lavoro, consegnando anche l'incasso del proprio "
            "blocchetto venduto tramite quel contatto, pagando Serena "
            "direttamente."
        ),
        "members": [
            ["13:06", "Gilda Di Iulio"], ["13:09", "Serena Di Stefano"],
            ["13:10", "Serena Di Stefano"], ["13:11", "Gilda Di Iulio"],
            ["13:23", "Serena Di Stefano"],
        ],
    },
    {
        "anchor_time": "15:27", "anchor_sender": "Emilio Caniglia",
        "type": "info",
        "text": (
            "Emilio dà aggiornamenti al gruppo: oltre 150 prenotazioni "
            "per il Capodanno (dato riferito ai soli adulti); ottime "
            "notizie su Sant'Antonio, da discutere in riunione; ottimi "
            "risultati anche per le prevendite delle calze della "
            "Befana; qualche difficoltà per le prenotazioni della "
            "Tombolata, ma è fiducioso. Alla domanda di Costance sul "
            "perché delle difficoltà, Emilio risponde che la gente non "
            "chiama per prenotare, ma che successe lo stesso anche "
            "l'anno scorso; Emidio osserva che di solito alla Tombolata "
            "la gente si presenta e basta. Emilio convoca la riunione "
            "per venerdì 18/12, per ultimare l'organizzazione della "
            "Tombolata: ci sarà anche un brevissimo incontro con lo "
            "sparatore (fuochi d'artificio) prima dell'inizio. Antonio "
            "commenta positivamente anche il dato delle 150 "
            "prenotazioni di Capodanno."
        ),
        "members": [
            ["15:27", "Emilio Caniglia"], ["15:29", "Costance Rossi"],
            ["15:30", "Elvis Ippoliti"], ["15:44", "Emilio Caniglia"],
            ["15:44", "Emidio Cerasani"], ["15:45", "Emilio Caniglia"],
            ["15:47", "Antonio Aceto"],
        ],
    },
]

if __name__ == "__main__":
    build_digest(DATE, CURATED, MEDIA_OVERRIDES, text_merges=TEXT_MERGES)
