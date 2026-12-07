# Hinweise zu Hibiscus 2.0 { #hinweise_zu_hibiscus_20 }

## Neuinstallation? { #neuinstallation }

1. Installiere Hibiscus entsprechend der [Anleitung zu Neuinstallation](handbuch/sonstiges/install.md)

## Update einer existierenden Installation? { #update_einer_existierenden_installation }

1. Erstelle ein [Backup](support/backup.md)
1. Aktualisiere Hibiscus entsprechend der [Anleitung zum Update](support/update.md)

## Was ist neu? { #was_ist_neu }

Im Folgenden die Liste der Neuerungen in Hibiscus 2.0

**2011-07-28 Version 2.0.3**

- BUG: 0122 [BUGZILLA 1109](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1109) - Bricht man einen Auftrag im chipTAN-Dialog ab, befindet sich im Job-Status die Erfolgsmeldung "0030 Auftrag angenommen - TAN erforderlich". Das wurde in AbstractHBCIJob#handleResult als Erfolg interpretiert, weil 0030 explizit ein OK-Status ist. Für diesen Status gibts jetzt eine Sonderrolle
- BUG: 0121 Zeitraum und Stichtag in Sparquote initial nicht gesetzt, wurde erst nach Klick auf "Aktualisieren" korrekt berechnet
- BUG: 0118 UmsatzTyp#matches(Umsatz,boolean allowReassign)
- BUG: 0117 Bei Sammelaufträgen fehlte die Längen-Prüfung der BLZ
- NEW: 0116 Filter-Einstellungen in Umsatzliste nur noch für die Dauer der Sitzung speichern [Posting im Forum](http://www.onlinebanking-forum.de/forum/topic.php?p=76837#76837)
- CHG: 0113 Zeitraum in Auswertung "Sparquote" jetzt auch über neuen Schiebe-Regler

**2011-07-06 Version 2.0.2**

- BUG: 0112 [BUGZILLA 1100](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1100) - Callbacks 12 und 13 dürfen nicht im Passport behandelt werden, weil das auch in Situationen passieren kann, wo der Passport gerade nicht im Callback registriert ist
- NEW: 0111 [BUGZILLA 1088](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1088) - Rechtsbündige Ausrichtung des verfügbaren Saldos in Kontoliste forcieren
- BUG: 0110 Syntax-Belegnummer wurde in den Kontoauszügen nicht mit angezeigt

**2011-06-24 Version 2.0.1**

- NEW: 0109 Ersetzen der Umlaute beim MT940-Export abschaltbar
- NEW: 0108 Beim MT940-Import explizit mit ISO-8859 lesen - ist zwar eigentlich nicht nötig, weil da per Definition keine Umlaute enthalten sein dürfen
- NEW: 0107 BLZ "55090500" zu NetbankUmsatzRewriter hinzugefügt
- NEW: 0106 BLZ "10070848" zu DeutscheBankUmsatzRewriter hinzugefügt
- BUG: 0105 Anzeigefehler in der Berechnung der nächsten Zahlung im Turnus [Posting im Forum](http://www.onlinebanking-forum.de/forum/topic.php?p=76102#76102)
- BUG: 0204 [30-hbci4java-chiptan-reset.patch](https://github.com/willuhn/hbci4java/blob/master/log/patches/30-hbci4java-chiptan-reset.patch)
- CHG: 0103 "Termin" umbenannt in "Fällig am", war vorher u.U. missverständlich, wenn es keine bank-geführte Termin-Überweisung ist sondern lediglich ein Hibiscus-interner Termin
- NEW: 0102 [BUGZILLA 1082](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1082) - mögliche Race-Condition unter Windows XP (Event-Verschluckung)

**2011-06-20 Version 2.0.0**

- NEW: 0101 [29-hbci4java-chiptan-opt-hhd13.patch](https://github.com/willuhn/hbci4java/blob/master/log/patches/29-hbci4java-chiptan-opt-hhd13.patch)
- NEW: 0100 [28-hbci4java-flicker-speed2.patch](https://github.com/willuhn/hbci4java/blob/master/log/patches/28-hbci4java-flicker-speed2.patch)
- NEW: 0099 [27-hbci4java-flickercode-luhnsum.patch](https://github.com/willuhn/hbci4java/blob/master/log/patches/27-hbci4java-flickercode-luhnsum.patch)
- NEW: 0098 [26-hbci4java-flicker-speed.patch](https://github.com/willuhn/hbci4java/blob/master/log/patches/26-hbci4java-flicker-speed.patch)
- **NEW: 0097 Konfiguration der Bank-Zugaenge ueberarbeitet [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/555-Hibiscus-Bank-Zugaenge-ueberarbeitet.html)**
- NEW: 0096 [25-hbci4java-task-maxsegversion.patch](https://github.com/willuhn/hbci4java/blob/master/log/patches/25-hbci4java-task-maxsegversion.patch) - maximale Segment-Version für Jobs definierbar
- BUG: 0095 [24-hbci4java-hhdversion.patch](https://github.com/willuhn/hbci4java/blob/master/log/patches/24-hbci4java-hhdversion.patch) - HHD-Version wurde u.U. falsch ermittelt
- BUG: 0094 [BUGZILLA 1056](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1056) - Unterkontonummer darf max. 30 Zeichen lang sein und auch Leerzeichen enthalten
- **NEW: 0093 [BUGZILLA 821](https://www.willuhn.de/bugzilla/show_bug.cgi?id=821) - Support fuer optisches chipTAN ([22-hbci4java-chiptan-opt.patch](https://github.com/willuhn/hbci4java/blob/master/log/patches/), [23-hbci4java-chiptan-opt2.patch](https://github.com/willuhn/hbci4java/blob/master/log/patches/23-hbci4java-chiptan-opt2.patch)) [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/562-Hibiscus-Support-fuer-optisches-chipTAN.html)**
- NEW: 0092 Export von SEPA-Ueberweisungen im HTML- und CSV-Format
- NEW: 0091 [21-hbci4java-password-retry.patch](https://github.com/willuhn/hbci4java/blob/master/log/patches/21-hbci4java-password-retry.patch)
- NEW: 0090 Bei falscher PIN-/Passwort-Eingabe nur noch die von dem betroffenen Bank-Zugang aus dem Cache loeschen (vorher wurde da immer der komplette Cache leergeraeumt)
- NEW: 0089 Kommentare im Termin-Eingabefeld ueberarbeitet
- NEW: 0088 Hinweistext in Kontoauswahl bei SEPA-Ueberweisung, wenn kein SEPA-faehiges Konto vorhanden
- **NEW: 0087 Unterstuetzung fuer HKTAN5/HHD1.4 ([HBCI4Java-Patches 13 bis 20](https://github.com/willuhn/hbci4java/blob/master/log/patches/)) [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/560-Hibiscus-Support-fuer-HKTAN5-und-HHD-1.4.html)**
- NEW: 0086 [BUGZILLA 1038](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1038) - Auswahl des Kontos speichern
- NEW: 0085 Funktion zum Loeschen der BPD.
- NEW: 0084 [BUGZILLA 1044](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1044) - Das erste Konto wurde nicht korrekt gezeichnet, wenn die Summen-Linie enthalten ist
- **NEW: 0083 [BUGZILLA 591](https://www.willuhn.de/bugzilla/show_bug.cgi?id=591) - Unterstuetzung fuer BZÜ-Ueberweisung**
- NEW: 0082 Text-Schluessel als Konstanten definiert - Teil aus dem Patch von Thomas vom 07.12.2010
- **NEW: 0081 [BUGZILLA 827](https://www.willuhn.de/bugzilla/show_bug.cgi?id=827) - Unterstuetzung fuer Eingabe des TAN-Mediums bei smsTAN ([10-hbci4java-tanmedia.patch](https://github.com/willuhn/hbci4java/blob/master/log/patches/10-hbci4java-tanmedia.patch)) [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/559-Hibiscus-Jetzt-mit-richtigem-smsTANmTAN-Support.html)**
- NEW: 0080 Zeitraum in Umsatzliste und Saldo-Chart kann jetzt freier und bequemer ueber einen Schieberegler eingestellt werden
- BUG: 0079 Titel des Charts wurde bei Aenderung des Zeitraumes nicht aktualisiert
- NEW: 0078 SWTChart aktualisiert auf 0.7
- CHG: 0077 Auswahl des Kartenleser-Presets ueber Combo-Box statt DialogInput
- NEW: 0076 Ausfuehrungsdatum von Auftraegen mit drucken
- CHG: 0075 CCombo ersetzt gegen Combo - nativerer Look
- CHG: 0074 Besseres Fehlerhandling beim Anlegen/Bearbeiten neuer Turnus-Informationen
- CHG: 0073 Hintergrund-Farbe nicht mehr explizit setzen. Erzeugt auf Windows und insb. Mac teilweise unschoene Effekte. Besonders innerhalb von Label-Groups, die auf Windows/Mac andere Hintergrund-Farben verwenden als der Default-Hintergrund [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/558-GUI-Cleanup.html)
- CHG: 0072 PDF-Handbuch entfernt - Menupunkt verlinkt jetzt auf das Wiki
- BUG: 0071 Patch [09-hbci4java-missing-ocmt.patch](https://github.com/willuhn/hbci4java/blob/master/log/patches/09-hbci4java-missing-ocmt.patch) in HBCI4Java
- NEW: 0070 [BUGZILLA 1036](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1036) - Saldo-Chart beginnt u.U. bei 0,00 wenn keine entsprechenden Umsaetze vorhanden sind. Ausserdem: Besitzt ein Konto gar keine Buchungen, wird der Saldo des Kontos ueber den ganzen Zeitraum gezeichnet
- NEW: 0069 [BUGZILLA 1035](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1035) - Valuta und Datum beim Anlegen von Umsaetzen in Offline-Konten automatisch mit aktuellem Datum vorbelegen
- NEW: 0068 Neue Spalte "ausgefuehrt_am", in der Hibicus automatisch das Ausfuehrungsdatum von Ueberweisungen und Lastschriften speichert.
- BUG: 0067 [BUGZILLA 1031](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1031) - fehlerhaftes Speichern von abgerufenen Dauerauftraegen tolerieren
- BUG: 0066 Umsaetze, die bereits fest zugeordnet sind, duerfen nicht via Suchbegriff zugeordnet werden
- BUG: 0065 Vormerkbuchungen nicht mehr als Auto-Gegenbuchung in Offline-Konten uebernehmen.
- BUG: 0064 [BUGZILLA 692](https://www.willuhn.de/bugzilla/show_bug.cgi?id=692) - Buchungen wurden in "Neue Umsaetze" unter Umstaenden doppelt angezeigt
- **NEW: 0063 "Zurueck"-Buttons entfernt, es gibt jetzt einen globalen Zurueck-Button**
- NEW: 0062 Loeschen von Vormerkbuchungen zulassen
- NEW: 0061 [BUGZILLA 781](https://www.willuhn.de/bugzilla/show_bug.cgi?id=781) - Markierte Umsaetze in "Umsaetze nach Kategorien" nach Rueckkehr aus Umsatzdetails wiederherstellen
- BUG: 0060 [BUGZILLA 629](https://www.willuhn.de/bugzilla/show_bug.cgi?id=629) - Auswahl der zu zeichnenden Graphen wurde unter Windows ggf. nicht uebernommen
- **NEW: 0059 Druck-Support für Umsätze, Ueberweisungen und Lastschriften (via Paperclips) [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/553-Hibiscus-Druck-Support.html)**
- CHG: 0058 [BUGZILLA 1014](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1014) - automatisches Formatieren des Betrages nach Focus-Wechsel. Wurde vorher auch schon in Hibiscus gemacht. Jetzt passierts direkt in DecimalInput
- CHG: 0057 Zweispaltige Anzeige in Detailansicht von Daueraufträgen - bessere Anzeige auf kleinen Bildschirmen
- CHG: 0056 Loeschen von Datensaetzen in separatem Thread entfernt - zu langsam
- BUG: 0055 [BUGZILLA 1003](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1003) - Spalten-Dreher in HTML-Export "Überweisungen"
- BUG: 0054 [BUGZILLA 1002](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1002) - MaxMsgSizeKB Bugfix in HBCI4Java - 08-hbci4java-bug-195.patch
- NEW: 0053 [BUGZILLA 999](https://www.willuhn.de/bugzilla/show_bug.cgi?id=999) - Dauerauftraege koennen jetzt auch nur lokal geloescht werden, obwohl sie auch bei der Bank vorliegen
- NEW: 0052 DeutscheBankUmsatzRewriter um 62070081 (Deutsche Bank Heilbronn) erweitert
- NEW: 0051 JobNotSupportedException in HBCIFactory fangen und als lesbare ApplicationException werden. Damit kann der User besser erkennen, wenn ein Geschaeftsvorfall von seiner Bank nicht unterstuetzt wird.
- CHG: 0050 Set-Aufrufe fuer Textschluessel und weitere Verwendungszwecke in SEPA-Ueberweisung nur dann mit Exception quittieren, wenn tatsaechlich etwas uebergeben wurde (wird in XML-RPC-Connector aufgerufen)
- NEW: 0049 [BUGZILLA 993](https://www.willuhn.de/bugzilla/show_bug.cgi?id=993) - Konto, Start- und Enddauer in Finanzuebersicht fuer die Dauer der Sitzung speichern
- NEW: 0048 [BUGZILLA 989](https://www.willuhn.de/bugzilla/show_bug.cgi?id=989) - Automatisch in Edit-View eines Umsatzes wechseln, falls es ein Offline-Konto ist
- BUG: 0047 [BUGZILLA 988](https://www.willuhn.de/bugzilla/show_bug.cgi?id=988) - Sortierung der Umsatznummer in Kategorie-Baum als Zahl, nicht als String
- NEW: 0046 libhbci4java-card-mac-os-x-10.6.jnilib hinzugefuegt
- CHG: 0045 HBCIProperties#startOfDay und HBCIProperties#endOfDay nach Jameica in DateUtil verschoben
- CHG: 0044 Erweitertes Appointment-Interface
- NEW: 0043 [BUGZILLA 887](https://www.willuhn.de/bugzilla/show_bug.cgi?id=887) - BLZ der Deutschen Bank Berlin zu DeutscheBankUmsatzRewriter hinzugefuegt
- NEW: 0042 ImportDialog zeigt Import-Formate sortiert an und merkt sich die letzte Auswahl
- BUG: 0041 Debugging MT940-Export
- NEW: 0040 [BUGZILLA 978](https://www.willuhn.de/bugzilla/show_bug.cgi?id=978) - Sortierung nach Flag in Kontoauszuegen, neuer Filter "nur ungepruefte Umsaetze"
- BUG: 0039 [BUGZILLA 977](https://www.willuhn.de/bugzilla/show_bug.cgi?id=977) - Sortierung der Kind-Kategorien nicht beruecksichtigt
- **NEW: 0038 [BUGZILLA 669](https://www.willuhn.de/bugzilla/show_bug.cgi?id=669) - MT940-Export fuer Umsaetze**
- NEW: 0037 Fettdruck (bei neuen Umsaetzen) und grauer Text (bei Vormerkbuchungen) jetzt auch in "Umsaetze nach Kategorien"
- BUG: 0036 Verfuegbarer Betrag wurde nicht korrekt als Waehrung formatiert
- BUG: 0035 [BUGZILLA 964](https://www.willuhn.de/bugzilla/show_bug.cgi?id=964) - Auftrag wird u.U. nicht als "ausgefuehrt" markiert, wenn die Synchronisierung mittendrin abgebrochen wird
- CHG: 0034 [BUGZILLA 962](https://www.willuhn.de/bugzilla/show_bug.cgi?id=962) - Sortierung der Unterkategorien in "Umsaetze nach Kategorien"
- NEW: 0033 Code zum Parsen der TAN-Verfahren in PtSecMech ausgelagert. Wenn ein TAN-Verfahren aus Vorauswahl abgespeichert wurde, wird es nun nur noch dann automatisch verwendet, wenn es in der aktuellen Liste der TAN-Verfahren noch enthalten ist [Posting im Forum](http://www.onlinebanking-forum.de/forum/topic.php?t=12545)
- NEW: 0032 BLZ "60070070" zu DeutscheBankUmsatzRewriter hinzugefuegt
- BUG: 0031 Turnus: Das Datum der ersten Zahlung darf nicht ohne Beruecksichtigung des Turnus verwendet werden. Beispiel: Erste Zahlung 22.11, Valuta 23.11, Turnus monatlich am 1., dann ist die erste Zahlung der 01.12. und nicht der 23.11. (nur Anzeigefehler)
- BUG: 0030 Cache wurde beim Anlegen/Aendern von Umsatz-Kategorien nicht korrekt aktualisiert → Dynamische Umsatz-Zuordnung stimmte erst nach 10 Sekunden wieder [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/542-Cache-Fehler-beim-AEndern-von-Kategorien-in-Hibiscus-1.12.html)
- BUG: 0029 Uebernahme des Termins beim Duplizieren war nicht konsistent. Jetzt wird er nur noch bei Bank-gefuehrten Termin-Ueberweisungen uebernommen
- BUG: 0028 HBCI-Version wurde nicht pro Chipkarten-Config gespeichert sondern galt fuer alle Kartenleser-Konfigurationen
- NEW: 0027 Neuer PDF-Export "PDF-Format: Summen aller Kategorien mit Einnahmen und Ausgaben" in Auswertung "Umsaetze nach Kategorien"
- NEW: 0026 In der Auswertung "Spar-Quote" kann nun ein Start-Datum angegeben werden
- **NEW: 0025 Neuer Filter "Umsatz-Kategorie" in Auswertung "Kontoauszuege"**
- CHG: 0024 Contextmenu-Eintrage fuer neue Auftraege im Konto nur aktivieren, wenn ein einzelnes Konto selektiert ist. Die Menueintraege machen sonst keinen Sinn
- BUG: 0023 Beim Löschen eines Sammelauftrages in der Detail-View wurden die enthaltenen Buchungen nicht sofort aus der Liste entfernt, sodass man eine ObjectNotFoundException durch Doppelklick auf eine Buchung provozieren konnte
- **NEW: 0022 Neue Kalender-Ansicht mit Terminen von Zahlungsaufträgen [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/539-Kalender-Ansicht-in-Hibiscus.html)**
- **CHG: 0021 Umstellung von Birt auf SWTChart, [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/540-BIRT-Charts-sind-tot.-Es-leben-die-Charts..html)**

- **NEW: Neuer Plugin-Manager [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/563-Eine-Sache-waere-da-noch....html)**
- **NEW: Neues Hibiscus-Handbuch im [Wiki](handbuch/index.md) [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/557-Neues-Handbuch-im-Wiki.html)**
- NEW: Neu-Gliederung der Menuleiste [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/551-Jameica-Plugin-Menu-eine-Ebene-hoeher.html)
- **NEW: Jameica-Benutzerverzeichnis beim Start auswählbar [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/549-Jameica-Benutzerverzeichnis-beim-Start-auswaehlbar.html)**

- [Alle gefixten Bug-Reports seit der letzten Version](https://www.willuhn.de/bugzilla/buglist.cgi?query_format=advanced&short_desc_type=allwordssubstr&short_desc=&product=Hibiscus&product=Jameica&long_desc_type=substring&long_desc=&bug_file_loc_type=allwordssubstr&bug_file_loc=&bug_status=RESOLVED&bug_status=VERIFIED&bug_status=CLOSED&resolution=FIXED&emailassigned_to1=1&emailtype1=substring&email1=&emailassigned_to2=1&emailreporter2=1&emailcc2=1&emailtype2=substring&email2=&bugidtype=include&bug_id=&chfieldfrom=2010-10-12&chfieldto=Now&chfieldvalue=&cmdtype=doit&order=Reuse+same+sort+as+last+time&field0-0-0=noop&type0-0-0=noop&value0-0-0=)

## Bekannte Fehler/Einschränkungen { #bekannte_fehler_einschraenkungen }

- derzeit keine

## Es treten Fehler auf? { #es_treten_fehler_auf }

1. Befolge die [Anleitung zum Lösen und Melden von Fehlern](support/fehlermelden.md)
