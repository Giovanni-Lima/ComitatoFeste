#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Digest del 2026-12-05 — solo dati di curatela, logica comune in digest_lib.py.

Finestra 08:33-16:33 (export Dropbox delle 22:00). Aceto e Dante condividono
due link social; Emidio sarà alla Novena dell'Immacolata di domani e poi Don Enzo
gli farà celebrare la Messa; Ilenia chiede se servono i faretti per l'8. Emilio
aggiorna sui mercatini di Natale (posizione dei due gazebo, Babbo Natale e
costumi disponibili) e convoca per domani pomeriggio in sede la riunione per
l'evento dell'8 dicembre, con un ragguaglio sul lascito della classe 1986 e sui
contatti con le aziende pirotecniche. Nessuna menzione di Giovanni Lima.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from digest_lib import build_digest

DATE = "2026-12-05"

CURATED = {
    ("08:33", "Antonio Aceto"): ("info",
        "Condivide un reel Instagram: "
        "https://www.instagram.com/reel/Dgjm-Scq7Gx/?lqvp=dXpsMTBndnRoN2J3"),
    ("10:35", "Dante Caniglia"): ("info",
        "Condivide un video Facebook: "
        "https://www.facebook.com/share/v/1ZKhfh6kCj/"),
    ("11:00", "Emidio Cerasani"): ("info",
        "Domani alle 16:15 sarà anche lui alla Novena dell'Immacolata; subito "
        "dopo, alle 17:00, Don Enzo gli farà celebrare la Messa."),
    ("14:39", "Emilio Caniglia"): ("info",
        "Aggiornamento sui mercatini di Natale: la proposta è mettere il "
        "primo gazebo, con il vin brulè, all'entrata dei mercatini (dopo la "
        "pizzeria), vicino al gazebo AVIS con la castagnata, e il secondo in "
        "una posizione più centrale. Dovrebbe esserci un Babbo Natale "
        "vestito, il che non impedisce iniziative simili o diverse: anzi, "
        "dovrebbero essere a disposizione alcuni vestiti da Babbo Natale. "
        "Domani, dopo il rosario e la Messa del pomeriggio, ci si incontra "
        "in sede per organizzare l'evento dell'8 dicembre, con un ragguaglio "
        "sul cospicuo lascito della classe 1986 e sui contatti con le "
        "aziende pirotecniche per spari e fuochi d'artificio."),
}

TEXT_MERGES = [
    {
        "anchor_time": "11:03", "anchor_sender": "Ilenia Piccozzi",
        "type": "domanda",
        "text": (
            "Ilenia chiede se servono i faretti per l'8, così se li fa "
            "riportare da Pietro; Ugo propone di farli portare comunque, in "
            "caso servano, e Alessandra conferma che serve luce per due "
            "stand."
        ),
        "members": [["11:03", "Ilenia Piccozzi"], ["11:56", "Ugo Trinchini"],
                    ["11:57", "Alessandra Toracchio"]],
    },
    {
        "anchor_time": "16:30", "anchor_sender": "Alessandra Toracchio",
        "type": "domanda",
        "text": "Alessandra chiede se il comitato ha due gazebo; Aceto conferma.",
        "members": [["16:30", "Alessandra Toracchio"], ["16:33", "Antonio Aceto"]],
    },
]

MEDIA_OVERRIDES = {
    (DATE, "14:44", "Emilio Caniglia", "IMG-20261205-WA0005.jpg"):
        "Immagine di riferimento per i mercatini di Natale: una piazza di "
        "sera con le bancarelle illuminate sotto file di luci.",
}

if __name__ == "__main__":
    build_digest(DATE, CURATED, MEDIA_OVERRIDES, text_merges=TEXT_MERGES)
