#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Digest del 2026-12-02 — solo dati di curatela, logica comune in digest_lib.py.

Finestra 07:38-11:02 (export Dropbox delle 13:28, giornata ancora in
corso). Antonio Sabatini gira il rendiconto finanziario di novembre;
Antonio Aceto chiede il punto su saldo e acquisto cioccolate; Serena
chiarisce i tempi di arrivo delle calze (acquistate ieri) ed Emilio
dettaglia gli acquisti per il riempimento (Milka Choco&Cake, patatine
Amica Chips), con arrivo delle calze previsto per il 9 dicembre.
Organizzazione del buffet per l'incontro sponsorizzato di venerdì 4
dicembre (bevande, dolci salati, vino curato da Maikel). Si discute
infine quante cartelle ordinare per la Tombolata (si orienta su 1200
pezzi, colore misto). Nessuna menzione di Giovanni Lima.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from digest_lib import build_digest

DATE = "2026-12-02"

CURATED = {
    ("08:26", "Serena Di Stefano"): ("info",
        "Chiarisce che il rendiconto appena condiviso riguarda "
        "novembre e che le calze della Befana sono state acquistate "
        "ieri (1/12): una parte è già stata ordinata e arriverà (a "
        "casa sua) tra oggi e venerdì, il resto andrà ordinato oggi. "
        "Antonio Sabatini conferma che l'operazione sarà contabilizzata "
        "a dicembre."),
    ("08:34", "Emilio Caniglia"): ("info",
        "Dettaglia gli acquisti di ieri per il riempimento delle "
        "calze (vedi foto): 864 pezzi di Milka Choco&Cake 35g "
        "(prodotto in offerta, presa tutta la disponibilità residua — "
        "se si superano le 864 calze si penserà a un sostituto simile, "
        "sicuramente non allo stesso prezzo) e 1008 pezzi di patatine "
        "Amica Chips 25g (tra classica e grigliata); arriveranno "
        "domani o al più tardi dopodomani. Oggi si procederà con il "
        "resto."),
    ("09:04", "Emilio Caniglia"): ("info",
        "Il 9 dicembre è il giorno previsto per l'arrivo delle "
        "calze."),
    ("09:39", "Antonio Sabatini"): ("domanda",
        "Per il buffet di venerdì (incontro sponsorizzato sui "
        "materassi), chiede chi può portare qualcosa: si offrono "
        "Elvis (bevande, in particolare Coca-Cola), Valentina "
        "D'Arcadia (una crostata), Alessandra Toracchio (qualcosa di "
        "salato), Serena (una torta rustica, pur non partecipando "
        "alla serata); per il vino se ne occupa Maikel Montano, con "
        "un ordine da circa 20 litri come per San Martino (vedi "
        "foto)."),
    ("10:51", "Alessandro Di Benedetto"): ("proposta",
        "Propone di ordinare su Amazon le cartelle per la Tombolata "
        "(stesso link già condiviso in precedenza): dopo un confronto "
        "sul numero necessario (Elvis stima che le 600 già previste "
        "siano poche — con 100 persone, 3 cartelle a testa e 3 round "
        "servirebbero circa 900 cartelle; Antonio Aceto suggerisce "
        "almeno 1000), si orienta su due pacchi da 600 (1200 "
        "totali), di colore misto se possibile (altrimenti tutte "
        "bianche); si valuta tra i colori disponibili sul link di "
        "Emanuele (blu, verdi, bordeaux)."),
}

AUDIO_MERGES = [
    {
        "anchor_time": "08:21",
        "anchor_sender": "Antonio Aceto",
        "type": "domanda",
        "text": (
            "Fa il punto sul saldo (sottolineando che è già al netto "
            "delle calze) e chiede al presidente (Emilio) a che punto "
            "sia l'acquisto delle cioccolate: si offre di andare a "
            "prenderle con la propria auto, anche in due o tre "
            "persone, per caricare gli scatoloni necessari per le "
            "calze."
        ),
        "members": ["PTT-20261202-WA0000.opus", "PTT-20261202-WA0001.opus"],
    },
]

MEDIA_OVERRIDES = {
    (DATE, "07:38", "Antonio Sabatini", "Comitato feste 1987-Novembre .pdf"):
        "Rendiconto finanziario di novembre: saldo al 31/10 di "
        "2.080€; movimenti del mese — acconto gita Corinaldo (-400€), "
        "saldo gita Corinaldo (-850€), incasso quote gita Corinaldo "
        "(+1.930€), incasso da lotteria (+200€), due donazioni "
        "private (+300€ e +20€), acquisto castagne e spese varie "
        "(-400€), San Martino cassa e lotteria (+840€); totale "
        "entrate 5.370€, uscite 1.650€, saldo finale 3.720€.",
    (DATE, "08:34", "Emilio Caniglia", "IMG-20261202-WA0006.jpg"):
        "Milka Choco&Cake 35g, confezione da 24 pezzi, in offerta a "
        "4,70€ (-50%, 0,20€ a pezzo).",
    (DATE, "08:36", "Emilio Caniglia", "IMG-20261202-WA0005.jpg"):
        "Amica Chips Patatina 25g formato vending, classica (0,28€) "
        "e grigliata (0,31€), confezioni da 28 pezzi.",
    (DATE, "10:34", "Maikel Montano", "IMG-20261202-WA0008.jpg"):
        "Foto di un bancale di bottiglie di vino rosso (Montepulciano "
        "d'Abruzzo), l'ordine fatto per il buffet di venerdì.",
}

if __name__ == "__main__":
    build_digest(DATE, CURATED, MEDIA_OVERRIDES, audio_merges=AUDIO_MERGES)
