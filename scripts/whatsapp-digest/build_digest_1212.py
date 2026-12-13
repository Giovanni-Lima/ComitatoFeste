#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Digest del 2026-12-12 — solo dati di curatela, logica comune in digest_lib.py.

Finestra 07:35-22:09 (export Dropbox del 13/12 delle 09:08; nessun messaggio
il 13/12). Giornata dominata dalla tombolata del 26 dicembre: cartellone
(il modello vecchio, Lutech chiuso il sabato) poi ritrovato già in sala, tavoli e
panche (15 completi per 100 €, consegna il 24 o il 26), carta rossa per i tavoli
a 2,70 € il rotolo e discussione se serva davvero la tovaglia, fogliettini per
chiudere i numeri (almeno 300), cartoncini e chiodini, premi raccolti nei
negozi (buoni, pasticceria Paola, Favola da ritirare), idea di Grinch con
costume o trucco di Di Loreto. Emilio riassume la riunione di venerdì 11
(azienda di Massa d'Albe per fuochi e spari, prime calze confezionate,
locandina della tombolata in arrivo); Serena propone le Majorette di
Collarmele alla Befana; Alessandra segnala un gruppo di Orticchio alla
tombolata (l'Orticchio ne fa una il 27). Alessandra ha 30 calze prenotate.
Foto dei prodotti delle calze, selfie e battute sono rumore o scartati
(due GIF e due selfie). Nessuna menzione di Giovanni Lima.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from digest_lib import build_digest

DATE = "2026-12-12"

CURATED = {
    ("10:08", "Serena Di Stefano"): ("domanda",
        "Chiede se va bene che alla Befana venga il gruppo delle Majorette "
        "di Collarmele a fare un'esibizione (c'è anche Naima)."),
    ("10:13", "Alessandra Toracchio"): ("domanda",
        "Per la tombolata parteciperà un bel gruppetto di Orticchio, alcuni "
        "dei quali sono nella Pro Loco di Orticchio, che il 27 fa anche lei "
        "una tombolata: se vengono da noi sarebbe giusto che qualcuno "
        "partecipasse alla loro. Chiede cosa ne pensano."),
    ("10:16", "Alessandra Toracchio"): ("info",
        "Chiede una foto con i prodotti delle calze, nel caso qualcuno "
        "glielo chieda, perché non ricorda tutto quello che c'è dentro; "
        "aggiunge che servono più tavoli e panche."),
    ("12:53", "Alessandra Toracchio"): ("info",
        "Serve la locandina per la tombolata, così da sponsorizzarla."),
    ("15:10", "Emilio Caniglia"): ("decisione",
        "Sintesi della riunione di venerdì 11 dicembre: per gli spari e i "
        "fuochi d'artificio c'è stata una convergenza sull'azienda di Massa "
        "d'Albe, che verrà contattata nei prossimi giorni per organizzare "
        "un incontro in sede. Sono state confezionate le prime calze della "
        "Befana e c'è stato un confronto sull'organizzazione della "
        "tombolata: nelle prossime ore usciranno la locandina e un "
        "contenuto social per l'evento del 26 dicembre. Chiede se c'è "
        "qualche volontario per prendere le prenotazioni della tombolata."),
    ("16:03", "Alessandra Toracchio"): ("info",
        "Servono fogliettini per chiudere i numeri che escono alla "
        "tombolata: almeno 300 (immagine di post-it colorati)."),
    ("16:07", "Alessandra Toracchio"): ("info",
        "Per l'allestimento della tombolata ci sono già i pacchi regalo "
        "grandi, le tovaglie rosse per i tavoli e le palle usate ai "
        "mercatini; manca qualcosa da mettere intorno al tombolone. "
        "Servirebbero anche bicchieri e tovaglioli."),
    ("16:08", "Alessandra Toracchio"): ("info",
        "Ha 30 calze prenotate."),
    ("18:02", "Emilio Caniglia"): ("info",
        "Alle 18:30, a Lecce, l'azienda di Massa d'Albe farà i fuochi "
        "d'artificio: chi è interessato può vederli lì."),
    ("18:30", "Serena Di Stefano"): ("info",
        "È passata da Lucio Trinchini, che le ha detto di ripassare "
        "mercoledì: le farà trovare un premio."),
}

AUDIO_CURATED = {
    (DATE, "11:47", "Alessandra Toracchio", "PTT-20261212-WA0017.opus"): ("info",
        "Per il Grinch: se lo si dice a Di Loreto, lui lo fa e fa il "
        "trucco, basta avvisarlo."),
    (DATE, "11:48", "Antonio Aceto", "PTT-20261212-WA0018.opus"): ("rumore", ""),
    (DATE, "12:11", "Alessandra Toracchio", "PTT-20261212-WA0020.opus"): ("info",
        "Sulle dimensioni del cartellone della tombolata direbbe quello "
        "più grande, ma dipende dal prezzo; se costa troppo no: farsi "
        "fare i prezzi."),
    (DATE, "16:15", "Elvis Ippoliti", "PTT-20261212-WA0026.opus"): ("info",
        "Sul buono del parrucchiere (per i premi): non ricorda il valore, "
        "era un taglio maschile o una piega femminile, circa una quindicina "
        "di euro; meglio chiedere a Cedro."),
}

AUDIO_MERGES = [
    {
        "anchor_time": "10:17", "anchor_sender": "Alessandra Toracchio",
        "type": "info",
        "text": (
            "Alessandra: servono più tavolini e più panche, perché con "
            "l'iPhone in palio verrà più gente (soprattutto ragazzi): ci si "
            "deve aspettare almeno 150 persone, visto che già i soci sono "
            "30 e con i parenti ci si arriva facilmente. Si informa alla "
            "Pro Loco di Lecce, che l'anno scorso ha preso le panche da "
            "noi (quelle grosse, più larghe e lunghe), per vedere il "
            "prezzo e confrontarlo."
        ),
        "members": ["PTT-20261212-WA0002.opus", "PTT-20261212-WA0003.opus"],
    },
]

TEXT_MERGES = [
    {
        "anchor_time": "07:35", "anchor_sender": "Costance Rossi",
        "type": "domanda",
        "text": (
            "Costance chiede se può scrivere a Lutech per il cartellone "
            "della tombolata e se le mandano una foto di quelli vecchi (che "
            "ha come modello: Alessandra la manda); Emilio dice di sì, ma "
            "di sabato sono chiusi. Costance gliel'ha mandato e chiede le "
            "misure: Emilio, come l'anno scorso, con i numeri visibili da "
            "una giusta distanza; Alessandra: circa 70x100. La struttura "
            "dietro dovrebbe stare già da Don Enzo."
        ),
        "members": [["07:35", "Costance Rossi"], ["07:53", "Alessandra Toracchio"],
                    ["07:55", "Costance Rossi"], ["08:33", "Emilio Caniglia"],
                    ["08:38", "Costance Rossi"], ["08:45", "Costance Rossi"],
                    ["08:46", "Costance Rossi"], ["08:56", "Emilio Caniglia"],
                    ["09:06", "Costance Rossi"], ["09:12", "Alessandra Toracchio"]],
    },
    {
        "anchor_time": "09:13", "anchor_sender": "Alessandra Toracchio",
        "type": "info",
        "text": (
            "Carta rossa per i tavoli: Alessandra l'ha in negozio a 3,50 € "
            "il rotolo; ogni rotolo copre circa 3 panche. Con 10 rotoli "
            "c'è uno sconto di 5 € (35-5 = 30), poi dice che li mette a "
            "2,70 € il rotolo, cioè 27 €; chiede se deve metterli da "
            "parte."
        ),
        "members": [["09:13", "Alessandra Toracchio"], ["10:10", "Alessandra Toracchio"],
                    ["10:37", "Alessandra Toracchio"], ["10:53", "Alessandra Toracchio"],
                    ["10:54", "Alessandra Toracchio"]],
    },
    {
        "anchor_time": "10:14", "anchor_sender": "Alessandra Simonetti",
        "type": "decisione",
        "text": (
            "Tavoli e panche per la tombolata: Alessandra Simonetti ha "
            "chiamato lo zio: 10 tavoli con 20 panche più il trasporto "
            "(andata e ritorno) costano 100 € (qualcosina in meno, da "
            "contrattare). Antonella chiede se non li noleggi Daniele CB; "
            "Aceto propone di chiedere 15 tavoli e 30 panche, anche a "
            "100 € ce lo si può permettere. Simonetti contratta sul "
            "numero e lo zio accetta: 15 completi per 100 €. Si chiede "
            "che li porti e li riprenda il 24 mattina o il 26 mattina; "
            "Ilenia preferisce il 24, per iniziare a preparare la sala, "
            "se ci danno l'ok dopo le pulizie."
        ),
        "members": [["10:14", "Alessandra Simonetti"], ["10:15", "Alessandra Simonetti"],
                    ["10:17", "Alessandra Simonetti"], ["10:40", "Antonella Profeta"],
                    ["11:17", "Antonio Aceto"], ["11:19", "Antonio Aceto"],
                    ["11:24", "Alessandra Simonetti"], ["11:26", "Alessandra Simonetti"],
                    ["11:38", "Antonio Aceto"], ["11:42", "Antonio Aceto"],
                    ["11:48", "Ilenia Piccozzi"], ["11:48", "Alessandra Simonetti"],
                    ["11:49", "Alessandra Simonetti"], ["11:50", "Ilenia Piccozzi"]],
    },
    {
        "anchor_time": "11:27", "anchor_sender": "Elvis Ippoliti",
        "type": "info",
        "text": (
            "Il Grinch: Elvis propone di trovare un vestito, oppure di far "
            "fare il trucco a Di Loreto. Aceto l'ha visto in un negozio "
            "di cinesi a 19,90 € e gira un'immagine di riferimento (tuta con "
            "pelo verde); Tina ha un pigiamone verde senza maschera e lo "
            "mette a disposizione (foto). Aceto: il trucco è a parte e deve "
            "metterlo Elvis."
        ),
        "members": [["11:27", "Elvis Ippoliti"], ["11:36", "Antonio Aceto"],
                    ["11:36", "Elvis Ippoliti"], ["11:37", "Antonio Aceto"],
                    ["11:38", "Elvis Ippoliti"], ["11:43", "Tina Giarrante"],
                    ["11:45", "Antonio Aceto"], ["11:46", "Tina Giarrante"],
                    ["11:46", "Elvis Ippoliti"], ["11:47", "Elvis Ippoliti"],
                    ["11:47", "Tina Giarrante"], ["11:48", "Antonio Aceto"]],
    },
    {
        "anchor_time": "11:58", "anchor_sender": "Costance Rossi",
        "type": "domanda",
        "text": (
            "Costance chiede quale grandezza scegliere per il cartellone "
            "(foto di riferimento): Aceto indica quello mostrato; Costance "
            "non può dirlo oggi e chiede se far fare il prezzo per entrambi; "
            "Alessandra dice di sì."
        ),
        "members": [["11:58", "Costance Rossi"], ["12:12", "Antonio Aceto"],
                    ["12:16", "Costance Rossi"], ["12:18", "Alessandra Toracchio"]],
    },
    {
        "anchor_time": "13:20", "anchor_sender": "Costance Rossi",
        "type": "info",
        "text": (
            "Costance mostra un cartellone fatto a mano; dovrebbero aver "
            "lasciato i cartelloni giù (in sala) e Livio le ha detto che ci "
            "sono anche cartelloni per effettuare la tombola: alle 15:30, "
            "quando porta Mia, controlla. Alessandra: facci sapere."
        ),
        "members": [["13:20", "Costance Rossi"], ["13:29", "Costance Rossi"],
                    ["13:30", "Alessandra Toracchio"]],
    },
    {
        "anchor_time": "15:29", "anchor_sender": "Costance Rossi",
        "type": "decisione",
        "text": (
            "Costance ha trovato in sala i tavoli e il tabellone della "
            "tombolata (foto): basterebbero una pulita e una ripassata di "
            "pennarello, ghirlande e via; servono 4 tavoli più alti. "
            "Chiede se va bene così, per avvisare Luca che il problema è "
            "risolto: Tina, Elvis, Ilenia, Aceto, Alessandra e Ugo "
            "approvano. Luca è avvisato."
        ),
        "members": [["15:29", "Costance Rossi"], ["15:30", "Costance Rossi"],
                    ["15:35", "Costance Rossi"], ["15:40", "Costance Rossi"],
                    ["15:52", "Costance Rossi"], ["15:52", "Tina Giarrante"],
                    ["15:53", "Elvis Ippoliti"], ["15:55", "Ilenia Piccozzi"],
                    ["15:56", "Antonio Aceto"], ["16:02", "Alessandra Toracchio"],
                    ["16:46", "Ugo Trinchini"], ["16:47", "Costance Rossi"]],
    },
    {
        "anchor_time": "16:14", "anchor_sender": "Costance Rossi",
        "type": "info",
        "text": (
            "Giro dei premi per la tombolata: Costance chiede a Elvis il "
            "valore del buono di Cristian (circa 15 €, secondo Elvis e "
            "Aceto) e che uno vada da Concezio e al distributore di "
            "Pescina. Giri fatti e tutto posato in sede; mancano la "
            "Pasticceria Paola, Concezio (lo chiama Ugo), La Favola da "
            "ritirare (domani Simonetti) e, se qualcuno vuole, Agritec, "
            "Casa Idea e Lucio Trinchini (ci passa Serena). Paola ha dato "
            "3 buoni da due colazioni ciascuno."
        ),
        "members": [["16:14", "Costance Rossi"], ["16:15", "Costance Rossi"],
                    ["16:42", "Antonio Aceto"], ["16:54", "Costance Rossi"],
                    ["16:55", "Costance Rossi"], ["16:55", "Alessandra Simonetti"],
                    ["16:56", "Costance Rossi"], ["16:56", "Elvis Ippoliti"],
                    ["16:57", "Serena Di Stefano"], ["17:22", "Costance Rossi"]],
    },
    {
        "anchor_time": "17:59", "anchor_sender": "Alessandra Polce",
        "type": "info",
        "text": (
            "Tovaglie per i tavoli: Alessandra Polce si offre di procurare "
            "quelle bianche (chiede quante ne servono). Aceto: \"almeno "
            "spezzano con le tovaglie rosse\", è più bello apparecchiato. "
            "Costance e Ilenia: i tavoli e le panche sono nuovi e le classi "
            "dell'85 e dell'86 non le hanno messe: con i soldi risparmiati "
            "(tabellone e tovaglie) si comprano le caramelle per le calze. "
            "Alessandra Toracchio: si faccia come si vuole."
        ),
        "members": [["17:59", "Alessandra Polce"], ["18:04", "Antonio Aceto"],
                    ["18:05", "Alessandra Polce"], ["18:05", "Costance Rossi"],
                    ["18:05", "Elvis Ippoliti"], ["18:05", "Antonio Aceto"],
                    ["18:05", "Alessandra Simonetti"], ["18:06", "Costance Rossi"],
                    ["18:32", "Ilenia Piccozzi"], ["19:01", "Alessandra Toracchio"]],
    },
    {
        "anchor_time": "19:38", "anchor_sender": "Alessandro Di Benedetto",
        "type": "info",
        "text": (
            "Per chiudere i numeri della tombola: Alessandro Di Benedetto "
            "ha qualche post-it; il suocero di Costance suggerisce di "
            "ritagliare cartoncini tondi e attaccarli con i chiodini (come "
            "per le lavagne di legno), così non si strappano (Ilenia "
            "d'accordo); Alessandra: bisogna comprare le puntine e i "
            "cartoncini."
        ),
        "members": [["19:38", "Alessandro Di Benedetto"], ["20:00", "Costance Rossi"],
                    ["20:01", "Ilenia Piccozzi"], ["20:46", "Alessandra Toracchio"]],
    },
]

MEDIA_OVERRIDES = {
    (DATE, "07:51", "Alessandra Toracchio", "IMG-20261202-WA0015.jpg"):
        "Immagine di riferimento del cartellone della tombolata dell'anno "
        "scorso (screenshot): due persone con costume da elfo davanti al "
        "tabellone con i numeri.",
    (DATE, "10:41", "Emilio Caniglia", "IMG-20261212-WA0005.jpg"):
        "Prodotto per le calze: Milka Choco & Cake.",
    (DATE, "10:41", "Emilio Caniglia", "IMG-20261212-WA0006.jpg"):
        "Prodotto per le calze: Ringo Goccioline (biscotti con crema al "
        "latte).",
    (DATE, "10:41", "Emilio Caniglia", "IMG-20261212-WA0007.jpg"):
        "Prodotto per le calze: Kinder Cereali.",
    (DATE, "10:41", "Emilio Caniglia", "IMG-20261212-WA0008.jpg"):
        "Prodotto per le calze: succo Valfrutta alla pera.",
    (DATE, "10:41", "Emilio Caniglia", "IMG-20261212-WA0009.jpg"):
        "Prodotto per le calze: patatine Amica Chips classica, senza "
        "glutine.",
    (DATE, "11:45", "Antonio Aceto", "IMG-20261212-WA0015.jpg"):
        "Costume da Grinch di riferimento: tuta con pelo verde e giacca "
        "rossa con cappello da Babbo Natale.",
    (DATE, "11:47", "Tina Giarrante", "IMG-20261212-WA0016.jpg"):
        "Il pigiamone verde (senza maschera) di Tina, usabile come "
        "costume da Grinch.",
    (DATE, "11:57", "Costance Rossi", "IMG-20261212-WA0019.jpg"):
        "Foto della sala durante una tombolata passata, con il palco, il "
        "pubblico ai tavoli e il tabellone sul fondo, come riferimento "
        "per le dimensioni del cartellone.",
    (DATE, "15:29", "Costance Rossi", "IMG-20261212-WA0021.jpg"):
        "I tavoli lunghi e le sedie già presenti in sala per la tombolata.",
    (DATE, "15:38", "Costance Rossi", "IMG-20261212-WA0022.jpg"):
        "Il tabellone della tombola in sala, con i numeri e i quadrati di "
        "carta da annerire.",
    (DATE, "15:44", "Costance Rossi", "IMG-20261212-WA0024.jpg"):
        "Il tabellone della tombola intero, appoggiato alla parete, con "
        "tutti i numeri da 1 a 90.",
    (DATE, "16:02", "Alessandra Toracchio", "IMG-20261212-WA0025.jpg"):
        "Screenshot di una ricerca \"postit colorati\": fogliettini adesivi "
        "da usare per chiudere i numeri della tombola.",
}

# Esclusi: la seconda copia di IMG-0019 (13:20) e di IMG-1202-0015 (11:58), un
# secondo scatto del tabellone con persone (WA0023), due selfie di Elvis (WA0027,
# WA0028), e in automatico la GIF di Grinch (VID-WA0014, senza audio).
def _extra_skip(time_, fname):
    if fname == "IMG-20261212-WA0019.jpg" and time_ == "13:20":
        return True
    if fname == "IMG-20261202-WA0015.jpg" and time_ == "11:58":
        return True
    return fname in {"IMG-20261212-WA0023.jpg", "IMG-20261212-WA0027.jpg",
                     "IMG-20261212-WA0028.jpg"}


if __name__ == "__main__":
    build_digest(DATE, CURATED, MEDIA_OVERRIDES, audio_curated=AUDIO_CURATED,
                 audio_merges=AUDIO_MERGES, text_merges=TEXT_MERGES,
                 extra_skip_media=_extra_skip,
                 extra_skip_label="doppioni e selfie scartati")
