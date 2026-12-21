"""Erstellt die Vertragsauswertung mit Python und SQLite."""
import csv
import hashlib
import sqlite3
from decimal import Decimal
from pathlib import Path
from urllib.request import urlretrieve

basis = Path(__file__).resolve().parent
quelle = basis / "data/raw/Telco-Customer-Churn.csv"
quelle.parent.mkdir(parents=True, exist_ok=True)
if not quelle.exists():
    urlretrieve("https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/master/data/Telco-Customer-Churn.csv", quelle)
if hashlib.sha256(quelle.read_bytes()).hexdigest() != "16320c9c1ec72448db59aa0a26a0b95401046bef5d02fd3aeb906448e3055e91":
    raise ValueError("Die CSV weicht von der geprüften IBM-Version ab.")

db = sqlite3.connect(":memory:")
db.execute("""CREATE TABLE kunden (
    customerID TEXT PRIMARY KEY CHECK(length(customerID)>0),
    Contract TEXT NOT NULL CHECK(Contract IN ('Month-to-month','One year','Two year')),
    Churn TEXT NOT NULL CHECK(Churn IN ('Yes','No')),
    Monatsbetrag_Cent INTEGER NOT NULL CHECK(Monatsbetrag_Cent >= 0),
    tenure INTEGER NOT NULL CHECK(tenure >= 0),
    TotalCharges REAL CHECK(CASE WHEN TotalCharges IS NULL THEN tenure=0 ELSE TotalCharges >= 0 END)
)""")
with quelle.open(encoding="utf-8-sig", newline="") as datei:
    for r in csv.DictReader(datei):
        gesamt = r["TotalCharges"].strip()
        db.execute("INSERT INTO kunden VALUES (?,?,?,?,?,?)", (
            r["customerID"].strip(), r["Contract"], r["Churn"],
            int(Decimal(r["MonthlyCharges"]) * 100), int(r["tenure"]),
            float(gesamt) if gesamt else None))

print("Kunden, Abgewanderte, fehlende Gesamtbeträge, davon mit Laufzeit > 0")
print(db.execute("""SELECT count(*), sum(Churn='Yes'), sum(TotalCharges IS NULL),
    sum(TotalCharges IS NULL AND tenure > 0) FROM kunden""").fetchone())
daten = db.execute((basis / "sql/vertragsanalyse.sql").read_text(encoding="utf-8"))
ziel = basis / "reports/vertragsanalyse.csv"
ziel.parent.mkdir(exist_ok=True)
with ziel.open("w", encoding="utf-8-sig", newline="") as datei:
    ausgabe = csv.writer(datei, delimiter=";")
    ausgabe.writerow([feld[0] for feld in daten.description])
    for vertrag, anzahl, weg, quote, betrag in daten:
        ausgabe.writerow([vertrag, anzahl, weg, f"{quote:.2f}".replace(".", ","),
                          f"{betrag:.2f}".replace(".", ",")])
