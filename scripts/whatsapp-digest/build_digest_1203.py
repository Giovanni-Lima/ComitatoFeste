#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Digest del 2026-12-03 — solo dati di curatela, logica comune in digest_lib.py.

Finestra 14:00-16:13 (export Dropbox delle 16:27, giornata ancora in
corso). Si aggiorna ulteriormente l'elenco coppie per l'incontro
sponsorizzato di venerdì 4 dicembre; Emilio convoca per stasera un
incontro con un'azienda pirotecnica per spari e fuochi d'artificio;
Valentina porta a San Benedetto dei Marsi parte dei prodotti per il
riempimento delle calze della Befana.

Sera (17:33-21:55, aggiornata con l'export del 5/12 delle 22:00): Ugo ha
sentito Gianvito per il menù bambini a Capodanno (se i bambini sono tanti
potrebbero stare nella stanza sotto) ed Emanuele ricorda che entro il 23 servono
tutti i soldi e il numero preciso di adulti e bambini; Costantino porta anche
Alexa all'incontro dei materassi di domani. Nessuna menzione di Giovanni Lima.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from digest_lib import build_digest

DATE = "2026-12-03"


def _skip_duplicate_resend(time_, fname):
    # IMG-20261203-WA0007.jpg (14:42, Alessandra Toracchio) è un reinvio
    # identico dell'elenco coppie già condiviso da Emilio alle 14:00
    # (IMG-20261203-WA0006.jpg): nessuna informazione nuova, si scarta.
    return (time_, fname) == ("14:42", "IMG-20261203-WA0007.jpg")


CURATED = {
    ("21:55", "Costantino Mariani"): ("info",
        "Per l'incontro dei materassi: domani viene anche Alexa con lui."),
    ("14:36", "Tina Giarrante"): ("info",
        "Si rende disponibile per l'incontro sponsorizzato di domani "
        "sera (4 dicembre), se serve."),
    ("15:40", "Emilio Caniglia"): ("info",
        "Comunica che questa sera, ore 21 in sede, ci sarà un incontro "
        "con un'azienda pirotecnica per spari e fuochi d'artificio; "
        "chi vuole può presenziare."),
    ("15:43", "Valentina D'Arcadia"): ("domanda",
        "Sta portando a San Benedetto dei Marsi una parte del carico "
        "di prodotti per il riempimento delle calze della Befana (vedi "
        "foto) e chiede chi ha le chiavi della sede per scaricare "
        "direttamente lì, dovendo poi rientrare prima di cena."),
    ("15:44", "Antonio Sabatini"): ("info",
        "Si rende disponibile ad aprire la sede, chiedendo a Valentina "
        "di avvisarlo quando arriva."),
    ("16:13", "Ilenia Piccozzi"): ("domanda",
        "Chiede di essere avvisata quando qualcuno è in sede, perché "
        "deve riprendere la busta dei giochi."),
}

MEDIA_OVERRIDES = {
    (DATE, "14:00", "Emilio Caniglia", "IMG-20261203-WA0006.jpg"):
        "Elenco coppie aggiornato per l'incontro sponsorizzato di "
        "venerdì 4 dicembre: 15 coppie complete (ultima aggiunta "
        "Andrea/Rossella); chiede se c'è qualcun altro disponibile per "
        "domani sera.",
    (DATE, "15:41", "Valentina D'Arcadia", "IMG-20261203-WA0008.jpg"):
        "Foto del bagagliaio dell'auto carico di scatoloni di prodotti "
        "(biscotti Kinder, Barilla, cioccolatini Riko) per il "
        "riempimento delle calze della Befana.",
    (DATE, "15:41", "Valentina D'Arcadia", "IMG-20261203-WA0009.jpg"):
        "Altra foto degli scatoloni di prodotti caricati in auto.",
}

TEXT_MERGES = [
    {
        "anchor_time": "17:33", "anchor_sender": "Ugo Trinchini",
        "type": "info",
        "text": (
            "Ugo è passato da Gianvito: il menù bambino per Capodanno si può "
            "fare; se i ragazzini con il menù bambino sono tanti, per "
            "questioni di logistica potrebbe metterli nella stanza sotto, "
            "se sono pochi anche sopra. Emanuele: si valuterà man mano con "
            "le prenotazioni; a chi gli scrive dice che entro il 23 servono "
            "tutti i soldi e il numero preciso di adulti e bambini, così "
            "Gianvito si può organizzare."
        ),
        "members": [["17:33", "Ugo Trinchini"], ["17:55", "Emanuele Sciarra"]],
    },
]

if __name__ == "__main__":
    build_digest(DATE, CURATED, MEDIA_OVERRIDES, text_merges=TEXT_MERGES,
                 extra_skip_media=_skip_duplicate_resend,
                 extra_skip_label="reinvii duplicati scartati")
