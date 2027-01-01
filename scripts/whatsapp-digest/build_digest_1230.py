#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Digest del 2026-12-30 — solo dati di curatela, logica comune in digest_lib.py.

Idee per gli spettacoli estivi, prospetto di Capodanno aggiornato, sintesi della
riunione del 29/12 scritta da Emilio Caniglia e sondaggio sul berretto del
comitato. Il 29/12 non ha un digest: solo messaggi di servizio sulla riunione.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from digest_lib import build_digest

DATE = "2026-12-30"

SRC = "C:/temp/ComitatoFeste/Chat WhatsApp con Il branco dei pazzi 87"
EXPORT = "C:/temp/ComitatoFeste/Export"
PARSED_FULL = "C:/temp/whatsapp_parsed_full.json"

CURATED = {
    ("22:02", "Antonio Aceto"): ("info",
        "Antonio Aceto dice che domattina alle 10 passa a prendere quelli di "
        "Innocenza e li porta al gruppo."),
    ("16:40", "Emilio Caniglia"): ("decisione",
        "Sintesi della riunione del 29/12 e aggiornamenti (Emilio Caniglia). "
        "Calze della Befana: resoconto parziale, perché non tutte le matrici "
        "erano disponibili; resoconto anche per Capodanno (vedi PDF). "
        "Sant'Antonio: dopo l'incontro con Don Enzo e il confronto con la "
        "Confraternita si può procedere con banchetto e questua; servono "
        "volontari per il banchetto di domenica 3 gennaio e poi vanno "
        "organizzati i turni della questua. Evento del 6 gennaio: per motivi "
        "tecnici Raffaele non può fare la discesa dal campanile; va trovata "
        "un'alternativa e deciso se tenere l'evento in piazza nel primo "
        "pomeriggio o in palestra. A Capodanno ci sarà una lotteria con alcuni "
        "premi della Tombolata. Per la Tombolata è stato saldato Andrea Di "
        "Loreto (100 euro) e andrà fatta un'offerta alla Parrocchia per l'uso "
        "della sala."),
}

MEDIA_OVERRIDES = {
    (DATE, "21:41", "Emilio Caniglia",
     "report comitato.xlsx - CAPODANNO 30.12 bis.pdf"):
        "Emilio Caniglia condivide il prospetto del Cenone di Capodanno, "
        "seconda versione del 30/12: 202 adulti, 43 bambini sotto, 17 bambini "
        "sopra, 4 seggioloni; acconti 4585€ e saldi 13355€, per un totale di "
        "17940€ versati al Ragno (ultimo versamento 2390€ il 30/12). Indicati "
        "a parte 635€ di quote pagate a Gianvito.",
    (DATE, "13:02", "Antonio Aceto", "IMG-20261230-WA0004.jpg"):
        "Antonio Aceto si fotografa in auto con il berretto nero con il logo "
        "1987 del comitato («Un altro stile»).",
    (DATE, "15:37", "Emilio Caniglia",
     "report comitato.xlsx - CAPODANNO 30.12.pdf"):
        "Emilio Caniglia condivide il prospetto del Cenone di Capodanno "
        "aggiornato al 30/12: 202 adulti, 43 bambini sotto, 17 bambini sopra, "
        "4 seggioloni; acconti 4285€ e saldi 11265€, per un totale di 15550€ "
        "versati al Ragno (3820€ il 24/12, 1000€ il 26/12, 2470€ il 27/12, "
        "3225€ il 28/12, 5035€ il 29/12). Indicati a parte 635€ di quote "
        "pagate a Gianvito.",
    (DATE, "17:35", "Emanuele Sciarra", "IMG-20261230-WA0008.jpg"):
        "Il berretto nero del comitato con la toppa gialla del logo 1987 a "
        "tema videogiochi.",
}

TEXT_MERGES = [
    {
        "anchor_time": "13:20", "anchor_sender": "Serena Di Stefano",
        "type": "proposta",
        "text": (
            "Serena Di Stefano propone di considerare per una serata di "
            "giugno o agosto il gruppo di questo video, che le sembra molto "
            "bravo: https://www.facebook.com/share/r/1G6WRFTA8s/ . Luca "
            "Cicchelli concorda che sia da valutare; Ilenia Piccozzi punterebbe "
            "piuttosto su una tribute band che possa piacere a più persone e "
            "segnala un altro gruppo molto bravo mai stato in zona: "
            "https://youtu.be/V3bVadTg9PI?is=ZiGAuoSo8EDvBLMJ"
        ),
        "members": [
            ["13:20", "Serena Di Stefano"], ["13:21", "Serena Di Stefano"],
            ["13:33", "Luca Cicchelli"], ["13:34", "Ilenia Piccozzi"],
            ["13:35", "Costance Rossi"], ["13:37", "Ilenia Piccozzi"],
            ["13:38", "Ilenia Piccozzi"], ["13:44", "Serena Di Stefano"],
        ],
    },
    {
        "anchor_time": "13:47", "anchor_sender": "Ilenia Piccozzi",
        "type": "proposta",
        "text": (
            "Altre idee per gli spettacoli: Ilenia Piccozzi suggerisce un "
            "comico per cambiare; Valentina D'Arcadia conosce un ottimo gruppo "
            "tributo a Ivan Graziani; Elvis Ippoliti andrebbe sull'usato "
            "sicuro con https://youtu.be/v1r9Kf1CYwk?is=RtBSd6FnD9hPEJ3D"
        ),
        "members": [
            ["13:47", "Ilenia Piccozzi"], ["13:53", "Valentina D'Arcadia"],
            ["13:55", "Elvis Ippoliti"],
        ],
    },
    {
        "anchor_time": "17:20", "anchor_sender": "Emanuele Sciarra",
        "type": "proposta",
        "text": (
            "SONDAGGIO di Emanuele Sciarra «Chi vuole il cappello del "
            "comitato»: Sì (18 voti), No (2 voti). Il berretto è quello di "
            "Antonio: lo realizza Giacomo Gentile, che lo offre a tutti i "
            "membri del comitato che lo vogliono e chiede di sapere chi è "
            "interessato. Emanuele lo ringrazia e Ugo Trinchini dice che lo "
            "prende."
        ),
        "members": [
            ["17:20", "Emanuele Sciarra"], ["17:21", "Emanuele Sciarra"],
            ["17:22", "Emanuele Sciarra"], ["17:35", "Ugo Trinchini"],
        ],
    },
    {
        "anchor_time": "19:29", "anchor_sender": "Emilio Caniglia",
        "type": "info",
        "text": (
            "Emilio Caniglia avvisa che dopo cena la sede sarà aperta, per chi "
            "vuole, per raccogliere le quote di Capodanno e organizzare i "
            "premi; Emanuele Sciarra dà appuntamento alle 9, Costance Rossi "
            "non ci sarà."
        ),
        "members": [
            ["19:29", "Emilio Caniglia"], ["19:33", "Costance Rossi"],
            ["19:35", "Emanuele Sciarra"],
        ],
    },
]

APPOINTMENTS = {
    ("16:40", "Emilio Caniglia"): {
        "date": "2027-01-03",
        "label": "Banchetto di Sant'Antonio (domenica 3 gennaio) — servono "
                 "volontari",
    },
}

if __name__ == "__main__":
    build_digest(DATE, CURATED, MEDIA_OVERRIDES, text_merges=TEXT_MERGES,
                 appointments=APPOINTMENTS,
                 src=SRC, export=EXPORT, parsed_full_path=PARSED_FULL)
