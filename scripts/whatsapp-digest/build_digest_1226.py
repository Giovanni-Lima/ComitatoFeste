#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Digest del 2026-12-26 — solo dati di curatela, logica comune in digest_lib.py.

Giorno della Tombolata di Natale (la "prima tombolata con le prenotazioni",
oltre 140 prenotazioni, sala sold out). Mattina: organizzazione logistica
(scatoloni dei premi, magliette del comitato, prenotazioni, orario di ritrovo
prima delle 15 a San Cipriano, discussione sul valore dei premi in palio).
Dal pomeriggio in poi: lunga serie di foto/video dell'evento (sala gremita,
premiazioni, foto di gruppo, pulizie finali) — descritte guardando le immagini,
raggruppate per blocco quando il contenuto è omogeneo. Un video (SpongeBob,
17:05) è uno scherzo non pertinente, scartato come le cartoline di auguri.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from digest_lib import build_digest

DATE = "2026-12-26"

SRC = "C:/temp/ComitatoFeste/Chat WhatsApp con Il branco dei pazzi 87"
EXPORT = "C:/temp/ComitatoFeste/Export"
PARSED_FULL = "C:/temp/whatsapp_parsed_full.json"

CURATED = {
    ("08:55", "Costance Rossi"): ("info",
        "Costance Rossi dice che andrà con il suocero e che alla sede "
        "bisogna andare a prendere gli scatoloni con i premi."),
    ("10:43", "Dante Caniglia"): ("info",
        "Dante Caniglia dice che sicuramente verranno persone senza "
        "prenotazione, e nota che una tombola ha un valore di almeno 300 "
        "euro; quella con l'iPhone sfora i 1000 euro."),
    ("12:12", "Valentina D'Arcadia"): ("info",
        "Valentina D'Arcadia avvisa che non arriverà prima delle 16:30."),
    ("14:50", "Luca Cicchelli"): ("info",
        "Luca Cicchelli comunica che non sarà presente perché sua figlia "
        "Claudia ha la febbre a 38.3."),
    ("14:55", "Antonio Aceto"): ("domanda",
        "Antonio Aceto chiede se gli altri sono già alla sede."),
}

MEDIA_OVERRIDES = {
    (DATE, "15:54", "Costance Rossi", "IMG-20261226-WA0003.jpg"):
        "Foto di gruppo dei membri del comitato con la maglietta gialla a "
        "tema \"1987\", davanti allo striscione dell'evento, prima "
        "dell'inizio della Tombolata.",
    (DATE, "16:19", "Serena Di Stefano", "IMG-20261226-WA0011.jpg"):
        "La sala, già gremita di persone sedute ai tavoli, prima "
        "dell'inizio dell'estrazione.",
    (DATE, "16:19", "Elvis Ippoliti", "IMG-20261226-WA0012.jpg"):
        "Due membri del comitato sul palco, davanti al tabellone dei "
        "numeri della tombola.",
    (DATE, "16:22", "Emanuele Sciarra", "IMG-20261226-WA0013.jpg"):
        "I premi in mostra sul tavolo: un cesto natalizio, la scatola di "
        "un iPhone e una busta con un biglietto scritto a mano.",
    (DATE, "16:30", "Elvis Ippoliti", "IMG-20261226-WA0014.jpg"):
        "Selfie di due membri del comitato sul palco, davanti al "
        "tabellone dei numeri della tombola.",
    (DATE, "16:34", "Emanuele Sciarra", "VID-20261226-WA0015.mp4"):
        "Video: un membro del comitato al microfono presenta l'evento, "
        "davanti a una casetta di marzapane decorativa.",
    (DATE, "17:03", "Emanuele Sciarra", "IMG-20261226-WA0016.jpg"):
        "Foto di gruppo dei membri del comitato in posa durante l'evento.",
    (DATE, "17:03", "Emanuele Sciarra", "IMG-20261226-WA0018.jpg"):
        "Vista dall'alto della sala, gremita di persone sedute ai tavoli "
        "durante la tombola.",
    (DATE, "17:03", "Emanuele Sciarra", "IMG-20261226-WA0017.jpg"):
        "La sala gremita di persone durante la tombola.",
    (DATE, "17:03", "Emanuele Sciarra", "IMG-20261226-WA0019.jpg"):
        "La sala gremita di persone durante la tombola.",
    (DATE, "17:03", "Emanuele Sciarra", "VID-20261226-WA0020.mp4"):
        "Video della sala piena di gente seduta ai tavoli durante la "
        "tombola.",
    (DATE, "17:34", "Daniele Boscolo", "IMG-20261226-WA0022.jpg"):
        "Un momento di premiazione sul palco, durante la consegna di uno "
        "dei doni della tombola.",
    (DATE, "17:34", "Daniele Boscolo", "IMG-20261226-WA0024.jpg"):
        "Un momento di premiazione sul palco, durante la consegna di uno "
        "dei doni della tombola.",
    (DATE, "17:34", "Daniele Boscolo", "IMG-20261226-WA0025.jpg"):
        "Un momento di premiazione sul palco, durante la consegna di uno "
        "dei doni della tombola.",
    (DATE, "17:34", "Daniele Boscolo", "IMG-20261226-WA0027.jpg"):
        "Un momento di premiazione sul palco, durante la consegna di uno "
        "dei doni della tombola.",
    (DATE, "18:06", "Tina Giarrante", "IMG-20261226-WA0028.jpg"):
        "Vista del palco con il tabellone dei numeri e la sala, gremita "
        "di persone, durante l'estrazione.",
    (DATE, "18:07", "Tina Giarrante", "IMG-20261226-WA0029.jpg"):
        "La sala gremita di persone durante l'estrazione.",
    (DATE, "18:07", "Tina Giarrante", "IMG-20261226-WA0030.jpg"):
        "La sala gremita di persone durante l'estrazione.",
    (DATE, "18:10", "Daniele Boscolo", "IMG-20261226-WA0031.jpg"):
        "La sala durante lo svolgimento della tombola.",
    (DATE, "18:13", "Elvis Ippoliti", "IMG-20261226-WA0032.jpg"):
        "La sala durante lo svolgimento della tombola.",
    (DATE, "18:14", "Antonio Aceto", "IMG-20261226-WA0033.jpg"):
        "La sala durante lo svolgimento della tombola.",
    (DATE, "18:14", "Elvis Ippoliti", "IMG-20261226-WA0034.jpg"):
        "La sala durante lo svolgimento della tombola.",
    (DATE, "18:15", "Daniele Boscolo", "IMG-20261226-WA0035.jpg"):
        "La sala, gremita di persone sedute ai tavoli, durante il gioco "
        "della tombola.",
    (DATE, "18:15", "Daniele Boscolo", "IMG-20261226-WA0036.jpg"):
        "La sala gremita di persone durante il gioco della tombola.",
    (DATE, "18:15", "Daniele Boscolo", "VID-20261226-WA0038.mp4"):
        "Video della sala gremita di persone durante il gioco della "
        "tombola.",
    (DATE, "18:15", "Daniele Boscolo", "IMG-20261226-WA0037.jpg"):
        "La sala gremita di persone durante il gioco della tombola.",
    (DATE, "18:15", "Daniele Boscolo", "IMG-20261226-WA0039.jpg"):
        "La sala gremita di persone durante il gioco della tombola.",
    (DATE, "18:15", "Daniele Boscolo", "IMG-20261226-WA0040.jpg"):
        "La sala gremita di persone durante il gioco della tombola.",
    (DATE, "18:15", "Daniele Boscolo", "IMG-20261226-WA0043.jpg"):
        "La sala gremita di persone durante il gioco della tombola.",
    (DATE, "18:15", "Daniele Boscolo", "IMG-20261226-WA0045.jpg"):
        "La sala gremita di persone durante il gioco della tombola.",
    (DATE, "18:15", "Daniele Boscolo", "VID-20261226-WA0052.mp4"):
        "Video della sala gremita di persone durante il gioco della "
        "tombola.",
    (DATE, "18:15", "Daniele Boscolo", "IMG-20261226-WA0047.jpg"):
        "La sala gremita di persone durante il gioco della tombola.",
    (DATE, "18:15", "Daniele Boscolo", "IMG-20261226-WA0049.jpg"):
        "La sala gremita di persone durante il gioco della tombola.",
    (DATE, "18:15", "Daniele Boscolo", "IMG-20261226-WA0051.jpg"):
        "La sala gremita di persone durante il gioco della tombola.",
    (DATE, "18:23", "Daniele Boscolo", "IMG-20261226-WA0053.jpg"):
        "La sala durante il gioco della tombola.",
    (DATE, "18:23", "Daniele Boscolo", "IMG-20261226-WA0055.jpg"):
        "La sala durante il gioco della tombola.",
    (DATE, "19:01", "Costantino Mariani", "IMG-20261226-WA0056.jpg"):
        "Vista dall'alto della sala, ancora gremita di persone, durante "
        "l'estrazione dei numeri.",
    (DATE, "19:02", "Costantino Mariani", "IMG-20261226-WA0057.jpg"):
        "Vista dall'alto della sala, ancora gremita di persone, durante "
        "l'estrazione dei numeri.",
    (DATE, "19:09", "Costance Rossi", "IMG-20261226-WA0058.jpg"):
        "La sala durante l'estrazione dei numeri.",
    (DATE, "19:10", "Tina Giarrante", "IMG-20261226-WA0058.jpg"):
        "La sala durante l'estrazione dei numeri.",
    (DATE, "19:10", "Tina Giarrante", "IMG-20261226-WA0059.jpg"):
        "La sala durante l'estrazione dei numeri.",
    (DATE, "19:10", "Tina Giarrante", "IMG-20261226-WA0060.jpg"):
        "La sala durante l'estrazione dei numeri.",
    (DATE, "19:10", "Tina Giarrante", "IMG-20261226-WA0061.jpg"):
        "La sala durante l'estrazione dei numeri.",
    (DATE, "19:10", "Tina Giarrante", "IMG-20261226-WA0062.jpg"):
        "La sala durante l'estrazione dei numeri.",
    (DATE, "19:27", "Costance Rossi", "IMG-20261226-WA0063.jpg"):
        "Foto di gruppo finale dei membri del comitato sul palco, sotto "
        "lo striscione \"Le nostre voci per il mondo\", con alcuni "
        "bambini presenti.",
    (DATE, "19:27", "Costance Rossi", "IMG-20261226-WA0064.jpg"):
        "Foto di gruppo finale dei membri del comitato sul palco, sotto "
        "lo striscione \"Le nostre voci per il mondo\".",
    (DATE, "19:27", "Costance Rossi", "IMG-20261226-WA0065.jpg"):
        "Foto di gruppo finale dei membri del comitato sul palco, sotto "
        "lo striscione \"Le nostre voci per il mondo\".",
    (DATE, "19:27", "Costance Rossi", "IMG-20261226-WA0066.jpg"):
        "Foto di gruppo finale dei membri del comitato sul palco, sotto "
        "lo striscione \"Le nostre voci per il mondo\".",
    (DATE, "19:27", "Costance Rossi", "IMG-20261226-WA0073.jpg"):
        "Foto di gruppo finale dei membri del comitato sul palco, sotto "
        "lo striscione \"Le nostre voci per il mondo\".",
    (DATE, "19:27", "Costance Rossi", "IMG-20261226-WA0067.jpg"):
        "Foto di gruppo finale dei membri del comitato sul palco, sotto "
        "lo striscione \"Le nostre voci per il mondo\".",
    (DATE, "19:27", "Costance Rossi", "IMG-20261226-WA0070.jpg"):
        "Foto di gruppo finale dei membri del comitato sul palco, sotto "
        "lo striscione \"Le nostre voci per il mondo\", con alcuni "
        "bambini presenti.",
    (DATE, "19:27", "Costance Rossi", "IMG-20261226-WA0077.jpg"):
        "Foto di gruppo finale dei membri del comitato sul palco, sotto "
        "lo striscione \"Le nostre voci per il mondo\".",
    (DATE, "19:27", "Costance Rossi", "IMG-20261226-WA0074.jpg"):
        "Foto di gruppo finale dei membri del comitato sul palco, sotto "
        "lo striscione \"Le nostre voci per il mondo\".",
    (DATE, "19:27", "Costance Rossi", "IMG-20261226-WA0071.jpg"):
        "Foto di gruppo finale dei membri del comitato sul palco, sotto "
        "lo striscione \"Le nostre voci per il mondo\".",
    (DATE, "19:27", "Costance Rossi", "IMG-20261226-WA0078.jpg"):
        "Foto di gruppo finale dei membri del comitato sul palco, sotto "
        "lo striscione \"Le nostre voci per il mondo\".",
    (DATE, "19:27", "Costance Rossi", "IMG-20261226-WA0080.jpg"):
        "Foto di gruppo finale dei membri del comitato sul palco, sotto "
        "lo striscione \"Le nostre voci per il mondo\".",
    (DATE, "19:44", "Tina Giarrante", "IMG-20261226-WA0081.jpg"):
        "Due membri del comitato puliscono il pavimento della sala a "
        "fine serata.",
    (DATE, "19:45", "Tina Giarrante", "IMG-20261226-WA0082.jpg"):
        "Due membri del comitato puliscono il pavimento della sala a "
        "fine serata.",
    (DATE, "20:12", "Emanuele Sciarra", "VID-20261226-WA0084.mp4"):
        "Video: i membri del comitato festeggiano e brindano a fine "
        "serata, applaudendo sotto lo striscione \"Le nostre voci per il "
        "mondo\".",
    (DATE, "20:12", "Emanuele Sciarra", "VID-20261226-WA0083.mp4"):
        "Video: i membri del comitato festeggiano e brindano a fine "
        "serata.",
}

_SKIP_FILES = {
    "VID-20261226-WA0021.mp4",  # clip di SpongeBob, scherzo non pertinente
}


def _skip(time_, fname):
    return fname in _SKIP_FILES


TEXT_MERGES = [
    {
        "anchor_time": "23:41", "anchor_sender": "Serena Di Stefano",
        "type": "info",
        "text": (
            "Prenotazioni delle calze della Befana: Serena Di Stefano chiede "
            "conferma del conteggio che ha (Maria Buttari 2, Emilio Caniglia "
            "25, Dante Caniglia 1, Giovanni Lima 3, più 2 di una sua amica), "
            "con 4 prevendite ancora disponibili; Maddalena gliene aveva "
            "chieste 5 e bisogna capire come fare. Anche Costantino Mariani "
            "ne cerca 2. Maria Buttari e Giovanni Lima confermano le proprie."
        ),
        "members": [
            ["23:16", "Costantino Mariani"], ["23:18", "Serena Di Stefano"],
            ["23:19", "Ilenia Piccozzi"], ["23:29", "Alessandra Toracchio"],
            ["23:41", "Serena Di Stefano"], ["23:43", "Maria Buttari"],
            ["23:43", "Giovanni Lima"], ["23:44", "Serena Di Stefano"],
        ],
    },
    {
        "anchor_time": "09:11", "anchor_sender": "Alessandra Toracchio",
        "type": "info",
        "text": (
            "Alessandra Toracchio chiede se indossare la maglia del "
            "comitato; Emilio Caniglia risponde che per i premi da "
            "portare ci pensa lui, e che per le magliette è meglio "
            "riuscire a indossarle (sopra un lupetto o un'altra maglia)."
        ),
        "members": [
            ["09:11", "Alessandra Toracchio"], ["09:19", "Emilio Caniglia"],
            ["11:38", "Emilio Caniglia"],
        ],
    },
    {
        "anchor_time": "09:20", "anchor_sender": "Emilio Caniglia",
        "type": "info",
        "text": (
            "Emilio Caniglia aggiorna che le prenotazioni per la "
            "Tombolata hanno superato quota 130 (poi oltre 140, sala già "
            "sold out) e che Daniele Cannelor sarebbe ripassato col "
            "furgone più tardi con l'annuncio. Vari membri confermano le "
            "proprie prenotazioni: Maikel Montano per una decina di "
            "persone (offrendosi anche col furgone per i premi), Elvis "
            "Ippoliti per 2 posti (i genitori), Serena Di Stefano per 3 "
            "posti. Alle richieste di orario, Emilio conferma: ritrovo "
            "prima delle 15 a San Cipriano con le magliette indossate, "
            "lui arriva con i premi per un piccolo briefing sulle "
            "indicazioni decise nell'ultima riunione, poi si aggiungono "
            "le altre prenotazioni."
        ),
        "members": [
            ["09:20", "Emilio Caniglia"], ["10:28", "Maikel Montano"],
            ["10:29", "Maikel Montano"], ["10:31", "Elvis Ippoliti"],
            ["10:32", "Maikel Montano"], ["10:41", "Serena Di Stefano"],
            ["10:43", "Serena Di Stefano"], ["11:23", "Maikel Montano"],
            ["11:23", "Emilio Caniglia"], ["11:25", "Emilio Caniglia"],
        ],
    },
    {
        "anchor_time": "10:33", "anchor_sender": "Dante Caniglia",
        "type": "info",
        "text": (
            "Dante Caniglia nota che le prenotazioni sembrano poche; "
            "Ilenia Piccozzi ribatte che non lo sono, considerando chi "
            "verrà senza prenotazione. Segue una discussione animata sul "
            "valore economico dei premi della tombolata (una tombola "
            "vale almeno 300€, l'iPhone messo in palio da solo circa "
            "800€, per un totale stimato anche oltre i 1000€): Serena Di "
            "Stefano e Ilenia Piccozzi sottolineano che quest'anno il "
            "Comitato ha superato ogni aspettativa col solo lavoro della "
            "squadra (con un po' di aiuto della classe '86), mentre "
            "Dante precisa di non voler criticare, solo che premi così "
            "ricchi avrebbero potuto attirare ancora più gente. Ilenia è "
            "comunque fiduciosa che sarà un successo e chiede a Dante se "
            "parteciperà: lui risponde che arriverà dopo le 19 per un "
            "problema di salute, e suggerisce di dichiarare il valore "
            "totale dei premi al momento della vendita delle cartelle "
            "per incentivare gli acquisti; Costance Rossi ribatte "
            "scherzando che con lei alla vendita non avanzerà comunque "
            "nessuna cartella."
        ),
        "members": [
            ["10:39", "Ilenia Piccozzi"], ["10:44", "Serena Di Stefano"],
            ["10:45", "Serena Di Stefano"], ["10:45", "Ilenia Piccozzi"],
            ["10:46", "Ilenia Piccozzi"], ["10:47", "Ilenia Piccozzi"],
            ["10:48", "Dante Caniglia"], ["10:49", "Dante Caniglia"],
            ["10:49", "Serena Di Stefano"], ["10:49", "Ilenia Piccozzi"],
            ["10:50", "Dante Caniglia"], ["10:51", "Dante Caniglia"],
            ["10:52", "Costance Rossi"], ["10:53", "Ilenia Piccozzi"],
        ],
    },
]

if __name__ == "__main__":
    build_digest(DATE, CURATED, MEDIA_OVERRIDES, extra_skip_media=_skip,
                 extra_skip_label="video non pertinenti (scherzi)",
                 text_merges=TEXT_MERGES,
                 src=SRC, export=EXPORT, parsed_full_path=PARSED_FULL)
