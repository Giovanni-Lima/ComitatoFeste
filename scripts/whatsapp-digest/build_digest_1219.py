#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Digest del 2026-12-19 — solo dati di curatela, logica comune in digest_lib.py.

Giornata completa, 09:41-22:21 (export Dropbox del 19/12 ore 23:53, solo
testo: niente media in questa finestra, cfr. nota "export solo testo" in
CLAUDE.md). Richieste mattutine di calze/prevendite e chiavi della sede;
ricerca di ghirlande per il tabellone; richiesta urgente di Emilio sul
conteggio delle vendite delle calze, con gli aggiornamenti dei blocchetti
nel pomeriggio; problema dei numeri del tabellone della Tombolata (puntine
scartate, si decide per i post-it); riepilogo serale di Emilio: oltre 900
calze vendute, oltre 180 prenotazioni per Capodanno. Nessuna menzione di
Giovanni Lima.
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
    {
        "anchor_time": "13:47", "anchor_sender": "Costantino Mariani",
        "type": "info",
        "text": (
            "Seguono nel pomeriggio gli aggiornamenti privati "
            "richiesti da Emilio sulle vendite delle calze della "
            "Befana: Costantino Mariani riferisce di averne ancora "
            "una decina; Valentina D'Arcadia chiede quante ne restino "
            "disponibili in sede, segnalando di averne vendute 60 dal "
            "proprio blocchetto (16 senza staccare il tagliandino) e "
            "di averne bisogno di un'altra ventina; Serena Di Stefano "
            "riporta che dal suo blocchetto sono state vendute 7 "
            "calze e altre 5 sono prenotate (tagliandino non ancora "
            "staccato perché deve ricevere i soldi); Alessandra "
            "Toracchio riferisce di averne vendute 8 e di averne "
            "altre 30 prenotate."
        ),
        "members": [
            ["13:47", "Costantino Mariani"], ["14:12", "Valentina D'Arcadia"],
            ["14:13", "Valentina D'Arcadia"], ["14:18", "Valentina D'Arcadia"],
            ["14:52", "Serena Di Stefano"], ["18:22", "Alessandra Toracchio"],
        ],
    },
    {
        "anchor_time": "14:11", "anchor_sender": "Costance Rossi",
        "type": "info",
        "text": (
            "Costance Rossi avvisa Ugo Trinchini che la consegna "
            "della dolciaria (i dolciumi per le calze) gli verrà "
            "portata tutta lunedì."
        ),
        "members": [
            ["14:11", "Costance Rossi"],
        ],
    },
    {
        "anchor_time": "14:27", "anchor_sender": "Costance Rossi",
        "type": "decisione",
        "text": (
            "Per i numeri del tabellone della Tombolata il gruppo "
            "scarta prima le puntine proposte da Nonno Livio (non si "
            "infilano) e poi il bioadesivo (rischia di strappare i "
            "numeri e di rovinare ulteriormente il tabellone, già "
            "danneggiato dal nastro usato negli anni scorsi); Dante "
            "Caniglia propone i fogliettini adesivi usati dal "
            "comitato dell'85, e si decide di usare i post-it, più "
            "delicati e rimovibili per lasciare il tabellone in "
            "condizioni migliori al prossimo comitato."
        ),
        "members": [
            ["14:27", "Costance Rossi"], ["14:28", "Costance Rossi"],
            ["14:28", "Ilenia Piccozzi"], ["15:38", "Alessandra Toracchio"],
            ["15:39", "Alessandra Toracchio"], ["15:41", "Costance Rossi"],
            ["15:56", "Alessandra Toracchio"], ["16:21", "Dante Caniglia"],
            ["16:22", "Dante Caniglia"], ["16:22", "Costance Rossi"],
            ["18:55", "Cesare Raglione"], ["18:57", "Cesare Raglione"],
            ["18:58", "Cesare Raglione"], ["19:01", "Costance Rossi"],
            ["19:04", "Costance Rossi"],
        ],
    },
    {
        "anchor_time": "18:41", "anchor_sender": "Serena Di Stefano",
        "type": "info",
        "text": (
            "Serena Di Stefano riferisce che domenica \"Paperone\" "
            "mette a disposizione 2 sciarpe (valore 15€ l'una), che "
            "andrà a ritirare domani mattina."
        ),
        "members": [
            ["18:41", "Serena Di Stefano"],
        ],
    },
    {
        "anchor_time": "22:12", "anchor_sender": "Emilio Caniglia",
        "type": "info",
        "text": (
            "Emilio Caniglia manda un riepilogo serale, richiamando "
            "la riunione di venerdì 18 dicembre: le prenotazioni per "
            "il Capodanno hanno superato i 180 adulti, con sold out "
            "probabile prima di Natale; per le calze della Befana il "
            "dato non è ancora certo ma sono state vendute più di 900 "
            "calze, con una rimanenza stimata di poco più di una "
            "cinquantina."
        ),
        "members": [
            ["22:12", "Emilio Caniglia"],
        ],
    },
]

if __name__ == "__main__":
    build_digest(DATE, CURATED, MEDIA_OVERRIDES, audio_curated=AUDIO_CURATED,
                 text_merges=TEXT_MERGES)
