# Wann lohnt sich die Rückgewinnung abgewanderter Kunden?

**Bei sechs Monaten erneuter Vertragsdauer müssen von 1.024 kontaktierten Personen mindestens 26 zusätzlich zurückkehren.** Wer auch ohne Ansprache zurückgekehrt wäre, zählt dabei nicht mit.

## Datenbasis und Annahmen

Die [Segmentanalyse](kundendauer.md) erfasst 1.024 abgewanderte Kunden mit monatlicher Kündigungsoption und höchstens zwölf Monaten Kundendauer. Ihre früheren Monatsentgelte summieren sich auf 68.301,45 Geldeinheiten (GE). Der Durchschnitt beträgt rund 66,70 GE.

Das Modell unterstellt, dass alle 1.024 Personen erreichbar sind und einmalig je 5 GE Kontaktkosten verursachen. Rückkehrer zahlen im Mittel das frühere Durchschnittsentgelt. Nach variablen Leistungskosten bleiben 50 % davon als Deckungsbeitrag. Rabatte, Einrichtungskosten und weitere Kampagnenkosten sind ausgeschlossen. Diese Annahmen und die Rückkehrquoten sind frei gewählt. Die IBM-Daten enthalten keine gemessenen Kampagnenergebnisse.

## Deckungsbeitrag nach Kontaktkosten in GE

| Erneute Vertragsdauer | +1 Prozentpunkt | +3 Prozentpunkte | +5 Prozentpunkte | Mindestzahl zusätzlicher Rückkehrer |
|---|---:|---:|---:|---:|
| 3 Monate | −4.095,48 | −2.046,43 | +2,61 | 52 |
| 6 Monate | −3.070,96 | +1.027,13 | +5.125,22 | 26 |
| 12 Monate | −1.021,91 | +7.174,26 | +15.370,44 | 13 |

Die Spalten zeigen die Differenz zur Rückkehrquote ohne Kontakt. Bei drei Prozentpunkten rechnet das Modell mit 30,72 zusätzlichen Rückkehrern im statistischen Mittel. Über sechs Monate ergeben sich 12.294,26 GE Mehrumsatz. Davon bleiben bei 50 % Marge nach Abzug von 5.120 GE Kontaktkosten 1.027,13 GE. Die Mindestzahl wird auf ganze Personen aufgerundet.

## Entscheidung für den Vertrieb

Zunächst einen Pilotversuch mit zufällig zugeteilter Kontrollgruppe durchführen. Bei drei Prozentpunkten zusätzlicher Rückkehrquote kippt das Ergebnis ins Minus, wenn die Kunden nur drei Monate bleiben. Deshalb neben der Rückkehrquote auch die bezahlten Vertragsmonate und tatsächlichen Kosten einschließlich Rabatten erfassen. Vor einer Ausweitung prüfen, ob der zusätzliche Deckungsbeitrag die Kosten auch unter Berücksichtigung der statistischen Unsicherheit deckt.

## Berechnung wiederholen

Im Projektordner zuerst `python kundendauer.py`, dann `python rueckgewinnung.py` ausführen. Das [Skript](../rueckgewinnung.py) prüft für jede Vertragsdauer, dass eine Person weniger als die errechnete Mindestzahl die Kontaktkosten nicht deckt.

[Alle neun Szenarien als CSV](rueckgewinnung.csv)
