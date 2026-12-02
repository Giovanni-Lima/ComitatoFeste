#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Digest del 2026-12-01 — solo dati di curatela, logica comune in digest_lib.py.

Finestra 09:53-22:44 (giornata completa). Emilio gira l'invito di Don
Enzo per la Solennità dell'Immacolata Concezione (8 dicembre) e risponde
a tre domande di Costance (orario del turno di Rosario del Comitato
domenica 6/12, locandina per l'8 dicembre, età minima accettata
dall'animazione di Capodanno). Antonio Sabatini conferma l'acquisto delle
calze della Befana (0,4026€/pezzo, consegna in 7/8 giorni) e condivide
l'etichetta "Befana 2027" proposta (realizzata gratuitamente); segue una
discussione su un possibile prototipo (2-3 pezzi) da tenere esposto ai
mercatini dell'8 dicembre. Prosegue la raccolta sponsor per la Tombolata;
in serata Emilio aggiorna l'elenco coppie per l'incontro di venerdì 4
dicembre e si riparla delle cartelle della Tombolata. Nessuna menzione di
Giovanni Lima.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from digest_lib import build_digest

DATE = "2026-12-01"

CURATED = {
    ("09:53", "Emilio Caniglia"): ("info",
        "Gira l'invito di Don Enzo (vedi foto): locandina per la "
        "Solennità dell'Immacolata Concezione dell'8 dicembre, con "
        "tutte le celebrazioni e gli appuntamenti; avverte che quel "
        "giorno gli orari non sono quelli della domenica."),
    ("09:55", "Costance Rossi"): ("domanda",
        "Pone tre domande, come poi nota scherzosamente Luca Cicchelli "
        "(\"Allora sono 3 le domande\"): a che ora si dice il Rosario "
        "domenica; se per l'8 dicembre è prevista una locandina; da "
        "che età l'animazione di Capodanno accetta i bambini. Sulla "
        "prima Emilio risponde con una foto del turno di Rosario del "
        "Comitato (domenica 6 dicembre, nell'ambito della Novena "
        "dell'Immacolata); sulla seconda chiarisce che l'8 dicembre "
        "non è un evento organizzato dal Comitato, quindi non ci sarà "
        "una locandina propria (ci si potrà eventualmente "
        "ricondividere quella della Proloco o dell'amministrazione), "
        "anche se per quel giorno (accensione dell'albero) ci sarà un "
        "villaggio di Babbo Natale con 20 pezzi, da confermare se con "
        "un Babbo Natale in persona, e per i dettagli dell'animazione "
        "bisognerà incontrare Magicabula; sulla terza domanda non "
        "arriva una risposta esplicita in chat."),
    ("10:30", "Antonio Sabatini"): ("decisione",
        "Conferma che le calze della Befana sono state acquistate "
        "(prezzo unitario 0,4026€, circa 2 centesimi di sconto), con "
        "consegna prevista in 7/8 giorni; il gruppo passa quindi a "
        "organizzare il riempimento (dolciumi)."),
    ("12:39", "Antonio Sabatini"): ("info",
        "Condivide (foto) la proposta di etichetta \"Befana 2027\" "
        "per le calze, realizzata e offerta gratuitamente; il gruppo "
        "la apprezza molto (Elvis, Daniele, Ilenia, Barbara, Cesare, "
        "Costantino)."),
    ("12:42", "Emanuele Sciarra"): ("domanda",
        "Per Capodanno, segnala che gli è stato chiesto se ragazzi di "
        "13-14 anni possano usufruire del menù bambino, dato che non "
        "mangiano quanto un adulto: bisognerebbe passare dal Ragno per "
        "chiarirlo con Gianvito. Lui questa settimana fa il turno "
        "pomeriggio e non può andarci, chiede se qualcun altro può "
        "occuparsene."),
    ("18:08", "Serena Di Stefano"): ("info",
        "Nuovo premio per la Tombolata: un tonico in farmacia, valore "
        "10€."),
    ("18:48", "Elvis Ippoliti"): ("info",
        "Condivide (foto) il buono ritirato dal parrucchiere \"Color "
        "Studio\" di San Benedetto dei Marsi, altro premio per la "
        "Tombolata."),
    ("20:52", "Emilio Caniglia"): ("domanda",
        "Condivide (foto) l'elenco coppie aggiornato per l'incontro "
        "sponsorizzato di venerdì 4 dicembre (9 coppie complete, più "
        "Elvis e Costantino ancora senza partner) e chiede se ce ne "
        "sono altre da aggiungere; Ilenia si propone da sola e fa "
        "coppia con Elvis, Daniele si aggiunge con Jessica."),
    ("21:31", "Elvis Ippoliti"): ("proposta",
        "Ricorda che bisogna occuparsi anche delle cartelle per la "
        "Tombolata e chiede se servono pure delle penne; Emanuele "
        "ricondivide il link Amazon delle 600 cartelle a strappo già "
        "proposte in precedenza "
        "(https://amzn.eu/d/0eoDGMmI, domande sul prodotto: "
        "https://amzn.eu/d/08ewcdY4)."),
}

AUDIO_MERGES = [
    {
        "anchor_time": "10:44",
        "anchor_sender": "Emanuele Sciarra",
        "type": "proposta",
        "text": (
            "Emanuele chiede se ai mercatini dell'8 dicembre si "
            "venderanno solo le prevendite o se fisicamente si riesce "
            "a tenere qualche calza già pronta: nota che in passato ha "
            "talvolta ritirato la propria calza anche prima della "
            "Befana. Ilenia è possibilista (chi viene ai mercatini ma "
            "non è di San Benedetto potrebbe non comprare la "
            "prevendita, ma essere comunque interessato alla calza già "
            "pronta), mentre Elvis è scettico: ricorda che le calze "
            "sono sempre state consegnate solo il giorno della Befana, "
            "al più ritirate qualche giorno prima ma non un mese "
            "prima. Emanuele chiarisce di pensare non a centinaia di "
            "calze ma solo a 2-3 esemplari come prototipo da esporre "
            "al banco, sullo stesso modello già usato dal comitato "
            "dell'86."
        ),
        "members": ["PTT-20261201-WA0005.opus", "PTT-20261201-WA0006.opus"],
    },
]

MEDIA_OVERRIDES = {
    (DATE, "09:53", "Emilio Caniglia", "IMG-20261201-WA0007.jpg"):
        "Locandina della Solennità dell'Immacolata Concezione (8 "
        "dicembre), parrocchia San Benedetto Abate: Santa Messa ore "
        "8:30 in chiesa parrocchiale; Messa Solenne ore 10:30 con "
        "processione verso la statua della Madonna alla villa "
        "comunale; Santa Messa Solenne ore 17:00 a seguire "
        "inaugurazione del presepe e accensione dell'albero (a cura "
        "dell'Amministrazione Comunale).",
    (DATE, "09:57", "Emilio Caniglia", "IMG-20261201-WA0008.jpg"):
        "Locandina della Novena dell'Immacolata con il calendario dei "
        "turni di Rosario: il Comitato 2027 è di turno domenica 6 "
        "dicembre (Rosario ore 16:15, Messa ore 17:00).",
    (DATE, "12:39", "Antonio Sabatini", "IMG-20261201-WA0009.jpg"):
        "Etichetta tonda \"Befana 2027\", stile cabinato arcade "
        "\"1987\": la Befana vola sulla scopa con i doni, sopra una "
        "luna crescente e lo skyline del paese.",
    (DATE, "18:48", "Elvis Ippoliti", "IMG-20261202-WA0003.jpg"):
        "Buono del parrucchiere \"Color Studio\" (San Benedetto dei "
        "Marsi) in busta rossa, premio per la Tombolata.",
    (DATE, "20:52", "Emilio Caniglia", "IMG-20261202-WA0007.jpg"):
        "Elenco coppie aggiornato per l'incontro sponsorizzato di "
        "venerdì 4 dicembre: 9 coppie complete, più Elvis e "
        "Costantino ancora senza partner.",
}

if __name__ == "__main__":
    build_digest(DATE, CURATED, MEDIA_OVERRIDES, audio_merges=AUDIO_MERGES)
