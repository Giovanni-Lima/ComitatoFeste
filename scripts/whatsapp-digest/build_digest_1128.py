#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Digest del 2026-11-28 — solo dati di curatela, logica comune in digest_lib.py.

Finestra 01:05-22:32 (export Dropbox delle 22:50, giornata ancora in corso;
le foto del 27/11 sera sono in build_digest_1127.py). Giornata dominata dalle
calze della Befana: Serena chiede cosa si è deciso, Costantino elenca il
contenuto della calza, Aceto e Ilenia chiedono dei tagliandini ufficiali e se
si può iniziare a vendere (la calza completa costa circa 2,6 €); Tina,
Costance e Alessandra discutono sul "trinchetto" scelto la sera prima
(prodotto ritenuto poco adatto e votazione a tarda ora, contro la
convenienza e il margine). Alle 16:07 Emilio chiede un cambio di
atteggiamento nel comitato (no a polemiche e iniziative personali non
condivise, proposte in riunione o direttamente a lui), con l'appoggio di
Maria, Elvis, Alessandra e Serena. Nel pomeriggio si prova a riempire la
calza (foto e vocali di Elvis, Luca, Tina e Maikel: patatine più voluminose,
carta paglia come riempitivo). Ilenia e Costance fanno il giro dei premi per
la tombolata, con le prime adesioni e il caso del Conad (serve la ricevuta);
Don Enzo ha confermato la tombolata. Emanuele annuncia i porta badge colorati
per martedì/mercoledì. In serata Emilio ed Elvis trovano alternative per
acquistare le calze vuote online (risparmio di 40-50 € a 1000 pezzi). Il resto
(cuori, applausi, battute, due vocali di sfondo) è rumore. Nessuna menzione di
Giovanni Lima da parte di altri.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from digest_lib import build_digest

DATE = "2026-11-28"

CURATED = {
    ("01:05", "Serena Di Stefano"): ("domanda",
        "Chiede di sapere cosa si è deciso per le calze."),
    ("02:02", "Costantino Mariani"): ("info",
        "Elenca il contenuto previsto per la calza: rotella Haribo, "
        "caramella Lupo Alberto, trinchetto, baiocchi, KitKat, patatine, "
        "marshmallow."),
    ("19:25", "Dante Caniglia"): ("info",
        "Condivide un reel Facebook: "
        "https://www.facebook.com/share/r/1cZgtJoSFq/"),
    ("20:06", "Emanuele Sciarra"): ("info",
        "Martedì o mercoledì dovrebbero arrivare i porta badge colorati."),
    ("22:26", "Elvis Ippoliti"): ("info",
        "Condivide un sito di calze vuote dell'Epifania (a circa 19-23 "
        "centesimi): "
        "https://dageraf.it/collections/calze-epifania-vuote?srsltid="
        "AY6E962_rQj43EgcqcN6C3JV1s9-4SYFKW3PIG5Gr68Nkui30LNURdFu"),
}

AUDIO_CURATED = {
    (DATE, "17:13", "Elvis Ippoliti", "PTT-20261128-WA0018.opus"): ("rumore", ""),
    (DATE, "17:14", "Elvis Ippoliti", "PTT-20261128-WA0021.opus"): ("rumore", ""),
    (DATE, "18:14", "Maikel Montano", "PTT-20261128-WA0024.opus"): ("info",
        "Spiega le due foto di prova: la prima con la calza schiacciata per "
        "mostrare la parte rimasta vuota, la seconda con il contenuto "
        "sollevato, forse un po' poco; la busta di patatine data da Elvis "
        "è più piccola di quella da acquistare, perciò l'ha avvolta nella "
        "carta per aumentare il volume: la misura reale è più o meno "
        "quella."),
}

AUDIO_MERGES = [
    {
        "anchor_time": "17:06", "anchor_sender": "Elvis Ippoliti",
        "type": "info",
        "text": (
            "Prova di riempimento della calza (Elvis): Mike è andato al 3F e "
            "ha preso quello che c'era; Elvis ha messo di suo i marshmallow "
            "(in una bustina della farmacia) e l'Haribo al posto del "
            "Lupo Alberto. Il problema è capire se questa roba riempie la "
            "calza: Mike farà la prova a casa; secondo Elvis servirebbero "
            "anche matite colorate o simili per riempire di più. I "
            "pacchetti di patatine dei Fonzies sono piccoli, a meno di "
            "prenderne di grossi (quelle scelte, da 35 g, sono quasi il "
            "doppio dei Fonzies). Luca ricorda che l'anno scorso la classe "
            "'86 ha usato lo stesso trucco: svuotando la calza c'era la "
            "carta paglia come riempitivo, quindi si può usare."
        ),
        "members": [
            "PTT-20261128-WA0015.opus", "PTT-20261128-WA0016.opus",
            "PTT-20261128-WA0017.opus", "PTT-20261128-WA0020.opus",
            "PTT-20261128-WA0022.opus", "PTT-20261128-WA0023.opus",
        ],
    },
    {
        "anchor_time": "22:26", "anchor_sender": "Elvis Ippoliti",
        "type": "info",
        "text": (
            "Elvis, a voce: ha trovato un sito con calze vuote anche a 19 e "
            "23 centesimi; la disponibilità è limitata, ma ce ne sono da "
            "22 centesimi (circa 500): si potrebbero prendere 500 di un "
            "modello, 300 di un altro e 200 di un altro (misura uguale), "
            "pagandole circa la metà di quelle viste prima. Poi corregge: "
            "il prezzo tra parentesi non era per singolo pezzo nel cartone "
            "ma l'IVA, non aveva capito bene."
        ),
        "members": ["PTT-20261128-WA0032.opus", "PTT-20261128-WA0033.opus"],
    },
]

TEXT_MERGES = [
    {
        "anchor_time": "11:15", "anchor_sender": "Antonio Aceto",
        "type": "domanda",
        "text": (
            "Aceto chiede dei bigliettini delle calze, cioè quando "
            "arrivano quelli ufficiali, e quanto viene così; Ilenia chiede "
            "se si può iniziare a vendere o si aspetta; Tina ricorda che se "
            "ne è parlato ieri. Sabatini: la calza compresa costa circa "
            "2,6 €. Aceto chiede se le calze sono state ordinate o "
            "comprese nel prezzo; Tina e Aceto, che non erano alla "
            "decisione, chiedono se la fornitura è da Alessandra o da "
            "Dolfood. Tina riferisce che Maurizio sentirà Deny Leomb, che "
            "magari darà un salame come premio, o se si preferisce "
            "Amarena."
        ),
        "members": [
            ["11:15", "Antonio Aceto"], ["11:15", "Ilenia Piccozzi"],
            ["11:16", "Tina Giarrante"], ["11:16", "Antonio Aceto"],
            ["11:18", "Tina Giarrante"], ["11:20", "Antonio Aceto"],
            ["11:20", "Antonio Sabatini"], ["11:21", "Antonio Aceto"],
        ],
    },
    {
        "anchor_time": "11:29", "anchor_sender": "Tina Giarrante",
        "type": "info",
        "text": (
            "Discussione sul \"trinchetto\" nelle calze. Tina: se è quello "
            "in foto, sfida chiunque abbia un figlio a darlo; preferiva "
            "l'altra proposta, prodotti più costosi ma di qualità; "
            "presumibilmente si è votato, ma lei era già andata via (erano "
            "le 23:30). Costance concorda e chiede se non si può "
            "sostituire il prodotto. Alessandra risponde che non crede, "
            "perché loro sono rimaste fino a mezzanotte e mezza e gli altri "
            "più tardi: la soluzione migliore per fare massa e a costo "
            "minore, con un margine più sostanzioso, era la scelta giusta; "
            "invita a non cercare il pelo nell'uovo, per rispetto di chi "
            "ci mette impegno e tempo, e a farsi sentire (ognuno ha le sue "
            "opinioni), visto che si è in ritardo."
        ),
        "members": [
            ["11:29", "Tina Giarrante"], ["11:30", "Tina Giarrante"],
            ["11:50", "Costance Rossi"], ["12:11", "Alessandra Toracchio"],
            ["12:12", "Alessandra Toracchio"], ["12:12", "Tina Giarrante"],
            ["12:13", "Tina Giarrante"], ["12:14", "Tina Giarrante"],
        ],
    },
    {
        "anchor_time": "16:07", "anchor_sender": "Emilio Caniglia",
        "type": "info",
        "text": (
            "Emilio chiede un cambio di atteggiamento: da settimane ci si "
            "aspetta un cambio di passo, ma si affrontano gli impegni come "
            "qualche mese fa, quando il punto era scegliere un logo o il "
            "colore delle magliette. Il gruppo deve essere un comitato, non "
            "la somma di singoli: l'errore di uno è l'errore di tutti, il "
            "successo di uno è il successo di tutti. Quello fatto dalle "
            "classi dal '76 all'86 non deve schiacciarli: loro hanno "
            "organizzato un autobus da 64 posti per Corinaldo e San "
            "Martino con 350-400 contatti, numeri che non ricorda per altre "
            "classi. Le iniziative personali senza condivisione sono "
            "deleterie e destabilizzanti; da una parte c'è il confronto, "
            "dall'altra polemiche e critiche senza azione propositiva. "
            "Sulle prevendite delle calze, dopo il problema creato si sta "
            "cercando una soluzione; il trinchetto si può cambiare, ma "
            "nessuno ha fatto una proposta, mentre chi sta cercando una "
            "soluzione è chi è stato criticato. Chi si impegna mette da "
            "parte famiglia, lavoro e tempo libero e non ha tempo da perdere "
            "in chat tra polemiche e stupidaggini: o si cambia atteggiamento "
            "o il primo a fare un passo indietro è lui. Maria concorda: le "
            "proposte vanno fatte in riunione o direttamente a Emilio, che "
            "le porterà al gruppo, evitando malcontenti e paragoni con gli "
            "altri. Elvis e Alessandra sostengono Emilio. Tina chiede di "
            "quali proposte e iniziative si parli e precisa di aver detto "
            "solo la sua sui prodotti delle calze; Serena pensa che Emilio "
            "non ce l'avesse con lei, che ha usato il trinchetto come "
            "esempio, e che tornare sulle stesse cose già decise non sia "
            "utile: si va avanti."
        ),
        "members": [
            ["16:07", "Emilio Caniglia"], ["16:44", "Maria Buttari"],
            ["16:45", "Elvis Ippoliti"], ["16:45", "Alessandra Toracchio"],
            ["16:49", "Tina Giarrante"], ["16:56", "Serena Di Stefano"],
        ],
    },
    {
        "anchor_time": "17:09", "anchor_sender": "Tina Giarrante",
        "type": "info",
        "text": (
            "Sul volume della calza: Tina fa notare che le patatine fanno "
            "più volume dei Ritz (una patatina più grande è più gonfia) e, "
            "con le foto delle buste, che i Ritz sono grandi più o meno "
            "come i Fonzies; la busta scelta è da 25 g o da 35 g, e messa "
            "in fondo occupa tutto il piede. Luca propone la paglia "
            "decorativa dei cesti di Natale come riempitivo e tappo."
        ),
        "members": [["17:09", "Tina Giarrante"], ["17:12", "Luca Cicchelli"],
                    ["17:15", "Tina Giarrante"], ["17:16", "Tina Giarrante"]],
    },
    {
        "anchor_time": "17:49", "anchor_sender": "Ilenia Piccozzi",
        "type": "info",
        "text": (
            "Premi per la tombolata: Ilenia e Costance hanno fatto un po' "
            "di giri; Serena andrà alla farmacia e al Conad; altri giri "
            "saranno fatti la prossima settimana, così gli altri non vanno "
            "nelle attività già visitate. Le attività dove non si vede "
            "nulla stanno preparando il premio da ritirare la settimana "
            "prossima; Emanuela (delle unghie) lo darà a Tina. Serena: la "
            "farmacia metterà un premio tra qualche giorno (passerà a "
            "ritirarlo); per il Conad non si può, perché serve una "
            "ricevuta e per ora il comitato non può farne."
        ),
        "members": [
            ["17:49", "Ilenia Piccozzi"], ["17:50", "Ilenia Piccozzi"],
            ["17:51", "Ilenia Piccozzi"], ["17:52", "Ilenia Piccozzi"],
            ["18:02", "Ilenia Piccozzi"], ["18:03", "Ilenia Piccozzi"],
            ["18:15", "Serena Di Stefano"],
        ],
    },
    {
        "anchor_time": "20:12", "anchor_sender": "Serena Di Stefano",
        "type": "domanda",
        "text": (
            "Serena chiede a Cesare e Aceto se sono riusciti a parlare con "
            "il tizio degli spari; Cesare risponde di sì."
        ),
        "members": [["20:12", "Serena Di Stefano"], ["20:23", "Cesare Raglione"],
                    ["20:24", "Serena Di Stefano"]],
    },
    {
        "anchor_time": "20:14", "anchor_sender": "Ilenia Piccozzi",
        "type": "domanda",
        "text": (
            "Ilenia chiede se per la tombolata si è parlato con Don Enzo; "
            "Emilio conferma che è tutto confermato, senza problemi."
        ),
        "members": [["20:14", "Ilenia Piccozzi"], ["20:39", "Emilio Caniglia"]],
    },
    {
        "anchor_time": "22:06", "anchor_sender": "Emilio Caniglia",
        "type": "info",
        "text": (
            "Emilio propone un altro e-commerce per le calze: "
            "https://gadgettiamo.it/index.php/nobo-calza-di-natale?list=1&"
            "cfg=RsZrgpVF. È la stessa calza e costa leggermente meno: a "
            "1000 calze il risparmio è di 40-50 €. Permette la "
            "personalizzazione, che però costerebbe tantissimo. Ha "
            "simulato un acquisto e dovrebbe andare senza partita IVA, solo "
            "con codice fiscale; i tempi di consegna sono visibili prima "
            "dell'acquisto."
        ),
        "members": [["22:06", "Emilio Caniglia"], ["22:11", "Emilio Caniglia"]],
    },
]

MEDIA_OVERRIDES = {
    (DATE, "11:29", "Tina Giarrante", "IMG-20261128-WA0008.jpg"):
        "Screenshot di una ricerca Google immagini per \"trinchetto\": "
        "bevande per bambini in bottigliette a forma di pupazzo, rosse e "
        "blu (Trinkettos).",
    (DATE, "17:05", "Elvis Ippoliti", "IMG-20261128-WA0014.jpg"):
        "Su un tavolo il contenuto di prova della calza: una bottiglietta "
        "di bevanda blu (trinchetto), caramelle e biscotti, un KitKat, una "
        "busta di Ritz mini e una bustina di marshmallow.",
    (DATE, "17:14", "Tina Giarrante", "IMG-20261128-WA0019.jpg"):
        "Due buste di patatine a confronto, San Carlo classica e Fonzies: "
        "Tina osserva che la patatina più grande è più gonfia e fa più "
        "volume; i Ritz sono più o meno come i Fonzies.",
    (DATE, "17:50", "Ilenia Piccozzi", "IMG-20261128-WA0025.jpg"):
        "Pagine di un'agenda con elenchi scritti a mano delle attività e "
        "dei premi contattati per la tombolata.",
    (DATE, "17:50", "Ilenia Piccozzi", "IMG-20261128-WA0026.jpg"):
        "Altra pagina dell'agenda con gli elenchi scritti a mano dei premi "
        "per la tombolata.",
    (DATE, "17:50", "Ilenia Piccozzi", "IMG-20261128-WA0027.jpg"):
        "Altre pagine dell'agenda con gli elenchi scritti a mano dei premi "
        "per la tombolata.",
    (DATE, "17:50", "Ilenia Piccozzi", "IMG-20261128-WA0028.jpg"):
        "Ultime pagine dell'agenda con gli elenchi scritti a mano dei "
        "premi per la tombolata.",
    (DATE, "18:09", "Ilenia Piccozzi", "IMG-20261128-WA0029.jpg"):
        "Buste di caramelle regalate da Maria Buttari, insieme a qualche "
        "cosina per i bambini, regalate al comitato.",
    (DATE, "18:13", "Maikel Montano", "IMG-20261128-WA0030.jpg"):
        "Prova di riempimento: una calza rossa tenuta in mano e "
        "schiacciata, per mostrare la parte rimasta vuota.",
    (DATE, "18:14", "Maikel Montano", "IMG-20261128-WA0031.jpg"):
        "Seconda foto di prova: la calza rossa con il contenuto sollevato.",
    (DATE, "22:12", "Emilio Caniglia", "IMG-20261128-WA0034.jpg"):
        "Screenshot della pagina contatti del sito Gadgettiamo, un marchio "
        "della SEMIR di Napoli (e-commerce delle calze proposto da Emilio).",
}

if __name__ == "__main__":
    build_digest(DATE, CURATED, MEDIA_OVERRIDES, audio_curated=AUDIO_CURATED,
                 audio_merges=AUDIO_MERGES, text_merges=TEXT_MERGES)
