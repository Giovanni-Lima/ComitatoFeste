#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Digest del 2026-12-09 — solo dati di curatela, logica comune in digest_lib.py.

Finestra 10:15-22:18 (giornata completa): blocchetti di tagliandini
delle calze della Befana, arrivo delle calze (foto delle scatole) e
organizzazione del confezionamento (100 calze da avere pronte per
domenica per Maurone), bloccato in attesa della merce mancante di
Dolfood — Emilio andrà a ritirarla di persona l'indomani. Discussione
sulla richiesta di una cliente sui prodotti senza glutine, risolta con
un "no" per non prendersi responsabilità non verificabili. Chiusura
con il solito giro su chi è passato da Gianvito per il menù di
Capodanno. Nessuna menzione di Giovanni Lima.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from digest_lib import build_digest

DATE = "2026-12-09"

CURATED = {
    ("10:15", "Ilenia Piccozzi"): ("domanda",
        "Chiede chi ha un blocchetto di tagliandini delle calze della "
        "Befana, per iniziare a venderli a scuola."),
    ("10:42", "Antonio Sabatini"): ("info",
        "Risponde: gli restano 20 tagliandini; un blocchetto intero lo "
        "ha preso Daniele Boscolo, per venderlo in magazzino con "
        "l'aiuto di Gilda ed Eliza. Altri non ce ne sono, si è in "
        "attesa dei nuovi."),
    ("11:24", "Costance Rossi"): ("info",
        "Aggiunge di avere a casa un blocchetto di tagliandini già "
        "iniziato."),
}

MEDIA_OVERRIDES = {
    (DATE, "16:45", "Antonio Sabatini", "IMG-20261209-WA0002.jpg"):
        "Foto delle scatole con le calze della Befana appena arrivate.",
}

TEXT_MERGES = [
    {
        "anchor_time": "16:46", "anchor_sender": "Elvis Ippoliti",
        "type": "info",
        "text": (
            "Elvis ricorda che per domenica servono 100 calze pronte "
            "per Maurone. Antonio Aceto si rende disponibile a "
            "confezionarle sia stasera che l'indomani mattina; Tina "
            "Giarrante e Ilenia Piccozzi preferirebbero iniziare al "
            "mattino, non appena arriva tutta la merce mancante. "
            "Antonio Sabatini conferma che manca ancora la merce di "
            "Dolfood. Emilio Caniglia si impegna a passare da Dolfood "
            "l'indomani per prendere i prodotti mancanti, con Antonio "
            "Aceto che si offre di accompagnarlo."
        ),
        "members": [
            ["16:46", "Elvis Ippoliti"], ["16:46", "Serena Di Stefano"],
            ["16:51", "Antonio Aceto"], ["16:57", "Tina Giarrante"],
            ["16:59", "Antonio Aceto"], ["17:02", "Ilenia Piccozzi"],
            ["17:04", "Ilenia Piccozzi"], ["17:05", "Antonio Sabatini"],
            ["17:10", "Antonio Aceto"], ["17:15", "Emilio Caniglia"],
            ["17:16", "Antonio Aceto"],
        ],
    },
    {
        "anchor_time": "17:44", "anchor_sender": "Gilda Di Iulio",
        "type": "domanda",
        "text": (
            "Riferisce che una cliente ha chiesto se nella calza ci "
            "sono prodotti senza glutine. Serena Di Stefano pensa che "
            "al massimo ci siano poche caramelle adatte (tipo quelle "
            "di Lupo Alberto); Elvis propone di rispondere direttamente "
            "di no, per non prendersi una responsabilità non "
            "verificabile. Gilda concorda e riferisce la risposta alla "
            "cliente."
        ),
        "members": [
            ["17:44", "Gilda Di Iulio"], ["18:02", "Serena Di Stefano"],
            ["18:03", "Elvis Ippoliti"], ["18:04", "Gilda Di Iulio"],
            ["18:05", "Gilda Di Iulio"], ["18:17", "Gilda Di Iulio"],
        ],
    },
    {
        "anchor_time": "21:07", "anchor_sender": "Cesare Raglione",
        "type": "domanda",
        "text": (
            "Chiede se qualcuno è andato da Teresa per il menù; "
            "Emanuele Sciarra risponde che oggi Ugo è passato al "
            "ristorante Ragno ma era chiuso, ha poi chiamato Gianvito "
            "che ha detto che farà sapere il menù l'indomani."
        ),
        "members": [
            ["21:07", "Cesare Raglione"], ["21:14", "Emanuele Sciarra"],
            ["22:18", "Cesare Raglione"],
        ],
    },
]

AUDIO_MERGES = [
    {
        "anchor_time": "17:03", "anchor_sender": "Serena Di Stefano",
        "type": "info",
        "text": (
            "Serena, in due vocali, chiede conferma che non si possa "
            "ancora iniziare a confezionare le calze perché manca la "
            "merce di Dolfood, e avverte che se l'ordine non verrà "
            "fatto l'indomani andrà ritirata di persona."
        ),
        "members": ["PTT-20261209-WA0003.opus", "PTT-20261209-WA0004.opus"],
    },
    {
        "anchor_time": "18:04", "anchor_sender": "Emanuele Sciarra",
        "type": "info",
        "text": (
            "Emanuele, in due vocali, spiega che da Dolfood i prodotti "
            "mostrati contenevano comunque glutine: mescolarli con gli "
            "altri negli stessi confezionamenti monoporzione non "
            "permetterebbe di garantire con certezza l'assenza di "
            "glutine, per questo è meglio escludere la garanzia."
        ),
        "members": ["PTT-20261209-WA0006.opus", "PTT-20261209-WA0007.opus"],
    },
]

AUDIO_CURATED = {
    (DATE, "18:16", "Barbara Rizio", "PTT-20261209-WA0008.opus"): ("info",
        "Ricorda che l'anno scorso le classi '85 e '86 avevano calze "
        "senza glutine (una trentina), e suggerisce di chiedere a "
        "Cassandra conferma e quante ne avessero vendute."),
}

if __name__ == "__main__":
    build_digest(
        DATE, CURATED, MEDIA_OVERRIDES,
        text_merges=TEXT_MERGES,
        audio_merges=AUDIO_MERGES,
        audio_curated=AUDIO_CURATED,
    )
