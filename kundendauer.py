"""Vertragsvergleich nach bisheriger Kundendauer."""
import csv
from analyse import basis, db

daten = db.execute((basis / "sql/kundendauer.sql").read_text(encoding="utf-8"))
zeilen = daten.fetchall()
summen = tuple(sum(r[i] for r in zeilen) for i in (2, 3))
if summen != db.execute("SELECT COUNT(*), SUM(Churn='Yes') FROM kunden").fetchone():
    raise ValueError("Die Gruppensummen stimmen nicht mit dem Bestand überein.")
with (basis / "reports/kundendauer.csv").open("w", encoding="utf-8-sig", newline="") as datei:
    ausgabe = csv.writer(datei, delimiter=";")
    ausgabe.writerow([feld[0] for feld in daten.description])
    for monate, vertrag, anzahl, weg, quote, betrag in zeilen:
        ausgabe.writerow([monate + " Monate", vertrag, anzahl, weg,
                          f"{quote:.2f}".replace(".", ","), f"{betrag:.2f}".replace(".", ",")])

