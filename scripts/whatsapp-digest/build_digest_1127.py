#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Digest del 2026-11-27 — solo dati di curatela, logica comune in digest_lib.py.

Finestra 07:39-07:45 (export Dropbox delle 15:25, giornata ancora in
corso). Emilio ricorda la riunione di stasera (ore 21, sede), importante
per decidere data della Tombolata, modalità di partecipazione
all'accensione dell'albero/mercatini, calze della Befana, costituzione
formale del Comitato; riporta anche la richiesta della Pro Loco di un
"nome accattivante" per gli eventi del Comitato, da inserire nella
locandina del calendario natalizio.

Sera (19:54-21:35, aggiornata con l'export del 28/11 delle 22:50): Emanuele
presenta il preventivo di Cesidio (tipografia) per i tagliandini con parte
staccabile, probabilmente quelli delle calze: logo di Chiara Gargano, 1000
pezzi a 70 € + IVA (86 € IVA compresa), pronti in 2-3 giorni; chiede un
riscontro per rispetto di Cesidio, che a quanto riferisce li offrirebbe tramite
Maria Buttari per il comitato. Stasera c'è la riunione ed Emanuele non ci sarà;
Elvis, Luca e Tina ringraziano Maria. Nessuna menzione di Giovanni Lima.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from digest_lib import build_digest

DATE = "2026-11-27"

CURATED = {
    ("21:35", "Emanuele Sciarra"): ("info",
        "Riferisce che Cesidio, se si sceglie di farli fare a lui, chiede di "
        "non dirlo in giro (tantomeno a Lutech): li ha fatti a un prezzo "
        "inferiore perché sono parenti."),
    ("07:39", "Emilio Caniglia"): ("info",
        "Ricorda la riunione di questa sera, ore 21 in sede: "
        "importante, è prioritario decidere la data della Tombolata, "
        "le modalità di partecipazione alla giornata dell'accensione "
        "dell'albero/mercatini di Natale, le calze della Befana, la "
        "costituzione del Comitato ed altro. Ci sarà anche un "
        "resoconto dell'attività della settimana (incontri per spari "
        "e fuochi d'artificio, incontro per Capodanno). Riporta "
        "infine che la Pro Loco ha chiesto di dare un \"nome "
        "accattivante\" agli eventi del Comitato (Capodanno, "
        "Tombolata, Befana, ecc.), da inserire nella locandina del "
        "calendario natalizio."),
}

MEDIA_OVERRIDES = {
    (DATE, "19:54", "Emanuele Sciarra", "IMG-20261127-WA0008.jpg"):
        "Screenshot della chat WhatsApp con una tipografia: il logo (una "
        "strega con un cabinato arcade e \"1987\", \"1000\") e le risposte "
        "\"il formato minimo è 5x8 cm per la parte che si stacca, la matrice "
        "circa 3/4 cm; per 1000 pezzi il costo è di 70 euro esclusa IVA; in "
        "2/3 giorni riusciremmo a farli\".",
}

TEXT_MERGES = [
    {
        "anchor_time": "19:57", "anchor_sender": "Emanuele Sciarra",
        "type": "proposta",
        "text": (
            "Emanuele chiede una risposta sui tagliandini preventivati da "
            "Cesidio, per rispetto di chi si sta impegnando per il comitato: "
            "il logo l'ha fatto Chiara Gargano, il costo finito di IVA è di "
            "86 €. A Ilenia, Tina e Dante piacciono. Emanuele riferisce che "
            "Cesidio, se si scelgono, li offre tramite Maria Buttari per il "
            "comitato. Stasera c'è la riunione: Emanuele non ci sarà perché "
            "lavora e chiede di scrivere qui per la conferma; Tina e Ilenia "
            "arriveranno un po' più tardi. Elvis, Luca e Tina ringraziano "
            "Maria."
        ),
        "members": [
            ["19:57", "Ilenia Piccozzi"], ["19:57", "Emanuele Sciarra"],
            ["19:58", "Emanuele Sciarra"], ["19:59", "Tina Giarrante"],
            ["20:01", "Dante Caniglia"], ["20:02", "Emanuele Sciarra"],
            ["20:03", "Ilenia Piccozzi"], ["20:04", "Emanuele Sciarra"],
            ["20:11", "Luca Cicchelli"], ["20:13", "Elvis Ippoliti"],
            ["20:16", "Maria Buttari"], ["20:31", "Luca Cicchelli"],
            ["20:39", "Tina Giarrante"],
        ],
    },
]

if __name__ == "__main__":
    build_digest(DATE, CURATED, MEDIA_OVERRIDES, text_merges=TEXT_MERGES)
