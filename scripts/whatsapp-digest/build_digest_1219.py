#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Digest del 2026-12-19 — solo dati di curatela, logica comune in digest_lib.py.

Finestra 09:41-13:11 (export Dropbox delle 13:38, giornata ancora in
corso). Richieste mattutine di calze/prevendite e chiavi della sede;
ricerca di ghirlande per il tabellone; richiesta urgente di Emilio sul
conteggio delle vendite delle calze; scambio di prevendite tra Gilda,
Dante e Ugo. Nessuna menzione di Giovanni Lima.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from digest_lib import build_digest

DATE = "2026-12-19"

CURATED = {}

MEDIA_OVERRIDES = {
    (DATE, "10:36", "Serena Di Stefano", "IMG-20261219-WA0015.jpg"): (
        "Foto di ghirlande natalizie oro, argento e rosso, proposte "
        "per il tabellone."),
    (DATE, "10:45", "Serena Di Stefano", "IMG-20261219-WA0017.jpg"): (
        "Foto di un'altra ghirlanda verde e bianca, appesa a una "
        "porta."),
}

AUDIO_CURATED = {
    ("2026-12-19", "11:54", "Dante Caniglia", "PTT-20261219-WA0016.opus"): ("info",
        "Chiede 9 calze, di cui 6 corrispondenti ai biglietti già "
        "presi; chiede come comportarsi per toglierle subito dal "
        "pensiero."),
    ("2026-12-19", "13:06", "Dante Caniglia", "PTT-20261219-WA0018.opus"): ("info",
        "Si scusa per il ritardo (era al lavoro) e segnala che c'è "
        "qualche problema, non meglio specificato."),
    ("2026-12-19", "13:06", "Ugo Trinchini", "PTT-20261219-WA0019.opus"): ("info",
        "Conferma che va bene, chiede a Dante dove recapitare le "
        "calze (da Carletto o da Mara)."),
    ("2026-12-19", "13:07", "Dante Caniglia", "PTT-20261219-WA0020.opus"): ("info",
        "Conferma che in 3-4 minuti risolvono."),
}

TEXT_MERGES = [
    {
        "anchor_time": "09:41", "anchor_sender": "Antonio Aceto",
        "type": "info",
        "text": (
            "Antonio Aceto, scusandosi per non essere riuscito a "
            "passare ieri (ha fatto tardi a lavoro), chiede 11 calze "
            "e 3 prevendite a chi può aiutarlo; Ilenia risponde che "
            "Costance ha 2 blocchetti. Più tardi Antonio chiede anche "
            "se qualcuno con le chiavi può aprirgli la sede prima di "
            "pranzo per prendere le calze; Tina risponde che le "
            "chiavi di Ilenia le ha Alessandro, e che loro andrebbero "
            "forse nel primo pomeriggio; Antonio insiste che a lui "
            "servono prima di pranzo, poi chiede se può andare a "
            "ritirare le chiavi da qualcuno e poi riportargliele; "
            "Elvis gli offre le proprie, non potendo uscire lui "
            "stesso, invitandolo a chiamarlo per sapere dove passare; "
            "Antonio accetta."
        ),
        "members": [
            ["09:41", "Antonio Aceto"], ["10:15", "Ilenia Piccozzi"],
            ["10:59", "Antonio Aceto"], ["11:00", "Tina Giarrante"],
            ["11:01", "Antonio Aceto"], ["11:23", "Antonio Aceto"],
            ["11:24", "Elvis Ippoliti"], ["11:24", "Antonio Aceto"],
            ["11:25", "Elvis Ippoliti"],
        ],
    },
    {
        "anchor_time": "10:33", "anchor_sender": "Ilenia Piccozzi",
        "type": "domanda",
        "text": (
            "Ilenia chiede se qualcuno ha a disposizione almeno altre "
            "2-3 ghirlande (di qualsiasi colore) per sistemare oggi "
            "il tabellone, avendone solo 2 blu; Serena posta la foto "
            "di ghirlande dorate/argento/rosse che ha disponibili, "
            "chiedendo conferma se sono il tipo giusto; Tina pensa "
            "possano andare bene comunque; Serena posta anche la foto "
            "di un'altra ghirlanda verde/bianca, chiedendo se va "
            "bene; Tina conferma che \"tutto fa brodo\"."
        ),
        "members": [
            ["10:33", "Ilenia Piccozzi"], ["10:37", "Serena Di Stefano"],
            ["10:37", "Tina Giarrante"], ["10:42", "Ilenia Piccozzi"],
            ["10:45", "Serena Di Stefano"], ["10:46", "Tina Giarrante"],
            ["10:53", "Ilenia Piccozzi"],
        ],
    },
    {
        "anchor_time": "10:44", "anchor_sender": "Emilio Caniglia",
        "type": "info",
        "text": (
            "Emilio chiede con urgenza, in privato, un aggiornamento "
            "sulle vendite delle calze della Befana ai responsabili "
            "dei blocchetti (Costance, Serena, Alessandra Toracchio, "
            "Costantino, Antonio Aceto, Ugo, Alessandra Simonetti): "
            "molti blocchetti sono già rientrati, solo 9 restano fuori "
            "(con i rispettivi nomi segnati); ha bisogno di sapere "
            "quante prevendite restano, perché ci sono prenotazioni "
            "da smistare sui blocchetti non ancora rientrati, e fissa "
            "il messaggio. Serena risponde che aggiornerà appena "
            "scende al bar; Costance che aggiornerà nel pomeriggio."
        ),
        "members": [
            ["10:44", "Emilio Caniglia"], ["10:46", "Serena Di Stefano"],
            ["10:46", "Costance Rossi"],
        ],
    },
    {
        "anchor_time": "12:44", "anchor_sender": "Gilda Di Iulio",
        "type": "info",
        "text": (
            "Gilda segnala che le servono 2 calze, già pagate da chi "
            "le ha richieste, senza prevendita associata. Ugo "
            "propone di staccare le 2 prevendite di Gilda dal proprio "
            "blocchetto, e lo stesso per le 9 prevendite di Dante, "
            "chiedendo conferma a Emilio. Dante, in due vocali, "
            "spiega di essere stato impegnato a lavoro e di avere "
            "qualche problema (non meglio specificato), poi conferma "
            "rapidamente di poter chiudere in pochi minuti; Ugo, a "
            "voce, chiede a Dante dove recapitargliele (da Carletto o "
            "da Mara) e conferma di staccare le prevendite, segnando "
            "che i 10 euro restano in mano a Gilda; Gilda conferma "
            "che si vedranno per saldare."
        ),
        "members": [
            ["12:44", "Gilda Di Iulio"], ["13:05", "Ugo Trinchini"],
            ["13:07", "Ugo Trinchini"], ["13:08", "Gilda Di Iulio"],
            ["13:09", "Ugo Trinchini"], ["13:11", "Gilda Di Iulio"],
        ],
    },
]

if __name__ == "__main__":
    build_digest(DATE, CURATED, MEDIA_OVERRIDES, audio_curated=AUDIO_CURATED,
                 text_merges=TEXT_MERGES)
