---
title: "1822direkt: Chipkarte"
---

### 1822direkt: Chipkarte { #direktchipkarte }

| Name | Wert |
| --- | --- |
| Bezeichnung | frei wählbar |
| Kontonummer | (siehe Bankunterlagen oder automatisch) |
| Bankleitzahl | 50050201 (1) (wird automatisch gesetzt) |
| Benutzerkennung | (siehe Bankunterlagen oder automatisch) |
| Kundennummer | (siehe Bankunterlagen oder automatisch) |
| HBCI-Index | 1 |
| HBCI-Version | FinTS 3.0 |
| URL der Bank | h030.s-hbci.de |
| TCP-Port des Bank-Servers | 3000 (wird automatisch gesetzt) |
| Filter für Übertragung | none (wird automatisch gesetzt) |

(1) Die automatisch gesetzte BLZ darf nicht geändert werden, auch wenn auf den EC-Karten inzwischen eine andere angegeben ist. 

Bei mir hat das automatische Auslesen der Kontendaten auf Anhieb geklappt. Selbst die HBCI-Version konnte vom Medium ermittelt werden.

### DKB AG: Chipkarte { #dkb_agchipkarte }

| Name | Wert |
| --- | --- |
| Bezeichnung | frei wählbar |
| Kontonummer | entnehmen Sie Ihren Bankunterlagen |
| Bankleitzahl | 12030000 |
| Benutzerkennung | 10-stellige Benutzerkennung |
| Kundennummer | identisch mit Benutzerkennung |
| HBCI-Version | FinTS 3.0 |
| URL der Bank | 195.140.54.199 oder banking.s-fints-pt-dkb.de |
| TCP-Port des Bank-Servers | 3000 (wird automatisch gesetzt) |
| Filter für Übertragung | none (wird automatisch gesetzt) |

Die HBCI-Chipkarte der DKB Bank wird unbeschrieben versandt. Vor der ersten Verwendung müssen die Zugangsdaten daher manuell auf der Karte gespeichert werden. Klicke daher nach Anlage der Kartenleser-Konfiguration (aber noch vor dem Klick auf "Konfiguration testen") auf den Button "Bankdaten ändern". Befülle dort die Felder entsprechend obiger Tabelle.

Die Benutzerkennung befindet sich auf dem Anschreiben zur HBCI-Chipkarte. Sie ist nicht identisch mit der Kontonummer. Eine neunstellige Benutzerkennung wird durch eine führende Null auf zehn Stellen ergänzt. 

Hinweis: Verwende **nicht** die Adresse banking**-dkb**.s-fints-pt-dkb.de. Die Server-Adresse wird auf der Chipkarte gespeichert. Dort ist aber nur Platz für 28 Zeichen. Bei Verwendung dieser Adresse würde das letzte Zeichen abgeschnitten werden. Verwende stattdessen entweder die IP-Adresse 195.140.54.199 oder banking.s-fints-pt-dkb.de.

### Sparkasse Heidelberg: Chipkarte { #sparkasse_heidelbergchipkarte }

| Name | Wert |
| --- | --- |
| Bezeichnung | frei wählbar |
| Kontonummer | entnehmen Sie Ihren Bankunterlagen |
| Bankleitzahl | entnehmen Sie Ihren Bankunterlagen |
| Benutzerkennung | 10stellige Benutzerkennung |
| Kundennummer | 10stellige Benutzerkennung |
| HBCI-Index | 1 |
| HBCI-Version | FinTS 3.0 |
| URL der Bank | i035.bw.s-hbci.de |
| TCP-Port des Bank-Servers | 3000 (wird automatisch gesetzt) |
| Filter für Übertragung | none (wird automatisch gesetzt) |

Anmerkung: Konfiguration läßt sich automatisch aus HBCI-Karte lesen. 
Zugang wird erst mit Hibiskus 1.9 unterstützt.

### Sparkasse Erlangen: Chipkarte { #sparkasse_erlangenchipkarte }

| Name | Wert |
| --- | --- |
| Bezeichnung | frei wählbar |
| Kontonummer | entnehmen Sie Ihren Bankunterlagen |
| Bankleitzahl | entnehmen Sie Ihren Bankunterlagen |
| Benutzerkennung | 10stellige Benutzerkennung |
| Kundennummer | 10stellige Benutzerkennung |
| HBCI-Index | 1 |
| HBCI-Version | FinTS 3.0 |
| URL der Bank | I015.by.s-hbci.de |
| TCP-Port des Bank-Servers | 3000 (wird automatisch gesetzt) |
| Filter für Übertragung | none (wird automatisch gesetzt) |

Anmerkung: Konfiguration läßt sich automatisch aus HBCI-Karte lesen. 

### Sparkasse Bielefeld: Chipkarte { #sparkasse_bielefeldchipkarte }

| Name | Wert |
| --- | --- |
| Bezeichnung | frei wählbar |
| Kontonummer | entnehmen Sie Ihren Bankunterlagen |
| Bankleitzahl | entnehmen Sie Ihren Bankunterlagen |
| Benutzerkennung | 10stellige Benutzerkennung |
| Kundennummer | 10stellige Benutzerkennung |
| HBCI-Index | 1 |
| HBCI-Version | FinTS 3.0 |
| URL der Bank | banking-wl1.s-fints-pt-wl.de |
| TCP-Port des Bank-Servers | 3000 (wird automatisch gesetzt) |
| Filter für Übertragung | none (wird automatisch gesetzt) |

Anmerkung: URL des Bankservers muss nach Abfrage der Kartendaten geändert werden
