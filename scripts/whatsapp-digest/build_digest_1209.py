#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Digest del 2026-12-09 — solo dati di curatela, logica comune in digest_lib.py.

Finestra 10:15-10:59 (export Dropbox delle 10:59, giornata ancora in
corso): si cerca un blocchetto di tagliandini delle calze della Befana
da vendere a scuola. Nessuna menzione di Giovanni Lima.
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
}

if __name__ == "__main__":
    build_digest(DATE, CURATED, {})
