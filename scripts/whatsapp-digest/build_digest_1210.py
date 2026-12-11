#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Digest del 2026-12-10 — solo dati di curatela, logica comune in digest_lib.py.

Finestra 06:02-20:27 (giornata completa). Convocata la riunione di
venerdì 11/12 (spari/fuochi d'artificio, resoconto Capodanno, calze
della Befana, Tombolata); si apre un confronto sui preventivi per gli
spari di fine festa, con un video di esempio condiviso da Facebook per
discutere professionalità e prezzo. In coda, richiesta di sgomberare il
vetro (bottiglie vuote) dalla sede. Nessuna menzione di Giovanni Lima.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from digest_lib import build_digest

DATE = "2026-12-10"

CURATED = {
    ("06:02", "Ugo Trinchini"): ("info",
        "Conferma di aver chiamato ieri Gianvito per il menù, che "
        "glielo farà avere oggi; in mattinata gli scriverà per sapere "
        "a che ora si potrà andare a ritirarlo."),
    ("11:45", "Emilio Caniglia"): ("info",
        "Convoca la riunione di domani, venerdì 11 dicembre alle ore "
        "9 in sede: confronto sui preventivi per gli spari/fuochi "
        "d'artificio, resoconto dell'organizzazione del Capodanno, "
        "calze della Befana e Tombolata."),
    ("11:49", "Elvis Ippoliti"): ("info",
        "Chiede di avere dettagli specifici su ogni tipo di sparo "
        "offerto da ciascun fornitore, per confrontare i preventivi "
        "non solo sul prezzo ma sulla qualità reale dello spettacolo: "
        "essendo la conclusione della festa, un risparmio su quello "
        "rischia di rovinare anche un'ottima organizzazione."),
    ("14:52", "Emilio Caniglia"): ("info",
        "Riepiloga lo stato dei preventivi per gli spari: su 4 "
        "aziende solo 2 hanno preventivato (Amiconi e Vicaretti di "
        "Cerchio non lo hanno fatto); si hanno un preventivo "
        "dell'azienda di Massa d'Albe e ben 4 di un'azienda di Celano, "
        "ma manca un modo oggettivo per confrontare offerte così "
        "diverse per informazioni e competenze nel settore."),
    ("16:02", "Ugo Trinchini"): ("info",
        "Ricorda l'appuntamento di stasera alle 18/18:30 da Gianvito, "
        "che farà conoscere il menù di Capodanno."),
}

# Nota: VID-20261210-WA0004.mp4 (un video ripreso da un post Facebook,
# senza traccia audio) viene riconosciuto da digest_lib come GIF di
# reazione travestita da mp4 e scartato automaticamente — il contenuto è
# comunque riportato nel testo del TEXT_MERGES qui sotto.
MEDIA_OVERRIDES = {}

TEXT_MERGES = [
    {
        "anchor_time": "14:54", "anchor_sender": "Dante Caniglia",
        "type": "info",
        "text": (
            "Dante interviene nel confronto sui fuochi d'artificio: il "
            "problema è la professionalità in senso stretto, perché "
            "chi offre questo tipo di spettacolo è come un artista, e "
            "il costo resta quindi un fatto personale anche a parità "
            "di preventivi; condivide un video di un piccolo "
            "spettacolo pirotecnico come esempio. Elvis osserva che "
            "senza conoscere il prezzo pagato per quello specifico "
            "spettacolo è difficile giudicarlo, e che il vero problema "
            "resta capire cosa offra ciascun fornitore e confrontarlo "
            "con gli altri preventivi; Dante aggiunge che va comunque "
            "verificato anche il tema di permessi ed eventuali danni."
        ),
        "members": [
            ["14:54", "Dante Caniglia"], ["14:55", "Dante Caniglia"],
            ["15:03", "Elvis Ippoliti"], ["15:06", "Dante Caniglia"],
        ],
    },
    {
        "anchor_time": "19:31", "anchor_sender": "Elvis Ippoliti",
        "type": "info",
        "text": (
            "Elvis chiede chi può portare via il vetro (bottiglie "
            "vuote) accumulato in sede. Alessandra Toracchio e lo "
            "stesso Elvis confermano che non è molto (controllato da "
            "Emilio), se lo riportano a casa un po' ciascuno."
        ),
        "members": [
            ["19:31", "Elvis Ippoliti"], ["20:09", "Alessandra Toracchio"],
            ["20:10", "Elvis Ippoliti"],
        ],
    },
]

if __name__ == "__main__":
    build_digest(DATE, CURATED, MEDIA_OVERRIDES, text_merges=TEXT_MERGES)
