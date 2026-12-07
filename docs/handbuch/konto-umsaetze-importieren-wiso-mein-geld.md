---
title: "Konto Umsätze von WISO Mein Geld 365 Professional importieren"
---

#### Konto Umsätze von WISO Mein Geld 365 Professional importieren { #konto_umsaetze_von_wiso_mein_geld_365_professional_importieren }

Es gibt ein paar Hisbiscus-Spalten für die es keine Entsprechung in WISO Mein Geld gibt. Z.B.:

- Verwendungszweck 2
- Primanota
- Weitere Verwendungszwecke

Es gibt aber auch ein paar WISO Mein Geld Spalten, für die es keine Entsprechung in Hibiscus gibt.
Diese Spalten sind jedoch größten Teils nicht mit Bezug zum HomeBanking, sondern dienen der Auswertungsfunktion in WISO Mein Geld. In Hibiscus fehlende Spalten mit HomeBanking-Bezug:

- Mandatsreferenz
- Gläubiger ID

Zudem gibt es Hibiscus-Spalten, die durch die Import-Funktion nicht befüllt werden können:

- GV-Code
- End-to-End ID

### Vorbereitung { #vorbereitung }

Beim Importieren in ein Hibiscus-Onlinekonto kann es zu Gegenbuchungen auf Hibiscus-Offlinekonten kommen, wenn die importierten Umsätze auf ein Empfänger-Konto (Gegenkonto) verweist, dass in Hibiscus als Offlinekonto geführt wird und bei dem die Option "Passende Gegenbuchungen automatisch anlegen" aktiviert ist. Bitte deaktivieren Sie diese Option bei allen betreffenden Offlinekonten. Nach dem Import können Sie diese Funktion wieder in den Offline-Konten aktivieren.

### Schritt-für-Schritt Anleitung { #schritt-fuer-schritt_anleitung }

1. Öffnen Sie WISO Mein Geld 365 Professional
1. Wechseln Sie zu der Ansicht "Buchungen" des betreffenden Kontos
1. Falls Sie WISO Mein Geld anschließend weiterverwenden wollen: notieren Sie sich die Namen und die Reihenfolge der Spalten
1. klicken Sie mit der Rechten Maustaste auf eine Spaltenüberschrift
1. wählen Sie "Buchungsliste anpassen"
1. Bearbeiten Sie "Angezeigte Felder" damit Sie exakt der Liste "Reihenfolge der Spalten" (siehe unten) entspricht - ACHTUNG: Reihenfolge der Spaltenüberschriften beachten!
1. Wenn Sie mehrere Konten exportieren möchten könnte es Sinn machen "Ansicht für alle Konten übernehmen" zu aktivieren. Es wird aber nur auf alle aktiven Konten angewendet. Falls Sie auch inaktive Konten exportieren möchte, sollten Sie diese zunächst reaktivieren, um die Spalten dort ebenfalls zu übernehmen. ACHTUNG: bitte machen Sie sich vorher von allen Konten-Ansichten notizen, wenn Sie mit WISO Mein Geld anschließend wie gewohnt weiterarbeiten möchten!
1. Klicken Sie auf Aktionen / Export / Excel-Datei (leider gibt es keinen Export als CSV)
1. Öffnen Sie die Excel-Datei in LibreOffice Calc (kostenlos, Open Source; Microsoft Excel ist für Probleme bei der CSV-Erstellung bekannt)
1. sollte Ihr Konto in Hibiscus ggf. schon Umsatzdaten enthalten können Sie auch Zeilen komplett löschen um eine Dopplung im Hibiscuskontos zu vermeiden (die letzten Zeilen enthalten meist die aktuell abrufbaren Umsätze)
1. klicken Sie auf Datei / Speichern unter und wählen Sie als Dateityp "Text CSV (.csv) (\*.csv)"
1. wählen Sie die unten genannten Export-Optionen
1. Gehen Sie in Hibiscus auf Start / Hibiscus / Konten
1. wählen Sie ein Konto aus (rechte Maustaste) und dann "Umsätze importieren"
1. Wählen Sie das Format "CSV"
1. Wählen Sie die unten genannten Import-Optionen
1. bitte konfigurieren Sie die "Zuordnung der Spalten" (siehe unten)
1. Diese Einstellungen können Sie in Hibiscus auch als Profil speichern und beim Import weiterer Konten wiederverwenden. Klicken Sie hierzu auf "Profil speichern...", geben Sie einen Namen für das Profil ein, klicken Sie dann auf "Übernehmen"
1. klicken Sie auf "Import starten"

Tipp:
Beobachten Sie die Ausgabe des Importers und klicken Sie "schnell" auf das "Schloss"-Symbol, damit Sie sich das Log in aller Ruhe anschauen können, andernfalls schließt der Dialog nach wenigen Sekunden.

### Reihenfolge der Spalten (in WISO Mein Geld): { #reihenfolge_der_spalten_in_wiso_mein_geld }

1. Buchungsdatum
1. IBAN/KontoNr
1. BIC/BLZ
1. Empfänger/Auftraggeber
1. Betrag
1. Wertstellung
1. Verwendungszweck
1. Stand
1. Kundenreferenz
1. Kategorie
1. Notiz
1. Art

Nach Möglichkeit automatische/variable Zeilenhöhe aktivieren.

### Export-Optionen (LibreOffice): { #export-optionen_libreoffice }

- Zeichensatz = "Unicode (UTF-8)"
- Feldtrenner = ;
- Texttrenner = "
- Zellinhalt wie angezeicht (aktiviert)
- Formeln anstatt berechneter Werten speichern (deaktiviert)
- Text zwischen Hochkommas ausgaben (deaktiviert)
- Feste Spaltenbreite (deaktiviert)

### Import-Optionen (Hibiscus): { #import-optionen_hibiscus }

- Zeichensatz = "UTF-8"
- Trennzeichen = ;
- Texttrenner = "
- Zeilen überspringen = 1
- Zuordnung der Spalten (siehe unten)

### Zuordung der Spalten: { #zuordung_der_spalten }

1. Datum
1. Gegenkonto (Kontonummer)
1. Gegenkonto BLZ
1. Gegenkonto Inhaber
1. Betrag
1. Valuta
1. Verwendungszweck
1. Saldo
1. Kundenreferenz
1. Kategorie
1. Notiz
1. Art der Buchung
