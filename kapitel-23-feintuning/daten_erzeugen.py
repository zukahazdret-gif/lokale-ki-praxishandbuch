# Erzeugt Trainingsbeispiele fuer die erfundene Firma "Rohr & Rinne GmbH"
# aus Bausteinen (Zufall mit festem Startwert). Ergebnis: train.jsonl
# im aktuellen Ordner. Die Testfragen stehen getrennt von Hand in test.jsonl.
import json
import random
from pathlib import Path

random.seed(23)
ZIEL = Path.cwd()

SIGNATUR = "Freundliche Grüsse\nIhr Kundendienst von Rohr & Rinne"
DRINGLICHKEIT = {"Notfall": "hoch", "Reklamation": "normal",
                 "Termin": "normal", "Offerte": "tief", "Rechnung": "tief"}

FRAUEN = ["Anna", "Monika", "Sandra", "Ruth", "Claudia", "Petra", "Nadine",
          "Esther", "Barbara", "Corinne", "Silvia", "Lea", "Martina", "Heidi"]
MAENNER = ["Peter", "Thomas", "Daniel", "Markus", "Urs", "Beat", "Stefan",
           "Reto", "Marco", "Bruno", "Roland", "Lukas", "Hans", "Adrian"]
NACHNAMEN = ["Meier", "Keller", "Huber", "Brunner", "Gerber", "Frei",
             "Baumann", "Widmer", "Fischer", "Zimmermann", "Schmid",
             "Moser", "Graf", "Hofer", "Bühler", "Suter", "Kägi", "Wyss",
             "Lüthi", "Steiner", "Roth", "Bachmann", "Kunz", "Studer"]
ORTE = ["Aarau", "Buchs", "Suhr", "Lenzburg", "Wohlen", "Brugg", "Zofingen",
        "Rupperswil", "Gränichen", "Oftringen", "Baden", "Wettingen"]
GRUSS = ["Freundliche Grüsse\n{v} {n}", "Gruss\n{v} {n}", "Danke und Gruss, {v} {n}",
         "Beste Grüsse\n{v} {n}", "MfG {v} {n}", "LG {v} {n}", "{v} {n}",
         "Mit freundlichen Grüssen\n{v} {n}, {o}"]
EINSTIEG = ["Guten Tag", "Hallo", "Grüezi", "Sehr geehrte Damen und Herren",
            "Hallo zusammen", "", "Guten Morgen", "Hoi"]

NOTFALL = [
    "Bei uns im Keller läuft Wasser aus der Wand, bitte schnell kommen!",
    "Unter dem Lavabo im Bad tropft es seit heute Morgen stark, der Boden ist nass.",
    "Unsere Heizung ist komplett ausgefallen, im ganzen Haus ist es kalt.",
    "Seit gestern Abend haben wir kein Warmwasser mehr, der Boiler zeigt nichts an.",
    "In der Waschküche ist ein Rohr geplatzt, das Wasser steht schon zwei Zentimeter hoch.",
    "Der Schlauch an der Waschmaschine ist abgerissen und es spritzt überall Wasser.",
    "Die Heizung geht nicht mehr, und es ist draussen minus fünf Grad.",
    "Aus der Decke im Wohnzimmer tropft Wasser, vermutlich vom Bad oben.",
    "Der Warmwasserspeicher leckt, unten bildet sich eine Pfütze.",
    "Bei uns ist ein Wasserrohr in der Garage geborsten, bitte dringend melden.",
    "Die Wärmepumpe zeigt eine Störung und heizt gar nicht mehr.",
    "Das Wasser hört nicht auf zu laufen, der Hahn in der Küche lässt sich nicht mehr schliessen.",
]
RRNR = ["2026-{:04d}".format(n) for n in range(310, 990, 7)]
TERMIN = [
    ("Wir möchten die jährliche Wartung unserer Ölheizung machen lassen. Wann hätten Sie Zeit?", "die Wartung Ihrer Ölheizung"),
    ("Könnten Sie im Januar den Boiler entkalken? Wir sind meistens ab 14 Uhr zu Hause.", "das Entkalken Ihres Boilers"),
    ("Ich muss den Termin vom nächsten Dienstag leider verschieben. Geht auch eine Woche später?", "die Verschiebung Ihres Termins"),
    ("Bitte kommen Sie für den Heizungsservice vorbei, wie jedes Jahr im Herbst.", "den Heizungsservice"),
    ("Wir brauchen einen Termin für die Kontrolle der Enthärtungsanlage.", "die Kontrolle Ihrer Enthärtungsanlage"),
    ("Der Kaminfeger hat gesagt, wir sollen den Brenner einstellen lassen. Wann geht das?", "das Einstellen Ihres Brenners"),
    ("Ich möchte den Termin am Freitag absagen, wir sind krank.", "die Absage Ihres Termins"),
    ("Können Sie die Wärmepumpe im Frühling warten? Am liebsten an einem Montag.", "die Wartung Ihrer Wärmepumpe"),
    ("Wann können Sie die Heizkörper entlüften kommen? Zwei Zimmer werden nicht richtig warm.", "das Entlüften Ihrer Heizkörper"),
    ("Wir hätten gerne einen Termin für den Wechsel des Filters an der Wasserleitung.", "den Filterwechsel"),
]
OFFERTE = [
    ("Wir planen, unser Badezimmer umzubauen. Was würde das ungefähr kosten?", "den Umbau Ihres Badezimmers"),
    ("Unsere Ölheizung ist 25 Jahre alt. Können Sie uns eine Wärmepumpe offerieren?", "eine Wärmepumpe"),
    ("Was kostet ein neuer Boiler mit 300 Litern inklusive Montage?", "einen neuen Boiler"),
    ("Wir möchten eine bodenebene Dusche statt der Badewanne. Bitte um Preisangabe.", "eine bodenebene Dusche"),
    ("Könnten Sie uns ein Angebot für eine Regenwasser-Zisterne im Garten machen?", "eine Regenwasser-Zisterne"),
    ("Wie teuer ist eine Enthärtungsanlage für ein Einfamilienhaus?", "eine Enthärtungsanlage"),
    ("Wir bauen die Küche um und brauchen neue Wasseranschlüsse. Was kostet das?", "die neuen Wasseranschlüsse in Ihrer Küche"),
    ("Bitte schicken Sie uns eine Offerte für Solarkollektoren auf dem Dach.", "Solarkollektoren"),
    ("Wir überlegen, eine Fussbodenheizung einzubauen. Können Sie uns ein Angebot machen?", "eine Fussbodenheizung"),
    ("Was würde ein zweites WC im Keller kosten?", "ein zweites WC im Keller"),
]
RECHNUNG = [
    "Auf der Rechnung {r} sind drei Stunden Arbeit verrechnet, Ihr Monteur war aber nur eine Stunde da.",
    "Ich habe eine Mahnung für die Rechnung {r} erhalten, obwohl ich schon bezahlt habe.",
    "Können Sie mir die Rechnung {r} noch einmal als PDF schicken? Ich finde sie nicht mehr.",
    "Auf der Rechnung {r} fehlt der vereinbarte Rabatt von zehn Prozent.",
    "Darf ich die Rechnung {r} in zwei Raten bezahlen?",
    "Die Rechnung {r} ist an die falsche Adresse gegangen, bitte korrigieren.",
    "Warum ist auf der Rechnung {r} eine Wegpauschale aufgeführt? Das war nicht abgemacht.",
    "Ich verstehe die Position Kleinmaterial auf der Rechnung {r} nicht.",
]
REKLAMATION = [
    ("Sie haben letzte Woche den Wasserhahn in der Küche ersetzt, aber er wackelt immer noch.", "der neue Wasserhahn in Ihrer Küche"),
    ("Nach Ihrer Reparatur macht die Heizung nachts laute Klopfgeräusche.", "Ihre Heizung nach unserer Reparatur"),
    ("Die neue Duschbrause, die Sie montiert haben, ist schief.", "die neue Duschbrause"),
    ("Ihr Monteur hat beim Boilerwechsel die Wand im Keller zerkratzt.", "die Wand nach dem Boilerwechsel"),
    ("Das WC, das Sie eingebaut haben, spült seit dem Einbau nur schwach.", "die Spülung Ihres neuen WCs"),
    ("Seit dem Service riecht es im Heizungsraum nach Öl.", "der Heizungsraum nach unserem Service"),
    ("Die Silikonfugen in der Dusche, die Sie gemacht haben, sind schon wieder schwarz.", "die Silikonfugen in Ihrer Dusche"),
    ("Der Thermostat, den Sie eingebaut haben, zeigt falsche Werte an.", "der neue Thermostat"),
    ("Nach der Entkalkung kommt das Wasser bräunlich aus dem Hahn.", "das Wasser nach der Entkalkung"),
]

def satz_antwort(kat, slot):
    if kat == "Notfall":
        return ("Unser Pikettdienst ruft Sie innerhalb von 30 Minuten zurück. "
                "Bitte schliessen Sie bei Wasseraustritt sofort den Haupthahn.")
    if kat == "Termin":
        return (f"Wir haben Ihre Anfrage für {slot} erfasst. "
                "Unsere Disposition schlägt Ihnen bis morgen um 12 Uhr zwei Termine vor.")
    if kat == "Offerte":
        return (f"Gerne erstellen wir Ihnen eine Offerte für {slot}. "
                "Dafür besichtigt unser Projektleiter Ihre Liegenschaft kostenlos.")
    if kat == "Rechnung":
        return (f"Wir prüfen Ihre Frage zur Rechnung {slot} und melden uns innerhalb von drei Arbeitstagen. "
                "Bis zur Klärung ist die Zahlungsfrist aufgehoben.")
    if kat == "Reklamation":
        return (f"Es tut uns leid, dass {slot} nicht in Ordnung ist. "
                "Wir beheben den Mangel kostenlos und melden uns heute noch für einen Termin.")
    raise ValueError(kat)

def beispiel(kat):
    frau = random.random() < 0.5
    vor = random.choice(FRAUEN if frau else MAENNER)
    nach = random.choice(NACHNAMEN)
    ort = random.choice(ORTE)
    if kat == "Notfall":
        kern, slot = random.choice(NOTFALL), None
    elif kat == "Termin":
        kern, slot = random.choice(TERMIN)
    elif kat == "Offerte":
        kern, slot = random.choice(OFFERTE)
    elif kat == "Rechnung":
        r = random.choice(RRNR)
        kern, slot = random.choice(RECHNUNG).format(r=r), r
    else:
        kern, slot = random.choice(REKLAMATION)
    teile = []
    e = random.choice(EINSTIEG)
    if e:
        teile.append(e + random.choice([",", "", " ", "!"]))
    if random.random() < 0.3:
        teile.append(random.choice([f"Wir wohnen in {ort}.", f"Adresse: Bahnhofstrasse {random.randint(2, 80)}, {ort}.",
                                    "Wir sind Kunden bei Ihnen.", "Ich schreibe wegen unserem Haus."]))
    teile.append(kern)
    if random.random() < 0.25:
        teile.append(random.choice(["Danke im Voraus.", "Bitte um Rückmeldung.", "Telefon 062 555 01 23.",
                                    "Vielen Dank.", "Ich bin tagsüber erreichbar."]))
    teile.append(random.choice(GRUSS).format(v=vor, n=nach, o=ort))
    nachricht = "\n".join(teile)
    anrede = f"Guten Tag {'Frau' if frau else 'Herr'} {nach}, vielen Dank für Ihre Nachricht."
    antwort = (f"Kategorie: {kat}\nDringlichkeit: {DRINGLICHKEIT[kat]}\n"
               f"Antwort: {anrede} {satz_antwort(kat, slot)}\n{SIGNATUR}")
    return {"messages": [{"role": "user", "content": nachricht},
                         {"role": "assistant", "content": antwort}],
            "kategorie": kat}

beispiele = []
for kat in ["Notfall", "Termin", "Offerte", "Rechnung", "Reklamation"]:
    for _ in range(48):
        beispiele.append(beispiel(kat))
random.shuffle(beispiele)
with open(ZIEL / "train.jsonl", "w", encoding="utf-8") as f:
    for b in beispiele:
        f.write(json.dumps(b, ensure_ascii=False) + "\n")
print("Beispiele:", len(beispiele))
print(beispiele[0]["messages"][0]["content"])
print("---")
print(beispiele[0]["messages"][1]["content"])
