#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Digest del 2026-12-11 — solo dati di curatela, logica comune in digest_lib.py.

Finestra 08:00-13:45 (export Dropbox delle 14:21, giornata ancora in
corso). Confronto su un riscaldamento per la sede (stufa/radiatore,
candidati fotografati da Alessandra) e, in parallelo, proposta/
controproposta sul portare un cannone a gas; don Enzo dà il primo via
libera alla discesa della Befana dal campanile (dopo la messa delle
17/18, non prima: Ilenia obietta che per i bambini è troppo tardi);
locandine Capodanno (Cena di Gala al Ristorante Ragno) e Befana
(prenotazione calze) finalizzate e pronte per la stampa; richieste di
altri blocchetti di tagliandini calze; aggiornamento sul menù di
Capodanno ancora in attesa da Gianvito. Nessuna menzione di Giovanni
Lima.

Sera (15:22-23:59, aggiornata con l'export del 13/12 delle 09:08): Ugo gira il
menù di Capodanno del Ristorante Ragno e poi quello dei bambini; alla riunione
della sera si confezionano le prime calze della Befana; Chiara gira i menù in due
versioni per stampa e social e Ugo aggiunge i vini da riportare sulla locandina
social. Nessuna menzione di Giovanni Lima da parte di altri (un suo messaggio
alle 23:59).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from digest_lib import build_digest

DATE = "2026-12-11"

CURATED = {
    ("15:22", "Ugo Trinchini"): ("info",
        "Gira il menù di Capodanno del Ristorante Ragno. Antipasti: "
        "Tagliere della Tradizione (prosciutto crudo stagionato e bresaola "
        "punta d'anca con rucola e parmigiano), Tortino di Polenta ai "
        "Quattro Formaggi, Parmigiana in Tortino. Primi: Risotto al "
        "Melograno (con fonduta d'alpeggio e succo di melograno), Ravioli "
        "con Burrata ai tre Pomodorini. Secondo: Filetto di Vitello ai "
        "Funghi Porcini. Contorni: Verdure Grigliate, Cime di Rapa "
        "Ripassate. Dolci: Millefoglie ai Frutti di Bosco, panettone e "
        "pandoro. Frutta: Macedonia di Frutta Fresca. A mezzanotte: "
        "Lenticchie e Salsiccia del Buon Augurio."),
    ("21:16", "Chiara Gargano"): ("info",
        "Gira i menù di Capodanno in due versioni (stampa e social): si può "
        "stampare quella che si vuole, anche entrambe. File per la stampa: "
        "https://www.swisstransfer.com/dl/01a266b2-616d-7010-9606-af8bebbd4997"),
    ("08:08", "Costantino Mariani"): ("domanda",
        "Chiede se per le calze della Befana abbiamo tutto il "
        "necessario."),
    ("08:09", "Elvis Ippoliti"): ("info",
        "Comunica di aver fatto ieri un'altra copia della chiave della "
        "sede e di averla data ad Emilio Caniglia: chi ne ha bisogno "
        "può chiederla a lui."),
    ("10:21", "Raffaele Di Cesare"): ("info",
        "Riferisce di aver parlato con don Enzo riguardo alla Befana "
        "che scende dal campanile: il parroco ha dato il suo via "
        "libera di massima, seguirà un sopralluogo in cima al "
        "campanile per valutare la fattibilità. Unica raccomandazione: "
        "alle 17 c'è la messa col bacio del bambinello, quindi "
        "l'evento andrebbe fatto dopo, verso le 18; ne ha già parlato "
        "anche con Emilio Caniglia."),
    ("10:49", "Barbara Rizio"): ("info",
        "Per la stampa delle locandine (Capodanno/Befana) riesce a "
        "farle martedì, se non è troppo tardi; nel frattempo chiede se "
        "si fa anche quella della tombolata."),
    ("13:35", "Ugo Trinchini"): ("info",
        "Il menù di Capodanno doveva arrivare ieri sera da Gianvito, "
        "ma non è ancora arrivato; lo ha sollecitato anche stamattina "
        "e ci riproverà a breve: il menù è pronto ma deve essere "
        "inviato scritto in modo adeguato (non come locandina) per "
        "poterlo usare nella locandina del Comitato."),
}

MEDIA_OVERRIDES = {
    (DATE, "17:24", "Ugo Trinchini", "IMG-20261211-WA0018.jpg"):
        "Menù bambini scritto a mano: antipasto di salumi; primo pasta al "
        "pomodoro; secondo cotoletta di pollo; contorno patatine fritte; "
        "dolci e frutta.",
    (DATE, "21:15", "Chiara Gargano", "IMG-20261211-WA0020.jpg"):
        "Menù di Capodanno 2027 al Ristorante Ragno (grafica a sfondo scuro, "
        "logo 1987): antipasti, primi, secondo, contorni, dolci, frutta e "
        "lenticchie a mezzanotte, menù bambini; 100 € a persona, 35 € "
        "bambini; prenotazioni con Emanuele.",
    (DATE, "21:15", "Chiara Gargano", "IMG-20261211-WA0021.jpg"):
        "Seconda versione dello stesso menù di Capodanno 2027 (sfondo "
        "marrone), con gli stessi piatti e prezzi.",
    (DATE, "21:43", "Serena Di Stefano", "IMG-20261211-WA0022.jpg"):
        "Alcuni membri riuniti in sede a confezionare le prime calze della "
        "Befana, con le calze rosse e i prodotti sul tavolo.",
    (DATE, "21:44", "Serena Di Stefano", "IMG-20261211-WA0023.jpg"):
        "Selfie di gruppo durante il confezionamento delle calze della "
        "Befana in sede.",
    (DATE, "09:17", "Alessandra Toracchio", "IMG-20261211-WA0006.jpg"):
        "Foto di uno dei radiatori candidati per riscaldare la sede "
        "(radiatore a olio 2000W, 69,90€), proposto in alternativa a "
        "una stufa da esterno e a un termoconvettore.",
    (DATE, "11:08", "Chiara Gargano", "IMG-20261211-WA0015.jpg"):
        "Locandina definitiva del Cenone di Capodanno 2027 al "
        "Ristorante Ragno (31 dicembre), musica/DJ set con Andrea Di "
        "Loreto, animazione per bambini con Magicabula, in "
        "collaborazione con la Classe 1987; contatti Emanuele e "
        "Gianvito per info e prenotazioni.",
    (DATE, "11:08", "Chiara Gargano", "IMG-20261211-WA0016.jpg"):
        "Locandina definitiva per prenotare la calza della Befana, "
        "firmata Classe 1987; per info e prenotazioni scrivere su "
        "Instagram o Messenger.",
}

_skip_files = {
    "IMG-20261211-WA0007.jpg", "IMG-20261211-WA0005.jpg",
    "IMG-20261211-WA0008.jpg", "IMG-20261211-WA0014.jpg",
    "IMG-20261211-WA0009.jpg",
    "IMG-20261211-WA0013.jpg", "IMG-20261211-WA0010.jpg",
}


def _skip(time_, fname):
    return fname in _skip_files


TEXT_MERGES = [
    {
        "anchor_time": "15:39", "anchor_sender": "Emanuele Sciarra",
        "type": "domanda",
        "text": (
            "Emanuele chiede il menù per i bambini; Ugo chiede di farselo "
            "inviare e più tardi lo riceve dettato (foto del menù bambini "
            "allegata)."
        ),
        "members": [["15:39", "Emanuele Sciarra"], ["16:40", "Ugo Trinchini"],
                    ["17:25", "Ugo Trinchini"]],
    },
    {
        "anchor_time": "21:04", "anchor_sender": "Valentina D'Arcadia",
        "type": "info",
        "text": (
            "Per la riunione di stasera: Valentina rinuncia a venire per la "
            "nebbia, Ilenia farà un po' di ritardo; Antonella conferma che "
            "per il Fucino c'è una nebbia assurda e in alcuni tratti la "
            "strada è già ghiacciata."
        ),
        "members": [["21:04", "Valentina D'Arcadia"], ["21:05", "Ilenia Piccozzi"],
                    ["21:06", "Antonella Profeta"]],
    },
    {
        "anchor_time": "21:32", "anchor_sender": "Ugo Trinchini",
        "type": "info",
        "text": (
            "Vini e brindisi del menù di Capodanno (Ugo): Cantina Alta Terra, "
            "Cerasuolo di Montepulciano e Pecorino, prosecco con un piccolo "
            "stuzzichino a ogni tavolo, prosecco e spumante a mezzanotte. "
            "Chiede a Chiara di aggiungerlo alla locandina per i social."
        ),
        "members": [["21:32", "Ugo Trinchini"], ["21:39", "Ugo Trinchini"]],
    },
    {
        "anchor_time": "09:15", "anchor_sender": "Alessandra Toracchio",
        "type": "info",
        "text": (
            "Alessandra chiede se ci sono già la locandina di Capodanno "
            "e le prevendite delle calze; Antonio Aceto risponde che "
            "le vedranno stasera in riunione, e che al momento non "
            "c'è ancora nulla di ufficiale a parte quello che gira sui "
            "social. Alessandra segnala poi che in negozio ha "
            "disponibili alcuni riscaldatori per la sede, che comincia "
            "a fare freddo: ne propone tre modelli (radiatore a olio "
            "2000W a 69,90€, stufa al quarzo da esterno, "
            "termoconvettore 750/1250/2000W a 40€), ma dubita che il "
            "modello più economico sia di qualità (lo trova "
            "leggerissimo, \"sembra uno scaldabagno grande\"); nessuna "
            "decisione presa in questo scambio."
        ),
        "members": [
            ["09:15", "Alessandra Toracchio"], ["09:16", "Antonio Aceto"],
            ["09:17", "Alessandra Toracchio"], ["09:17", "Antonio Aceto"],
            ["09:18", "Antonio Aceto"], ["09:19", "Alessandra Toracchio"],
            ["09:19", "Antonio Aceto"], ["09:20", "Alessandra Toracchio"],
            ["09:20", "Antonio Aceto"], ["09:22", "Alessandra Toracchio"],
            ["09:22", "Antonio Aceto"], ["09:26", "Alessandra Toracchio"],
        ],
    },
    {
        "anchor_time": "11:12", "anchor_sender": "Ilenia Piccozzi",
        "type": "domanda",
        "text": (
            "Ilenia obietta sull'orario proposto per la discesa della "
            "Befana dal campanile (le 18, dopo la messa): per i "
            "bambini è troppo tardi, rischia di fare troppo freddo e "
            "di non farli partecipare; andrebbe fatta prima della "
            "messa, massimo alle 15."
        ),
        "members": [["11:12", "Ilenia Piccozzi"]],
    },
    {
        "anchor_time": "10:28", "anchor_sender": "Costance Rossi",
        "type": "domanda",
        "text": (
            "Costance propone di fare una locandina per il 26 "
            "dicembre con possibilità di prenotare i tavoli, visto che "
            "non ce ne sono molti; Emanuele Sciarra chiede se la Pro "
            "Loco non abbia tavoli e panche propri, come fatto per un "
            "altro evento (\"ferraluglio\"), suggerendo di chiederglieli."
        ),
        "members": [
            ["10:28", "Costance Rossi"], ["10:29", "Emanuele Sciarra"],
            ["10:29", "Costance Rossi"], ["10:30", "Emanuele Sciarra"],
        ],
    },
    {
        "anchor_time": "11:24", "anchor_sender": "Costance Rossi",
        "type": "info",
        "text": (
            "Costance chiede chi farà la Befana quest'anno; Raffaele "
            "risponde che, se si scende dal campanile, sarà per forza "
            "lui o Verdiana."
        ),
        "members": [
            ["11:24", "Costance Rossi"], ["11:26", "Raffaele Di Cesare"],
        ],
    },
    {
        "anchor_time": "11:37", "anchor_sender": "Chiara Gargano",
        "type": "info",
        "text": (
            "Dopo vari problemi di formattazione nell'esportazione da "
            "iPhone (risolti), Chiara finalizza le locandine di "
            "Capodanno e della Befana, pronte per la stampa; per il "
            "menù di Capodanno aspetta che Gianvito lo invii (vedi "
            "sopra Ugo Trinchini): se arriva oggi farà subito una "
            "locandina dedicata, altrimenti aspetta fino a domani così "
            "da poter eventualmente aggiungere una riga su quella già "
            "pronta."
        ),
        "members": [
            ["11:18", "Chiara Gargano"], ["11:18", "Chiara Gargano"],
            ["11:19", "Chiara Gargano"], ["11:37", "Chiara Gargano"],
            ["11:38", "Elvis Ippoliti"], ["11:40", "Chiara Gargano"],
            ["11:55", "Barbara Rizio"],
        ],
    },
    {
        "anchor_time": "11:59", "anchor_sender": "Costance Rossi",
        "type": "info",
        "text": (
            "Costance Rossi, Valentina D'Arcadia e Alessandra Toracchio "
            "chiedono ciascuna un altro blocchetto di tagliandini delle "
            "calze della Befana."
        ),
        "members": [
            ["11:59", "Costance Rossi"], ["12:02", "Valentina D'Arcadia"],
            ["12:18", "Alessandra Toracchio"],
        ],
    },
]

AUDIO_MERGES = [
    {
        "anchor_time": "10:06", "anchor_sender": "Emanuele Sciarra",
        "type": "proposta",
        "text": (
            "Emanuele propone di portare stasera un cannone a gas per "
            "scaldare, da provare per decidere se tenerlo. Maikel "
            "Montano obietta: ce l'ha anche lui ma non lo propone "
            "perché va acceso in un ambiente grande e arieggiato "
            "(altrimenti la puzza resta), e chiede se valga davvero la "
            "pena complicarsi con un attacco a gas quando si hanno già "
            "altre opzioni di riscaldamento (scaldabagno, radiatori, "
            "ecc.) senza risparmiare né soldi né grattacapi."
        ),
        "members": ["PTT-20261211-WA0003.opus", "PTT-20261211-WA0004.opus"],
    },
]

if __name__ == "__main__":
    build_digest(DATE, CURATED, MEDIA_OVERRIDES, extra_skip_media=_skip,
                 extra_skip_label="foto non significative/doppioni scartati",
                 text_merges=TEXT_MERGES, audio_merges=AUDIO_MERGES)
