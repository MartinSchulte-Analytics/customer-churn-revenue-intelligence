# Kundenabwanderung und Umsatzrisiken im Telekommunikationsmarkt

[Management Summary](reports/Management-Summary.md) · [Power BI herunterladen (.pbix)](https://github.com/MartinSchulte-Analytics/customer-churn-revenue-intelligence/raw/refs/heads/main/dashboard/Kundenbindung.pbix) · [Kundendauer](reports/kundendauer.md) · [Rückgewinnung](reports/rueckgewinnung.md)

**Welche Kundengruppe sollte der Vertrieb für einen ersten Kundenbindungstest auswählen?**

Von 7.043 Kunden sind 1.869 als abgewandert gekennzeichnet (26,54 %). Auf monatlich kündbare Verträge entfallen 1.655 dieser Fälle (88,55 %). Diese Gruppe stellt rund 55 % des Kundenbestands.

## Interaktiver Power-BI-Bericht

![Screenshot aus Power BI Desktop mit Abwanderungsquoten nach Vertrag und Kundendauer](dashboard/Kundenbindung.jpg)

[Bericht herunterladen](https://github.com/MartinSchulte-Analytics/customer-churn-revenue-intelligence/raw/refs/heads/main/dashboard/Kundenbindung.pbix) und in Power BI Desktop öffnen. Die Datei enthält die zwölf Kundensegmente. Mit dem Filter unten rechts lässt sich die Kundendauer auswählen. Die Kennzahlen und Diagramme passen sich der Auswahl an.

## Abwanderung nach Vertragsart

| Vertrag | Kunden | Abgewandert | Quote | Summe der Monatsentgelte abgewanderter Kunden |
|---|---:|---:|---:|---:|
| Monatlich kündbar | 3.875 | 1.655 | 42,71 % | 120.847,10 |
| Ein Jahr | 1.473 | 166 | 11,27 % | 14.118,45 |
| Zwei Jahre | 1.695 | 48 | 2,83 % | 4.165,30 |
| **Gesamt** | **7.043** | **1.869** | **26,54 %** | **139.130,85** |

Die Quote ist der Anteil der Kunden mit `Churn = Yes` innerhalb der jeweiligen Gruppe. Die letzte Spalte summiert deren `MonthlyCharges` in den Geldeinheiten der Quelldatei. Sie zeigt die Größenordnung der betroffenen Monatsentgelte. Der tatsächliche künftige Umsatzverlust lässt sich daraus nicht ableiten.

## Empfehlung für den Vertrieb

Bei monatlich kündbaren Verträgen liegt die Quote um 31,44 Prozentpunkte über der von Jahresverträgen. Auch die bisherige Kundendauer könnte diesen Unterschied erklären. Als Nächstes sollten wir die Vertragsarten innerhalb vergleichbarer Kundendauern untersuchen.

Für einen Pilotversuch könnte der Vertrieb zufällig ausgewählten Bestandskunden mit monatlicher Kündigungsoption eine Tarifberatung anbieten. Eine Kontrollgruppe erhält den üblichen Service. Nach 90 Tagen lassen sich Kündigungsquote und zusätzlicher Deckungsbeitrag nach Beratungskosten vergleichen. Die vorliegenden Daten allein belegen keine Wirkung der Beratung oder einer längeren Vertragsbindung.

## Datenqualität und Reproduktion

[IBM Telco Customer Churn – CSV](https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/master/data/Telco-Customer-Churn.csv) · Python 3 · SQLite

Alle 7.043 Kundennummern sind eindeutig und befüllt. Bei elf Kunden mit null Monaten Vertragsdauer fehlt der Gesamtbetrag (`TotalCharges`). Sie bleiben in der Analyse, da die Monatsentgelte vorliegen. Fehlende Gesamtbeträge bleiben als NULL erhalten.

1. Repository herunterladen und im Projektordner `python analyse.py` ausführen. Beim ersten Start ist eine Internetverbindung erforderlich. Zusätzliche Python-Pakete sind nicht nötig.
2. [Das Skript](analyse.py) lädt die CSV nach `data/raw/`, prüft die Dateiversion und validiert die Daten in SQLite.
3. [Die SQL-Abfrage](sql/vertragsanalyse.sql) erzeugt die [Ergebnistabelle](reports/vertragsanalyse.csv). Für Excel oder Power BI beim Import Semikolon und deutsches Zahlenformat wählen.
