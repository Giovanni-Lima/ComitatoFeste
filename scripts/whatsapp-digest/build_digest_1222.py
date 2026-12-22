#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Digest del 2026-12-22 — solo dati di curatela, logica comune in digest_lib.py.

Giornata completa, 05:48-23:14. Compleanno di Domenico Rossi (auguri di gruppo);
Ilenia Piccozzi fa le calze; Daniele Boscolo mostra due scatoloni a Emilio per
conferma; Emilio Caniglia annuncia la riunione serale (ore 21, organizzazione
Tombolata + resoconto Capodanno/Befana) con relative assenze; proposta dettagliata
di Emilio sull'organizzazione logistica della Tombolata; Alessandra Toracchio
propone un sondaggio presenze per il 26/12 e prepara i cartellini "Prenotato";
sondaggio WhatsApp sulla disponibilità del 26/12; domanda sull'estrazione dei
numeri; in serata Serena Di Stefano mostra gli scatoloni-premi per categoria di
vincita e i tre premi principali delle tombole piene.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from digest_lib import build_digest

DATE = "2026-12-22"

CURATED = {
    ("05:48", "Ugo Trinchini"): ("info",
        "Oggi è il compleanno di Domenico Rossi, il gruppo si scambia auguri "
        "in chat."),
    ("10:31", "Ilenia Piccozzi"): ("info",
        "Ilenia Piccozzi sta facendo le calze e invita chi è libero a "
        "raggiungerla."),
    ("14:14", "Emilio Caniglia"): ("proposta",
        "SONDAGGIO:\nDisponibilità Tombolata 26 dicembre\nOPZIONE: Sì (15 "
        "voti)\nOPZIONE: No (2 voti)"),
    ("23:14", "Serena Di Stefano"): ("info",
        "Serena Di Stefano mostra gli scatoloni con gli elenchi scritti a "
        "mano dei premi/buoni raccolti per ogni categoria di vincita della "
        "tombolata (ambo, terno, quaterna, cinquina) e segnala che per le "
        "tre tombole piene i premi principali sono: un iPhone, un buono per "
        "il ristorante \"Il Feudo\" e una macchina da caffè Amaranto."),
}

MEDIA_OVERRIDES = {
    ("2026-12-22", "10:18", "Daniele Boscolo", "IMG-20261222-WA0003.jpg"):
        "Daniele Boscolo mostra due scatoloni in un magazzino e chiede a "
        "Emilio Caniglia se vanno bene; Emilio conferma.",
    ("2026-12-22", "10:18", "Daniele Boscolo", "IMG-20261222-WA0005.jpg"):
        "Altro scatto degli stessi scatoloni.",
    ("2026-12-22", "14:55", "Alessandra Toracchio", "IMG-20261222-WA0007.jpg"):
        "Un cartellino \"Prenotato\" preparato da Alessandra Toracchio, per "
        "evitare che chi arriva senza prenotazione occupi comunque un "
        "tavolo riservato.",
    ("2026-12-22", "14:55", "Alessandra Toracchio", "IMG-20261222-WA0008.jpg"):
        "Altro scatto dello stesso cartellino.",
    ("2026-12-22", "23:13", "Serena Di Stefano", "IMG-20261222-WA0009.jpg"):
        "Scatolone \"Ambo\" con l'elenco scritto a mano dei premi/buoni "
        "donati da attività e persone locali per quella categoria di "
        "vincita, con i relativi valori in euro.",
    ("2026-12-22", "23:13", "Serena Di Stefano", "IMG-20261222-WA0010.jpg"):
        "Scatolone \"Terno\", stesso tipo di elenco.",
    ("2026-12-22", "23:13", "Serena Di Stefano", "IMG-20261222-WA0011.jpg"):
        "Scatolone \"Quaterna\", stesso tipo di elenco.",
    ("2026-12-22", "23:13", "Serena Di Stefano", "IMG-20261222-WA0012.jpg"):
        "Scatolone \"Cinquina\", stesso tipo di elenco.",
}

TEXT_MERGES = [
    {
        "anchor_time": "10:28", "anchor_sender": "Emilio Caniglia",
        "type": "info",
        "text": (
            "Emilio Caniglia annuncia che questa sera, alle 21 in sede, ci "
            "sarà una riunione per ultimare l'organizzazione della "
            "Tombolata e fare un resoconto di Capodanno e Befana. "
            "Alessandra Toracchio conferma la presenza; Costance Rossi, "
            "Cesare Raglione, Valentina D'Arcadia e Ilenia Piccozzi "
            "comunicano che non potranno esserci."
        ),
        "members": [
            ["10:28", "Emilio Caniglia"], ["10:32", "Alessandra Toracchio"],
            ["10:34", "Costance Rossi"], ["10:50", "Cesare Raglione"],
            ["10:51", "Valentina D'Arcadia"], ["11:39", "Ilenia Piccozzi"],
        ],
    },
    {
        "anchor_time": "13:39", "anchor_sender": "Emilio Caniglia",
        "type": "proposta",
        "text": (
            "Emilio Caniglia propone, come anticipazione della riunione "
            "serale, questa organizzazione per la Tombolata: un gruppo di "
            "ragazze vende le cartelle da giocare mentre un gruppo di "
            "ragazzi ritira le cartelle giocate; un gruppo va alla consegna "
            "dei premi e controlla anche la vincita; due persone vanno al "
            "tombolone per apporre i post-it; un gruppo è di supporto ai "
            "tavoli per bevande e dolci, un altro dietro le quinte con i "
            "premi da consegnare. Come nei ristoranti, i tavoli prenotati e "
            "non prenotati saranno numerati (la prenotazione riserva il "
            "tavolo) e ogni gruppo avrà i propri tavoli per non "
            "accavallarsi. I premi saranno suddivisi in fasce di prezzo e "
            "messi in scatoloni già divisi per tipo di vincita (scatolone "
            "ambo, scatolone terno, ecc.), dando priorità alla consegna dei "
            "premi deperibili. Chiede pareri o idee migliori, da discutere "
            "comunque stasera. Serena Di Stefano risponde che va bene così; "
            "Barbara Rizio e Maria Buttari si complimentano per "
            "l'organizzazione."
        ),
        "members": [
            ["13:39", "Emilio Caniglia"], ["13:43", "Serena Di Stefano"],
            ["13:45", "Barbara Rizio"], ["13:50", "Maria Buttari"],
        ],
    },
    {
        "anchor_time": "14:06", "anchor_sender": "Alessandra Toracchio",
        "type": "domanda",
        "text": (
            "Alessandra Toracchio propone di decidere stasera le postazioni "
            "(così ognuno sa già il suo ruolo) e di fare un sondaggio su chi "
            "sarà presente il 26 per definire i posti, chiedendo se "
            "qualcuno può occuparsene. Ilenia Piccozzi risponde che può "
            "venire ma più tardi; Serena Di Stefano conferma la presenza; "
            "Elvis Ippoliti comunica che questa sera non può."
        ),
        "members": [
            ["14:06", "Alessandra Toracchio"], ["14:07", "Alessandra Toracchio"],
            ["14:08", "Ilenia Piccozzi"], ["14:09", "Serena Di Stefano"],
            ["14:11", "Elvis Ippoliti"], ["14:11", "Alessandra Toracchio"],
        ],
    },
    {
        "anchor_time": "15:31", "anchor_sender": "Alessandra Toracchio",
        "type": "domanda",
        "text": (
            "Alessandra Toracchio chiede come vengono estratti i numeri; "
            "Emilio Caniglia risponde che se ne occupa Andrea Di Loreto, "
            "come nella tombola normale."
        ),
        "members": [
            ["15:31", "Alessandra Toracchio"], ["15:34", "Emilio Caniglia"],
        ],
    },
]

if __name__ == "__main__":
    build_digest(DATE, CURATED, MEDIA_OVERRIDES, text_merges=TEXT_MERGES)
