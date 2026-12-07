#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Digest del 2026-12-07 — solo dati di curatela, logica comune in digest_lib.py.

Finestra 08:55-15:40 (export Dropbox delle 17:57, giornata ancora in
corso). Si chiarisce chi gestisce le prenotazioni per il veglione di
Capodanno, con una richiesta specifica di tavolo condiviso e un dubbio
sui bambini sotto i 3 anni. Emilio riepiloga la riunione di ieri sera
(solo organizzazione trasporti) e gli aggiornamenti in vista dell'evento
di domani (8 dicembre): niente fotografo quindi campo libero sui
calendari, gazebo da montare alle 12, ritiro di parte delle prevendite
delle calze. Nessuna menzione di Giovanni Lima.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from digest_lib import build_digest

DATE = "2026-12-07"

CURATED = {
    ("13:19", "Costantino Mariani"): ("domanda",
        "Chiede a chi vadano comunicate le prenotazioni per il veglione "
        "di Capodanno; Emilio Caniglia risponde che se ne occuperà "
        "anche lui. Nel frattempo arrivano una richiesta specifica di "
        "tavolo (vedi vocale di Antonio Aceto) e un dubbio di Tina "
        "Giarrante sui bambini piccoli: Emilio chiama personalmente chi "
        "ha fatto la richiesta e ne parla con Gianvito (Ristorante "
        "Ragno) per sistemare entrambe le cose."),
    ("14:18", "Tina Giarrante"): ("domanda",
        "Chiede se i bambini sotto i 3 anni pagano per il veglione di "
        "Capodanno."),
    ("14:56", "Emilio Caniglia"): ("info",
        "Riepiloga la riunione di ieri sera e gli aggiornamenti: in "
        "realtà ieri sera è stato organizzato solo il trasporto "
        "dell'occorrente (tavoli, gazebo, ecc.) per l'evento di domani, "
        "mentre l'allestimento nel dettaglio (pesca per i bambini, "
        "stand, ecc.) è stato curato dalle ragazze; non essendoci un "
        "fotografo, c'è campo libero sull'iniziativa dei calendari e "
        "altro; alle 12 si montano i gazebo, compito dei ragazzi, con "
        "ritrovo prima in sede (orario preciso comunicato domani "
        "mattina); oggi pomeriggio viene ritirata parte delle "
        "prevendite per le calze della Befana. Costance Rossi ricorda "
        "di passare a prendere tavolino e sedie da casa."),
    ("15:38", "Serena Di Stefano"): ("info",
        "Chiede se per domani si hanno già due gazebo, offrendo i "
        "propri in caso di necessità; Emanuele Sciarra chiarisce che il "
        "suo lo porterà Maikel Montano e che un altro gazebo è già in "
        "sede."),
}

AUDIO_CURATED = {
    (DATE, "14:09", "Antonio Aceto", "PTT-20261207-WA0004.opus"): ("info",
        "Riferisce di aver incontrato Gabriele Pizzascik, che "
        "vorrebbe prenotare per Capodanno un tavolo per 2 adulti e 2 "
        "bambini, chiedendo se possibile di stare allo stesso tavolo "
        "di Pierpaola (gruppo della classe '86), con cui ha "
        "confidenza."),
}

if __name__ == "__main__":
    build_digest(DATE, CURATED, {}, audio_curated=AUDIO_CURATED)
