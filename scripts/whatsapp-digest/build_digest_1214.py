#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Digest del 2026-12-14 — solo dati di curatela, logica comune in digest_lib.py.

Finestra 08:33-21:37 (giornata completa). Mattinata di confezionamento
calze alla sede; si conferma l'iPhone come primo premio della
Tombolata (con un passaggio sulla corretta giustificazione fiscale,
risolto trattandolo come donazione) e si pubblicano le locandine di
menù e Tombolata, con un giro di recap dei post social; organizzazione
della serata del 23/12 (pulizie e montaggio tavoli) e gestione delle
richieste di intolleranze per il menù di Capodanno; riunione serale con
la confraternita di Sant'Antonio; in coda, un confronto sul fumo in
sede dopo le pulizie. Nessuna menzione di Giovanni Lima.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from digest_lib import build_digest

DATE = "2026-12-14"

CURATED = {
    ("08:33", "Ilenia Piccozzi"): ("info",
        "Comunica che in mattinata lei, Tina e Antonio vanno a "
        "confezionare le calze della Befana: chi vuole può "
        "raggiungerli alla sede."),
    ("09:38", "Serena Di Stefano"): ("info",
        "Si stupisce che la Befana sia il 7 gennaio, condividendo lo "
        "screenshot del post ufficiale della Classe 1987 che conferma "
        "quella data per la tradizionale consegna delle calze."),
    ("09:52", "Emilio Caniglia"): ("info",
        "Risponde a Dante (vedi sopra) che le calze si possono "
        "ritirare quando si vuole, basta solo il tempo necessario per "
        "confezionarle."),
    ("12:42", "Emilio Caniglia"): ("info",
        "Convoca per questa sera, alle 20:30/21 in sede (o altro "
        "luogo), un incontro con la confraternita di Sant'Antonio."),
    ("10:58", "Chiara Gargano"): ("info",
        "Pubblica il post della Tombolata di Natale: sabato 26 "
        "dicembre 2026, dalle ore 16:30, ai locali parrocchiali di San "
        "Cipriano (San Benedetto dei Marsi); prenotazioni tramite "
        "Costance (353 4298718), Antonio Sabatini (338 5429729) o "
        "Emilio (320 8755167). "
        "https://www.instagram.com/p/Dg7LzYNtCzi/?knvt=cG55aG56Z3FmMHZo"),
    ("11:08", "Chiara Gargano"): ("info",
        "Fa il punto sui post pubblicati: sulla pagina del Comitato ha "
        "condiviso Befana "
        "(https://www.facebook.com/photo.php?fbid=122121377313506060&set=pb.61595181806599.-2207520000&type=3), "
        "Capodanno "
        "(https://www.facebook.com/photo.php?fbid=122125525785506060&set=pb.61595181806599.-2207520000&type=3), "
        "Menù "
        "(https://www.facebook.com/photo.php?fbid=122125533117506060&set=pb.61595181806599.-2207520000&type=3) "
        "e Tombola "
        "(https://www.facebook.com/photo.php?fbid=122125650051506060&set=pb.61595181806599.-2207520000&type=3); "
        "sul gruppo San Benedetto ha ricondiviso Capodanno "
        "(https://www.facebook.com/photo?fbid=122125525785506060&set=a.122100254283506060) "
        "e Tombola "
        "(https://www.facebook.com/photo?fbid=122125650051506060&set=a.122100254283506060), "
        "chiedendo di controllare che sia tutto ok."),
}

MEDIA_OVERRIDES = {
    (DATE, "09:38", "Serena Di Stefano", "IMG-20261214-WA0006.jpg"):
        "Screenshot del post Facebook della Classe 1987 che conferma "
        "la consegna delle calze della Befana per il 7 gennaio 2027.",
    (DATE, "10:27", "Tina Giarrante", "IMG-20261214-WA0008.jpg"):
        "Foto del gruppo al lavoro in sede sul confezionamento delle "
        "calze della Befana, tra scatole di merendine e materiale "
        "vario.",
    (DATE, "18:30", "Elvis Ippoliti", "IMG-20261214-WA0018.jpg"):
        "Foto del panettone (pasticceria Buccilli) lasciato in sede "
        "come premio della lotteria, con una bottiglia di vino.",
}

AUDIO_CURATED = {
    (DATE, "09:48", "Dante Caniglia", "PTT-20261214-WA0003.opus"): ("domanda",
        "Chiede se, per chi vende le calze fuori San Benedetto, sia "
        "possibile consegnarle qualche giorno prima rispetto al "
        "giorno del ritiro ufficiale."),
    (DATE, "10:07", "Antonio Aceto", "PTT-20261214-WA0004.opus"): ("info",
        "Chiede che nell'immagine della Tombolata venga messo come "
        "primo premio l'iPhone, perché è quello che la gente desidera "
        "di più (vedi sopra il seguito con Chiara ed Emanuele)."),
    (DATE, "10:14", "Elvis Ippoliti", "PTT-20261214-WA0005.opus"): ("domanda",
        "Prima di scrivere i premi della Tombolata in chiaro sulla "
        "locandina, chiede di informarsi bene: come si giustifica un "
        "premio da 1800€? Meglio non procedere senza saperlo con "
        "certezza."),
    (DATE, "16:26", "Emanuele Sciarra", "PTT-20261214-WA0011.opus"): ("info",
        "Riferisce di aver chiamato Gianvito: nessun problema per le "
        "intolleranze, basta scrivere l'esigenza (lattosio, celiachia, "
        "ecc., anche niente formaggio) sulla prenotazione del tavolo; "
        "non ha però saputo precisare con esattezza cosa si possa "
        "variare nel menù."),
}

_skip_files = {
    "IMG-20261214-WA0007.jpg",  # stesso soggetto di WA0008, angolo meno chiaro
    "IMG-20261214-WA0009.jpg",  # screenshot di un evento analogo di un altro comitato, citato solo come precedente
}


def _skip(time_, fname):
    return fname in _skip_files


TEXT_MERGES = [
    {
        "anchor_time": "09:39", "anchor_sender": "Maria Buttari",
        "type": "domanda",
        "text": (
            "Maria chiede a chi rivolgersi per prenotare le calze; "
            "Serena si offre di mettergliene da parte, chiedendo "
            "quante; Maria ne chiede due per i suoi bambini, "
            "riservandosi di chiederne altre in seguito."
        ),
        "members": [
            ["09:39", "Maria Buttari"], ["09:40", "Serena Di Stefano"],
            ["09:45", "Maria Buttari"],
        ],
    },
    {
        "anchor_time": "10:06", "anchor_sender": "Chiara Gargano",
        "type": "domanda",
        "text": (
            "Chiara propone di mettere 5€ a testa per sponsorizzare i "
            "post su Instagram e Facebook e farli girare di più, "
            "chiedendo un parere al gruppo."
        ),
        "members": [["10:06", "Chiara Gargano"], ["10:07", "Chiara Gargano"]],
    },
    {
        "anchor_time": "10:18", "anchor_sender": "Chiara Gargano",
        "type": "info",
        "text": (
            "Chiara conferma che sta per aggiungere l'iPhone alla "
            "locandina della Tombolata (non era al corrente del dubbio "
            "sollevato da Elvis). Costance ha nel frattempo già chiesto "
            "a Monica; Emanuele chiarisce che la giustificazione "
            "corretta è trattarlo come una donazione, come già fatto "
            "per il Bimby messo in palio alla lotteria del Comitato: "
            "Chiara procede ad aggiungerlo."
        ),
        "members": [
            ["10:18", "Chiara Gargano"], ["10:18", "Chiara Gargano"],
            ["10:28", "Chiara Gargano"], ["10:29", "Elvis Ippoliti"],
            ["10:30", "Costance Rossi"], ["10:31", "Emanuele Sciarra"],
            ["10:36", "Chiara Gargano"],
        ],
    },
    {
        "anchor_time": "10:13", "anchor_sender": "Costance Rossi",
        "type": "info",
        "text": (
            "Costance chiede chi può aiutare, la sera del 23 dicembre "
            "alle 20:45, a pulire la sala (il 24 non sarebbe "
            "possibile). Luca, in ferie dal 21/22, si rende disponibile "
            "per tavoli e sedie; Costance ha già chiesto ad Annamaria "
            "il via libera per montare i tavoli già la sera del 23, "
            "dopo la recita: resta da capire se quelli de \"il "
            "Trabucco\" vengano scaricati il 23 sera o solo il 26 "
            "mattina. Alessandra Simonetti conferma che per lei (e per "
            "un'altra persona di cui aspetta certezza sul giorno) non "
            "ci sono problemi: il 23 fa il turno pomeriggio ma può "
            "arrivare per le 21:30."
        ),
        "members": [
            ["10:13", "Costance Rossi"], ["10:46", "Luca Cicchelli"],
            ["10:47", "Costance Rossi"], ["10:49", "Luca Cicchelli"],
            ["10:53", "Costance Rossi"], ["10:53", "Costance Rossi"],
            ["10:54", "Luca Cicchelli"], ["11:22", "Alessandra Simonetti"],
            ["11:22", "Costance Rossi"], ["11:22", "Costance Rossi"],
            ["11:23", "Costance Rossi"], ["11:23", "Alessandra Simonetti"],
        ],
    },
    {
        "anchor_time": "14:24", "anchor_sender": "Emanuele Sciarra",
        "type": "domanda",
        "text": (
            "Emanuele condivide (screenshot non incluso) una richiesta "
            "arrivata sui social di una variazione al menù di "
            "Capodanno per un'intolleranza, chiedendo cosa rispondere. "
            "Costance propone di verificare con Teresa se è possibile "
            "fare una variazione; Chiara propone come risposta "
            "ufficiale di invitare chi scrive a contattarli in privato "
            "per trovare la soluzione più adatta. Emanuele ricorda che "
            "va comunque chiesto prima a Gianvito, offrendosi di "
            "passare di persona a verificare; Luca aggiunge di "
            "chiedere a Gianvito anche delle altre eventuali "
            "intolleranze, per regolarsi per tempo. Valentina "
            "D'Arcadia segnala di avere un'amica intollerante al "
            "glutine interessata, in attesa di una sua conferma, e "
            "chiede di essere aggiornata."
        ),
        "members": [
            ["14:24", "Emanuele Sciarra"], ["14:25", "Chiara Gargano"],
            ["14:26", "Costance Rossi"], ["14:27", "Chiara Gargano"],
            ["14:27", "Chiara Gargano"], ["14:28", "Emanuele Sciarra"],
            ["14:29", "Chiara Gargano"], ["14:35", "Luca Cicchelli"],
            ["16:02", "Valentina D'Arcadia"],
        ],
    },
    {
        "anchor_time": "17:29", "anchor_sender": "Costance Rossi",
        "type": "domanda",
        "text": (
            "Costance chiede se stasera bisogna fare altre calze; Tina "
            "risponde che stasera c'è la riunione con la confraternita "
            "quindi non è sicura, ma che lei, Ilenia, Antonio e "
            "Alessandra comunque tornano anche domani mattina, orario "
            "più comodo per loro; Costance replica che di mattina per "
            "lei non va bene; Serena avvisa che stasera non ci sarà."
        ),
        "members": [
            ["17:29", "Costance Rossi"], ["17:49", "Tina Giarrante"],
            ["17:50", "Tina Giarrante"], ["17:58", "Costance Rossi"],
            ["18:03", "Serena Di Stefano"],
        ],
    },
    {
        "anchor_time": "18:54", "anchor_sender": "Costance Rossi",
        "type": "info",
        "text": (
            "Costance ha mandato la locandina della sede a Gabriella "
            "per la stampa: chiede se va plastificata, Antonio risponde "
            "di no visto che resta all'interno. Sarà pronta domani "
            "pomeriggio, ma resta da capire chi possa andarla a "
            "ritirare: Antonio non può, lavora il turno pomeriggio."
        ),
        "members": [
            ["18:54", "Costance Rossi"], ["18:55", "Costance Rossi"],
            ["19:20", "Antonio Aceto"], ["20:10", "Costance Rossi"],
            ["20:10", "Costance Rossi"], ["20:19", "Antonio Aceto"],
            ["21:37", "Costance Rossi"],
        ],
    },
]

AUDIO_MERGES = [
    {
        "anchor_time": "18:31", "anchor_sender": "Elvis Ippoliti",
        "type": "info",
        "text": (
            "Elvis trova puzza di fumo in sede nonostante le pulizie "
            "appena fatte, e chiede di evitare di fumare dentro o "
            "quantomeno di aprire le finestre quando capita: è "
            "preoccupato per l'impressione su chi viene in sede per "
            "preventivi o incontri (il locale \"puzza\" come una "
            "cantina). Tina ammette (in un messaggio di testo) di "
            "essersi fumata una sigaretta vicino a una finestra già "
            "aperta in cucina, scusandosi; Ilenia esprime il "
            "dispiacere di aver pulito e sistemato tutto invano. "
            "Maikel concorda: meglio non fumare affatto dentro la "
            "sede, oltre ad aprire le finestre."
        ),
        "members": [
            "PTT-20261214-WA0012.opus", "PTT-20261214-WA0013.opus",
            "PTT-20261214-WA0014.opus", "PTT-20261214-WA0015.opus",
            "PTT-20261214-WA0016.opus", "PTT-20261214-WA0017.opus",
        ],
    },
]

if __name__ == "__main__":
    build_digest(DATE, CURATED, MEDIA_OVERRIDES, extra_skip_media=_skip,
                 extra_skip_label="foto non significative/doppioni scartati",
                 text_merges=TEXT_MERGES, audio_curated=AUDIO_CURATED,
                 audio_merges=AUDIO_MERGES)
