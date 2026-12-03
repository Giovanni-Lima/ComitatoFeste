#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Digest del 2026-12-02 — solo dati di curatela, logica comune in digest_lib.py.

Finestra 07:38-21:17 (giornata completa). Antonio Sabatini gira il
rendiconto finanziario di novembre; Antonio Aceto chiede il punto su saldo
e acquisto cioccolate; Serena chiarisce i tempi di arrivo delle calze
(acquistate ieri) ed Emilio dettaglia gli acquisti per il riempimento
(Milka Choco&Cake, patatine Amica Chips), con arrivo delle calze previsto
per il 9 dicembre. Organizzazione del buffet per l'incontro sponsorizzato
di venerdì 4 dicembre (bevande, dolci salati, vino curato da Maikel). Si
discute quante cartelle ordinare per la Tombolata (si orienta su 1200
pezzi, colore misto) e, nel pomeriggio, pennarelli per segnarle e costumi
da elfo per le animatrici. Si organizza la pesca a sorpresa per bambini
dell'8 dicembre (gadget da Action/Pepco) e i pacchetti regalo. Dopo alcune
bozze pomeridiane, il gruppo approva la locandina definitiva dei mercatini
di Natale dell'8 dicembre; Dante gira anche l'invito della Pro Loco a una
riunione sul Carnevale Marsicano. In serata Emilio riepiloga gli
aggiornamenti della giornata (calze, riempimento, ordini, date). Nessuna
menzione di Giovanni Lima.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from digest_lib import build_digest

DATE = "2026-12-02"

# Bozze intermedie della locandina Natale dell'8/12 (regola "iterazioni di
# design": si tiene solo la versione definitiva, vedi MEDIA_OVERRIDES
# 19:47 Emilio Caniglia / IMG-20261202-WA0023.jpg). WA0023 è usato anche
# da Costance alle 18:52 (bozza intermedia, generata via link ChatGPT): va
# escluso solo lì, non quando lo rimanda Emilio alle 19:47.
_SKIP_DESIGN_DRAFTS = {
    ("18:30", "IMG-20261202-WA0021.jpg"),
    ("18:43", "IMG-20261202-WA0021.jpg"),
    ("18:43", "IMG-20261202-WA0022.jpg"),
    ("18:52", "IMG-20261202-WA0023.jpg"),
}


def _skip_design_drafts(time_, fname):
    return (time_, fname) in _SKIP_DESIGN_DRAFTS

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
    ("15:00", "Alessandra Toracchio"): ("decisione",
        "Per le cartelle della Tombolata propone di prendere 3 pacchi "
        "(uno per colore), così da non far brutta figura con chi ne "
        "vuole di più, e suggerisce di prendere anche dei costumi da "
        "elfo per le animatrici (vedi foto, almeno 3 pezzi); per "
        "segnare le cartelle propone circa 150 pennarelli colorati, "
        "condividendo un link Amazon (GIOTTO Turbo Color, barattolo da "
        "96 pennarelli a punta fine, "
        "https://amzn.eu/d/0aw8h1BK) di cui propone 2 pacchi. "
        "Alessandro Di Benedetto conferma poco dopo di procedere con 1 "
        "pezzo di ogni colore per le cartelle e due pacchi di "
        "pennarelli (approvato da Antonio Aceto ed Elvis) e lo fa."),
    ("17:58", "Costance Rossi"): ("domanda",
        "Chiede se l'8 dicembre è confermata la pesca a sorpresa per i "
        "bambini e, in caso, cosa comprare ad Action: segue un "
        "confronto su gadget economici (pennarelli Disney Stitch a "
        "0,89€, portachiavi squishy a 0,69€, bolle di sapone a 1€), "
        "sulla quantità (Ilenia parla di un'ottantina/un centinaio di "
        "regalini con spesa minima) e su chi può passare a comprarli "
        "(Luca sabato mattina ad Action, Ilenia e Alessandra Toracchio "
        "da Pepco)."),
    ("18:28", "Alessandra Simonetti"): ("info",
        "Per non fare gli stessi giri, elenca gli sponsor da cui sono "
        "già stati ritirati i premi: Vapoforno Tomassetti, Desanka, "
        "Cristina la fioraia, Bar Ragno, Colvinio, Pu Due, Lucio "
        "Ippoliti, Domenico il barbiere; in settimana si ritirano "
        "anche quelli di Selma, Davide Ippoliti, Mariano e Pizzeria "
        "Paradiso."),
    ("18:32", "Alessandra Toracchio"): ("proposta",
        "Ricorda che entro domenica (dopo il Rosario) vanno preparati "
        "i pacchetti regalo per i bambini (carta di giornale e fiocchi) "
        "e propone a chi è disponibile di fermarsi in sede dopo il "
        "Rosario per farli; Luca Cicchelli conferma la propria "
        "disponibilità."),
    ("20:56", "Emilio Caniglia"): ("info",
        "Riepiloga gli aggiornamenti della giornata: le calze della "
        "Befana sono state ordinate e arriveranno prima del 9 "
        "dicembre (domani la tracciabilità della spedizione); le "
        "patatine Amica Chips sono state consegnate (1008 pezzi), "
        "così come le merendine Milka, il cui numero corretto è 816 "
        "pezzi (non 864 come comunicato stamattina); con questi "
        "acquisti è stato omaggiato anche un borsone Adidas (destinato "
        "a un premio o altro); oggi sono stati ordinati anche 1008 "
        "brik di succo Valfrutta, 1026 Ringo/Pavesi Gocciole e 1008 "
        "Kinder Cereali, e domani si procede con l'ordine dei prodotti "
        "Dolfood; prima del fine settimana arriverà parte dei "
        "tagliandini per le prevendite delle calze; ci sono stati "
        "contatti per spari e fuochi d'artificio (dettagli alla "
        "prossima riunione). Promemoria date: 4 dicembre ore 21 "
        "incontro sponsorizzato in sala consiliare (elenco coppie "
        "aggiornato a seguire, vedi foto), 6 dicembre novena "
        "dell'Immacolata ore 16:15, 8 dicembre mercatini di Natale, 26 "
        "dicembre Tombolata."),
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

AUDIO_CURATED = {
    (DATE, "18:02", "Alessandra Toracchio", "PTT-20261202-WA0019.opus"): ("info",
        "Sul materiale per la pesca a sorpresa dei bambini: Barbara le "
        "presta il supporto in legno per la pesca, mentre i "
        "foglietti (vinto/non vinto, numerati) sono già pronti, da "
        "ritagliare soltanto."),
}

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
    (DATE, "13:36", "Maikel Montano", "IMG-20261202-WA0013.jpg"):
        "Foto di una confezione regalo con 3 bottiglie della Cantina "
        "Giuliano Teatino, premio per la Tombolata: l'azienda ha dato "
        "la propria disponibilità.",
    (DATE, "15:00", "Alessandra Toracchio", "IMG-20261202-WA0015.jpg"):
        "Foto di due animatrici in costume da elfo (verde e rosso, "
        "calze a righe) davanti al tabellone della Tombolata, esempio "
        "del tipo di costume da acquistare per le animatrici.",
    (DATE, "18:10", "Ilenia Piccozzi", "IMG-20261202-WA0020.jpg"):
        "Screenshot di un set di 7 matite Disney Stitch con ciondoli, "
        "in vendita da Action a 0,89€, esempio di gadget economico per "
        "la pesca a sorpresa dei bambini.",
    (DATE, "19:39", "Dante Caniglia", "IMG-20261203-WA0000.jpg"):
        "Comunicato ufficiale della Pro Loco di San Benedetto dei "
        "Marsi: invito a tutta la cittadinanza a una riunione aperta "
        "per discutere una possibile partecipazione al Carnevale "
        "Marsicano di Luco dei Marsi, giovedì 3 dicembre ore 21 in "
        "sala consiliare del Comune.",
    (DATE, "19:47", "Emilio Caniglia", "IMG-20261202-WA0023.jpg"):
        "Locandina definitiva per i mercatini di Natale dell'8 "
        "dicembre (Piazza Risorgimento, San Benedetto dei Marsi, dalle "
        "ore 15:00): calendari personalizzati, pesca a sorpresa per i "
        "bambini, vin brulè, a cura della Classe 1987. È la versione "
        "scelta dopo un paio di bozze proposte nel pomeriggio da "
        "Alessandra Toracchio e Costance Rossi: Emilio chiede conferma "
        "per la pubblicazione e il gruppo approva (Costantino Mariani "
        "propone anche di farne un reel).",
    (DATE, "20:56", "Emilio Caniglia", "IMG-20261203-WA0001.jpg"):
        "Elenco coppie aggiornato per l'incontro sponsorizzato di "
        "venerdì 4 dicembre: 14 coppie complete (ultime aggiunte "
        "Donato/Onorina e Aquilino/Annamaria).",
}

if __name__ == "__main__":
    build_digest(DATE, CURATED, MEDIA_OVERRIDES, audio_merges=AUDIO_MERGES,
                 audio_curated=AUDIO_CURATED,
                 extra_skip_media=_skip_design_drafts,
                 extra_skip_label="bozze locandina Natale scartate")
