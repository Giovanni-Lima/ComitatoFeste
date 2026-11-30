#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Digest del 2026-11-29 — solo dati di curatela, logica comune in digest_lib.py.

Finestra 10:16-17:15. Lungo confronto mattutino, in vista della riunione
decisiva di lunedì sera, sull'acquisto delle calze della Befana (prezzo,
misura) e del materiale di riempimento (gadget economici, un dolcetto
decorativo scartato). Nel pomeriggio prosegue la raccolta di sponsor/premi
per la Tombolata (Elvis, Ilenia, Ugo) e un aggiornamento serale sulla
ricerca della calza (modello a 0,50€). Nessuna menzione di Giovanni Lima.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from digest_lib import build_digest

DATE = "2026-11-29"

CURATED = {
    ("12:43", "Emilio Caniglia"): ("info",
        "Ricorda la riunione di domani sera, ore 21 in sede, per le "
        "calze della Befana."),
    ("14:40", "Elvis Ippoliti"): ("info",
        "Prosegue la raccolta di sponsor/premi per la Tombolata: Elvis "
        "aggiunge il forno Buccilli di Ortucchio come nuovo premio "
        "(valore da definire) e conferma che il buono offerto da "
        "\"Pezzetto\" è pronto, lo ritirerà martedì. Ilenia elenca una "
        "serie di attività/nominativi ancora da verificare o "
        "aggiungere rispetto all'elenco sponsor già redatto (Trinchini "
        "e Ippoliti, Iani Rancitelli e Ferrone, Paradiso, La Favola, "
        "Leombruni, i forni, Calvarese Lolita e Rossella, Cristian) e "
        "segnala che anche Casaidea ha aderito."),
    ("16:46", "Ilenia Piccozzi"): ("info",
        "Aggiorna sulla ricerca della calza (vedi foto): trovato un "
        "modello a 0,50€ se ordinato entro il giorno dopo (consegna "
        "mercoledì); un altro fornitore (\"Cinelin\") lo offre a "
        "0,60€; le altre opzioni viste costano di più."),
    ("17:12", "Ugo Trinchini"): ("info",
        "Comunica che passerà lui stesso in settimana da Concezio "
        "Gentile e dal capitano per i contatti sponsor; aggiunge "
        "inoltre alla lista premi della Tombolata un tronchetto con "
        "vasetti di creme tartufate offerto da \"Magia Tartufi\" "
        "(valore 30€)."),
}

AUDIO_MERGES = [
    {
        "anchor_time": "10:17",
        "anchor_sender": "Antonio Aceto",
        "type": "proposta",
        "text": (
            "Lungo confronto, in vista della riunione decisiva di "
            "lunedì sera, sull'acquisto delle calze della Befana e del "
            "materiale per riempirle. Sulla calza: si valuta se "
            "confermare quella già individuata (circa 4,20€/1000 "
            "pezzi, consegna il 4 dicembre) o cercare, tramite la "
            "partita IVA di qualcuno (es. Serena Di Stefano), "
            "un'alternativa più carina/piccola a un prezzo simile, "
            "decidendo entro oggi o al più tardi domani vista "
            "l'urgenza di ordinare. Per il riempimento si propongono "
            "gadget economici (vedi foto: matite colorate a 0,11€, "
            "pastelli di cera) e un dolcetto decorativo a forma di "
            "fiore (vedi foto, ispirato a un marshmallow da matrimonio), "
            "scartato perché non piaciuto a nessuno."
        ),
        "members": [
            "PTT-20261129-WA0000.opus", "PTT-20261129-WA0001.opus",
            "PTT-20261129-WA0002.opus", "PTT-20261129-WA0003.opus",
            "PTT-20261129-WA0004.opus", "PTT-20261129-WA0005.opus",
            "PTT-20261129-WA0009.opus",
        ],
    },
]

MEDIA_OVERRIDES = {
    (DATE, "10:33", "Costantino Mariani", "IMG-20261129-WA0008.jpg"):
        "Screenshot di un set di matite colorate personalizzabili (6 "
        "pezzi) da un sito di gadget, proposto come riempimento "
        "economico per le calze (11 centesimi a pezzo).",
    (DATE, "10:36", "Elvis Ippoliti", "IMG-20261129-WA0006.jpg"):
        "Screenshot di un set di pastelli di cera in scatola di "
        "cartone personalizzabile, altro gadget economico proposto "
        "come riempimento.",
    (DATE, "10:43", "Ilenia Piccozzi", "IMG-20261129-WA0010.jpg"):
        "Dolcetti decorativi a forma di fiore e di albero di Natale, "
        "proposti come possibile riempimento (scartati, non piaciuti "
        "al gruppo).",
    (DATE, "10:52", "Ilenia Piccozzi", "IMG-20261129-WA0011.jpg"):
        "Foto di ispirazione da Instagram (\"stick marshmallow "
        "segnaposto\"): marshmallow decorati su stecco, da cui era "
        "nata l'idea del dolcetto proposto.",
    (DATE, "16:46", "Ilenia Piccozzi", "IMG-20261130-WA0001.jpg"):
        "Foto di una calza natalizia rossa da 30 cm, il modello "
        "proposto a 0,50€.",
}

if __name__ == "__main__":
    build_digest(DATE, CURATED, MEDIA_OVERRIDES, audio_merges=AUDIO_MERGES)
