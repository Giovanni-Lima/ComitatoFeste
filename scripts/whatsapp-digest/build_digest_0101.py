#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Digest del 2027-01-01 — solo dati di curatela, logica comune in digest_lib.py.

Auguri di buon anno scartati. Restano le foto del Cenone, i prospetti finali di
Capodanno e delle calze, gli aggiornamenti di Emilio Caniglia e l'organizzazione
del confezionamento delle calze. Scartate la foto di famiglia inviata come
auguri e le seconde copie di due scatti.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from digest_lib import build_digest

DATE = "2027-01-01"

SRC = "C:/temp/ComitatoFeste/Chat WhatsApp con Il branco dei pazzi 87"
EXPORT = "C:/temp/ComitatoFeste/Export"
PARSED_FULL = "C:/temp/whatsapp_parsed_full.json"

CURATED = {
    ("21:36", "Emilio Caniglia"): ("info",
        "Aggiornamenti di Emilio Caniglia. Capodanno: numeri incredibili, "
        "oltre 260 presenze, seguirà l'ultimo report. Calze della Befana: "
        "residuo di 20 prevendite (993 stampate, 7 in meno delle 1000 calze "
        "acquistate, più 13 rimaste sull'ultimo blocchetto); i numeri "
        "corrispondono al dato contabile, se ne parlerà alla prossima "
        "riunione. Evento del 6 gennaio: va decisa la location tra piazza e "
        "palestra; lui valuterebbe anche la sala di San Cipriano, perché è un "
        "locale non pubblico (niente piani di sicurezza e viabilità) ed è già "
        "allestita dalla Tombolata, con le calze ancora da finire di "
        "confezionare. Sant'Antonio: ci sono già volontari per il banchetto di "
        "domenica 3 gennaio, poi va organizzata la questua; lui il 3 non potrà "
        "partecipare."),
    ("21:39", "Serena Di Stefano"): ("domanda",
        "Serena Di Stefano dice che le hanno chiesto 7 calze (5 una signora e "
        "2 un'altra) e chiede se può confermare che ci sono ancora o se "
        "servono a qualcun altro."),
    ("21:43", "Serena Di Stefano"): ("proposta",
        "Serena Di Stefano ritiene più adatta la piazza per l'evento della "
        "Befana; per le autorizzazioni propone di andare in Comune e far "
        "richiedere direttamente a loro, visto che l'animazione la metterebbe "
        "il Comune."),
    ("21:52", "Costance Rossi"): ("info",
        "A Costance Rossi servono 7 calze fisiche: 6 biglietti li ha già e uno "
        "le viene restituito domani."),
    ("21:53", "Costance Rossi"): ("domanda",
        "Costance Rossi chiede della lotteria di Sant'Antonio."),
}

MEDIA_OVERRIDES = {
    (DATE, "00:12", "Valentina D'Arcadia", "IMG-20270101-WA0001.jpg"):
        "Cenone di Capodanno: gruppo in posa dietro una cornice con la "
        "scritta «2027», accanto all'albero di Natale.",
    (DATE, "00:12", "Valentina D'Arcadia", "IMG-20270101-WA0004.jpg"):
        "Cenone di Capodanno: foto di gruppo dietro la cornice «2027».",
    (DATE, "00:12", "Valentina D'Arcadia", "IMG-20270101-WA0005.jpg"):
        "Cenone di Capodanno: il gruppo festeggia dietro la cornice «2027».",
    (DATE, "00:12", "Valentina D'Arcadia", "IMG-20270101-WA0006.jpg"):
        "Cenone di Capodanno: il gruppo si prepara per la foto con la cornice "
        "«2027».",
    (DATE, "03:43", "Costantino Mariani", "IMG-20270101-WA0010.jpg"):
        "Costantino Mariani si fotografa in sala mentre alle sue spalle si "
        "balla («Mi avete lasciato solo»).",
    (DATE, "21:37", "Emilio Caniglia",
     "report comitato.xlsx - CAPODANNO (1).pdf"):
        "Emilio Caniglia condivide il prospetto finale del Cenone di "
        "Capodanno: 196 adulti, 42 bambini sotto, 17 bambini sopra, 4 "
        "seggioloni; versati al Ragno 20795€ (3820€ il 24/12, 1000€ il 26/12, "
        "2470€ il 27/12, 3225€ il 28/12, 5035€ il 29/12, 2390€ il 30/12, 1750€ "
        "e 1105€ il 31/12), più 935€ di quote pagate a Gianvito, per un totale "
        "quote di 21730€.",
    (DATE, "21:37", "Emilio Caniglia",
     "report comitato.xlsx - Calze Befana.pdf"):
        "Emilio Caniglia condivide il riepilogo dei blocchetti delle calze "
        "della Befana: 20 blocchetti, 993 prevendite, 13 ancora disponibili "
        "sull'ultimo blocchetto.",
}

TEXT_MERGES = [
    {
        "anchor_time": "21:40", "anchor_sender": "Serena Di Stefano",
        "type": "info",
        "text": (
            "Per la Befana, Domenica Paperone ha chiesto a Serena Di Stefano "
            "di partecipare con la sua bancarella; Serena ha risposto che le "
            "cose sono ancora da definire."
        ),
        "members": [
            ["21:40", "Serena Di Stefano"], ["21:41", "Serena Di Stefano"],
        ],
    },
    {
        "anchor_time": "21:45", "anchor_sender": "Maria Buttari",
        "type": "info",
        "text": (
            "Confezionamento delle calze: ne restano poco meno di 200 (Antonio "
            "Sabatini), circa due ore di lavoro secondo Costance Rossi. Maria "
            "Buttari è a San Benedetto e si rende disponibile; Antonio "
            "Sabatini domani c'è mattina e primo pomeriggio, Costance Rossi "
            "domani mattina ma non la sera; Serena Di Stefano è a Roma tutto "
            "il giorno e chiede di finire il prima possibile."
        ),
        "members": [
            ["21:45", "Maria Buttari"], ["21:45", "Costance Rossi"],
            ["21:46", "Serena Di Stefano"], ["21:47", "Costance Rossi"],
            ["21:47", "Serena Di Stefano"], ["21:48", "Serena Di Stefano"],
            ["21:48", "Costance Rossi"], ["21:48", "Antonio Sabatini"],
            ["21:49", "Antonio Sabatini"], ["21:50", "Costance Rossi"],
        ],
    },
]

_SKIP_FILES = {
    "IMG-20270101-WA0003.jpg",  # stesso scatto di WA0001
    "IMG-20270101-WA0007.jpg",  # foto di famiglia inviata come auguri
    "IMG-20270101-WA0011.jpg",  # stesso scatto di WA0010
}


def _skip(time_, fname):
    return fname in _SKIP_FILES


if __name__ == "__main__":
    build_digest(DATE, CURATED, MEDIA_OVERRIDES, extra_skip_media=_skip,
                 extra_skip_label="doppioni e foto di soli auguri",
                 text_merges=TEXT_MERGES,
                 src=SRC, export=EXPORT, parsed_full_path=PARSED_FULL)
