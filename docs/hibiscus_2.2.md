# Hinweise zu Hibiscus 2.2 { #hinweise_zu_hibiscus_22 }

## Neuinstallation? { #neuinstallation }

1. Installiere Hibiscus entsprechend der [Anleitung zu Neuinstallation](handbuch/sonstiges/install.md)

## Update einer existierenden Installation? { #update_einer_existierenden_installation }

1. Erstelle ein [Backup](support/backup.md)
1. Aktualisiere Hibiscus entsprechend der [Anleitung zum Update](support/update.md)

## Was ist neu? { #was_ist_neu }

Im Folgenden die Liste der Neuerungen in Hibiscus 2.2

- **NEW: 0166 [BUGZILLA 940](https://www.willuhn.de/bugzilla/show_bug.cgi?id=940) - Diverse Tastenkürzel zur Navigation**
- NEW: 0165 [35-mt940-buchungsdatum.patch](https://github.com/willuhn/hbci4java/blob/master/log/patches/35-mt940-buchungsdatum.patch) - Buchungsdatum des Buchungstages verwenden, wenn in Buchung nicht vorhanden
- NEW: 0164 [34-javax.smartcardio.patch](https://github.com/willuhn/hbci4java/blob/master/log/patches/34-javax.smartcardio.patch)
- NEW: 0163 [33-catch-exception.patch](https://github.com/willuhn/hbci4java/blob/master/log/patches/33-catch-exception.patch)
- NEW: 0162 [32-spk-urls.patch](https://github.com/willuhn/hbci4java/blob/master/log/patches/32-spk-urls.patch) - neue Server-URL bei einigen Sparkassen
- **NEW: 0161 [31-hbci4java-postbank.patch](https://github.com/willuhn/hbci4java/blob/master/log/patches/31-hbci4java-postbank.patch) - BPD automatisch beim Registrieren des Users nochmal abrufen, wenn sie noch nicht vorhanden sind. Die Postbank unterstützt den anonymen Abruf der BPD nicht [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/578-Hinweis-fuer-User,-die-Hibiscus-Probleme-mit-der-Postbank-haben.html)**
- NEW: 0160 Ausführung der HBCI-Geschäftsvorfälle kann jetzt abgebrochen werden [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/577-Jameica-Cancel-Support-fuer-Hintergrund-Jobs.html)
- NEW: 0159 [BUGZILLA 1181](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1181) - Auftrag vorm Duplizieren speichern
- NEW: 0158 Datenbank-IDs beginnen bei H2 jetzt bei "1" statt bei "0" - macht eine spätere Migration des Users nach MySQL erheblich einfacher
- NEW: 0157 [BUGZILLA 1170](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1170) - Maximale Länge des Suchbegriffes in Kategorien von 255 auf 1000 Zeichen erhöht.
- NEW: 0156 Beim Löschen eines Reminder-fähigen Auftrages wird der Reminder jetzt via Messaging automatisch gleich mit gelöscht
- BUG: 0155 Im Kalender wurde der aktuelle Tag in allen Monaten gelb hervorgehoben, ist aktuell der 31. und hat der Monat gar keine 31 Tage, wurde fälschlicherweise der Monatsletzte (z.Bsp. 30.) hervorgehoben
- BUG: 0154 In der Dropdown-Box zur Auswahl eines Empfängers in einem Auftrag wurde die Auswahl auch dann übernommen, wenn man die Liste mit Escape abgebrochen hat
- NEW: 0153 GUI-Politur
    - Grundsätzlich einheitlich Tabs für Anzeige-Filter verwenden
    - Buttons in Auftragslisten oben rechts anordnen
    - getrenntes Caching von From-/To-Datum zwischen Auftrags- und Umsatzlisten
- NEW: 0152 [BUGZILLA 1162](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1162) - Support für geplante Wiederholungen von "Offline-Daueraufträge" in AppointmentProvidern [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/597-Hibiscus-Status-Update.html)
- NEW: 0151 [BUGZILLA 1159](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1159) - bei Anlage einer PIN/TAN-Config den TCP-Port aus URL entfernen, falls vorhanden
- NEW: 0150 [BUGZILLA 1151](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1151) - Name des Kontos in TanMediaDialog und PtSecMechDialog anzeigen
- NEW: 0149 [BUGZILLA 1149](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1149) - Umsätze beim XML-Import einem beliebigen Konto zuordenbar
- NEW: 0148 [BUGZILLA 1142](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1142) - Nachrichten auf der Startseite als Tabelle statt als Formtext anzeigen
- NEW: 0147 Update von obantoo 1.5.0 auf 1.5.1 - [Posting im Forum](http://www.onlinebanking-forum.de/forum/topic.php?p=79127a#79127)
- CHG: 0146 Auswahl des Stichtages in Spar-Quote als Spinner-Input
- BUG: 0145 automatisch aktuelles Datum als Fälligkeit verwenden, wenn keines angegeben ist
- NEW: 0144 In den Auftragslisten ebenfalls die weiteren Verwendungszweck-Zeilen anzeigen (so wie in der Umsatzliste bereits vorhanden)
- BUG: 0143 Update von obantoo 1.4.11 auf 1.5.0 - [Posting im Forum](http://www.onlinebanking-forum.de/forum/topic.php?t=13679)
- BUG: 0142 Wenn Einzel-Aufträge zu einem neuen Sammel-Auftrag zusammengefasst wurden, wurde das Fälligkeits-Datum (aktuelles Datum) nicht eingetragen, wodurch der neue Sammel-Auftrag nicht gespeichert werden konnte.
- **NEW: 0141 [BUGZILLA 182](https://www.willuhn.de/bugzilla/show_bug.cgi?id=182) - Zeitgesteuertes Duplizieren von Aufträgen aka "Offline-Daueraufträge" [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/590-Hibiscus-Support-fuer-Offline-Dauerauftraege.html)**
- NEW: 0140 Support zum Speichern beliebiger Meta-Daten an Entities
- NEW: 0139 Wenn bei einer Überweisung ein Termin in der Zukunft ausgewählt wird, erscheint jetzt eine Sicherheitsabfrage, mit der der User darauf hingewiesen wird, den Auftrag ggf. als bankseitig geführte Termin-Überweisung einzureichen
- CHG: 0138 Neue Wiki-URL [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/587-Wikis-jetzt-auf-willuhn.de.html)
- **NEW: 0137 Anzeige der Umsätze in Termin-Ansicht, anzuzeigende Kalender konfigurierbar [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/585-Kalender-jetzt-in-konfigurierbar.html)**
- BUG: 0136 XML-Export von Hibiscus-Adressen funktionierte nicht mehr wegen "virtuellen" Konto-Adressen
- BUG: 0135 setText nur aufrufen, wenn Leerzeichen entfernt wurden - [Posting im Forum](http://www.onlinebanking-forum.de/forum/topic.php?p=78495#78495)
- NEW: 0134 Kontonummer und Saldo in Kontoliste rechtsbündig forcieren
- **NEW: 0133 [BUGZILLA 728](https://www.willuhn.de/bugzilla/show_bug.cgi?id=728) - Umsatz-Notizen jetzt auch direkt in Umsatz-Tabelle änderbar [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/581-Hibiscus-Notizen-direkt-in-Umsatzliste-eingeben.html)**
- BUG: 0132 Datum des Saldos in Box "Finanz-Übersicht" nicht ganz korrekt - [Posting im Forum](http://www.onlinebanking-forum.de/forum/topic.php?p=78121#78121)
- NEW: 0131 Mindestens 8 Zeichen Passwort-Länge bei RDH2
- DEL: 0130 Biometrie-Support bei Kartenlesern entfernt - wurde nie benutzt
- NEW: 0129 [BUGZILLA 1125](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1125) - Vorauswahl des Kontos wurde nicht zurückgesetzt
- NEW: 0128 [BUGZILLA 937](https://www.willuhn.de/bugzilla/show_bug.cgi?id=937) - Fenster mit dem Master-Passwort-Prompt jetzt APPLICATION_MODAL
- NEW: 0127 [BUGZILLA 1118](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1118) - Mehrere Buchungen in einem Sammelauftrag auf einmal löschen
- NEW: 0126 Änderungen nur an den Dauerauftrags-Eigenschaften zulassen, die gemäß BPD änderbar sind
- CHG: 0125 Adressbuch-Details: Bei nicht-änderbaren Adressen Buttons (Speichern+Löschen) zwar einblenden aber readonly machen - irritiert nicht so wie komplett fehlende Buttons
- BUG: 0124 [BUGZILLA 1115](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1115) - Menu-Extension wurde nicht deregistriert
- CHG: 0123 Verhalten von Von- und Bis-Datum überarbeitet [Posting im Forum](http://www.onlinebanking-forum.de/forum/topic.php?p=77292#77292)
- CHG: 0120 Beim Lesen der SQL-Scripts explizites Encoding verwenden
- NEW: 0119 [BUGZILLA 1065](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1065) - Unterstützung für GV-Code in Umsätzen
- NEW: 0115 [BUGZILLA 1093](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1093) - Unread-Count links in Navigation (noch unvollständig)
- NEW: 0114 Fällige Aufträge werden jetzt nicht mehr farbig angezeigt sondern fett gedruckt

- [Alle gefixten Bug-Reports seit der letzten Version](https://www.willuhn.de/bugzilla/buglist.cgi?chfieldto=Now&query_format=advanced&chfieldfrom=2011-07-29&bug_status=RESOLVED&bug_status=VERIFIED&bug_status=CLOSED&resolution=FIXED&product=Hibiscus&product=Jameica)

## Bekannte Fehler/Einschränkungen { #bekannte_fehler_einschraenkungen }

- derzeit keine

## Es treten Fehler auf? { #es_treten_fehler_auf }

1. Befolge die [Anleitung zum Lösen und Melden von Fehlern](support/fehlermelden.md)
