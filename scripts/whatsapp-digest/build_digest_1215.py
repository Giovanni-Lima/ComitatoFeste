#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Digest del 2026-12-15 — solo dati di curatela, logica comune in digest_lib.py.

Finestra 09:35-18:39 (giornata completa, nessun media). Sintesi
dell'incontro con la Confraternita di Sant'Antonio (festa del 17
gennaio, decisione in mano a don Enzo); conteggio delle cartelle della
tombola acquistate; consegna di calze a Ugo Trinchini e organizzazione
di una sessione serale di confezionamento per il 16/12. Nessuna
menzione di Giovanni Lima.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from digest_lib import build_digest

DATE = "2026-12-15"

CURATED = {
    ("09:35", "Ilenia Piccozzi"): ("info",
        "Comunica che stanno andando a confezionare le calze della "
        "Befana: chi vuole può raggiungerli."),
    ("11:41", "Emilio Caniglia"): ("info",
        "Sintesi dell'incontro con la Confraternita di Sant'Antonio di "
        "lunedì 14 dicembre: l'organizzazione della festa, che cade il "
        "17 gennaio, è ancora da definire, sarà don Enzo a decidere su "
        "tutto. Qualora fosse il Comitato ad organizzarla, la "
        "Confraternita ha esortato a dare importanza soprattutto "
        "all'aspetto religioso (cerimonia, addobbi religiosi, spari) e "
        "non solo a quello folcloristico. Il Comitato ha rassicurato "
        "la Confraternita: gli spari sono già stati preventivati "
        "(anche per Sant'Antonio), così come la banda, ed è già "
        "pronto. Seguirà un incontro nel 2027."),
}

MEDIA_OVERRIDES = {}

TEXT_MERGES = [
    {
        "anchor_time": "11:53", "anchor_sender": "Luca Cicchelli",
        "type": "domanda",
        "text": (
            "Luca chiede quando si inizierà a girare per raccogliere "
            "le offerte, sia porta a porta sia con il banchetto in "
            "piazza; Emilio ribadisce che sarà don Enzo a decidere "
            "tutto (prima se affidare l'organizzazione al Comitato, "
            "poi le modalità) — gli ha riportato la sintesi "
            "dell'incontro con la Confraternita; il Comitato è già "
            "pronto, si vedrà."
        ),
        "members": [
            ["11:53", "Luca Cicchelli"], ["12:01", "Emilio Caniglia"],
        ],
    },
    {
        "anchor_time": "14:06", "anchor_sender": "Costance Rossi",
        "type": "domanda",
        "text": (
            "Costance chiede quante cartelle della tombola sono state "
            "acquistate; Alessandro risponde: 3 pacchi da 600 cartelle "
            "ciascuno (1800 in totale)."
        ),
        "members": [
            ["14:06", "Costance Rossi"], ["14:08", "Alessandro Di Benedetto"],
        ],
    },
    {
        "anchor_time": "15:39", "anchor_sender": "Ugo Trinchini",
        "type": "info",
        "text": (
            "Ugo chiede se si può avere un'ottantina di calze da "
            "consegnare al più presto; Tina riferisce che ce ne sono "
            "circa 270 già pronte, disponibile a farne altre giovedì "
            "mattina se serve. Si organizzano per il ritiro in "
            "giornata: le calze stanno dietro al bancone, tranne 60 "
            "già chiuse riservate al marito di Tina."
        ),
        "members": [
            ["15:39", "Ugo Trinchini"], ["15:42", "Tina Giarrante"],
            ["15:45", "Tina Giarrante"], ["15:46", "Ugo Trinchini"],
            ["15:47", "Tina Giarrante"], ["15:49", "Ugo Trinchini"],
        ],
    },
    {
        "anchor_time": "17:05", "anchor_sender": "Gilda Di Iulio",
        "type": "info",
        "text": (
            "Gilda segnala che il blocchetto di tagliandini di Daniele "
            "è stato venduto: a loro ne servirebbero altri 45 (i "
            "restanti 5 si ritirano in piazza). Chiede se in sede per "
            "le calze si va solo di mattina, potendo lei dare una mano "
            "solo nel tardo pomeriggio o la sera; Antonio chiarisce che "
            "chi è disponibile può andare anche la sera, ci si accorda "
            "di volta in volta sul gruppo."
        ),
        "members": [
            ["17:05", "Gilda Di Iulio"], ["17:08", "Gilda Di Iulio"],
            ["17:09", "Gilda Di Iulio"], ["17:10", "Antonio Aceto"],
            ["17:11", "Antonio Aceto"],
        ],
    },
    {
        "anchor_time": "17:19", "anchor_sender": "Gilda Di Iulio",
        "type": "domanda",
        "text": (
            "Gilda chiede chi si sta occupando di raccogliere i "
            "blocchetti di tagliandini venduti e i relativi incassi, "
            "per poter consegnare anche il suo."
        ),
        "members": [["17:19", "Gilda Di Iulio"]],
    },
    {
        "anchor_time": "17:24", "anchor_sender": "Valentina D'Arcadia",
        "type": "info",
        "text": (
            "Valentina si offre di venire giovedì pomeriggio (a San "
            "Benedetto dalle 15 circa) per aiutare a confezionare le "
            "calze; chiede anche un blocchetto e/o alcune calze, avendo "
            "venduto qualche tagliandino."
        ),
        "members": [["17:24", "Valentina D'Arcadia"]],
    },
    {
        "anchor_time": "17:31", "anchor_sender": "Tina Giarrante",
        "type": "info",
        "text": (
            "Tina spiega il procedimento: ripiegare le calze e "
            "attaccare i bollini ai cartoncini è la parte più lunga, "
            "poi riempirle e chiuderle è rapido. Si raccolgono le "
            "disponibilità per i prossimi giorni: Costance (domani da "
            "tardo pomeriggio, giovedì pomeriggio/sera, venerdì "
            "mattina/pomeriggio), Antonio (giovedì e venerdì mattina), "
            "Ugo (la sera). Ilenia propone di vedersi domani sera "
            "(16/12) alle 21: confermano Costance, Ugo, Gilda, "
            "Antonella e Costantino (dopo le 21); Alessandra Simonetti "
            "si corregge, non può perché è il compleanno del figlio."
        ),
        "members": [
            ["17:31", "Tina Giarrante"], ["17:32", "Tina Giarrante"],
            ["17:32", "Costance Rossi"], ["17:33", "Costance Rossi"],
            ["17:37", "Antonio Aceto"], ["17:53", "Ugo Trinchini"],
            ["17:59", "Ilenia Piccozzi"], ["18:00", "Costance Rossi"],
            ["18:00", "Ugo Trinchini"], ["18:00", "Ilenia Piccozzi"],
            ["18:02", "Alessandra Simonetti"], ["18:02", "Gilda Di Iulio"],
            ["18:03", "Alessandra Simonetti"], ["18:03", "Alessandra Simonetti"],
            ["18:03", "Antonella Profeta"], ["18:39", "Costantino Mariani"],
        ],
    },
]

if __name__ == "__main__":
    build_digest(DATE, CURATED, MEDIA_OVERRIDES, text_merges=TEXT_MERGES)
