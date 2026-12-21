"""Szenarien zur Rückgewinnung nach python kundendauer.py ausführen."""
import csv
from decimal import Decimal as D, ROUND_CEILING
from pathlib import Path

berichte = Path(__file__).resolve().parent / "reports"
with (berichte / "kundendauer.csv").open(encoding="utf-8-sig") as f:
    segment, = [r for r in csv.DictReader(f, delimiter=";")
                if r["Monate"] == "00-12 Monate" and r["Contract"] == "Month-to-month"]
anzahl = int(segment["Abgewandert"])
entgelt = D(segment["Monatsentgelte_Abgewanderter"].replace(",", ".")) / anzahl

# Modellannahmen in Geldeinheiten der Quelle
kontaktkosten = D("5")
marge = D("0.50")
kosten = anzahl * kontaktkosten
def formatieren(wert):
    return f"{wert:.2f}".replace(".", ",")

with (berichte / "rueckgewinnung.csv").open("w", encoding="utf-8-sig", newline="") as f:
    tabelle = csv.writer(f, delimiter=";")
    tabelle.writerow(["Monate", "Zusätzliche Rückkehrquote in Prozentpunkten",
                      "Zusätzliche Kunden (Erwartungswert)", "Mehrumsatz", "Kontaktkosten",
                      "Deckungsbeitrag nach Kontaktkosten", "Mindestzahl zusätzlicher Kunden"])
    for monate in (3, 6, 12):
        beitrag = entgelt * monate * marge
        minimum = int((kosten / beitrag).to_integral_value(rounding=ROUND_CEILING))
        assert (minimum - 1) * beitrag < kosten <= minimum * beitrag
        for punkte in (1, 3, 5):
            kunden = D(anzahl) * punkte / 100
            umsatz = kunden * entgelt * monate
            tabelle.writerow([monate, punkte, formatieren(kunden), formatieren(umsatz),
                              formatieren(kosten), formatieren(umsatz * marge - kosten), minimum])
