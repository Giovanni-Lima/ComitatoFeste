#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Digest del 2026-12-17 — solo dati di curatela, logica comune in digest_lib.py.

Giornata completa 09:15-21:09. Spillatrice/puntine per le calze; scontrino
Eurospin delle caramelle; organizzazione del pomeriggio in sede; raccolta
premi per la Tombolata da vari sponsor (Leda LC, Lucio Trinchini, Amaranto,
Concezio, Leombruni, benzinaio Salvatore, buono Tigre); serata su calze e
caramelle mancanti in vista della riunione del 18/12; thread sulla
merendina sostitutiva della Milka (sondaggio in sospeso, verso Bauli);
questione del ritiro del vetro; calza senza glutine; prevendite. Nessuna
menzione di Giovanni Lima.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from digest_lib import build_digest

DATE = "2026-12-17"

CURATED = {
    ("14:14", "Costance Rossi"): ("info",
        "La pasticceria/dolciaria offrirà dei dolcetti da mettere sui "
        "tavoli della Tombolata; li consegnerà a Ugo Trinchini."),
    ("16:15", "Costance Rossi"): ("info",
        "Segnala che bisogna ritirare i premi al Tigre e da Concezio."),
}

MEDIA_OVERRIDES = {
    (DATE, "12:45", "Ilenia Piccozzi", "IMG-20261217-WA0005.jpg"): (
        "Scontrino Eurospin per l'acquisto di caramelle toffee alla "
        "frutta (23 pezzi, totale 29,65€), con sopra il resto in "
        "monete; nel messaggio successivo Ilenia scrive: \"Abbiamo "
        "comprato le caramelle e sono avanzati questi spicci\"."),
    (DATE, "12:45", "Ilenia Piccozzi", "IMG-20261217-WA0006.jpg"): (
        "Stessa foto dello scontrino Eurospin, ripetuta."),
    (DATE, "16:52", "Costance Rossi", "IMG-20261217-WA0007.jpg"): (
        "Foto del cesto regalo con capsule di caffè \"Segni d'Arte\" "
        "offerto da Amaranto come premio per la Tombolata (valore "
        "indicato: 150€)."),
    (DATE, "19:38", "Emilio Caniglia", "IMG-20261202-WA0006.jpg"): (
        "Foto del volantino dell'offerta Milka Choco&Cake, lo stock "
        "già acquistato per le calze."),
    (DATE, "19:39", "Emilio Caniglia", "IMG-20261218-WA0000.jpg"): (
        "Foto del volantino dell'offerta Bauli (Croissant Classico e "
        "Treccina Classica), alternativa proposta."),
    (DATE, "20:01", "Emilio Caniglia", "IMG-20261218-WA0004.jpg"): (
        "Pagina intera del volantino SuperFood con i prodotti Bauli "
        "(Croissant, Treccina, Buondì) e lo sconto 10% da 15€ di "
        "ordine."),
    (DATE, "21:00", "Serena Di Stefano", "IMG-20261218-WA0002.jpg"): (
        "Foto dell'ecocalendario 2026 del Comune di San Benedetto dei "
        "Marsi (raccolta porta a porta), a conferma del giorno di "
        "ritiro del vetro."),
    (DATE, "21:00", "Serena Di Stefano", "IMG-20261218-WA0003.jpg"): (
        "Zoom sul riquadro vetro/lattine dello stesso ecocalendario "
        "(ritiro ogni 14 giorni)."),
}

AUDIO_CURATED = {
    ("2026-12-17", "17:02", "Antonio Aceto", "PTT-20261217-WA0009.opus"): ("info",
        "Propone la macchinetta di cioccolatini vista nel catalogo "
        "come premio adatto per la seconda mandata della tombola, "
        "nella fascia dei biglietti da 2 euro."),
    ("2026-12-17", "17:02", "Antonio Aceto", "PTT-20261217-WA0008.opus"): ("info",
        "Ha sentito Salvatore per il buono del benzinaio di Pescina: "
        "basta passare a ritirarlo, ci andrà sabato mattina."),
    ("2026-12-17", "18:24", "Costantino Mariani", "PTT-20261217-WA0010.opus"): ("domanda",
        "Chiede se le caramelle Eurospin bastano per chiudere le "
        "calze rimanenti (circa 270)."),
    ("2026-12-17", "18:26", "Antonio Aceto", "PTT-20261217-WA0011.opus"): ("info",
        "Conferma che domani mattina verso le 10 lui e Alessandro Di "
        "Benedetto andranno a Dol Food a comprare le caramelle "
        "mancanti (Aribo, Lupo Alberto, cocomeri)."),
    ("2026-12-17", "18:27", "Costantino Mariani", "PTT-20261217-WA0012.opus"): ("info",
        "Propone che, se le caramelle arrivano domani, convenga "
        "chiudere le calze rimanenti domani sera."),
    ("2026-12-17", "18:32", "Dante Caniglia", "PTT-20261217-WA0013.opus"): ("domanda",
        "Chiede se sono passati da Perruzza per qualcosa che aveva "
        "offerto di dare quando serviva."),
}

TEXT_MERGES = [
    {
        "anchor_time": "09:15", "anchor_sender": "Vincenzo Lacasasanta",
        "type": "info",
        "text": (
            "Vincenzo segnala che le puntine della spillatrice stanno "
            "finendo; Tina ha una spillatrice extra e la porta, le "
            "puntine le prendono stamattina prima di andare, chiede "
            "ad Alessandro se le ha lui; Alessandro conferma di "
            "averle ma arriva più tardi per un impegno, chiede se "
            "bastano quelle che ci sono nell'immediato; Tina chiede "
            "di avvisare prima di passare, loro vanno prima a "
            "comprare le caramelle e poi in sede."
        ),
        "members": [
            ["09:15", "Vincenzo Lacasasanta"], ["09:16", "Tina Giarrante"],
            ["09:20", "Alessandro Di Benedetto"], ["09:22", "Tina Giarrante"],
        ],
    },
    {
        "anchor_time": "13:31", "anchor_sender": "Valentina D'Arcadia",
        "type": "domanda",
        "text": (
            "Valentina chiede chi si trova al pomeriggio in sede; "
            "Tina risponde che probabilmente ci saranno lei, "
            "Alessandro Di Benedetto e Costance, si accorderanno e "
            "scriveranno in chat; Gilda si aggiungerà se non fa "
            "troppo tardi (intende a fine turno di lavoro); Costance "
            "chiede ad Alessandro di venire ad aprire alle tre."
        ),
        "members": [
            ["13:31", "Valentina D'Arcadia"], ["13:33", "Tina Giarrante"],
            ["13:34", "Gilda Di Iulio"], ["13:34", "Valentina D'Arcadia"],
            ["13:34", "Tina Giarrante"], ["13:37", "Gilda Di Iulio"],
            ["13:39", "Tina Giarrante"], ["13:43", "Costance Rossi"],
            ["13:46", "Gilda Di Iulio"],
        ],
    },
    {
        "anchor_time": "16:42", "anchor_sender": "Costance Rossi",
        "type": "info",
        "text": (
            "Aggiornamento sui premi per la Tombolata raccolti dagli "
            "sponsor: Costance segnala un trattamento + piega da Leda "
            "LC hair style (valore 45€, Serena si offre di andare a "
            "ritirarlo) e una collana da Lucio Trinchini (79€); posta "
            "anche la foto di un cesto regalo con capsule di caffè "
            "\"Segni d'Arte\" offerto da Amaranto (valore 150€). Serena "
            "aggiorna: Concezio le porterà il suo buono domani al "
            "bar; Leombruni non ha ancora preparato il buono ma "
            "conferma 20€. Antonio Aceto (in due vocali) propone una "
            "macchinetta a gettoni come premio per la seconda mandata "
            "della tombola e riferisce di aver sentito Salvatore per "
            "il buono del benzinaio di Pescina (basta passare a "
            "ritirarlo, ci va sabato mattina). Ilenia ricorda che per "
            "la fascia da 2€ hanno un buono da 300€ lasciato dall'86, "
            "da usare per la prima tombolata. Elvis racconta che "
            "anche a lui Salvatore aveva proposto un lavaggio auto in "
            "omaggio; Antonio conferma che il benzinaio è l'Eni, non "
            "l'Agip come pensava Antonella. Antonella si offre di "
            "passare a ritirare il buono da Salvatore ma non glielo "
            "danno per mancanza di buste: lo recupererà sabato a "
            "mezzogiorno. In serata Serena porta tutti i premi "
            "raccolti."
        ),
        "members": [
            ["16:42", "Costance Rossi"], ["16:46", "Serena Di Stefano"],
            ["16:49", "Serena Di Stefano"], ["16:52", "Costance Rossi"],
            ["16:54", "Serena Di Stefano"], ["16:55", "Serena Di Stefano"],
            ["17:06", "Antonella Profeta"], ["17:06", "Ilenia Piccozzi"],
            ["17:07", "Antonella Profeta"], ["17:07", "Elvis Ippoliti"],
            ["17:09", "Antonio Aceto"], ["17:10", "Antonio Aceto"],
            ["17:10", "Serena Di Stefano"], ["17:12", "Antonella Profeta"],
            ["17:29", "Serena Di Stefano"], ["17:40", "Costance Rossi"],
            ["17:44", "Antonio Aceto"], ["17:46", "Serena Di Stefano"],
            ["18:13", "Antonella Profeta"], ["18:16", "Antonella Profeta"],
        ],
    },
    {
        "anchor_time": "18:19", "anchor_sender": "Costantino Mariani",
        "type": "info",
        "text": (
            "Costantino chiede se stasera bisogna andare in sede; "
            "Tina risponde che sono finite le caramelle e sono fermi "
            "con la piega delle calze (non quelle dell'Eurospin, le "
            "altre); oggi comunque ne hanno chiuse 208, con 22 "
            "pacchetti di caramelle presi. In un vocale Costantino "
            "chiede se le caramelle Eurospin bastano per le circa 270 "
            "calze rimaste; Ilenia pensa di no, ma Tina ritiene che il "
            "poco che manca si recuperi al volo all'Eurospin. Antonio "
            "Aceto, in un vocale, conferma che domani mattina verso "
            "le 10 lui e Alessandro Di Benedetto andranno a Dol Food "
            "a comprare le caramelle mancanti (Aribo, Lupo Alberto, "
            "cocomeri). Costantino, sempre a voce, propone che se "
            "portano le caramelle domani, convenga chiudere le calze "
            "rimanenti domani sera durante la riunione; Tina conferma: "
            "un paio di persone piegheranno e faranno i cartoncini "
            "durante la riunione stessa per non creare casino, mentre "
            "la piega vera e propria delle calze la fanno loro al "
            "volo la mattina. Ilenia ricorda che domani sera si "
            "dividono anche i premi, e Tina che bisogna decidere i "
            "premi. Costance dà la propria disponibilità per sabato "
            "pomeriggio. In un vocale Dante chiede se sono passati da "
            "Perruzza per qualcosa che aveva offerto di dare quando "
            "serviva; Costance conferma di sì. Valentina segnala di "
            "avere il blocchetto di Aceto/Ilenia e di aver già "
            "rivenduto le 60 calze che si era portata."
        ),
        "members": [
            ["18:19", "Costantino Mariani"], ["18:21", "Tina Giarrante"],
            ["18:22", "Costantino Mariani"], ["18:22", "Tina Giarrante"],
            ["18:25", "Ilenia Piccozzi"], ["18:25", "Tina Giarrante"],
            ["18:27", "Tina Giarrante"], ["18:27", "Ilenia Piccozzi"],
            ["18:28", "Tina Giarrante"], ["18:29", "Tina Giarrante"],
            ["18:30", "Costance Rossi"], ["18:32", "Costance Rossi"],
            ["18:48", "Valentina D'Arcadia"],
        ],
    },
    {
        "anchor_time": "19:38", "anchor_sender": "Emilio Caniglia",
        "type": "proposta",
        "text": (
            "Emilio comunica che domani chiederà se è tornata "
            "disponibile la merendina Milka Choco&Cake, il cui intero "
            "stock in offerta (816 pezzi a 20 centesimi) era già "
            "stato acquistato; se non fosse più disponibile nemmeno a "
            "prezzo pieno (40 centesimi), propone un'alternativa "
            "simile come la merendina Bauli, postando i volantini "
            "delle offerte Milka e Bauli (croissant/treccina "
            "classica). Serena e Valentina si dicono d'accordo "
            "comunque; Elvis preferisce la Bauli, chiedendo il "
            "prezzo: Emilio posta la pagina intera del volantino "
            "SuperFood (Bauli con sconto 10% da 15 euro) e propone di "
            "provare a farsi dare in omaggio anche un borsone Adidas "
            "per la Tombolata. Elvis suggerisce in alternativa il "
            "cornetto Bauli (29 centesimi l'uno prendendone una "
            "settantina) o il Buondì; Ilenia preferisce restare sulla "
            "Milka per avere tutte le merendine uguali, ma anche il "
            "Buondì andrebbe bene per gli zuccherini sopra che "
            "piacciono ai bambini; concludono che, se non si trova la "
            "Milka, un'alternativa vale l'altra, purché si riesca a "
            "completare le scorte."
        ),
        "members": [
            ["19:38", "Emilio Caniglia"], ["19:39", "Serena Di Stefano"],
            ["19:54", "Valentina D'Arcadia"], ["19:55", "Elvis Ippoliti"],
            ["20:02", "Emilio Caniglia"], ["20:02", "Elvis Ippoliti"],
            ["20:03", "Elvis Ippoliti"], ["20:04", "Ilenia Piccozzi"],
            ["20:06", "Elvis Ippoliti"], ["20:07", "Ilenia Piccozzi"],
            ["20:08", "Elvis Ippoliti"], ["20:09", "Ilenia Piccozzi"],
        ],
    },
    {
        "anchor_time": "20:12", "anchor_sender": "Ilenia Piccozzi",
        "type": "domanda",
        "text": (
            "Ilenia chiede se domani passa il ritiro del vetro, "
            "perché in sede ce n'è abbastanza; Elvis risponde di no. "
            "Più tardi Serena corregge: domani passa davvero; Elvis "
            "non è convinto, ricordava di averlo già portato fuori "
            "venerdì scorso e di aver avvisato il gruppo il 10 di "
            "toglierlo dalla sede; posta due foto dell'ecocalendario "
            "comunale per verificare; concludono che il prossimo "
            "passaggio utile sarà venerdì prossimo, che però è "
            "Natale."
        ),
        "members": [
            ["20:12", "Ilenia Piccozzi"], ["20:13", "Elvis Ippoliti"],
            ["20:57", "Serena Di Stefano"], ["20:59", "Elvis Ippoliti"],
            ["21:01", "Elvis Ippoliti"], ["21:01", "Serena Di Stefano"],
            ["21:09", "Elvis Ippoliti"],
        ],
    },
    {
        "anchor_time": "20:22", "anchor_sender": "Costance Rossi",
        "type": "info",
        "text": (
            "Costance ricorda di prendere qualcosa per fare una calza "
            "senza glutine: a scuola l'hanno chiesta, anche se resta "
            "a discrezione del Comitato farla o meno; si rammarica di "
            "non averci pensato prima. Elvis conferma che bisognava "
            "pensarci prima. Nello stesso scambio, Elvis chiede anche "
            "8 prevendite per domani; Serena suggerisce di lasciarle "
            "ai \"secchioni\" del bar per chi può portargliele."
        ),
        "members": [
            ["20:22", "Costance Rossi"], ["20:23", "Elvis Ippoliti"],
            ["20:24", "Elvis Ippoliti"], ["20:24", "Costance Rossi"],
            ["20:25", "Costance Rossi"], ["20:25", "Elvis Ippoliti"],
            ["20:30", "Serena Di Stefano"],
        ],
    },
]

if __name__ == "__main__":
    build_digest(DATE, CURATED, MEDIA_OVERRIDES, audio_curated=AUDIO_CURATED,
                 text_merges=TEXT_MERGES)
