#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Digest del 2026-12-08 — solo dati di curatela, logica comune in digest_lib.py.

Finestra 00:03-22:25: festa dell'Immacolata e giornata dei mercatini di
Natale in piazza (gazebo del comitato a tema "Classe 1987", vendita di
gadget/regali e calze della Befana, banco cassa, stand di altre
associazioni — AVIS, Protezione Civile, ANSPI/oratori —, vin brulè,
banda musicale in costume da Babbo Natale e accensione dell'albero in
piazza la sera). Bilancio finale: circa 400€ raccolti (merito per il
70% attribuito alle ragazze del comitato) e circa 200 calze della
Befana vendute. Una lunga sequenza di foto/video pressoché identici
dello stesso banco cassa e della stessa foto di gruppo sotto l'albero
è stata ridotta a un esemplare rappresentativo per scena (vedi
extra_skip_media); scartati anche due vocali scherzosi/rumore sulla
preparazione del vin brulè e due grafiche augurali generiche. Nessuna
menzione di Giovanni Lima.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from digest_lib import build_digest

DATE = "2026-12-08"

CURATED = {
    ("09:21", "Emilio Caniglia"): ("info",
        "Buongiorno e buona festa dell'Immacolata a tutti: appuntamento "
        "dopo le 11:30 alla sede per montare i gazebo dei mercatini di "
        "Natale. Per il veglione di Capodanno ci sono già 70-80 "
        "prenotazioni. Le calze della Befana arrivano il 10 dicembre; "
        "nel frattempo sono state ritirate parte delle prevendite "
        "(300)."),
    ("10:00", "Costance Rossi"): ("info",
        "Ricorda di passare a prendere tavolo e sedie."),
    ("10:13", "Alessandro Di Benedetto"): ("info",
        "Le cartelle e i pennarelli per i bambini sono arrivati, "
        "verranno portati in sede."),
    ("20:33", "Emanuele Sciarra"): ("info",
        "Condivide un video della giornata pubblicato su Facebook: "
        "https://www.facebook.com/share/r/1CYwgxHhfH/?mibextid=wwXIfr"),
    ("21:38", "Chiara Gargano"): ("info",
        "Il post social di chiusura e ringraziamento per la giornata "
        "dei mercatini uscirà l'indomani a mezzogiorno."),
    ("21:43", "Antonio Sabatini"): ("info",
        "Bilancio della giornata dei mercatini di Natale: circa 400€ "
        "raccolti nelle casse del comitato, oltre ogni aspettativa, con "
        "il merito del risultato attribuito per il 70% alle ragazze del "
        "comitato; vendute inoltre circa 200 calze della Befana."),
}

AUDIO_CURATED = {
    (DATE, "13:00", "Emanuele Sciarra", "PTT-20261208-WA0019.opus"):
        ("rumore", ""),
    (DATE, "13:00", "Elvis Ippoliti", "PTT-20261208-WA0020.opus"):
        ("rumore", ""),
    (DATE, "13:00", "Dante Caniglia", "PTT-20261208-WA0021.opus"):
        ("rumore", ""),
    (DATE, "13:00", "Elvis Ippoliti", "PTT-20261208-WA0022.opus"):
        ("rumore", ""),
}

MEDIA_OVERRIDES = {
    (DATE, "09:22", "Emilio Caniglia", "IMG-20261208-WA0001.jpg"):
        "Screenshot del tracking della spedizione delle calze della "
        "Befana, in transito dalla Polonia con consegna prevista il 10 "
        "dicembre.",
    (DATE, "09:30", "Emilio Caniglia", "IMG-20261208-WA0002.jpg"):
        "Dettaglio del tracking: il pacco delle calze è arrivato ad "
        "Avezzano.",
    (DATE, "12:50", "Emilio Caniglia", "IMG-20261208-WA0016.jpg"):
        "Foto di gruppo del comitato allo stand del mercatino di "
        "Natale, allestito a tema \"Classe 1987\".",
    (DATE, "12:50", "Emilio Caniglia", "IMG-20261208-WA0017.jpg"):
        "Selfie di due membri del comitato allo stand, con cappelli "
        "natalizi e pass dell'evento al collo.",
    (DATE, "12:59", "Elvis Ippoliti", "VID-20261208-WA0018.mp4"):
        "Video scherzoso: alla stand si prepara il vin brulè, "
        "mescolato in un grande paiolo.",
    (DATE, "13:20", "Elvis Ippoliti", "VID-20261208-WA0024.mp4"):
        "Video: le fette di arancia e le spezie che friggono nel "
        "paiolo per il vin brulè.",
    (DATE, "15:34", "Elvis Ippoliti", "IMG-20261208-WA0025.jpg"):
        "Selfie di due membri del comitato allo stand dei giochi "
        "arcade a tema.",
    (DATE, "15:56", "Costance Rossi", "IMG-20261208-WA0026.jpg"):
        "Foto del banco regali del comitato, con decorazioni natalizie "
        "e gadget in vendita.",
    (DATE, "15:57", "Daniele Boscolo", "IMG-20261208-WA0027.jpg"):
        "Alcune donne del comitato e una bambina al banco regali.",
    (DATE, "15:58", "Daniele Boscolo", "IMG-20261208-WA0032.jpg"):
        "Gruppo di membri del comitato riunito al tavolo della cassa, "
        "sotto il gazebo a tema videogiochi.",
    (DATE, "17:11", "Emanuele Sciarra", "IMG-20261208-WA0033.jpg"):
        "Lo stand dell'AVIS al mercatino.",
    (DATE, "17:11", "Emanuele Sciarra", "IMG-20261208-WA0034.jpg"):
        "Lo stand \"Da Zio Elvis\" con vin brulè e decorazioni "
        "natalizie, in serata.",
    (DATE, "17:11", "Emanuele Sciarra", "IMG-20261208-WA0036.jpg"):
        "Gli stand della Protezione Civile e dell'ANSPI/oratori, con "
        "dolci artigianali in vendita.",
    (DATE, "17:11", "Emanuele Sciarra", "IMG-20261208-WA0038.jpg"):
        "Lo stand di regali e gadget del comitato, con alcune mamme, "
        "una bambina e due membri del comitato sullo sfondo.",
    (DATE, "17:11", "Emanuele Sciarra", "IMG-20261208-WA0040.jpg"):
        "Le decorazioni natalizie gonfiabili (Babbo Natale e renne) "
        "nella piazza, in serata.",
    (DATE, "17:11", "Emanuele Sciarra", "VID-20261208-WA0037.mp4"):
        "Video della piazza illuminata la sera, con le bancarelle del "
        "mercatino.",
    (DATE, "17:11", "Emanuele Sciarra", "VID-20261208-WA0039.mp4"):
        "Video dello stand della Pro Loco, con la cassetta delle "
        "offerte a tema Polo Nord.",
    (DATE, "17:40", "Antonella Profeta", "IMG-20261208-WA0041.jpg"):
        "Selfie di quattro donne del comitato allo stand.",
    (DATE, "17:55", "Dante Caniglia", "IMG-20261208-WA0042.jpg"):
        "Alcuni membri del comitato sotto il gazebo a tema videogiochi, "
        "in serata.",
    (DATE, "17:59", "Emanuele Sciarra", "IMG-20261208-WA0043.jpg"):
        "Il presepe allestito in piazza per i mercatini.",
    (DATE, "17:59", "Emanuele Sciarra", "VID-20261208-WA0044.mp4"):
        "Video della banda musicale vestita da Babbo Natale che sfila "
        "in piazza.",
    (DATE, "18:10", "Emanuele Sciarra", "VID-20261208-WA0047.mp4"):
        "Video della folla radunata in piazza per l'accensione "
        "dell'albero di Natale.",
    (DATE, "18:56", "Elvis Ippoliti", "IMG-20261208-WA0048.jpg"):
        "Selfie di tre membri del comitato allo stand, con alle spalle "
        "il banner a tema videogiochi.",
    (DATE, "18:59", "Alessandra Simonetti", "IMG-20261208-WA0050.jpg"):
        "Quattro donne del comitato mangiano un panino allo stand, in "
        "serata.",
    (DATE, "18:59", "Alessandra Simonetti", "VID-20261208-WA0052.mp4"):
        "Video di un gruppo di donne del comitato che mangiano insieme "
        "allo stand.",
    (DATE, "21:25", "Emanuele Sciarra", "IMG-20261208-WA0060.jpg"):
        "Foto di gruppo del comitato (\"Classe 1987\") davanti "
        "all'albero di Natale illuminato in piazza, a fine serata.",
}

# Grafiche augurali generiche, doppioni di invio e scatti ripetuti della
# stessa foto di gruppo (banco cassa, selfie sotto l'albero): si tiene un
# solo esemplare rappresentativo per scena, vedi digest_lib.build_digest.
_SKIP_FILES = {
    ("00:03", "IMG-20261208-WA0000.jpg"),
    ("09:35", "IMG-20261208-WA0003.jpg"),
    ("10:28", "IMG-20261208-WA0013.jpg"),
    ("13:04", "VID-20261208-WA0023.mp4"),
    ("15:57", "IMG-20261208-WA0029.jpg"),
    ("15:58", "IMG-20261208-WA0030.jpg"),
    ("17:11", "IMG-20261208-WA0035.jpg"),
    ("18:02", "VID-20261208-WA0045.mp4"),
    ("18:03", "VID-20261208-WA0046.mp4"),
    ("18:59", "IMG-20261208-WA0049.jpg"),
    ("18:59", "VID-20261208-WA0051.mp4"),
    ("19:00", "IMG-20261208-WA0053.jpg"),
    ("19:00", "IMG-20261208-WA0054.jpg"),
    ("19:00", "IMG-20261208-WA0055.jpg"),
    ("19:00", "IMG-20261208-WA0056.jpg"),
    ("19:32", "IMG-20261208-WA0027.jpg"),
    ("19:32", "IMG-20261208-WA0029.jpg"),
    ("19:32", "IMG-20261208-WA0057.jpg"),
    ("19:32", "IMG-20261208-WA0059.jpg"),
    ("21:25", "IMG-20261208-WA0061.jpg"),
    ("21:25", "IMG-20261208-WA0062.jpg"),
    ("21:25", "IMG-20261208-WA0063.jpg"),
    ("21:25", "IMG-20261208-WA0064.jpg"),
    ("21:25", "IMG-20261208-WA0065.jpg"),
    ("21:25", "IMG-20261208-WA0066.jpg"),
}


def _skip_files(time_, fname):
    return (time_, fname) in _SKIP_FILES


if __name__ == "__main__":
    build_digest(
        DATE, CURATED, MEDIA_OVERRIDES,
        audio_curated=AUDIO_CURATED,
        extra_skip_media=_skip_files,
        extra_skip_label="foto non significative/doppioni scartati",
    )
