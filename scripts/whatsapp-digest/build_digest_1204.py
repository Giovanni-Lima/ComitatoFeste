#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Digest del 2026-12-04 — solo dati di curatela, logica comune in digest_lib.py.

Finestra 10:53-20:21 (export Dropbox del 5/12 delle 22:00). Giorno della
dimostrazione di materassi (ore 21, Sala Consiliare). Valentina propone il testo
del post; dopo alcune bozze (l'immagine degli orsetti di Valentina, la locandina
blu di Emilio, le versioni di Dante con la data sbagliata) si pubblica la
locandina di Dante corretta con "venerdì 4 dicembre, oggi" e "senza impegno
all'acquisto"; nel digest resta solo la versione definitiva. L'elenco delle
coppie cresce fino al numero raggiunto (con ulteriori aggiunte in giornata).
Organizzazione del buffet (torta rustica, ciarancelle, tramezzini, Coca-Cola) e
dell'apertura della sede; Ilenia chiede il menù di Capodanno per chi vuole
prenotare (Teresa contatterà il gruppo per definirlo); Luca propone un'anteprima
delle calze della Befana allo stand dell'accensione dell'albero. Battute e
vocali di scherzo sono rumore. Nessuna menzione di Giovanni Lima.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from digest_lib import build_digest

DATE = "2026-12-04"

CURATED = {
    ("11:54", "Alessandra Toracchio"): ("info",
        "Aggiunge la coppia Marco e Antonella per stasera."),
    ("13:00", "Emanuele Sciarra"): ("info",
        "Ha pubblicato il post con la locandina."),
    ("13:45", "Costance Rossi"): ("info",
        "Chiede di aggiungere Mario e Patrizia."),
    ("15:38", "Giacomo Gentile"): ("info",
        "Non crede di farcela per stasera; ha avvisato Antonio Sabatini in "
        "mattinata."),
}

AUDIO_CURATED = {
    (DATE, "11:54", "Dante Caniglia", "PTT-20261204-WA0005.opus"): ("rumore", ""),
    (DATE, "15:39", "Elvis Ippoliti", "PTT-20261204-WA0012.opus"): ("rumore", ""),
    (DATE, "15:24", "Luca Cicchelli", "PTT-20261204-WA0011.opus"): ("proposta",
        "Propone, per le calze della Befana che si consegneranno il 6 "
        "gennaio, un'anteprima allo stand dell'accensione dell'albero di "
        "martedì, per far vedere alla gente com'è la calza e invogliarla a "
        "comprarla (\"la gente compra con gli occhi\"). Ilenia risponde "
        "scherzando che è meglio di no: se poi non piacciono, non le "
        "comprano."),
}

TEXT_MERGES = [
    {
        "anchor_time": "10:53", "anchor_sender": "Valentina D'Arcadia",
        "type": "proposta",
        "text": (
            "Valentina chiede come si è messi con le coppie per stasera e "
            "propone un post sulla pagina del gruppo, poi lo scrive per chi "
            "può copiarlo sui social: \"Hey, tu! Ultimamente ti alzi già "
            "stanco? Dormi male? Non prendertela più con la persona accanto a "
            "te, ma fai un salto da noi stasera! La classe 1987 organizza una "
            "dimostrazione per la vendita di materassi d'eccellenza. "
            "Affrettati!! Ultimi posti a disposizione per poter partecipare e "
            "ricorda che se si dorme bene si vive meglio. Contattaci per "
            "prenotare e/o altre info. Sala Consiliare presso il Comune di "
            "San Benedetto dei Marsi, 04 dicembre dalle ore 21:00. Ti "
            "aspettiamo! Non mancare!\", suggerendo di aggiungere una foto "
            "con il logo. Emilio approva."
        ),
        "members": [["10:53", "Valentina D'Arcadia"], ["11:06", "Emilio Caniglia"],
                    ["11:06", "Valentina D'Arcadia"], ["11:17", "Valentina D'Arcadia"]],
    },
    {
        "anchor_time": "11:33", "anchor_sender": "Emanuele Sciarra",
        "type": "decisione",
        "text": (
            "Scelta della locandina per il post: Emanuele si offre di "
            "pubblicare e aspetta indicazioni; Valentina ritira la sua "
            "immagine, Dante prepara un'immagine e poi la locandina, Emilio "
            "ne propone una blu e chiede di specificare che non c'è "
            "l'impegno ad acquistare. Valentina trova più bella la blu ma "
            "carina l'immagine di Dante; Emilio decide: \"vai con quella di "
            "Dante\", con la dicitura senza impegno all'acquisto. Valentina "
            "fa correggere la data in venerdì 4 dicembre (non giovedì) e "
            "Aceto suggerisce \"ti aspettiamo stasera, venerdì 04 "
            "dicembre\", perché si capisca che è stasera; Dante gira la "
            "versione corretta con \"oggi\"."
        ),
        "members": [
            ["11:33", "Emanuele Sciarra"], ["11:38", "Valentina D'Arcadia"],
            ["11:51", "Valentina D'Arcadia"], ["11:55", "Emilio Caniglia"],
            ["11:57", "Valentina D'Arcadia"], ["11:57", "Dante Caniglia"],
            ["11:58", "Emanuele Sciarra"], ["11:59", "Valentina D'Arcadia"],
            ["11:59", "Dante Caniglia"], ["12:00", "Emanuele Sciarra"],
            ["12:00", "Dante Caniglia"], ["12:02", "Valentina D'Arcadia"],
            ["12:05", "Emilio Caniglia"], ["12:06", "Dante Caniglia"],
            ["12:06", "Valentina D'Arcadia"], ["12:07", "Emilio Caniglia"],
            ["12:07", "Valentina D'Arcadia"], ["12:09", "Dante Caniglia"],
            ["12:10", "Valentina D'Arcadia"], ["12:11", "Dante Caniglia"],
            ["12:12", "Valentina D'Arcadia"], ["12:12", "Dante Caniglia"],
            ["12:15", "Emanuele Sciarra"], ["12:18", "Dante Caniglia"],
            ["12:21", "Antonio Aceto"], ["12:24", "Antonio Aceto"],
        ],
    },
    {
        "anchor_time": "11:36", "anchor_sender": "Serena Di Stefano",
        "type": "domanda",
        "text": (
            "Per il buffet di stasera Serena prepara una torta rustica e "
            "chiede dove portarla; Ilenia porta le ciarancelle."
        ),
        "members": [["11:36", "Serena Di Stefano"], ["11:37", "Ilenia Piccozzi"]],
    },
    {
        "anchor_time": "13:39", "anchor_sender": "Ilenia Piccozzi",
        "type": "domanda",
        "text": (
            "Ilenia chiede il menù di Capodanno, perché chi vuole prenotare "
            "lo vuole sapere (anche Leda con i suoi amici). Ugo: Teresa "
            "contatterà il gruppo la settimana prossima per fare il menù "
            "insieme."
        ),
        "members": [["13:39", "Ilenia Piccozzi"], ["13:40", "Ilenia Piccozzi"],
                    ["14:00", "Ugo Trinchini"], ["14:24", "Ilenia Piccozzi"],
                    ["14:25", "Ilenia Piccozzi"]],
    },
    {
        "anchor_time": "17:19", "anchor_sender": "Costance Rossi",
        "type": "domanda",
        "text": (
            "Costance chiede se l'appuntamento è alle 21 stasera; Emilio "
            "conferma."
        ),
        "members": [["17:19", "Costance Rossi"], ["17:49", "Emilio Caniglia"]],
    },
    {
        "anchor_time": "19:04", "anchor_sender": "Serena Di Stefano",
        "type": "info",
        "text": (
            "Serena stasera non viene e chiede dove lasciare la torta "
            "rustica: Tina e Ilenia passano a prenderla al bar prima di "
            "andare. Elvis chiede se bastano 2 Coca-Cola e Sabatini conferma; "
            "Alessandra ha preparato i tramezzini."
        ),
        "members": [["19:04", "Serena Di Stefano"], ["19:12", "Tina Giarrante"],
                    ["19:12", "Elvis Ippoliti"], ["19:13", "Antonio Sabatini"],
                    ["19:25", "Serena Di Stefano"], ["19:26", "Alessandra Toracchio"]],
    },
    {
        "anchor_time": "20:08", "anchor_sender": "Alessandra Toracchio",
        "type": "domanda",
        "text": (
            "Alessandra chiede se qualcuno le apre la sede verso le 20:50 per "
            "lasciare un bel po' di cose: passa Antonio Sabatini. Ilenia "
            "chiede di essere aspettata per lasciare i premi ripresi, e "
            "anche Costance, se fa in tempo, porta quelli presi con "
            "Alessandra."
        ),
        "members": [["20:08", "Alessandra Toracchio"], ["20:13", "Antonio Sabatini"],
                    ["20:15", "Alessandra Toracchio"], ["20:16", "Ilenia Piccozzi"],
                    ["20:20", "Alessandra Toracchio"], ["20:21", "Costance Rossi"]],
    },
]

MEDIA_OVERRIDES = {
    (DATE, "11:05", "Emilio Caniglia", "IMG-20261204-WA0002.jpg"):
        "Elenco coppie aggiornato (tabella \"COPPIE\" M/F): 15 coppie "
        "complete, più Tina e Alessandra T. ancora senza partner.",
    (DATE, "12:23", "Dante Caniglia", "IMG-20261204-WA0009.jpg"):
        "Locandina definitiva pubblicata: \"Hey, tu! Ultimamente ti alzi già "
        "stanco? Dormi male? Dormi bene, vivi meglio!\" - la classe 1987 "
        "presenta la dimostrazione per la vendita di materassi d'eccellenza, "
        "oggi venerdì 4 dicembre ore 21:00, Sala Consiliare del Comune di San "
        "Benedetto dei Marsi; ultimi posti disponibili, contattaci per "
        "prenotare, senza impegno all'acquisto.",
    (DATE, "15:15", "Emilio Caniglia", "IMG-20261205-WA0002.jpg"):
        "\"Numero coppie raggiunto\": elenco aggiornato con 19 coppie.",
    (DATE, "17:49", "Emilio Caniglia", "IMG-20261204-WA0020.jpg"):
        "Elenco aggiornato con 18 coppie; Emilio scrive che chi può "
        "aggiungersi da solo o in coppia è ben accetto, perché potrebbe "
        "mancare qualcuno.",
}

# Bozze superate della locandina/immagine del post (regola sulle iterazioni di
# design: resta solo la versione definitiva, WA0009): WA0003 immagine degli
# orsetti ritirata da Valentina, WA0004 immagine di Dante poi usata nella
# locandina, WA0006 locandina blu di Emilio non scelta, WA0007/WA0008 versioni
# di Dante con data sbagliata o senza "oggi", WA0010 screenshot del post già
# pubblicato (stessa locandina).
_SKIP_FILES = {
    "IMG-20261204-WA0003.jpg", "IMG-20261204-WA0004.jpg",
    "IMG-20261204-WA0006.jpg", "IMG-20261204-WA0007.jpg",
    "IMG-20261204-WA0008.jpg", "IMG-20261204-WA0010.jpg",
}


def _extra_skip(time_, fname):
    return fname in _SKIP_FILES


if __name__ == "__main__":
    build_digest(DATE, CURATED, MEDIA_OVERRIDES, audio_curated=AUDIO_CURATED,
                 text_merges=TEXT_MERGES, extra_skip_media=_extra_skip,
                 extra_skip_label="bozze locandina superate")
