---
title: "Dresdner Bank"
---

### Dresdner Bank { #dresdner_bank }

**Hinweise**

- Die Dresdner Bank wurde von der Commerzbank übernommen. Die folgenden Einstellungen sind daher nicht mehr gültig. Verwende daher künftig die Einstellungen für die Commerzbank.
- Es muss vorher ein Antrag auf "Multikanalbanking" gestellt werden. Dieser muss aber nicht aktiviert werden.

| Name | Wert |
| --- | --- |
| Bezeichnung | frei wählbar |
| Bankleitzahl | 50080000 (Dresdner Bank Frankfurt) **NICHT** BLZ der Konto-führenden Filiale |
| Benutzerkennung | 8-stellige Banking-ID |
| Kundenkennung | kann leer gelassen werden |
| URL der Bank | hbci.dresdner-bank.de |
| TCP-Port des Bank-Servers | 3000 |
| Filter für Übertragung | None |
| HBCI-Version | FinTS3 |

### Commerzbank { #commerzbank }

**Wichtig**
Die Commerzbank hat 2020/2021 begonnen, die Unterstützung für RDH-Schlüsseldateien abzuschaffen und gegen RAH zu ersetzen. Im Forum unter <https://homebanking-hilfe.de/forum/topic.php?p=155491#real155491> findet sich hierzu bereits ein Thread. Bei der Erstellung eines neuen INI-Briefes muss daher als Datei-Format "HBCI4Java/Hibiscus-Format (RAH) (Commerzbank)" ausgewählt werden. Stelle sicher, dass du mindestens Hibiscus-Version 2.10.15 verwendest.

Da sich mit einer Schlüsseldatei prinzipbedingt kein sicherer "zweiter Faktor" abbilden lässt, ist das Verfahren eigentlich nicht PSD2-konform. Möglicherweise wird die Bank das Schlüsseldatei-Verfahren daher ohnehin irgendwann komplett abschaffen müssen.

**Hinweise**

- Aktiviere im Menü unter "Hibiscus→Einstellungen→Erweitert" die experimentellen Funktionen und deaktiviere anschließend die beiden Parameter "SYNC_SEPAINFO" und "INIT_FLIP_USER_INST". Siehe <https://homebanking-hilfe.de/forum/topic.php?p=153236#real153236>
- Damit das Abrufen der Umsätze und das Senden von Überweisungen funktioniert, muss in der Detail-Ansicht des Kontos ggf. als Unterkontonummer "EUR100" eingetragen werden (der Grund dafür ist nicht bekannt). Andernfalls meldet die Bank den Fehler "9210:Keine gültige Kontoverbindung des Kunden". Siehe auch <https://homebanking-hilfe.de/forum/topic.php?p=133616#real133616>
- Tipp: Über die Telefon-Hotline 069 98 66 00 22 und dann nach der Ansage und anschließendem Drücken der "1" mit den Online-banking-Daten (per Website, NICHT HBCI), also Teilnehmer-Nummer und PIN  (NICHT HBCI) anmelden. Damit ist man dann legitimiert und kann wesentlich einfacher und zielgerichtet weitere Maßnahmen wie Entsperrung des Schlüssels und Eingabe des Hash-Wertes vollziehen.

| Name | Wert |
| --- | --- |
| Bankleitzahl | BLZ der kontoführenden Filiale |
| Benutzerkennung | ​weitere oder neue bei der Bank anfordern, ​alte Kennung würde sonst ungültig |
| Kundenkennung | frei lassen |
| URL der Bank | hbci.commerzbank.de |
| TCP-Port des Bank-Servers | 3000 |
| Filter für Übertragung | None |
| HBCI-Version | FinTS3 |
| Schlüsselformat | HBCI4Java/Hibiscus-Format |

### Hypovereinsbank { #hypovereinsbank }

Die Hypovereinsbank hat das Verfahren auf RAH-10 umgestellt. Sieher hierzu auch die Hinweise bei der Commerzbank.

### Oldenburgische Landesbank { #oldenburgische_landesbank }

**Hinweise**

- Bitte immer die Bankleitzahl der Hauptstelle verwenden und nicht die eigene, falls abweichend

| Name | Wert |
| --- | --- |
| Bezeichnung | frei wählbar |
| Bankleitzahl | 28020050 (Oldenburgische Landesbank) **NICHT** BLZ der Konto-führenden Filiale |
| Benutzerkennung | 13-stellige Benutzer-ID (bitte in Großschrift) |
| Kundenkennung | Kunde-ID siehe Anschreiben |
| URL der Bank | hbci.olb.de |
| TCP-Port des Bank-Servers | 3000 |
| Filter für Übertragung | None |
| HBCI-Version | FinTS3 |

GAD-Volksbanken: siehe [Eintrag](../vrb.md): Genossenschaftsbanken am Rechenzentrum GAD (Volksbanken) Signaturdatei

### Raiffeisenbank München-Nord eG { #raiffeisenbank_muenchen-nord_eg }

| Name | Wert |
| --- | --- |
| Bezeichnung | \[frei wählbar\] |
| Bankleitzahl | 70169465 |
| Benutzerkennung | 13-stellige Benutzerkennung |
| Kundenkennung | \[kann leer bleiben\] |
| URL der Bank | fints2.atruvia.de |
| TCP-Port des Bank-Servers | 3000 |
| Filter für Übertragung | None |
| HBCI-Version | FinTS3 |
