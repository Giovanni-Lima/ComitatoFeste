#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Digest del 2026-12-16 — solo dati di curatela, logica comune in digest_lib.py.

Giornata completa 13:06-23:49 (estesa rispetto al run precedente, che si
fermava alle 16:31: il giorno non era ancora stato chiuso da
close_past_days.py). Passaggio di prevendite tra Gilda e Serena;
aggiornamento di Emilio su prenotazioni Capodanno/calze/Tombolata;
convocazione della riunione di venerdì 18/12 (anche con lo sparatore);
organizzazione serale per piegare le calze; foto del conteggio calze per
persona; annuncio di Teresa che cerca personale per Capodanno. Nessuna
menzione di Giovanni Lima.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from digest_lib import build_digest

DATE = "2026-12-16"

CURATED = {
    ("23:49", "Serena Di Stefano"): ("info",
        "Segnala che Teresa cerca qualcuno per lavorare a Capodanno, "
        "per chi fosse interessato o conoscesse qualcuno."),
}

MEDIA_OVERRIDES = {
    (DATE, "22:24", "Costance Rossi", "IMG-20261216-WA0004.jpg"): (
        "Foto di un appunto con il conteggio delle calze assegnate a "
        "ciascuno: Alessandra 3, Gilda 47, Ilenia una cinquantina, "
        "Ugo 80."),
    (DATE, "22:37", "Ilenia Piccozzi", "IMG-20261216-WA0006.jpg"): (
        "Stessa pagina di conteggio calze, con l'aggiunta della riga "
        "di Antonio (25 calze)."),
    (DATE, "22:37", "Ilenia Piccozzi", "IMG-20261216-WA0007.jpg"): (
        "Ripetizione della stessa foto del conteggio calze."),
}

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
    {
        "anchor_time": "19:21", "anchor_sender": "Costance Rossi",
        "type": "info",
        "text": (
            "Si organizzano per la serata: Costance chiede chi piega "
            "le calze stasera e chi apre la sede; Tina può venire "
            "domani mattina, sperando che qualcuno vada già stasera; "
            "Gilda conferma che ci sarà anche lei; Antonio Sabatini "
            "c'è ma non ha le chiavi; Valentina si rende disponibile "
            "per domani pomeriggio, chiedendo compagnia; Gilda "
            "potrebbe raggiungerli anche domani pomeriggio se non fa "
            "troppo tardi a lavoro. Costantino chiede chi apre "
            "stasera: risponde Ilenia, alle 21. In serata si avviano "
            "verso la sede (Ugo esulta, Gilda avvisa che passa un "
            "attimo al bar di Serena prima di arrivare)."
        ),
        "members": [
            ["19:21", "Costance Rossi"], ["19:21", "Costance Rossi"],
            ["19:22", "Tina Giarrante"], ["19:25", "Gilda Di Iulio"],
            ["19:26", "Antonio Sabatini"], ["19:26", "Valentina D'Arcadia"],
            ["19:27", "Gilda Di Iulio"], ["19:46", "Costantino Mariani"],
            ["19:46", "Ilenia Piccozzi"], ["19:53", "Gilda Di Iulio"],
            ["21:04", "Ugo Trinchini"], ["21:08", "Gilda Di Iulio"],
        ],
    },
]

if __name__ == "__main__":
    build_digest(DATE, CURATED, MEDIA_OVERRIDES, text_merges=TEXT_MERGES)
