#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Digest del 2026-12-06 — solo dati di curatela, logica comune in digest_lib.py.

Finestra 11:37-22:51 (giornata completa). Emilio ricorda l'appuntamento
della Novena dell'Immacolata (ore 16:15) seguita dalla riunione per
l'organizzazione dell'8 dicembre; si organizzano due stand da addobbare e
viene condivisa la foto del gruppo in chiesa con il parroco. In serata un
post Facebook ambiguo, letto come una possibile frecciata da parte della
classe 1986 di Pescina, scatena una lunga discussione nel gruppo (poi
chiarita da Ugo: il post non riguarda il Comitato 87) — chiacchiericcio
non legato all'organizzazione del comitato, scartato come rumore.
Nessuna menzione di Giovanni Lima.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from digest_lib import build_digest

DATE = "2026-12-06"

# Foto duplicate (stesso scatto del gruppo in chiesa, inviate 3 volte) e
# screenshot dei post Facebook al centro della discussione da "classe 86 di
# Pescina" (chiacchiericcio non legato all'organizzazione, scartato: vedi
# docstring sopra).
_SKIP_FILES = {
    ("20:03", "IMG-20261206-WA0007.jpg"),
    ("20:03", "IMG-20261206-WA0008.jpg"),
    ("20:08", "IMG-20261206-WA0009.jpg"),
    ("20:08", "IMG-20261206-WA0010.jpg"),
}


def _skip_files(time_, fname):
    return (time_, fname) in _SKIP_FILES


CURATED = {
    ("11:37", "Emilio Caniglia"): ("info",
        "Ricorda l'appuntamento di oggi: ore 16:15 presso la Chiesa "
        "principale per la Novena dell'Immacolata; a seguire, dopo la "
        "messa celebrata da Emidio Cerasani, riunione per "
        "l'organizzazione della giornata dell'8 dicembre."),
    ("11:52", "Alessandra Toracchio"): ("info",
        "Chiede a Serena Di Stefano (assente oggi ma presente l'8) di "
        "portare un'altra cassa: per l'8 dicembre c'è da allestire, "
        "dato che ci sono due stand da addobbare."),
}

MEDIA_OVERRIDES = {
    (DATE, "20:03", "Emanuele Sciarra", "IMG-20261206-WA0006.jpg"):
        "Foto del gruppo sull'altare della chiesa principale, scattata "
        "dopo la Novena dell'Immacolata, insieme al parroco.",
}

if __name__ == "__main__":
    build_digest(DATE, CURATED, MEDIA_OVERRIDES,
                 extra_skip_media=_skip_files,
                 extra_skip_label="foto duplicate/post Facebook scartati")
