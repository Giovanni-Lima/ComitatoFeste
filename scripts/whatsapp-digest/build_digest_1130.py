#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Digest del 2026-11-30 — solo dati di curatela, logica comune in digest_lib.py.

Finestra 08:16-22:14 (giornata completa). Emilio ricorda la riunione
decisiva di stasera per le calze della Befana, comunica che i tagliandini
per le prevendite sono stati ordinati e pagati, e gira i contenuti social
per il Capodanno (locandina "Cena di Gala 2027" al Ristorante Ragno +
video promozionale). Si chiarisce perché prezzo e menù non compaiono in
locandina (scelta di Andrea Di Loreto e Gianvito). Prosegue la raccolta
di premi/sponsor per la Tombolata (Vapoforno, Enilive, set di pinze,
pranzo Iani Café, premi di Alessandra Toracchio) e la lista
disponibilità per l'incontro sponsorizzato di venerdì 4 dicembre
(materassi). In serata Chiara promuove a pagamento il reel di
Magicabula per i social; dopo la riunione Elvis gira il link Amazon
della calza scelta. Una locandina per la stampa del Capodanno condivisa
da Chiara risulta tra i "<Media omessi>", non recuperabile. Nessuna
menzione di Giovanni Lima.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from digest_lib import build_digest

DATE = "2026-11-30"

CURATED = {
    ("08:16", "Emilio Caniglia"): ("info",
        "Ricorda la riunione di questa sera, ore 21 in sede, per la "
        "calza della Befana: visti i tempi stretti, quanto deciso "
        "stasera sarà definitivo; chi non può presenziare ma vuole "
        "contribuire può scrivere in chat o contattare qualcuno. "
        "Comunica inoltre che i tagliandini per le prevendite delle "
        "calze sono stati ordinati e pagati, pronti a breve. Gira "
        "infine (vedi foto e video) i contenuti social per "
        "promuovere il Capodanno."),
    ("09:05", "Costance Rossi"): ("domanda",
        "Chiede se venerdì (4 dicembre) ci sarà l'incontro "
        "sponsorizzato sui materassi. Emilio conferma e dice che "
        "preparerà una lista delle disponibilità, come per le altre "
        "volte; nei minuti successivi Costance, Valentina D'Arcadia e "
        "Antonio Aceto comunicano i propri nominativi per "
        "parteciparvi."),
    ("09:23", "Costance Rossi"): ("info",
        "Per il premio sponsorizzato dalla Pasticceria Paola, chiede "
        "se sia meglio un buono da 10€ o due buoni per due colazioni "
        "ciascuno; Elvis preferisce due buoni, utilizzabili ad "
        "esempio per due ambi diversi."),
    ("09:32", "Emilio Caniglia"): ("info",
        "Risponde (dopo un breve confronto) che sia il prezzo sia il "
        "menù sono stati omessi dalla locandina del Capodanno su "
        "indicazione/consiglio di Andrea Di Loreto."),
    ("09:34", "Donato Cerasani"): ("info",
        "Comunica un nuovo premio per la Tombolata: anche il "
        "Vapoforno può offrire un vassoio di dolci da 20€. Costance "
        "Rossi segnala inoltre un possibile buono lavaggio auto da "
        "Enilive Pescina, da verificare ripassando verso fine "
        "settimana."),
    ("10:03", "Serena Di Stefano"): ("info",
        "Chiede di aggiungere \"Magicabula\" vicino alla voce "
        "Animazione per bambini nei contenuti social; Chiara "
        "accetta."),
    ("11:43", "Giacomo Gentile"): ("info",
        "Su chi possa stampare le locandine: Giacomo non ha "
        "l'attrezzatura adatta (si gira eventualmente a Lutech); "
        "Barbara Rizio si offre di stamparle lei, ma solo in formato "
        "A3 e A4."),
    ("16:08", "Chiara Gargano"): ("info",
        "Condivide il link del post Facebook con la locandina del "
        "Capodanno, invitando tutti a condividerlo "
        "(https://www.facebook.com/share/p/1CzwpXfZzM/); annuncia "
        "che alle 18 pubblicherà anche un reel."),
    ("17:23", "Ugo Trinchini"): ("info",
        "Nuovo premio per la Tombolata: un set di pinze (valore 13€) "
        "offerto da Bazzar Capitano."),
    ("18:50", "Costance Rossi"): ("info",
        "Altro premio per la Tombolata: un pranzo per due persone "
        "(valore 50€) offerto da Iani Café."),
    ("18:53", "Luca Cicchelli"): ("domanda",
        "Chiede se nella locandina del Capodanno non andasse messo "
        "anche il menù, mostrando (foto) la locandina dell'anno "
        "scorso del Comitato 1986, che lo riportava esplicitamente "
        "(\"menù a base di carne\"); nota che, trattandosi solo di "
        "un'anteprima, la locandina attuale va comunque bene, ma "
        "andrebbe specificato se il Ragno farà menù di carne o di "
        "pesce. Emilio ribadisce che sia il prezzo sia l'indicazione "
        "del menù sono state omesse su consiglio di Andrea Di Loreto "
        "e Gianvito."),
    ("19:18", "Alessandra Toracchio"): ("info",
        "Comunica di avere altri premi per la Tombolata, offerti da "
        "\"Giovani Vanità\" e Proshop."),
    ("22:14", "Elvis Ippoliti"): ("info",
        "Dopo la riunione serale, condivide il link Amazon della "
        "calza scelta (https://amzn.eu/d/0eN8GC82) e il link per "
        "eventuali domande sul prodotto "
        "(https://amzn.eu/d/0jgJBzlM)."),
}

AUDIO_CURATED = {
    (DATE, "09:26", "Antonio Aceto", "PTT-20261130-WA0004.opus"): ("domanda",
        "Chiede (vocale), ripensando alla locandina del Capodanno "
        "appena condivisa, se i prezzi/costi non debbano essere "
        "scritti."),
}

MEDIA_OVERRIDES = {
    (DATE, "08:17", "Emilio Caniglia", "IMG-20261130-WA0000.jpg"):
        "Locandina \"Cena di Gala 2027 — Un Capodanno al Top\": 31 "
        "dicembre al Ristorante Ragno, musica e dj set con Andrea Di "
        "Loreto, animazione per bambini, in collaborazione con la "
        "Classe 1987 (contatti per prenotazioni: Emanuele, Gianvito).",
    (DATE, "08:17", "Emilio Caniglia", "VID-20261130-WA0003.mp4"):
        "Video promozionale per i social dell'evento di Capodanno "
        "(\"Capodanno 2027\"), stile festa/controluce con testo "
        "sovrimpresso.",
    (DATE, "11:10", "Emilio Caniglia", "IMG-20261130-WA0006.jpg"):
        "Elenco coppie iscritte all'incontro sponsorizzato di "
        "venerdì 4 dicembre (materassi): 6 coppie già segnate su 20 "
        "posti disponibili.",
    (DATE, "19:04", "Costance Rossi", "IMG-20261130-WA0008.jpg"):
        "Locandina del Capodanno 2026 (Comitato 1986, stesso "
        "Ristorante Ragno), mostrata come esempio: riportava "
        "esplicitamente \"menù a base di carne\".",
    (DATE, "20:56", "Chiara Gargano", "IMG-20261201-WA0002.jpg"):
        "Comunica di aver promosso con 20€ il reel sui social "
        "(\"Animazione per bambini con Magicabula\", vedi "
        "screenshot: 299 visualizzazioni, 5 like, 2 condivisioni) "
        "per aumentare un po' i follower, e ricorda la proposta di "
        "contribuire stasera con 5/10€ a testa per spingere "
        "ulteriormente i canali del Comitato.",
}

if __name__ == "__main__":
    build_digest(DATE, CURATED, MEDIA_OVERRIDES, audio_curated=AUDIO_CURATED)
