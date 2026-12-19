#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Digest del 2026-12-18 — solo dati di curatela, logica comune in digest_lib.py.

Giornata completa 09:38-20:19. Sondaggio per la merendina sostitutiva della
Milka (non più disponibile); promozione delle calze in un altro gruppo
WhatsApp (oratorio di Marsia); lungo thread su bicchieri/tovaglioli/addobbi
natalizi per la Tombolata; idee sui cioccolatini premio per bambini e
adulti (Bianco Cuore / Il Boero); locandine affisse in paese; riunione
serale (con la notizia che lo sparatore non ci sarà) e recap premi
raccolti in giornata. Esclusa una foto horror fuori tema (sticker/meme,
non pertinente al Comitato). Nessuna menzione di Giovanni Lima.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from digest_lib import build_digest

DATE = "2026-12-18"

CURATED = {
    ("14:12", "Antonella Profeta"): ("info",
        "Precisa (non avendo letto tutti i messaggi) che Paolo del "
        "benzinaio di Pescina le ha detto che il buono va ritirato "
        "sabato a mezzogiorno, perché il pomeriggio è chiuso."),
}

MEDIA_OVERRIDES = {
    (DATE, "09:49", "Costance Rossi", "IMG-20261218-WA0011.jpg"): (
        "Screenshot di un altro gruppo WhatsApp (oratorio di Marsia) "
        "con l'annuncio che sabato 19/12 il Comitato Feste raccoglierà "
        "le prenotazioni delle calze della Befana."),
    (DATE, "10:10", "Alessandra Toracchio", "IMG-20261218-WA0009.jpg"): (
        "Foto di uno scaffale di negozio con diverse marche di "
        "tovaglioli di carta, a supporto della scelta."),
    (DATE, "10:55", "Antonio Aceto", "IMG-20261218-WA0010.jpg"): (
        "Selfie di due uomini sorridenti dentro un'auto, probabilmente "
        "durante la spedizione per comprare le caramelle mancanti."),
    (DATE, "11:21", "Emilio Caniglia", "IMG-20261218-WA0013.jpg"): (
        "Catalogo dei cioccolatini Witor's \"Bianco Cuore\" (gusto "
        "latte e cereali, adatto ai bambini), proposti come premio "
        "per i bambini alla tombolata."),
    (DATE, "11:21", "Emilio Caniglia", "IMG-20261218-WA0015.jpg"): (
        "Stessa pagina del catalogo \"Bianco Cuore\", con il dettaglio "
        "del meccanismo \"apri e vinci\"."),
    (DATE, "12:16", "Alessandro Di Benedetto", "IMG-20261218-WA0017.jpg"): (
        "Foto di un uomo che affigge una locandina del Comitato Feste "
        "Patronali sulla vetrina della sede."),
    (DATE, "14:37", "Emilio Caniglia", "IMG-20261218-WA0025.jpg"): (
        "Catalogo dei cioccolatini Witor's \"Il Boero\" (al liquore e "
        "ciliegia), proposto come premio per adulti."),
    (DATE, "14:37", "Emilio Caniglia", "IMG-20261218-WA0026.jpg"): (
        "Stessa pagina del catalogo \"Il Boero\", vista intera con "
        "prezzo (116,30€ per il collo da 240 pezzi)."),
    (DATE, "14:49", "Alessandra Simonetti", "IMG-20261218-WA0027.jpg"): (
        "Zoom sul dettaglio del catalogo \"Il Boero\" con il "
        "meccanismo \"apri e vinci\"."),
}


def extra_skip(time_, fname):
    # Meme horror fuori tema, non pertinente al Comitato (15:54 Alessandra
    # Toracchio): trattato come sticker/GIF di reazione.
    return fname == "IMG-20261218-WA0031.jpg"


AUDIO_CURATED = {
    ("2026-12-18", "10:10", "Alessandra Toracchio", "PTT-20261218-WA0005.opus"): ("info",
        "Stima le quantità necessarie per la tombolata: pacchi di "
        "tovaglioli doppi (almeno 300 tovaglioli) e, contando circa "
        "200 persone, almeno 500 bicchieri."),
    ("2026-12-18", "10:36", "Alessandra Toracchio", "PTT-20261218-WA0006.opus"): ("info",
        "Anche scegliendo il bianco, propone di inserire un tocco di "
        "rosso per spezzare (piantine o un quadrato di tovaglia rossa "
        "ritagliato), lasciando i tavoli il più liberi possibile "
        "visto che ci staranno già panettone e torrone."),
    ("2026-12-18", "10:36", "Alessandra Toracchio", "PTT-20261218-WA0007.opus"): ("info",
        "Obietta che tutto bianco ricorda l'allestimento di un "
        "matrimonio o un battesimo; meglio addobbare a tema natalizio "
        "visto il periodo."),
    ("2026-12-18", "11:09", "Costance Rossi", "PTT-20261218-WA0008.opus"): ("info",
        "Riferisce di aver parlato con Pierpaola: l'anno scorso per i "
        "bambini alla tombolata avevano fatto una tavolata grande "
        "unica (non separata), con le caramelle al centro; da "
        "ragionare insieme in riunione stasera."),
    ("2026-12-18", "14:43", "Antonio Aceto", "PTT-20261218-WA0018.opus"): ("info",
        "Spiega il meccanismo dei cioccolatini: aprendoli si trova "
        "scritto se si è vinto un altro cioccolatino o no, quindi "
        "comprandone due confezioni si guadagnerebbe quasi il doppio."),
    ("2026-12-18", "14:48", "Antonio Aceto", "PTT-20261218-WA0019.opus"): ("info",
        "Ribadisce la spiegazione: dentro ogni cioccolatino c'è "
        "scritto se si è vinto o no un altro cioccolatino."),
    ("2026-12-18", "14:49", "Elvis Ippoliti", "PTT-20261218-WA0020.opus"): ("info",
        "Spiega che il meccanismo è lo stesso del cioccolatino Boero: "
        "aprendolo si trova una scritta che dice se si vince un altro "
        "cioccolatino, così con un euro se ne mangiano anche due."),
    ("2026-12-18", "14:50", "Elvis Ippoliti", "PTT-20261218-WA0021.opus"): ("info",
        "Precisa che l'idea di Emilio per i bambini riguardava la "
        "tombolata; il Boero (al liquore) non è adatto ai bambini, "
        "mentre non è sicuro sull'altro tipo blu."),
    ("2026-12-18", "14:51", "Elvis Ippoliti", "PTT-20261218-WA0022.opus"): ("info",
        "Conferma che il tipo blu (al latte e cereali) è adatto ai "
        "bambini; per gli adulti, che pagano già un euro a cartella, "
        "non crede sia conveniente aggiungere anche un euro per il "
        "cioccolatino."),
    ("2026-12-18", "14:55", "Elvis Ippoliti", "PTT-20261218-WA0023.opus"): ("info",
        "Conferma che l'idea del cioccolatino per i bambini era "
        "pensata per la tombolata."),
    ("2026-12-18", "14:58", "Antonio Aceto", "PTT-20261218-WA0028.opus"): ("rumore", ""),
    ("2026-12-18", "14:58", "Elvis Ippoliti", "PTT-20261218-WA0029.opus"): ("rumore", ""),
    ("2026-12-18", "14:59", "Antonio Aceto", "PTT-20261218-WA0030.opus"): ("rumore", ""),
}

TEXT_MERGES = [
    {
        "anchor_time": "09:38", "anchor_sender": "Emilio Caniglia",
        "type": "proposta",
        "text": (
            "Emilio comunica che la merendina Milka non è più "
            "disponibile, nemmeno a prezzo pieno; posta quindi un "
            "sondaggio per scegliere un'alternativa (prezzi IVA "
            "inclusa):\nSONDAGGIO: Sostituzione Merendina Milka\n"
            "OPZIONE: Buondì Bauli - 0.42 (0 voti)\n"
            "OPZIONE: Girella Bauli - 0.42 (16 voti)\n"
            "OPZIONE: Treccina Bauli - 0.42 (1 voto)\n"
            "OPZIONE: Pan di Stelle Mulino Bianco - 0.53 (0 voti)"
        ),
        "members": [
            ["09:38", "Emilio Caniglia"], ["09:41", "Emilio Caniglia"],
        ],
    },
    {
        "anchor_time": "09:49", "anchor_sender": "Costance Rossi",
        "type": "info",
        "text": (
            "Costance posta uno screenshot di un altro gruppo "
            "WhatsApp (l'oratorio di Marsia) dove viene annunciato "
            "che sabato 19/12 il Comitato raccoglierà le prenotazioni "
            "delle calze della Befana: \"stiamo a fa pressing\", scrive "
            "scherzando; Elvis e Ilenia commentano divertiti che la "
            "gente, quando li vede, cambia strada."
        ),
        "members": [
            ["09:49", "Costance Rossi"], ["09:50", "Elvis Ippoliti"],
            ["09:50", "Ilenia Piccozzi"],
        ],
    },
    {
        "anchor_time": "10:05", "anchor_sender": "Valentina D'Arcadia",
        "type": "proposta",
        "text": (
            "Valentina chiede quanti bicchieri e tovaglioli servano "
            "per la Tombolata: ha sentito Alessandra Polce, che dice "
            "si possano prendere a Torti (poi ci si organizza per chi "
            "li porta a San Benedetto), e chiede entro quando "
            "decidere. Costance ha visto una busta di bicchieri già "
            "in sede ma non sa quanti siano. Alessandra Toracchio "
            "calcola 3 pacchi di tovaglioli (foto dello scaffale del "
            "negozio) e, in due vocali, stima almeno 300 tovaglioli e "
            "almeno 500 bicchieri per circa 200 persone. Emilio "
            "concorda, aggiungendo che la scelta va fatta anche in "
            "base alla capienza della sala e alle panche, e che "
            "apparecchiando anche solo con tovaglia di carta la sala "
            "sarà \"una bomboniera\". Valentina chiarisce che a Torti "
            "hanno solo tovaglioli bianchi; si apre una discussione "
            "sui colori: Elvis propone di aggiungere un po' di rosso "
            "e verde per Natale (centri tavola rossi su tovaglia "
            "bianca, piantine verdi, pacchetti regalo finti); Tina è "
            "d'accordo sul rosso, proponendo tovaglia rossa con il "
            "resto bianco; Alessandra Toracchio, in due vocali, "
            "obietta che il tutto bianco ricorda un matrimonio o un "
            "battesimo e che è meglio addobbare a tema natalizio, ma "
            "suggerisce di lasciare i tavoli il più liberi possibile "
            "(già occupati da panettone e torrone) e propone quadrati "
            "di tovaglia rossa ritagliati a rombo al centro, con un "
            "tavolo a parte per le bevande con tovaglia rossa intera "
            "(si offre di portarne 2-3 rotoli già stasera). Ilenia "
            "preferisce tenere solo panettone e torrone al centro, "
            "senza aggiungere altro, con tovaglie rosse e tovaglioli/"
            "bicchieri bianchi; Tina concorda. Valentina propone di "
            "riciclare la carta da regalo natalizia che ognuno ha in "
            "casa per fare dei piccoli pacchetti regalo decorativi da "
            "mettere vicino al panettone (offrendosi di prepararne "
            "alcuni con scatole vuote, fattibile anche per 25 tavoli). "
            "Emilio chiude dicendo che bianco o colorato va bene "
            "comunque, l'obiettivo è alzare l'asticella rispetto agli "
            "anni passati con premi senza patate e tavoli "
            "apparecchiati. Costance aggiunge che ci saranno anche i "
            "dolci della dolciaria (serviranno vassoi e buste per "
            "alimenti per tagliarli) e che bisogna prendere i "
            "panettoni, o farne portare uno a testa; Elvis aggiunge "
            "anche i pandori. Antonio Sabatini e Ilenia concludono che "
            "anche il bianco andrebbe bene, sarà comunque un passo "
            "avanti rispetto agli anni passati."
        ),
        "members": [
            ["10:05", "Valentina D'Arcadia"], ["10:08", "Costance Rossi"],
            ["10:10", "Alessandra Toracchio"], ["10:11", "Emilio Caniglia"],
            ["10:11", "Valentina D'Arcadia"], ["10:15", "Ilenia Piccozzi"],
            ["10:16", "Valentina D'Arcadia"], ["10:17", "Valentina D'Arcadia"],
            ["10:19", "Elvis Ippoliti"], ["10:20", "Tina Giarrante"],
            ["10:21", "Elvis Ippoliti"], ["10:22", "Valentina D'Arcadia"],
            ["10:22", "Ilenia Piccozzi"], ["10:22", "Elvis Ippoliti"],
            ["10:25", "Ilenia Piccozzi"], ["10:27", "Ilenia Piccozzi"],
            ["10:28", "Tina Giarrante"], ["10:30", "Valentina D'Arcadia"],
            ["10:31", "Valentina D'Arcadia"], ["10:33", "Valentina D'Arcadia"],
            ["10:33", "Emilio Caniglia"], ["10:38", "Costance Rossi"],
            ["10:39", "Costance Rossi"], ["10:40", "Elvis Ippoliti"],
            ["10:50", "Antonio Sabatini"], ["10:51", "Ilenia Piccozzi"],
        ],
    },
    {
        "anchor_time": "11:20", "anchor_sender": "Emilio Caniglia",
        "type": "proposta",
        "text": (
            "Dopo che Costance (in un vocale) riporta quanto detto da "
            "Pierpaola sul tavolo dei bambini alla tombolata, da "
            "discutere meglio in riunione stasera, Emilio propone "
            "un'idea per i più piccoli: posta le foto del catalogo "
            "dei cioccolatini Witor's \"Bianco Cuore\" (gusto latte e "
            "cereali, adatto ai bambini) e un'altra idea simile, "
            "spiegando che aprendo un cioccolatino se ne possono "
            "vincere altri. Elvis e Antonio Aceto trovano l'idea "
            "carina."
        ),
        "members": [
            ["11:20", "Emilio Caniglia"], ["11:21", "Emilio Caniglia"],
            ["11:22", "Elvis Ippoliti"], ["11:22", "Antonio Aceto"],
        ],
    },
    {
        "anchor_time": "11:22", "anchor_sender": "Barbara Rizio",
        "type": "domanda",
        "text": (
            "Barbara chiede se qualcuno è in sede; Costance risponde "
            "più tardi di avere dei premi da scaricare, chiedendo di "
            "essere chiamata per portarli."
        ),
        "members": [
            ["11:22", "Barbara Rizio"], ["11:38", "Costance Rossi"],
        ],
    },
    {
        "anchor_time": "12:16", "anchor_sender": "Alessandro Di Benedetto",
        "type": "info",
        "text": (
            "Alessandro posta la foto di una locandina del Comitato "
            "appena affissa in paese; Elvis si complimenta. Barbara "
            "avvisa che nel pomeriggio, se trova qualcuno, porta "
            "altre locandine; Alessandro si rende disponibile ad "
            "aprire la sede dopo le 17, chiedendo conferma; Barbara "
            "conferma."
        ),
        "members": [
            ["12:16", "Alessandro Di Benedetto"], ["12:19", "Elvis Ippoliti"],
            ["12:20", "Barbara Rizio"], ["12:57", "Alessandro Di Benedetto"],
            ["13:14", "Alessandro Di Benedetto"], ["13:59", "Barbara Rizio"],
        ],
    },
    {
        "anchor_time": "14:37", "anchor_sender": "Emilio Caniglia",
        "type": "proposta",
        "text": (
            "Emilio posta la foto del catalogo dei cioccolatini "
            "Witor's \"Il Boero\" (al liquore, \"tipo il mon Chéri\"), "
            "precisando che non va bene per i bambini: è la versione "
            "da \"grandi\", che funziona così: si acquistano 240 "
            "cioccolatini più altri 300 per le vincite eventuali, e "
            "pagando un euro a pesca si guadagna quasi il doppio. "
            "Segue uno scambio di chiarimenti (anche a voce, tra "
            "Antonio Aceto ed Elvis) sul meccanismo \"apri e vinci\" "
            "(si trova scritto se si è vinto o no un altro "
            "cioccolatino) e su quale versione sia adatta a quale "
            "pubblico: il Boero (al liquore) non per i bambini, la "
            "versione blu (al latte e cereali) sì; per gli adulti, "
            "che pagano già un euro a cartella, non è detto convenga. "
            "Alessandra Simonetti conferma postando una foto del "
            "dettaglio del catalogo. Si chiarisce che l'idea del "
            "cioccolatino-premio per i bambini era pensata per la "
            "tombolata in generale, non per un evento specifico; "
            "Alessandra Toracchio nota che sarebbe stato meglio "
            "organizzare una tombola separata per i bambini con premi "
            "tipo pesca, ma ormai è tardi per farlo; Emilio precisa "
            "che era solo un'idea generale. Costance propone, più "
            "semplicemente, un cestone di gelée al centro del tavolo "
            "per la tombolata."
        ),
        "members": [
            ["14:37", "Emilio Caniglia"], ["14:40", "Emilio Caniglia"],
            ["14:43", "Costance Rossi"], ["14:45", "Ilenia Piccozzi"],
            ["14:48", "Costance Rossi"], ["14:49", "Alessandra Simonetti"],
            ["14:51", "Alessandra Simonetti"], ["14:55", "Costance Rossi"],
            ["14:55", "Alessandra Toracchio"], ["14:55", "Emilio Caniglia"],
            ["14:56", "Costance Rossi"],
        ],
    },
    {
        "anchor_time": "18:39", "anchor_sender": "Emilio Caniglia",
        "type": "info",
        "text": (
            "Emilio ricorda la riunione di questa sera, ore 21 in "
            "sede, per ultimare l'organizzazione della Tombolata e "
            "fare un recap sulle calze della Befana e su Capodanno; "
            "precisa che lo sparatore non ci sarà per diversi motivi "
            "(cambio rispetto a quanto annunciato il 16/12). Elvis "
            "scherza (\"Inizia col botto\"); Alessandro ironizza che lo "
            "sparatore \"ha finito le cartucce\"; Emilio chiarisce che "
            "è stato lui a voler rimandare, per via degli impegni "
            "della serata; Elvis commenta \"polveri bagnate\"."
        ),
        "members": [
            ["18:39", "Emilio Caniglia"], ["18:40", "Elvis Ippoliti"],
            ["18:41", "Alessandro Di Benedetto"], ["18:41", "Emilio Caniglia"],
            ["18:41", "Elvis Ippoliti"],
        ],
    },
    {
        "anchor_time": "20:10", "anchor_sender": "Serena Di Stefano",
        "type": "info",
        "text": (
            "Serena aggiorna sui premi raccolti: Concezio le ha dato "
            "un buono da 15€; ha chiesto un premio anche a Fabio di "
            "Casa Idea (Conad), che ha accettato ma non sa dirle il "
            "valore, lo porterà lui stesso al bar. Chiede conferma a "
            "Costance di essere stata lei ad andare al Tigre; Ilenia "
            "conferma. Ilenia aggiunge di aver ritirato i premi di "
            "Totò, L'Aurora, Giulia e Mara, e di portare tutto "
            "stasera; propone di tornare domani a chiedere anche alla "
            "Conad."
        ),
        "members": [
            ["20:10", "Serena Di Stefano"], ["20:11", "Serena Di Stefano"],
            ["20:14", "Serena Di Stefano"], ["20:15", "Ilenia Piccozzi"],
            ["20:17", "Ilenia Piccozzi"], ["20:19", "Ilenia Piccozzi"],
            ["20:19", "Costance Rossi"],
        ],
    },
]

if __name__ == "__main__":
    build_digest(DATE, CURATED, MEDIA_OVERRIDES, audio_curated=AUDIO_CURATED,
                 extra_skip_media=extra_skip,
                 extra_skip_label="meme fuori tema",
                 text_merges=TEXT_MERGES)
