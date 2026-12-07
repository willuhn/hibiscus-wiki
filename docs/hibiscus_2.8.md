---
title: "Hibiscus 2.10.21 (09.10.2024)"
---

### Hibiscus 2.10.21 (09.10.2024) { #hibiscus_21021_09102024 }

- BUG: 1115 Kontoauswahl-Dialog: Darstellungsfehler wenn nur ein Konto vorhanden ist und dieses automatisch selektiert wurde
- BUG: 1114 Spalte "Kunden-/Mandatsreferenz" wurde beim CSV-Import von Umsätze nicht beachtet - <https://github.com/willuhn/hibiscus/pull/144>
- NEW: 1113 Update auf HBCI4Java 3.1.82 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.1.82>
- NEW: 1112 Update auf HBCI4Java 3.1.81 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.1.81>
- NEW: 1111 Neue Option "\[x\] Vorzeichen von Beträgen umkehren" beim CSV-Import
- NEW: 1110 Spalte "#" auch in "Umsätze nach Kategorien" anzeigen
- NEW: 1109 Neue obantoo-Version mit aktualisierter BLZ-Datei gültig ab 09.09.2024
- NEW: 1108 Kontogruppe sowie Kontobezeichnung in den virtuellen Konto-Adressen mit anzeigen
- NEW: 1107 Drucken von einzelnen Buchungen in Sammelaufträgen - siehe <https://homebanking-hilfe.de/forum/topic.php?p=172122#real172122>
- CHG: 1106 Prüfung auf Vorhandensein der BIC im Konto beim Speichern eines Auftrages entfernt
- NEW: 1105 Globale Suche: Buchungen aus Sammelaufträgen nach Termin sortieren
- NEW: 1104 Globale Suche: Buchungen aus Sammelaufträgen in Ergebnisliste aufschlüsseln und beim Klick direkt in Buchung wechseln
- NEW: 1103 Export von Umsatz-Kategorien im Banking4-Format (\*.tre)
- NEW: 1103 Spalte "Auftragstyp" in der Liste der Überweisungen mit anzeigen - siehe <https://homebanking-hilfe.de/forum/topic.php?t=26596>
- NEW: 1102 Neue obantoo-Version mit PR #1 und #2
- NEW: 1101 Import von Umsatz-Kategorien im Banking4-Format (\*.tre)
- NEW: 1100 Löschen aller Umsatz-Kategorien ermöglichen
- CHG: 1099 Such-Provider der Vor-SEPA-Auftragsarten entfernt
- BUG: 1098 Automatisch Whitespaces aus Bank-URL entfernen (siehe <https://homebanking-hilfe.de/forum/topic.php?p=171637#real171637>)
- NEW: 1097 Unterstützung für den Import von XRechnung per PDF. Konik sowie die alte ZUGFeRD-Implementierung entfernt
- NEW: 1096 Bei Rückmeldecode "3956 - Starke Kundenauthentifizierung noch ausstehend" den Rückmeldecode nicht als ausgeführt betrachten - auch dann nicht, wenn keine Fehlermeldung geliefert wurde. Siehe Mail von Axel vom 15.05.2024
- NEW: 1095 Update auf HBCI4Java 3.1.80 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.1.80> - INIT_FLIP_USER_INST auch dann aktivieren, wenn experimentelle Funktionen nicht aktiviert sind
- NEW: 1094 Neue Option "BIC nach Eingabe der IBAN automatisch vervollständigen", um die Vervollständigung auch dann deaktivieren zu können, wenn "Kontonummern und Bankleitzahlen mittels Prüfsumme testen" aktiviert ist
- NEW: 1093 Neue obantoo-Version mit aktualisierter BLZ-Datei gültig ab 03.06.2024
- BUG: 1092 Saldo-Chart: Ende-Datum wurde nicht berücksichtigt, wenn es in der Vergangenheit lag
- BUG: 1091 Bei der Saldoprognose wurde als Startsaldo der Anfangssaldo von heute verwendet. Richtig ist aber der Endsaldo. Andernfalls gibt es einen Bruch am Übergang von realen Daten zur Prognose

### Hibiscus 2.10.20 (05.04.2024) { #hibiscus_21020_05042024 }

- NEW: 1090 Update auf HBCI4Java 3.1.79 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.1.79> (siehe <https://homebanking-hilfe.de/forum/topic.php?p=170837#real170837>)

### Hibiscus 2.10.19 (04.04.2024) { #hibiscus_21019_04042024 }

- NEW: 1089 Update auf HBCI4Java 3.1.78 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.1.78> (siehe <https://homebanking-hilfe.de/forum/topic.php?p=170785#real170785>)
- NEW: 1088 Update auf HBCI4Java 3.1.77 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.1.77> (siehe <https://homebanking-hilfe.de/forum/topic.php?p=170785#real170785>)
- BUG: 1087 PDF-Export der Umsätze - wenn kein Name des Gegenkontoinhabers angegeben wurde, konnte "null" angezeigt werden

### Hibiscus 2.10.18 (20.03.2024) { #hibiscus_21018_20032024 }

- NEW: 1086 Update auf HBCI4Java 3.1.76 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.1.76> (Fehler "Das gesendete SEPA-Dokument ist nicht valide.")
- NEW: 1085 Startdatum der letzten automatischen Synchronisierung mit anzeigen

### Hibiscus 2.10.17 (29.02.2024) { #hibiscus_21017_29022024 }

- NEW: 1084 Update auf HBCI4Java 3.1.75 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.1.75>
- NEW: 1083 Migrationsassistent für geänderte PIN/TAN-URLs
- NEW: 1082 PIN/TAN-URL in Bankzugang bearbeitbar (u.a. für Atruvia-Migration hilfreich)
- NEW: 1081 Benutzerspezifische Zeiträume mit bis zu +/- 10 Jahren zulassen
- NEW: 1080 Unter Hibiscus→Einstellungen→Zeiträume können jetzt eigene Zeiträume definiert werden
- BUG: 1079 Nachtrag zu 1070: Bugfixing der Saldo-Limits
- NEW: 1078 Nachtrag zu 1073: Hinweistext bei Wiederholungsaufträgen auch bei Sammellastschriften anzeigen
- NEW: 1077 Nachtrag zu 1066: Shortcut "ALT+A" für "Neue Sammelüberweisung..." geändert in "ALT+W" - kollidierte mit "Aktualisieren" auf Umsatzliste
- NEW: 1076 Saldo-Prognose auch basierend auf vergangenen Umsätzen (per Default deaktiviert)
- NEW: 1075 Kontextmenü-Eintrag "Nach SEPA konvertieren..." im Adressbuch nur anzeigen, wenn Adressen ohne IBAN markiert sind
- NEW: 1074 Saldo-Limits als Unread-Counter auf der Startseite markieren
- NEW: 1073 Beim Zusammenfassen zu Sammelaufträgen die Einzelaufträge nicht löschen, wenn sie Wiederholungsvorlagen sind
- NEW: 1072 IBAN aus Konto-Kontext-Menü kopieren
- NEW: 1071 Konfigurierbarkeit von oberen und unteren Saldo-Limits bei Konten
- NEW: 1070 Auswertungen/Saldo im Verlauf: Anzeige einer Saldoprognose basierend auf den bereits bekannten noch fälligen Aufträgen
- NEW: 1069 Spalte "Kunden-/Mandatsreferenz" bei CSV-Import von Umsätzen hinzugefügt
- CHG: 1068 Bei Zeitraum "Letzte 7/30/90 Tage" und "Letzte ...Jahre" das Bis-Datum frei lassen, um auch Buchungen der nächsten Tage anzuzeigen
- NEW: 1067 Neue obantoo-Version mit aktualisierter BLZ-Datei gültig ab 04.03.2024
- NEW: 1066 Shortcut "ALT+S" für "Neue Sammelüberweisung..." geändert in "ALT+A" - kollidierte mit "Speichern"-Button
- NEW: 1065 In der Vorschlagsliste aus dem Adressbuch auch Teile der IBAN mit anzeigen (für gleichnamige Treffer im Adressbuch)
- NEW: 1064 Warnhinweis anzeigen, wenn beim Zusammenführen von Überweisungen bankseitige Terminaufträge enthalten waren
- NEW: 1063 Bessere Erkennung von Kontoinhaber beim Erstellen einer neuen Überweisung aus der Zwischenablage
- NEW: 1062 Shortcuts ALT+L, CTRL+ALT+L und SHIFT+ALT+L zum Gelesen/Ungelesen-Markieren von Umsätzen

### Hibiscus 2.10.16 (13.01.2024) { #hibiscus_21016_13012024 }

- NEW: 1060 Update auf HBCI4Java 3.1.74 (PushTAN Decoupled) - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.1.74>
- BUG: 1059 Beim PDF-Export nicht "null" ausgeben, wenn kein Gegenkontoname vorhanden ist
- NEW: 1058 Beim PDF-Export von Umsätzen die Notiz im Verwendungszweck mit ausgeben
- NEW: 1057 Counter für Ungelesen/Überfällig links in der Navigation auch bei Inaktivität stündlich aktualisieren (z.B. wenn eine Überweisung fällig wird und Hibiscus über den Tageswechsel durchlief)
- NEW: 1056 Update auf HBCI4Java 3.1.73 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.1.73>
- NEW: 1055 Neue obantoo-Version mit aktualisierter BLZ-Datei gültig ab 04.12.2023
- CHG: 1054 Das fehlgeschlagene Laden eines Datensatzes per ObjectNotFoundException sollte nicht dazu führen, dass das Backup übersprungen wird
- BUG: 1053 Wenn der Rechner in Standby versetzt wird, kann es vorkommen, dass die nächste automatische Synchronisierung nicht zum angezeigten Zeitpunkt stattfindet

### Hibiscus 2.10.15 (03.11.2023) { #hibiscus_21015_03112023 }

- NEW: 1052 Beim erstmaligen Markieren von Umsätzen als gelesen eine Auswahl anzeigen, ob dies beim Beenden automatisch geschehen soll
- CHG: 1051 Dialog für Erinnerungstermine etwas größer
- NEW: 1050 Einheitliche Schreibweise des Kontos auch in der Liste der elektronischen Kontoauszüge
- NEW: 1049 Update auf HBCI4Java 3.1.72 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.1.72>
- NEW: 1048 Update auf SWT-Chart 0.14
- BUG: 1047 Tooltip in Line-Charts wurde nicht zuverlässig angezeigt - siehe <https://homebanking-hilfe.de/forum/topic.php?t=25998>
- NEW: 1046 Neue Option "\[x\] Umsätze beim Beenden als Gelesen markieren" in den Anzeigeoptionen der Umsätze
- BUG: 1045 Option "Im Fehlerfall anhalten" in den Einstellungen der automatischen Synchronisierung wurde nicht gespeichert
- NEW: 1044 Update auf HBCI4Java 3.1.70 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.1.70>

### Hibiscus 2.10.14 (01.09.2023) { #hibiscus_21014_01092023 }

- BUG: 1043 Beim CSV-Export von Umsätzen wurde bei Umsätzen ohne Kategorie fälschlicherweise die Kategorie des vorherigen Umsatzes angezeigt
- NEW: 1042 Wildcards im Kartenleser-Namen erlaubt. Für den Fall, dass der SmartCard-Service abhängig von Lade-/Port-Reihenfolge variierende Bezeichnungen liefert
- BUG: 1041 Markierte Synchronisierungsaufgaben auch bereits beim Klick auf "Automatische Synchronisierung einrichten..." zwischenspeichern

### Hibiscus 2.10.13 (24.08.2023) { #hibiscus_21013_24082023 }

- NEW: 1040 Import von Sammelaufträgen im "Hibiscus-Format": Konto nur dann erfragen, wenn keines in der XML-Datei angegeben ist
- NEW: 1039 Ungelesen-Information der Umsätze auch in Datenbank speichern
- BUG: 1038 Tippfehler in SEPA-Purpose-Code "GOWT". Muss "GOVT" heissen. Siehe <https://homebanking-hilfe.de/forum/topic.php?p=167894#real167894>
- NEW: 1037 Bei "Umsätze nach Kategorie" ebenfalls "Name 2" der Gegenkonten anzeigen (wurde in Umsatzliste bereits so angezeigt, fehlte hier aber noch)
- NEW: 1036 Gelesen/Ungelesen-Information für jeden Umsatz einzeln speichern und änderbar machen
- NEW: 1035 Beim CSV-Export von Umsätzen auch den kompletten Pfad der Kategorien in einer neuen Spalte "Kategorie-Pfad" exportieren
- NEW: 1034 Adressbuch: In der Liste der Sammelauftragsbuchungen zu einer Adresse auch die Termine der korrespondierenden Sammelaufträge mit anzeigen
- NEW: 1033 Update auf HBCI4Java 3.1.69 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.1.69>
- NEW: 1032 Update auf HBCI4Java 3.1.68 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.1.68>
- NEW: 1031 Neue obantoo-Version mit aktualisierter BLZ-Datei gültig ab 05.06.2023 (Update vom 25.05.2023)
- CHG: 1030 Reihenfolge (Sortierung erst nach Name, dann nach Kontonummer) und Anzeige der Konten in der Kontoauswahl leicht geändert
- NEW: 1029 Neue obantoo-Version mit aktualisierter BLZ-Datei gültig ab 05.06.2023
- BUG: 1028 Automatische Synchronisierung: Synchronisationsaufgaben, die in der Liste der Synchronisationsaufgaben abgewählt sind, wurden bei der automatischen Ausführung dennoch ausgeführt
- NEW: 1027 Verwendungszweck im MT940-Export nach Bedarf mit SVWZ-Tag versehen - siehe <https://homebanking-hilfe.de/forum/topic.php?t=25786>

### Hibiscus 2.10.12 (18.04.2023) { #hibiscus_21012_18042023 }

- NEW: 1026 Intervall der automatischen Konten-Synchronisierung konfigurierbar

### Hibiscus 2.10.11 (17.04.2023) { #hibiscus_21011_17042023 }

- NEW: 1025 System-Tray auch in den Einstellungen der automatischen Synchronisierung aktivierbar
- NEW: 1024 Automatische zeitgesteuerte Konten-Synchronisierung
- NEW: 1023 Verwendungszweck-Vervollständigung nach Addressbuch-Auswahl: Auch nach Name in vorherigen Aufträgen suchen. Ermöglicht unterschiedliche Verwendungszweck-Vorschläge je nach ausgewählter Adresse (selbst bei identischer Ziel-IBAN)
- NEW: 1022 Update auf HBCI4Java 3.1.67 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.1.67>
- BUG: 1021 Umsatzliste: Nachtrag zu 1019 - Auswahl von "&lt;Nicht zugeordnet>" funktionierte nicht mehr
- NEW: 1020 Postgres-Treiber aktualisiert
- BUG: 1019 Umsatzliste: Bei Auswahl einer Umsatzkategorie konnten auch Umsätze angezeigt werden, die eigentlich per automatischer Zuordnung einer anderen Kategorie zugewiesen wurden, zusätzlich aber auch zur ausgewählten Kategorie passen
- NEW: 1018 Update auf HBCI4Java 3.1.66 - RAH-10 Support
- NEW: 1017 Neue obantoo-Version mit aktualisierter BLZ-Datei gültig ab 06.03.2023

### Hibiscus 2.10.10 (25.01.2023) { #hibiscus_21010_25012023 }

- NEW: 1016 Die von hibiscus.transferwise genutzten Libs (Apache HTTP-Client, Jackson und SLF4J-API) direkt in Hibiscus verschoben, damit sie von mehreren Plugins genutzt werden können
- CHG: 1015 Umsatzliste: Nachtrag zu 1009 - Verhalten ist in den Einstellungen der Umsatzliste oben rechts jetzt mit der Option "Suche bei Eingabe eines Suchbegriffs sofort starten" konfigurierbar
- BUG: 1014 Umsatzkategorie-Auswahl: Wenn auch Kinder von Treffern angezeigt werden, konnte es vorkommen, dass ein Element mehrfach angezeigt wird. - siehe <https://homebanking-hilfe.de/forum/topic.php?t=25537>
- CHG: 1013 Umsatzliste: Bei Änderung des Von-/Bis-Datums ebenfalls nicht mehr sofort aktualisieren sondern erst bei Klick auf "Aktualisieren"/Enter - siehe <https://homebanking-hilfe.de/forum/topic.php?t=25309>
- NEW: 1012 Beim Druck von Überweisungen deutlicher machen, ob es sich um bankseitig terminierte Aufträge handelt

### Hibiscus 2.10.9 (14.11.2022) { #hibiscus_2109_14112022 }

- NEW: 1011 Update auf HBCI4Java 3.1.64 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.1.64> - siehe <https://homebanking-hilfe.de/forum/topic.php?p=164595#real164595>
- NEW: 1010 Neue obantoo-Version mit aktualisierter BLZ-Datei gültig ab 05.12.2022
- CHH: 1009 Umsatzliste: Suche nicht mehr direkt bei Eingabe in "Suchbegriff" starten sondern bei Klick auf "Aktualisieren"/Enter - siehe <https://homebanking-hilfe.de/forum/topic.php?t=25309>
- NEW: 1008 Gespeichertes TAN-Verfahren und Medienbezeichnung neben dem Button "TAN-Verfahren zurücksetzen" anzeigen, falls etwas gespeichert wurde
- NEW: 1007 Beim PDF-Export von Umsätzen auch Name2, IBAN und Bank des Gegenkontos mit ausgeben
- NEW: 1006 Umsatzliste: Name der Kategorie in der Farbe der Kategorie anzeigen - siehe <https://homebanking-hilfe.de/forum/topic.php?p=164418#real164418>
- BUG: 1005 Nur die Kategorien färben, nicht die Umsätze selbst - siehe <https://homebanking-hilfe.de/forum/topic.php?t=17474>
- NEW: 1004 Checkbox "In Adressbuch übernehmen" merkt sich jetzt den vom User ausgewählten Zustand - siehe <https://homebanking-hilfe.de/forum/topic.php?t=25423>
- BUG: 1003 Umsätze nach Kategorie: Anzahl der Kategorien und Umsätze in Summenzeile war immer 0 - siehe <https://homebanking-hilfe.de/forum/topic.php?t=25413>
- BUG: 1002 Saldo im Verlauf: Summenlinie dicker anzeigen
- BUG: 1001 Beim XML-Datenbank-Dump die Konten vor den Umsatzkategorien exportieren, da Umsätze auf Konten referenzieren können - siehe <https://homebanking-hilfe.de/forum/topic.php?t=25409>

### Hibiscus 2.10.8 (12.09.2022) { #hibiscus_2108_12092022 }

- BUG: 1000 Update auf HBCI4Java 3.1.62 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.1.62> - siehe <https://homebanking-hilfe.de/forum/topic.php?t=25388>
- BUG: 0999 Mögliche NPE - kann den Fehler selbst aber nicht reproduzieren - siehe Mail von Paul vom 16.08.2022
- BUG: 0998 Beim Import von Sammelaufträgen per SEPA-PAIN XML wurde das Batchbooking-Flag nicht berücksichtigt - siehe <https://homebanking-hilfe.de/forum/topic.php?p=163721#real163721>
- NEW: 0997 Update auf HBCI4Java 3.1.61 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.1.61>
- NEW: 0996 Neue obantoo-Version mit aktualisierter BLZ-Datei gültig ab 05.09.2022
- CHG: 0995 Beim MT940-Export in das Tag ":20:" den Wert "STARTUMS" schreiben. Siehe <https://homebanking-hilfe.de/forum/topic.php?t=25333&page=1&fup=163636#real163636>

### Hibiscus 2.10.7 (21.06.2022) { #hibiscus_2107_21062022 }

- CHG: 0994 Option "Unterkategorien von Treffern anzeigen" aus Changeset #0976 unter die Tabelle verschoben - siehe <https://homebanking-hilfe.de/forum/topic.php?t=25248&page=1&fup=163107#real163107>
- NEW: 0993 Neuer Preset-Zeitraum "Letzte 90 Tage"
- NEW: 0992 Update auf HBCI4Java 3.1.60 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.1.60>
- NEW: 0991 Option, um in der Umsatzliste nur den Betrag farbig anzuzeigen sowie eine extra Box für die Starseite mit den Umsätzen (Datum-Slider funktioniert hier aber noch nicht richtig) - siehe <https://homebanking-hilfe.de/forum/topic.php?t=25228>
- BUG: 0990 Der Verwendungszweck darf beim MT940-Export nur 27 Zeichen lang sein. Die 65-Zeichen gelten für das ganze Tag 86
- NEW: 0989 Feld für die Kontonummer auf 16 Zeichen verlängert - siehe <https://github.com/willuhn/hibiscus/pull/133>
- NEW: 0988 Pauschale Längenprüfung deutscher IBANs auch bei deaktivierter Kontonummernprüfung wieder entfernt wegen <https://github.com/willuhn/hibiscus/pull/133> - es gibt auch IBANs mit weniger als 22 Zeichen. Ausserdem Adressbuch-Ausnahme auch bei IBAN hinzugefügt
- NEW: 0987 Upgrade von Guava von Version 25.1 auf Version 31.1 wegen Abhängigkeit zu Selenium. 31.1 erfordert jetzt auch 'failureaccess-1.0.1.jar' - sonst funktioniert hibiscus.transferwise nicht mehr
- CHG: 0987 Bibliothek fastqrcodegen auf qrcodegen umgestellt - siehe <https://github.com/nayuki/QR-Code-generator/pull/143>

### Hibiscus 2.10.6 (12.05.2022) { #hibiscus_2106_12052022 }

- BUG: 0986 Umsatzliste: Kategorie "&lt;Nicht zugeordnet>" wurde nicht korrekt als Vorauswahl wiederhergestellt, wenn man aus der Detailansicht zurückwechselte - siehe <https://homebanking-hilfe.de/forum/topic.php?t=25174&page=1&fup=162697#real162697>
- NEW: 0985 Neue obantoo-Version mit aktualisierter BLZ-Datei gültig ab 06.06.2022
- BUG: 0984 Hinweistext aus 0972 in Auftragslisten wieder zurückgebaut - dadurch wird der Textfilter nicht mehr angewendet - siehe <https://homebanking-hilfe.de/forum/topic.php?t=25170&page=1&fup=162657#real162657>

### Hibiscus 2.10.5 (03.05.2022) { #hibiscus_2105_03052022 }

- NEW: 0983 Update auf HBCI4Java 3.1.59 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.1.59>
- NEW: 0982 Anzeige des eigenen Kontos in "Umsätze nach Kategorien" - siehe <https://homebanking-hilfe.de/forum/topic.php?p=162518#real162518>
- CHG: 0981 Schönere Default-Farben für Soll- und Habenbuchungen, die auch auf Dark-Themes besser lesbar sind
- CHG: 0980 CSV-Import: Bezeichnungen im Dialog für die Zuordnung der Spalten des Gegenkontos zu denen in der Umsatzliste angeglichen - siehe <https://homebanking-hilfe.de/forum/topic.php?t=25139>
- NEW: 0979 Bei Lastschriften mit clientseitiger Wiederholung in den duplizierten Aufträgen als SEPA Zieltermin nicht morgen verwenden sondern das nächstmögliche Datum in der Zukunft basierend auf Zieldatum der Vorlage und Wiederholungsintervall
- NEW: 0978 Unterstützung für SEPA-Echtzeitüberweisungen (SEPA Instant Payments) - als Auftragsart bei der Erstellung einer Überweisung auswählbar
- NEW: 0977 Im Adressbuch auch die Einzelaufträge von/an diese Adresse anzeigen (um auch jene anzeigen zu können, die noch nicht ausgeführt wurden und daher noch nicht in den Umsätzen auftauchen)
- NEW: 0976 Neue Option "Unterkategorien von Treffern anzeigen" im Dialog "Auswahl der Kategorie" - siehe <https://homebanking-hilfe.de/forum/topic.php?p=162002#real162002>
- NEW: 0975 Feature INIT_FLIP_USER_INST per Default aktiv - siehe <https://github.com/hbci4j/hbci4java/pull/67>
- NEW: 0974 Update auf HBCI4Java 3.1.58 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.1.58>
- NEW: 0973 Neue obantoo-Version mit aktualisierter BLZ-Datei gültig ab 07.03.2022
- NEW: 0972 Hinweistext in Auftragslisten anzeigen, wenn durch Filterkriterien Aufträge ausgeblendet sind - siehe <https://homebanking-hilfe.de/forum/topic.php?p=161817#real161817>
- BUG: 0971 Parameter "usage.list.all" und "usage.display.all" zu "usage.display.all" zusammengefasst. Vorher konnte mit beiden Parametern in Detail-Ansicht und Liste zwischen gekürztem und komplettem Verwendungszweck umgeschaltet werden
- NEW: 0970 Flickercode bei Bedarf in QR-Code umwandeln. Code stammt von <https://github.com/oezgueremir/hibiscus/tree/feature/QRDataFromFlickerData>
- NEW: 0969 Update auf HBCI4Java 3.1.57 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.1.57>
- NEW: 0968 Update auf HBCI4Java 3.1.56 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.1.56>
- NEW: 0967 Wiederherstellen der Selektion in der Liste der Synchronisierungsaufgaben
- BUG: 0966 Kontonummer und BLZ im Adressbuch nur noch für DE-IBANs vervollständigen
- NEW: 0965 Play/Pause-Button für Flicker-Code sowie Option "\[x\] Automatisch starten"
- BUG: 0964 In der Auswertung "Einnahmen/Ausgaben" konnte es fälschlicherweise zur Anzeige von Differenzen kommen
- NEW: 0963 Umsatzliste: Valuta-Datum in Klammern hinter Buchungsdatum anzeigen, wenn es abweicht

### Hibiscus 2.10.4 (19.11.2021) { #hibiscus_2104_19112021 }

- NEW: 0962 CSV-Export von Umsätzen: Name2 mit exportieren, falls vorhanden
- NEW: 0961 Neue obantoo-Version mit aktualisierter BLZ-Datei gültig ab 06.12.2021
- NEW: 0960 Beim Klick auf "Umsätze abrufen..." in Umsatzliste die Kontoauswahl überspringen, wenn bereits ein Konto ausgewählt ist
- NEW: 0959 Duplizieren von Daueraufträgen per Kontextmenü
- NEW: 0958 Strengere Prüfung der IBAN im Zahlungsverkehr - bisher wurden hier unbekannte IBANs toleriert, wenn die Option zur CRC-Prüfung aktiv war
- NEW: 0957 Korrektur des Startdatums beim Umsatzabruf, falls es außerhalb einer von der Bank in den BPD festgelegten Zeitspanne liegt
- BUG: 0956 Korrektur des Startdatums beim Umsatzabruf, falls es in der Zukunft liegt, erst nachdem ggf. ein Offset hinzugezählt wurde
- NEW: 0955 Neue obantoo-Version mit aktualisierter BLZ-Datei gültig ab 06.09.2021
- BUG: 0954 BIC nicht mehr basierend auf IBAN vorbefüllen, wenn bereits eine eingetragen wurde
- BUG: 0953 Das Vergrößern des Flicker-Codes führte ab einer gewissen Größe zu Darstellungsfehlern
- BUG: 0952 Option "Nur aktive Konten" in "Saldo im Verlauf" wurde nicht gespeichert
- BUG: 0951 Bearbeiten eines Umsatzes: Beim Übernehmen einer Adresse wurde Kto/BLZ statt IBAN/BIC übernommen
- NEW: 0950 Neue obantoo-Version mit aktualisierter BLZ-Datei gültig ab 07.06.2021
- BUG: 0949 Ungültigen Resize-Wert im PhotoTAN-Dialog ignorieren - siehe <https://homebanking-hilfe.de/forum/topic.php?p=159450#real159450>
- BUG: 0948 Nachtrag zu 0941: Die UnsupportedOperationException kam zwar nicht mehr, dafür stimmte die Berechnung aber bei Sommer-/Winterzeitwechsel nicht mehr. Vor der Verwendung das SQL-Date in Util-Date umwandeln
- NEW: 0947 TAN-Dialog: Zeilenumbruch bei Auftrag und Konto

### Hibiscus 2.10.3 (20.04.2021) { #hibiscus_2103_20042021 }

- NEW: 0946 Verlustfreies Vergrößern/Verkleinern der PhotoTAN und Zusammenführen von PhotoTAN und QRTAN in einem gemeinsamen Dialog
- NEW: 0945 Anzeige der Text-Informationen in TAN-Dialogen erneut überarbeitet
- NEW: 0944 In Bezug auf 0919 - Auswahl nicht vorgeben sondern letzte Auswahl speichern
- BUG: 0943 NullPointerException durch Logausgabe in Einnahmen/Ausgaben
- CHG: 0942 Beim Ausdruck einer Sammellastschrift die Spalten "Gegenkonto" und "Zweck" ungefähr gleich gross
- BUG: 0941 Bei einem User kam es zu einem Fehler bei Berechnung des Zeitraums in Einnahme/Ausgabe ("UnsupportedOperationException at java.sql/java.sql.Date.toInstant" obwohl da gar kein java.sql.Date verwendet wird)
- CHG: 0940 Anzeige des PhotoTAN-Dialogs nochmal überarbeitet

### Hibiscus 2.10.2 (07.04.2021) { #hibiscus_2102_07042021 }

- BUG: 0939 Bei ungültigen Größen-Angaben im PhotoTAN-Dialog das Resizen abbrechen
- BUG: 0938 Beim Löschen eines Kontos die fest zugeordneten Kategorien lösen

### Hibiscus 2.10.1 (02.04.2021) { #hibiscus_2101_02042021 }

- NEW: 0937 Update auf HBCI4Java 3.1.55 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.1.55>
- BUG: 0936 Obere und untere Limits für das Vergrößern/Verkleinern der PhotoTAN-Grafik
- NEW: 0935 Beim PhotoTAN-Dialog auch die Fenstergröße mit speichern
- NEW: 0934 Update auf HBCI4Java 3.1.54 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.1.54>
- BUG: 0933 Wenn man aus der Detailansicht eines Kontos in der Umsatzliste unten "Alle als gelesen markieren" auswählt, kam es zu einer "Widget is disposed "Exception
- BUG: 0932 Bei Umsatzsuche per ID Zeitraum und Konto nicht ignorieren
- BUG: 0931 Die Summen bei "Umsätze nach Kategorie" waren nicht korrekt und wurden nicht sofort aktualisiert
- BUG: 0930 IndexOutOfBoundsException in Einnahmen/Ausgaben
- NEW: 0929 Mindesthöhe von 300px bei TAN-Dialog definiert. Bei aktiviertem Netbook-Mode ist der sonst zu schmal bei manuellem ChipTAN.
- NEW: 0928 IBAN-Rechner: Berechnung der IBAN automatisch starten, sobald Kontonummer und BLZ eingegeben wurden.
- NEW: 0927 Neue obantoo-Version mit aktualisierter BLZ-Datei gültig ab 08.03.2021
- NEW: 0926 <https://github.com/willuhn/hibiscus/pull/70> AccountBalanceProvider in Einnahmen/Ausgaben
- NEW: 0925 Beim detaillierten HTML-Export von SEPA-Ueberweisungen Name, IBAN und BIC des Auftraggebers in dedizierten Feldern
- NEW: 0924 Beim CSV-Export von Umsätzen beim eigenen Konto IBAN/BIC statt Kontonummer/BLZ anzeigen
- NEW: 0923 Update auf HBCI4Java 3.1.51 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.1.51> - Degussa sendet in DialogInitRes unaufgefordert HITAB - siehe <https://homebanking-hilfe.de/forum/topic.php?t=24405>
- BUG: 0922 In der Detailansicht eines Kontos wurden im Saldo-Verlauf u.U. alle Konten angezeigt statt nur das aktuelle
- NEW: 0921 Markierte Umsatzbuchungen nach Änderungen der Suchkriterien wiederherstellen
- NEW: 0920 BIC bei Zahlungen nicht mehr automatisch beim Speichern vervollständigen (nur noch nach Auswahl einer IBAN) - damit ist dann auch IBAN only möglich
- NEW: 0919 Option "Auswahl speichern" in den Dialogen für TAN-Verfahren und TAN-Medium jetzt per Default aktiv
- NEW: 0918 Empfänger-Name 2 auch in Umsatzkategorien suchen

### Hibiscus 2.10.0 (27.11.2020) { #hibiscus_2100_27112020 }

- NEW: 0917 Empfänger-Name 2 bei Umsätzen anzeigen
- NEW: 0916 Bei PDF-Auswertung und Anzeige der Summe ganz am Ende noch eine Gesamtsumme über alle Konten/Kategorien anzeigen. Ausserdem Option zur Saldo-Anzeige invertiert (nicht mehr "Saldo ausblenden" sondern "Saldo anzeigen")
- NEW: 0915 Auswertungen→Einnahmen/Ausgaben→Grafische Auswertung - Beschriftung der Balken in Schwarz, damit sie vor weissem Hintergrund lesbar sind, wenn die Balken zu schmal fuer die Zahlen sind
- NEW: 0914 Neue obantoo-Version mit aktualisierter BLZ-Datei gültig ab 07.12.2020
- NEW: 0913 Bei Kategorie-Zuordnung auch in Kundenreferenz suchen
- BUG: 0912 Update auf HBCI4Java 3.1.49 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.1.49> - neues Feature-Flag PINTAN_SEGCODE_STRICT - siehe <https://homebanking-hilfe.de/forum/topic.php?p=157546#real157546>
- BUG: 0911 Update auf HBCI4Java 3.1.47 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.1.47> - neues Feature-Flag PINTAN_INITANON_SKIPNOTLASTTAN - siehe <https://homebanking-hilfe.de/forum/topic.php?p=157481#real157481>
- NEW: 0910 Neue Möglichkeit, Umsatz-Kategorien auf einzelne Konten oder Konto-Gruppen zu limitieren
- NEW: 0909 Neue Option "In Auswertungen ignorieren" in Umsatz-Kategorie
- NEW: 0908 Neue Option "Nur aktive Konten" jetzt auch bei "Saldo im Verlauf"
- BUG: 0907 Update auf HBCI4Java 3.1.46 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.1.46>
- BUG: 0906 Update auf HBCI4Java 3.1.45 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.1.45>
- BUG: 0905 Update auf HBCI4Java 3.1.44 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.1.44>
- NEW: 0904 Neue obantoo-Version mit aktualisierter BLZ-Datei gültig ab 03.09.2020
- NEW: 0903 Neue Option "Alle als gelesen markieren" im Kontextmenü der Umsatzliste
- BUG: 0902 Update auf HBCI4Java 3.1.43 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.1.43> - HKTAN: Das 7. DE "Weitere TAN folgt" darf nur bei Prozess-Variante 1 und 2 belegt werden
- NEW: 0901 Rewrappen der Zeilenumbrüche beim CSV-Import von Umsätzen entfernt, da die erste Zeile inzwischen 255 Zeichen fassen kann
- NEW: 0900 Konfigurierbare Auswahl der Zeitrum-Presets - siehe <https://github.com/willuhn/hibiscus/pull/64>
- NEW: 0899 Umsätze nach ID suchbar - siehe <https://homebanking-hilfe.de/forum/topic.php?t=24095>
- NEW: 0898 Versionsinformationen auch beim Testen des Bankzugangs mit loggen - siehe <https://homebanking-hilfe.de/forum/topic.php?p=156239#real156239>

### Hibiscus 2.8.24 (08.07.2020) { #hibiscus_2824_08072020 }

- NEW: 0897 Update auf HBCI4Java 3.1.42 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.1.42> - ApoBank-spezifisch - Batchbooking-Flag bei Einzelaufträgen immer mitsenden - <https://homebanking-hilfe.de/forum/topic.php?p=155881#real155881>
- NEW: 0896 Update auf HBCI4Java 3.1.41 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.1.41> - weitere ApoBank-spezifische Fixes - <https://homebanking-hilfe.de/forum/topic.php?p=155733#real155733>
- NEW: 0895 Update auf HBCI4Java 3.1.40 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.1.40> - ApoBank-spezifische Fixes - siehe <https://homebanking-hilfe.de/forum/topic.php?t=24018>
- BUG: 0894 Beim Testen und Synchronisieren des PIN/TAN-Bankzugangs wurden PINs trotz deaktivierter Option gecached (war eine Feature-Kollision mit Nr. 0601 BUGZILLA 1809)
- NEW: 0893 Update auf HBCI4Java 3.1.39 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.1.39>
- BUG: 0892 "Saldo und Umsätze abrufen" aus Kontextmenü des Kontos bzw. Detailansicht des Kontos funktionierte nicht mehr - siehe <https://homebanking-hilfe.de/forum/topic.php?t=23981>
- NEW: 0891 Neue obantoo-Version mit aktualisierter BLZ-Datei gültig ab 08.06.2020
- NEW: 0890 Wenn in einem Auftrag ein Empfänger aus dem Adressbuch gewählt und dieser danach geändert wurde, kann diese Änderung beim Speichern im Adressbuch aktualisiert werden - siehe <https://homebanking-hilfe.de/forum/topic.php?t=24006>
- NEW: 0889 Neue Kontextmenü-Einträge "Aktivieren/Deaktivieren" in Liste der Synchronisierungsaufgaben - siehe <https://homebanking-hilfe.de/forum/topic.php?t=23981>
- NEW: 0888 Neuer Button "Umsätze abrufen..." in der Umsatzliste - siehe <https://homebanking-hilfe.de/forum/topic.php?t=24007>
- NEW: 0887 $-Zeichen in Pfad beim Speichern elektronischer Kontoauszüge tolerieren, auch wenn es Teil des Jameica-Benutzerordners ist
- NEW: 0886 Schriftgröße beim Druck von Umsätzen etwas vergrößert und die Spalten Gegenkonto und Verwendungszweck aus Platzgründen zu einer zusammengefasst
- NEW: 0885 Eingabe des PC/SC-Kartenleser-Namens jetzt in der Kartenleser-Konfiguration ebenfalls per kombinierter Auswahlbox (wie bei ChipTAN USB)
- NEW: 0884 Neue obantoo-Version mit aktualisierter BLZ-Datei gültig ab 09.03.2020
- NEW: 0883 Pull-Request 61 - <https://github.com/willuhn/hibiscus/pull/61> - Performance-Überarbeitung Einnahmen/Ausgaben
- NEW: 0882 Pull-Request 63 - <https://github.com/willuhn/hibiscus/pull/63> - Auswahl des Zeitraumes in Saldo-Verlauf jetzt einheitlich allen anderen Auswertungen (Von/Bis/Zeitraum)
- BUG: 0881 Pull-Request 62 - <https://github.com/willuhn/hibiscus/pull/62> - in der grafischen Darstellung der Sparquote fehlte der letzte Zeitraum

### Hibiscus 2.8.23 (14.01.2020) { #hibiscus_2823_14012020 }

- NEW: 0880 Einnahmen/Ausgaben - Beträge immer rechtsbündig ausrichten
- NEW: 0879 Performance Einnahmen/Ausgaben - die Daten wurden hier immer doppelt geladen
- NEW: 0878 Neue experimentelle Funktion "SYNC_SEPAINFO" - siehe <https://homebanking-hilfe.de/forum/topic.php?t=23688&page=6>
- NEW: 0877 Update auf HBCI4Java 3.1.37 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.1.37>
- NEW: 0876 Update auf HBCI4Java 3.1.36 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.1.36>
- NEW: 0875 Update auf HBCI4Java 3.1.35 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.1.35>
- NEW: 0874 Update auf HBCI4Java 3.1.34 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.1.34>
- CHG: 0873 SQL-Optimierung: Beim Laden der Sammelaufträge die Konten cachen
- CHG: 0872 SQL-Optimierung: Laden der Werte "Anzahl Buchungen" und "Summe" in Liste der Sammelaufträge optimiert
- CHG: 0871 Schwarze Werte-Beschriftung im Bar-Chart - liest sich besser als weisse Schrift, wenn sie über den Balken hinaus reicht
- BUG: 0870 NullPointerException, wenn bei Einnahmen/Ausgaben kein Zeitraum ausgewählt ist
- CHG: 0869 Im Adressbuch bei den eigenen Konten nur noch die aktiven anzeigen, nicht die deaktivierten (siehe <https://github.com/willuhn/hibiscus/pull/57>)
- NEW: 0868 SQL-Optimierung: Erste experimentelle Version eines Caches in den generischen DB-Properties (u.a. für BPD und Meta-Daten). Sollte das Laden der Meta-Daten deutlich beschleunigen
- NEW: 0867 Weiterer experimenteller RAH10-Code - Update auf HBCI4Java 3.1.33 - <https://github.com/hbci4j/hbci4java/commit/b330b56e90bf9d6fa87f733e28dc9d049f441cfb>

### Hibiscus 2.8.22 (19.12.2019) { #hibiscus_2822_19122019 }

- BUG: 0866 Das Konto-Icon fehlte in den HighDPI-Versionen
- NEW: 0865 Erster experimenteller Support für SEPA-Sammelterminüberweisungen - Update auf HBCI4Java 3.1.32 - <https://github.com/hbci4j/hbci4java/commit/a6483d19707245e2b23a502eeb49c48f192eba3d>
- NEW: 0864 Erster experimenteller RAH10-Code - Update auf HBCI4Java 3.1.31 - <https://github.com/hbci4j/hbci4java/commit/a30f3deee65a08f4f0330f7c56fa6331d392b64c>
- NEW: 0863 Update auf HBCI4Java 3.1.29 - <https://github.com/hbci4j/hbci4java/commit/dab6f88270c0c80c0f69baa8c4a7f19f71da440d>
- NEW: 0862 Update auf HBCI4Java 3.1.28 - <https://github.com/hbci4j/hbci4java/commit/488a31be51b1b52d7cc6c43087ebe4f555d42f8d>
- NEW: 0861 Update auf HBCI4Java 3.1.27 - <https://github.com/hbci4j/hbci4java/commit/d4da36c376eb4adadd9a3415cc02d4586e2c4e0d>
- NEW: 0860 Update auf HBCI4Java 3.1.26 - <https://github.com/hbci4j/hbci4java/issues/34>
- NEW: 0859 Auswahl des Zeitraumes in "Sparquote" jetzt auch als Von/Bis statt per Schieberegler
- BUG: 0858 Wird ein Auftrag im TAN-Dialog abgebrochen, dann wird er bei erneuter erfolgreicher Ausführung nicht als ausgeführt markiert
- NEW: 0857 Neue grafische Auswertung in "Einnahmen/Ausgaben" - siehe <https://github.com/willuhn/hibiscus/pull/53>

### Hibiscus 2.8.21 (02.11.2019) { #hibiscus_2821_02112019 }

- NEW: 0856 Update auf HBCI4Java 3.1.24 - Nochmal Postbank - <https://homebanking-hilfe.de/forum/topic.php?p=151712#real151712>

### Hibiscus 2.8.20 (02.11.2019) { #hibiscus_2820_02112019 }

- NEW: 0855 Update auf HBCI4Java 3.1.23 - Fehler beim Anlegen eines neuen Bankzugangs, wenn die Bank kein Einschritt-TAN-Verfahren erlaubt - <https://homebanking-hilfe.de/forum/topic.php?p=151712#real151712>
- BUG: 0854 Workaround für überlange Verwendungszweck-Zeilen (mehr als 1000 Zeichen) beim Import von CAMT-Umsätzen
- NEW: 0853 Experimentelle Features auch dann in den Einstellungen anzeigen, wenn sie deaktiviert sind

### Hibiscus 2.8.19 (01.11.2019) { #hibiscus_2819_01112019 }

- NEW: 0852 Neue obantoo-Version mit aktualisierter BLZ-Datei gültig ab 09.12.2019
- NEW: 0851 Update auf HBCI4Java 3.1.22 - Fehler mit gesperrten RDH2-Schlüsseln aus Fremdprogrammen - <https://homebanking-hilfe.de/forum/topic.php?p=151578#real151578>
- NEW: 0850 PR von ds10: Neue Option "Auch nur teilweise im Zeitraum liegende Kontoauszüge anzeigen" bei den elektronischen Kontoauszügen
- NEW: 0849 Experimentelle Funktionen nicht mehr an Nightly-Build gekoppelt
- NEW: 0848 Update auf HBCI4Java 3.1.21 - SPEA-Infos nur noch abrufen, wenn von Bank explizit unterstützt
- NEW: 0847 Funktion "Synchronisieren" im Bankzugang
- NEW: 0846 Update auf HBCI4Java 3.1.20 - Funktion zum Neu-Synchronisieren eines Bankzugangs
- NEW: 0845 Update auf HBCI4Java 3.1.19 - Abruf der TAN-Medienbezeichnungen jetzt mit Fallback (erst ohne SCA, dann mit)
- BUG: 0844 Bei der Postbank konnte es passieren, dass ein Auftrag fälschlicherweise als ausgeführt markiert wird, wenn die Übertragung im TAN-Dialog abgebrochen wurde
- NEW: 0843 Update auf HBCI4Java 3.1.18 - Wenn die Bank Code 3040 meldet, konnte es zu einer versehentlichen doppelten Ausführung von GVs kommen - <https://homebanking-hilfe.de/forum/topic.php?t=23384>
- NEW: 0842 Neuer Reiter "Experimentelle Funktionen" in den Einstellungen beim Nightly-Build
- NEW: 0841 Update auf HBCI4Java 3.1.17 - Weitere Optimierung beim Abruf der TAN-Medienbezeichnungen und SEPA-Infos
- NEW: 0840 Update auf HBCI4Java 3.1.16 - Fehler 25 bei ChipTAN optisch behoben
- NEW: 0839 Update auf HBCI4Java 3.1.15 - Abruf der TAN-Medienbezeichnungen gefixt, neue URL der ING
- NEW: 0838 Update auf HBCI4Java 3.1.14 - Neueinreichung von INI-Briefen korrigiert, IBAN und BIC aus UPD nur noch übernehmen, wenn etwas empfangen wurde

### Hibiscus 2.8.18 (17.09.2019) { #hibiscus_2818_17092019 }

- NEW: 0837 Update auf HBCI4Java 3.1.13
- CHG: 0836 Neue HBCI4Java-Version <https://github.com/hbci4j/hbci4java/commit/9813da9a9898eadc65f07fa8724c3079502863cc>
- BUG: 0835 Klickt man bei einem neu angelegten ChipTAN-USB-tauglichen Bankzugang direkt nach dem Anlegen nochmal auf Speichern, wurde ein Fehler angezeigt, weil die Checkbox "Kartenleser via USB..." noch fehlt
- NEW: 0834 Update auf HBCI4Java 3.1.12
- NEW: 0833 Update auf HBCI4Java 3.1.12-SNAPSHOT

### Hibiscus 2.8.17 (16.09.2019) { #hibiscus_2817_16092019 }

- NEW: 0832 Update auf HBCI4Java 3.1.11 (relevant für Comdirect)
- NEW: 0831 Update auf HBCI4Java 3.1.10
- NEW: 0830 Neue Option "Bei Erhalt der TAN automatisch fortsetzen" bei ChipTAN USB

### Hibiscus 2.8.16 (12.09.2019) { #hibiscus_2816_12092019 }

- NEW: 0829 Update auf HBCI4Java 3.1.9
- NEW: 0828 Update auf HBCI4Java 3.1.8
- NEW: 0827 Update auf HBCI4Java 3.1.7
- NEW: 0826 Update auf HBCI4Java 3.1.6

### Hibiscus 2.8.15 (09.09.2019) { #hibiscus_2815_09092019 }

- NEW: 0826 Ergänzende Hilfetexte für die feste Zuordnung von Konten zu einem Bank-Zugang
- NEW: 0825 Update auf HBCI4Java 3.1.5 (Bugfix für Postbank)

### Hibiscus 2.8.14 (06.09.2019) { #hibiscus_2814_06092019 }

- NEW: 0824 Update auf [HBCI4Java 3.1.4](https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.1.4)
- NEW: 0823 Neue HBCI4Java-Version [HBCI4Java-Version](https://github.com/hbci4j/hbci4java/commit/d0c10a2ca4f64e2e010b4dcd7c254f4ae7cce91d) - tolerieren, wenn Eingabestream nicht vorhanden ist
- BUG: 0822 Update auf [HBCI4Java 3.1.3](https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.1.3) - NPE beim Umsatzabruf im CAMT-Format, wenn BIC in Gegenkonto fehlt
- NEW: 0821 Update auf [HBCI4Java 3.1.2](https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.1.2) - SCA-Code 3076 auch in HIRMG suchen
- NEW: 0820 Hinweis-Text anzeigen, wenn nicht die erwartete HBCI4Java-Version geladen wurde - potentieller Installationsfehler
- NEW: 0819 Buttons zum Vergrößern und Verkleinern der Grafik bei Matrix-TAN
- CHG: 0818 Überlange Namen von Banken stärker kürzen
- NEW: 0817 Update auf [HBCI4Java 3.1.1](https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.1.1) - beim Aktualisieren eines Dauerauftrages war die Reihenfolge der HBCI-Nachrichten nicht korrekt
- NEW: 0816 Update auf [HBCI4Java 3.1.0](https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.1.0)
- NEW: 0815 Neue HBCI4Java-Version [HBCI4Java-Version](https://github.com/hbci4j/hbci4java/commit/8b4419305d56ef38ca459d1b0a1d07aa3aa36767) - Fehler beim Finalisieren der ChipTAN-USB Transaktion tolerieren
- NEW: 0814 Neue HBCI4Java-Version [HBCI4Java-Version](https://github.com/hbci4j/hbci4java/commit/443919107d3f172491e4ace2bd00410ae7b6caf0) - Sicherstellen, dass HBCI+ noch funktioniert - wenn auch ohne SCA
- NEW: 0813 Neue HBCI4Java-Version [HBCI4Java-Version](https://github.com/hbci4j/hbci4java/commit/e8f79e75ecadf7cafde769b85e5579c75f1d945e) - Abruf TAN-Medien und SEPA-Infos nur noch, wenn nötig
- NEW: 0812 Fortschrittsbalken bei der Konten-Synchronisierung jetzt kontinuierlicher und mit übersichtlicherem Logging
- NEW: 0811 Neue HBCI4Java-Version [HBCI4Java-Version](https://github.com/hbci4j/hbci4java/commit/dbcebea52e1fedf6a680203ea33cb917c232ab86) - weniger Logging, dafür aber verständlicher
- NEW: 0810 Neue HBCI4Java-Version [HBCI4Java-Version](https://github.com/hbci4j/hbci4java/commit/f1b3ff7a7443742e3bd21d91a1ba01b20309c23b) - HKTAN jetzt auch in der anonymen Dialog-Initialisierung mitsenden, wenn noch keine Infos zum TAN-Verfahren bekannt sind
- NEW: 0809 Neue HBCI4Java-Version [HBCI4Java-Version](https://github.com/hbci4j/hbci4java/commit/782a012ed602c43560125671e261249a4e188bde) - erste funktional komplette Version mit SCA-Support
- NEW: 0808 Eigene Datumsformate in Velocity-Templates verwendbar
- NEW: 0807 Neue obantoo-Version mit aktualisierter BLZ-Datei gültig ab 09.09.2019
- NEW: 0806 Neue HBCI4Java-Version [HBCI4Java-Version](https://github.com/hbci4j/hbci4java/commit/84444459efab1dc9ce08c839a8884d749f40069c) - HKTAN mit SCA-Ausnahme via 3076 sollte jetzt auch bei GVs gehen
- NEW: 0805 Neue HBCI4Java-Version [HBCI4Java-Version](https://github.com/hbci4j/hbci4java/commit/d8b723f163db10983d718b2057cee8ee9b36e401) - besseres Handling bei fehlendem tanmedia
- NEW: 0804 Neue HBCI4Java-Version [HBCI4Java-Version](https://github.com/hbci4j/hbci4java/commit/500f0753218a136bec10ddee9ba47c2e52473a3d) mit erstem SCA-Support für PSD2
- CHG: 0803 Deutlicheren Hinweis anzeigen, wenn man versucht, eine SEPA-Lastschrift als Überweisung zu importieren (und umgekehrt)
- BUG: 0802 Wenn man in der Umsatzliste eine Kontogruppe ausgewählt hat und diese Auswahl bestehen blieb, führte das beim nächsten Hibiscus-Start zu einem internen Fehler, der anschließend das automatisch Backup beim Shutdown verhinderte
- NEW: 0801 Nummer der Umsatzbuchung beim Druck mit ausgeben
- BUG: 0800 Erneutes Fix bei der Auswertung des Job-Status - Auftrag konnte u.U. fälschlicherweise als ausgeführt markiert werden, obwohl die Bank einen Fehler gesendet hat
- BUG: 0799 Bei der Anzeige der Umsätze nach Kategorien kann es zu einem Fehler wegen der Sortierung kommen
- NEW: 0798 Spaltenbreite im Kategorie-Auswahl-Dialog speichern, die Spalte mit der Bezeichnung kann zu kurz werden, wenn man einen Suchbegriff eingibt
- BUG: 0797 Wenn eine Auftragsart nicht unterstützt wird, wurde beim Versuch diese abzusenden in der Logdatei eine NPE geloggt. Das leitete bei der Fehlersuche in die Irre - siehe <https://homebanking-hilfe.de/forum/topic.php?p=145321#real145321>

### Hibiscus 2.8.13 (24.06.2019) { #hibiscus_2813_24062019 }

- NEW: 0796 Neue [HBCI4Java-Version](https://github.com/hbci4j/hbci4java/commit/4282abcadf1ae3813511f7e4d19359a829e71bec) - fehlendes Tag ":25:" in MT940 tolerieren
- NEW: 0795 Neue [HBCI4Java-Version](https://github.com/hbci4j/hbci4java/commit/d075bbc6878aac28bcaf4c2dd6383ae33bd15749) mit Fallback-Länderkennung DE, wenn in UPD nicht/falsch übertragen
- NEW: 0794 Neue obantoo-Version mit aktualisierter BLZ-Datei gültig ab 03.06.2019
- CHG: 0793 Auswahldialog für das Schlüsselformat beim Import einer Schlüsseldatei etwas höher gestaltet - Inhalt sonst kaum erkennbar
- NEW: 0792 Import von SEPA-Überweisungen: Wenn die PAIN-Datei ein Datum hat, dann Auftrag automatisch als Terminüberweisung markieren (da wir das Datum ja auch nur dann exportieren, wenn es wirklich eine Terminüberweisung ist)
- NEW: 0791 SEPA-Lastschrift: Whitespaces in Gläubiger-Identifikation automatisch entfernen - kann z.Bsp. passieren, wenn man sie via Zwischenablage eingefügt hat
- NEW: 0790 Im Kategorieauswahldialog die Namen der übergeordneten Kategorien mit anzeigen, wenn nach Eingabe eines Suchbegriffs nicht mehr ersichtlich ist, zu welcher übergeordneten Kategorie der Eintrag gehört - siehe <https://homebanking-hilfe.de/forum/topic.php?t=22753>
- CHG: 0780 Eingabefelder für Benutzer- und Kundenkennung auf 30 Zeichen verlängert - siehe <https://homebanking-hilfe.de/forum/topic.php?p=144122#real144122>
- DEL: 0779 Haspa-Sonderbehandlung für die neue URL ab 20.04. wieder entfernt - die neue URL ist inzwischen in blz.properties enthalten
- BUG: 0778 XML-Export von Adressen war nicht mehr möglich
- NEW: 0777 Neue [HBCI4Java-Version](https://github.com/hbci4j/hbci4java/commit/0072d401187a69a451eae1cbe928da3e2be6109f) mit neuer BLZ-Datei per 20.04.2019
- NEW: 0776 Beim Erhalt eines neuen INI-Briefs den Bestätigungsdialog dedizierten Schließen-Button anzeigen um mehrfaches Drucken zu erlauben
- BUG: 0775 Neue [HBCI4Java-Version](https://github.com/hbci4j/hbci4java/commit/77d70ab120bbbdc06432f0798e1c665417b1cf31) - NPE beim Anlegen einer neuen Schlüsseldatei
- NEW: 0774 Import von mehreren CAMT-Dateien in einer ZIP-Datei
- BUG: 0773 Auswahl einer Kontogruppe in "Einnahmen/Ausgaben" führte zur Anzeige der Konten, die nicht in der Gruppe sind
- BUG: 0772 Elektr. Kontoauszug: "$"-Zeichen im Parameter "Kontoauszüge speichern in" erlauben - es kann tatsächlich Pfade mit diesem Zeichen geben
- NEW: 0771 Tolerieren, wenn die Bank nur Warnings - auch mehrere - gesendet hat
- NEW: 0770 Nach der Synchronisierung nur jene Warnungen in der Zusammenfassung anzeigen, die sich nicht darauf beziehen, dass lediglich bei der Bank keine neuen Daten vorlagen
- NEW: 0769 Neuer Zeitfilter "Monat: Letzte 12"
- CHG: 0768 Bei der Auswertung der Bankantwort jetzt generell tolerieren, wenn die Bank keinen Erfolgscode meldet sondern nur eine Warnung (siehe auch 0739 und 0757)

### Hibiscus 2.8.12 (05.04.2019) { #hibiscus_2812_05042019 }

- BUG: 0767 Neue [HBCI4Java-Version](https://github.com/hbci4j/hbci4java/commit/31dcfdb0ad2313efd6f3e1596cba14314e59b232) - Fehler bei Erkennung des AES-Passport-Formats unter Java 8

### Hibiscus 2.8.11 (04.04.2019) { #hibiscus_2811_04042019 }

- NEW: 0766 Neue [HBCI4Java-Version](https://github.com/hbci4j/hbci4java/commit/d0151ef400d59689fc836ccbe6664b45c918aebf)
- NEW: 0765 Fenstergröße des Kategorie-Auswahl-Dialogs speichern - siehe <https://homebanking-hilfe.de/forum/topic.php?p=143616#real143616>
- NEW: 0764 Fehlermeldungen bei HBCI-Synchronisierung am Ende noch etwas deutlicher hervorheben
- CHG: 0763 Default-Limit für PINs auf 50 Zeichen erhöht
- NEW: 0762 Fenstergröße des Adressauswahl-Dialogs speichern - siehe <https://homebanking-hilfe.de/forum/topic.php?p=143572#real143572>
- NEW: 0761 Einnahmen/Ausgaben: Deaktivierte Konten ausblendbar - siehe <https://homebanking-hilfe.de/forum/topic.php?t=22649>
- NEW: 0760 HASPA: Bei Anlage eines neuen Bankzugangs automatisch die neue URL vorschlagen, wenn das Systemdatum der Umstellungstag 20.04.2019 ist
- BUG: 0759 Nachtrag zu BUGZILLA 1860 - Bei langen Banknachricht wurde der Scrollbalken u.U. nicht angezeigt, weil die Höhe des Textes vom Control scheinbar falsch berechnet wurde
- NEW: 0758 Neue obantoo-Version mit aktualisierter BLZ-Datei gültig ab 04.03.2019
- BUG: 0757 Code 3290 ebenfalls tolerieren (keine Dauerauftraege beim Abruf)
- BUG: 0756 Wertebereich für PmtInfId noch etwas eingeschränkt (RestrictedIdentificationSEPA1)
- BUG: 0755 Neues Feld mit der Mandatsreferenz wurde in der globalen Suche noch nicht berücksichtigt
- NEW: 0754 Neues CSV-Exportformat für "Einnahmen/Ausgaben"
- BUG: 0753 In Export "PDF-Format: Summen aller Kategorien mit Einnahmen und Ausgaben" war die Summenzeile nicht korrekt
- NEW: 0752 Feature #170 - Beim MT940-Export "pro Buchung eine logische Datei" ebenfalls immer chronologisch sortieren
- NEW: 0751 Feature #169 - Beim MT940-Export von CAMT-Umsätzen die Tags EREF, KREF und MREF mit berücksichtigen
- BUG: 0750 Bug #168 - Beim MT940-Export von CAMT-Umsätzen muss der Verwendungszweck pro 65 Zeichen umgebrochen werden. Mehr ist in MT940 nicht erlaubt, CAMT hat jedoch 140 Zeichen
- NEW: 0749 Feature #162 - neues dediziertes Feld für die Mandatsreferenz in Umsatzbuchungen
- BUG: 0748 Neue [HBCI4Java-Version](https://github.com/hbci4j/hbci4java/commit/4e8226142e319a3b6aabda7ef2a6bfdcf85c2b10) - Verbindung zum Kartenleser nur im Fehlerfall schliessen
- NEW: 0747 Sicherheitsabfrage beim Löschen eines Kontos stark erweitert. Zeigt jetzt auch die Anzahl der ebenfalls zu löschenden zugeordneten Daten an sowie eine extra Checkbox
- BUG: 0746 Neue [HBCI4Java-Version](https://github.com/hbci4j/hbci4java/commit/81a27b51809c6d7c0baa2ccd3e176cbf81d6a66c) - automatisches Korrigieren von Passport-Dateinamen bei Chipkarten
- BUG: 0745 Neue [HBCI4Java-Version](https://github.com/hbci4j/hbci4java/commit/cac9ce383829e6d2a4a4c9349075b6be6a22dd76) - smsTAN in HHD-Version 1.3 wurde falsch als QR-TAN erkannt.
- NEW: 0744 Neue [HBCI4Java-Version](https://github.com/hbci4j/hbci4java/commit/5b28ebb5e1497c49547f28feeeadc8124bdb2d4e) - mit neuem PassportStorage

### Hibiscus 2.8.10 (30.01.2019) { #hibiscus_2810_30012019 }

- BUG: 0743 Nachtrag zu 0739 - einschränkenden Text "liegen keine" bzw. "keine Umsätze" entfernt, da noch weitere Textkombinationen existieren

### Hibiscus 2.8.9 (29.01.2019) { #hibiscus_289_29012019 }

- NEW: 0742 "Umsätze nach Kategorien" - Export: Bei Format "PDF-Format: Summen aller Kategorien mit Einnahmen und Ausgaben" neue Option zur Anzeige einer Gesamtsumme über alle Kategorien
- NEW: 0741 Support für End-to-End ID bei Import und Export im CSV-Format
- BUG: 0740 Elektr. Kontoauszüge, die sich genau am Anfang oder Ende des in "Anzeige einschränken" angegebenen Zeitraumes befinden, wurden u.U. nicht angezeigt
- NEW: 0741 Geldbeträge in Tabellen fett gedruckt anzeigen. Konfigurierbar mit der neuen Option "Geld-Beträgen fett gedruckt anzeigen" unter Hibiscus→Einstellungen→Benutzeroberfläche
- NEW: 0740 [Neue HBCI4Java-Version](https://github.com/hbci4j/hbci4java/commit/c0680a2a91f60d04b60330fea044c4854acda943)
- NEW: 0739 Wenn keine Umsaetze vorliegen, senden manche Banken nicht "0020 - Es sind keine Umsätze vorhanden." sondern nur "3010 - Für Konto &lt;nr> liegen keine Daten vor.". Siehe <https://homebanking-hilfe.de/forum/topic.php?t=22461&page=fst_unread>
- NEW: 0738 Auf der Startseite in "Hibiscus: Konten-Übersicht" die deaktivierten Konten nicht anzeigen - siehe <https://homebanking-hilfe.de/forum/topic.php?p=142089#real142089>
- NEW: 0737 Anzeige von Tooltips in den Line-Charts (siehe <https://github.com/willuhn/hibiscus/pull/49>)
- NEW: 0736 Inkrementielles Update des UPD- und BPD-Cache in der Datenbank. Sollte den den Abruf bei Verwendung von MySQL deutlich beschleunigen, da nur noch die geänderten Parameter gespeichert werden
- NEW: 0735 Unterstützung für chipTAN QR-Code
- BUG: 0734 Kam es im TAN-Dialog zu einem Fehler, konnte es u.U. passieren, dass eine Überweisung fälschlicherweise als ausgeführt markiert wurde
- NEW: 0733 Manuelles Anlegen von elektronischen Kontoauszügen - siehe <https://homebanking-hilfe.de/forum/topic.php?p=141868#real141868>

### Hibiscus 2.8.8 (03.01.2019) { #hibiscus_288_03012019 }

- BUG: 0732 Neue obantoo-Version, die gegen iText 5.5.2 compiliert wurde
- NEW: 0731 Upgrade von Guava von Version 18.0 auf Version 25.1 wegen Abhängigkeit zu Selenium
- NEW: 0730 Abruf elektronischer Kontoauszüge: Jahr basierend auf Start-Datum, End-Datum oder Erstell-Datum vervollständigen, wenn von Bank nicht übertragen. Nummer basierend auf vorherigen Kontoauszug vervollständigen, wenn von Bank nicht übertragen.
- BUG: 0729 Nachtrag zu 0717: Menüpunkt zur Neuberechnung der Salden war versehentlich nur noch bei Online-Konten auswählbar

### Hibiscus 2.8.7 (28.12.2018) { #hibiscus_287_28122018 }

- NEW: 0728 Neue Vorgabezeitäume "Woche: Vorletzte", "Quartal: Vorletztes" und "Jahr: Vorletztes" in der Auswahl des Zeitraumes
- BUG: 0727 Sparquote: Beim Export im CSV-Format wurde die Spalte "Monat" nicht korrekt befüllt
- NEW: 0726 Support für den Import von PDF-Rechnungen im ZUGFeRD-Format (Rechtsklick in der Liste der Überweisungen und "Importieren..." im Contextmenü wählen)
- BUG: 0725 [Neue HBCI4Java-Version](https://github.com/hbci4j/hbci4java/commit/caf42bb190bda7627b3e59705408f18edcfc5619) mit NPE-Fix wenn die Bank in CAMT-Umsätzen die eigene BIC nicht mitsendet -
- NEW: 0724 Funktion "Konten aus Bank-Zugang importieren..." in Kontoliste auch dann ermöglichen, wenn kein Konto ausgewählt ist, an dem das HBCI-Verfahren festgemacht werden kann
- NEW: 0723 Adressauswahldialog etwas höher gestaltet und Button "Neue Adresse" entfernt
- NEW: 0722 EndToEnd-ID auch in globaler und Kategorie-Suche prüfen
- NEW: 0721 [BUGZILLA 1872](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1863): Auch bei deaktivierter Checksummenprüfung von IBANs zumindest bei deutschen IBANs die Länge von 22 Zeichen prüfen
- BUG: 0720 Nachtrag zu 0717: Freigabe des Kontextmenüeintrages fehlte noch
- BUG: 0719 Einnahmen/Ausgaben: In den Spalten "Einnahmen" und "Ausgaben" wurden Vormerkbuchungen fälschlicherweise mit berücksichtigt
- CHG: 0718 Spaltenbreiten beim Druck der Umsatzliste angepasst. Durch die langen CAMT-Verwendungszwecke wurde die Zweck-Spalte zu breit - <https://homebanking-hilfe.de/forum/topic.php?p=140955#real140955>
- NEW: 0717 Neuberechnung der Zwischensummen bei allen Konten erlauben - nicht nur bei Offline-Konten
- NEW: 0716 Farbe Grün und Rot beim PDF-Export etwas dunkler gestaltet, damit es beim Ausdruck in Schwarz/Weiss besser lesbar ist

### Hibiscus 2.8.6 (01.11.2018) { #hibiscus_286_01112018 }

- NEW: 0715 Neue obantoo-Version mit aktualisierter BLZ-Datei gültig ab 03.12.2018 (enthaelt auch ein Fix, das dazu fuehrte, dass auch bei korrekten Pruefziffern angezeigt wurde, die Pruefziffer sei nicht kontrolliert worden)
- NEW: 0714 Spalte "art" in Tabelle "umsatz" auf 500 Zeichen vergrößert - siehe <https://homebanking-hilfe.de/forum/topic.php?p=140726>

### Hibiscus 2.8.5 (26.10.2018) { #hibiscus_285_26102018 }

- NEW: 0713 Neue HBCI4Java-Version mit korrigiertem Umsatzabruf per CAMT auf Konten mit Soll-Saldo, Zwischensummen waren u.U. falsch - <https://github.com/hbci4j/hbci4java/commit/5bac6886d5ef8f0c08aec8cc5c5ff35d866ce221>
- NEW: 0712 Kopieren/Verschieben der Kontoauszugsdateien jetzt möglich
- NEW: 0711 [BUGZILLA 1863](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1863) - Daten des elektronischen Kontoauszuges bearbeitbar
- NEW: 0710 Die rohen CAMT-Daten können jetzt per "umsatz.camt.path=&lt;Pfad>" in 'de.willuhn.jameica.hbci.HBCI.properties' gespeichert werden
- DEL: 0709 Zusätzliche Längenprüfung unter Berücksichtigung des "ß" entfernt - in SEPA-Zeiten vermutlich nicht mehr nötig
- DEL: 0708 Hinweis mit der Längenbeschränkung der Verwendungszweck-Zeilen beim manuellen Bearbeiten eines Umsatzes entfernt
- NEW: 0707 Neue HBCI4Java-Version mit Trimmen von Leerzeichen bei Umsatzabruf per CAMT - <https://github.com/hbci4j/hbci4java/commit/7bba2509cc97f66aa932d916ae6a229170121448>
- NEW: 0706 Wenn die Bank trotz CAMT die Verwendungszweck-Zeilen alle 27 Zeichen trennt, dann neu zusammensetzen - siehe <https://homebanking-hilfe.de/forum/topic.php?p=140438#real140438>
- CHG: 0705 Parameter "search.ignore.whitespace" nicht permanent neu laden, performance-kritisch beim Laden der Umsätze
- NEW: 0704 CSV-Import - zuletzt ausgewähltes Profil automatisch als Vorauswahl für den nächsten Import speichern
- BUG: 0703 Wenn EREF beim Umsatzabruf per MT940 nicht korrekt aus Verwendungszweck extrahiert wurde und mehr als 100 Zeichen lang ist, dann abschneiden
- NEW: 0702 Limit für Maximallänge des Verwendungszwecks in Umsatzbuchungen auf volle 255 Zeichen erhöht, damit auch Nicht-SEPA-Umsätze reinpassen
- NEW: 0701 Umsatz-Export im PDF-Format jetzt wahlweise gruppierbar nach Konto oder nach Kategorie

### Hibiscus 2.8.4 (26.09.2018) { #hibiscus_284_26092018 }

- NEW: 0700 Beim Empfang neuer UPD gleich die BPD mit aktualisieren
- NEW: 0699 Neue HBCI4Java-Version mit Server-Adressen für IsBank - <https://github.com/hbci4j/hbci4java/commit/649179cd52cc57bc540ce224cc8ef6ebaf0a806e>
- NEW: 0698 Scrollbalken in Einstellungsdialog für elektr. Kontoauszug für kleine Displays anzeigen, Fenstergröße speichern
- NEW: 0697 [BUGZILLA 1495](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1495) - automatisches Entfernen nicht unterstüzter Zeichen beim Einfügen des Verwendungszweck per Zwischenablage
- NEW: 0696 Neue HBCI4Java-Version mit aktualisierter Server-Adresse der Sparda-Bank Berlin - <https://github.com/hbci4j/hbci4java/commit/c91f6ed2c5b6b5ddc8d29c4ec6cb66428af6f15e>
- NEW: 0695 Support für dedizierte EndToEnd-ID in Umsätzen
- BUG: 0694 NPE beim Parsen von CAMT-Dateien - <https://github.com/hbci4j/hbci4java/commit/b2b607ad8b72012978badab5f8cc39a8f8dfccaa>
- CHG: 0693 Nachtrag zu Bugzilla 1864 - Kontofilter in der Liste der Konten auf der Startseite ausblenden, dort ist der Platz dafuer zu knapp
- NEW: 0692 [BUGZILLA 1864](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1864) - Filterkriterien in der Liste der Konten (u.a. deaktivierte Konten ausblenden)
- NEW: 0691 Suchbegriff "flicker" in die Liste der TAN-Verfahren aufgenommen, für die chipTAN USB in Frage kommt
- NEW: 0690 Sonderbehandlung fuer Fehlerfall <https://homebanking-hilfe.de/forum/topic.php?p=139423#real139423> (Fehler beim Update der H2-Datenbank durch fehlerhaften H2-Treiber)
- NEW: 0689 [BUGZILLA 1861](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1861) - Unterstützung für benutzerspezifische CSV-Import-Profile
- NEW: 0688 Neue obantoo-Version mit aktualisierter BLZ-Datei gültig ab 03.09.2018
- NEW: 0687 Nur jene Synchronizisierungsoptionen anzeigen, die das Backend unterstützt
- NEW: 0686 Manueller Import von Umsätzen im CAMT-Format
- BUG: 0685 [BUGZILLA 1860](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1860) - Kein Scrollbalken bei Anzeige einer überlangen Banknachricht
- NEW: 0684 [BUGZILLA 1621](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1621) - Support für Umsatz-Abruf im CAMT-Format
- BUG: 0683 Neuer PIN/TAN-Bankzugang liess sich nicht mehr anlegen, da die ChipTAN-USB-Checkbox zu dem Zeitpunkt nicht korrekt berücksichtigt wurde
- NEW: 0682 Neue HBCI4Java-Version mit CAMT-Bugfix - <https://github.com/hbci4j/hbci4java/commit/3dc9ebf080810acc2636aef0c9413e0d40672dbb>
- NEW: 0681 Neue HBCI4Java-Version mit Unterstützung für CAMT - <https://github.com/hbci4j/hbci4java/commit/ecca11320308b1fa1dc40bb37e6571d629064471>
- BUG: 0680 [BUGZILLA 1858](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1858) - Hibiscus sucht auch bei deaktivierter chipTAN-USB-Option weiter nach Kartenlesern
- NEW: 0679 Support für HKKAZ/HKKAN in Segment-Version 7 - <https://github.com/hbci4j/hbci4java/commit/e3372a339bd5b9f0c2cea80155199f475dd46ed4>
- DEL: 0678 Option "Dauerhafte Internetverbindung, Aufforderung zum Verbinden nicht erforderlich" aus den Einstellungen entfernt, braucht keiner mehr
- NEW: 0677 Option "Alle Daten des Verwendungszwecks anzeigen" auch in Liste der Umsätze konfigurierbar (per Config-Button oben rechts)
- NEW: 0676 In der Auswertung "Umsätze nach Kategorien → Im Verlauf" können durch Rechtsklick in die Grafik auch andere Intervalle (Jahr, Monat, Woche) ausgewählt werden.
- BUG: 0675 In Kontoliste in der Spalte "verfügbarer Saldo" das Währungskennzeichen des konkreten Kontos verwenden und nicht des ersten gefundenen
- NEW: 0674 Wenn eine Bank im Verwendungszweck zwar das "SVWZ"-Tag liefert, es aber keinen Wert enthält, wird ebenfalls ein Fallback auf die Anzeige des kompletten Verwendungszweck gemacht
- NEW: 0673 Beim MT940-Export in Feld :25: das Währungskennzeichen weglassen und die Auszugsnummer in Feld ":28C:" mit dem Pseudowert "1" ausgeben - SAP benötigt das für den Import
- NEW: 0672 Fehler beim Ermitteln der Kartenleser-Features tolerieren (der tanJACK USB scheint das nicht zu unterstützen) - <https://github.com/hbci4j/hbci4java/commit/22b702505bc9aef54bdb7b6663c948ce4b0b91cf>
- BUG: 0671 Export-Optionen "Saldo ausblenden" und "Summenzeile anzeigen" funktionierten nur, wenn die Checkboxen beim Export betätigt wurden - <https://homebanking-hilfe.de/forum/topic.php?p=138415>

### Hibiscus 2.8.3 (27.06.2018) { #hibiscus_283_27062018 }

- NEW: 0670 chipTAN USB auch dann anbieten, wenn zwar chipTAN optisch ausgewählt aber ein Kartenleser gefunden wurde
- NEW: 0669 Support für chipTAN USB per ReinerSCT tanJACK USB - <https://github.com/hbci4j/hbci4java/commit/3d166d85aec80a1e8da0439fccde4e8c437c3ff2>
- NEW: 0668 Neuer Parameter "database.driver.h2.parameters" in 'de.willuhn.jameica.hbci.rmi.HBCIDBService.properties' zum Hinzufügen eigener JDBC-Parameter
- CHG: 0667 0x6D im SW1 von Finalize-TX tolerieren, manche Kartenleser unterstützen das wohl nicht - <https://github.com/hbci4j/hbci4java/commit/8bfed0a12af312a88ba8270f5e67810545c4866f>
- CHG: 0666 Typo im Dialog zum Ausführen einer Überweisung
- CHG: 0665 Beim Löschen der BPD explizit auch die UPD-Versionsnummer löschen sowie die BPD/UPD-Caches als expired markieren um auch ein Update des UPD-Caches zu forcieren
- CHG: 0664 Auto-Korrektur des Dateinamens, wenn die Card-ID ungueltige Zeichen enthält, die nicht als Dateiname abbildbar wären <https://github.com/hbci4j/hbci4java/commit/00ff4491a63edff7179dea3ed4a978993b64f5b2>
- NEW: 0663 Beim Abgleich der Konten die Kundenkennung mit berücksichtigen

### Hibiscus 2.8.2 (05.06.2018) { #hibiscus_282_05062018 }

- NEW: 0662 [BUGZILLA 1850](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1850) - Wenn ein Kontoauszugsintervall konfiguriert wurde, automatisch auch die korrespondierende Synchronisationsoption "Elektronischen Kontoauszug abrufen" des Kontos aktivieren
- NEW: 0661 Parsen der TAN bei chipTAN USB war fehlerhaft bei TANs mit ungerader Länge <https://github.com/hbci4j/hbci4java/commit/2266407b15ed137c283080f107445e15e25f21d0>
- NEW: 0660 Die Option "Alle Daten des Verwendungszwecks anzeigen" wirkt sich jetzt auch beim Umsatz-Export im CSV-Format aus
- NEW: 0659 Verwendung von ChipTAN USB und Name des Kartenlesers in Bank-Zugang konfigurierbar
- CHG: 0658 [BUGZILLA 1848](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1848) -  Beim Anlegen der Konten statt Name die Kontoart beruecksichtigen
- NEW: 0657 Support für ChipTAN USB
- NEW: 0656 [Neue HBCI4Java-Version](https://github.com/hbci4j/hbci4java/commit/2266407b15ed137c283080f107445e15e25f21d0) 3.0.17-SNAPSHOT
- NEW: 0655 Bei Klick auf "Neuer Bankzugang..." im Kontextmenu eines Verfahrens dieses direkt vorauswählen
- NEW: 0654 Befehl "Umsätze importieren..." auch im Kontextmenu von Konten. Viele User suchen dort nach der Import-Möglichkeit von Umsätzen
- BUG: 0653 Kontoauszug per HKEKP: Auch in Segment-Version 1 IBAN/BIC verwenden - <https://github.com/hbci4j/hbci4java/commit/25524d041a6b85fad88a3c4d65fc519f242dd459>
- BUG: 0652 Sparquote - tabellarische Ansicht: Spalte "Monat" wurde nicht korrekt chronologisch (sondern alphabetisch) sortiert

### Hibiscus 2.8.1 (23.05.2018) { #hibiscus_281_23052018 }

- CHG: 0651 System-Anforderung geändert: Jameica in Version 2.8.0+

### Hibiscus 2.8.0 (17.05.2018) { #hibiscus_280_17052018 }

- NEW: 0650 HiDPI-Icons
- NEW: 0649 [Neue HBCI4Java-Version](https://github.com/hbci4j/hbci4java/commit/035342b8bd84574b914eb779cf836d00abbcd960) 3.0.16-SNAPSHOT
- NEW: 0648 Neue obantoo-Version mit aktualisierter BLZ-Datei gültig ab 04.06.2018
- BUG: 0647 Wenn in der Auswertung "Sparquote" als Zeitraum "Alle Umsätze" ausgewählt wurde, wurde kein gültiges Startdatum ermittelt (Bug war in Zusammenhang mit BUGZILLA 1842 entstanden)
- NEW: 0646 Zustand von "Summe-Zeile am Ende der Datei anfügen" und "Spalte 'Saldo' in Export ausblenden" im Export-Dialog speichern
- NEW: 0645 In der Summenzeile der Umsätze auch die Summen der Einnahmen und Ausgaben der markierten Umsätze anzeigen
- NEW: 0644 [BUGZILLA 1231](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1231) - Elektronischer Kontoauszug via HKEKA/HKEKP
- BUG: 0643 [BUGZILLA 1845](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1845) - Beim Speichern eines Dauerauftrages wurde nicht geprüft, ob ein Konto ausgewählt wurde
- NEW: 0642 [BUGZILLA 1844](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1844) - Button "Speichern und Zurück" in Umsatz-Detailanzeige
- BUG: 0641 [BUGZILLA 1843](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1843) - "Nur ungeprüfte Umsätze" Filter funktionierte nicht mehr seit "NEW: 0638" (fehlte ein NULL-Check)
- CHG: 0640 Begriff "Schlüsseldiskette" generell gegen "Schlüsseldatei" ersetzt
- BUG: 0639 [BUGZILLA 1842](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1842) - Sparquote: Wenn Stichtag am Ende des Monats definiert ist, kann es bei Konten mit sehr wenigen Buchungen vorkommen, dass eine Buchung dem falschen Auswertungsmonat zugeordnet wird
- NEW: 0638 Beim Laden der Umsätze die Geprüft-Markierung (obwohl Bitmask) per SQL-Query filtern, um die zu übertragende Datenmenge bei externer MySQL-DB zu reduzieren
- NEW: 0637 [Neue HBCI4Java-Version](https://github.com/hbci4j/hbci4java/commit/1bef1a798d4359e15fce65092a3d82630df2e6ec) 3.0.15-SNAPSHOT
- NEW: 0636 Neue obantoo-Version mit aktualisierter BLZ-Datei gültig ab 05.03.2018
- NEW: 0635 [BUGZILLA 1841](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1841) - In Pruefziffern-Methode 90 fehlte die Variante G
- NEW: 0634 Neuer Panel-Button "+" oben rechts in der Detailansicht von Aufträgen, um schnell einen neuen Auftrag erstellen zu können
- NEW: 0633 Offizielle HBCI-Produktregistrierung von Hibiscus hinterlegt: A44C2953982351617D475443E - siehe <http://hbci-zka.de/register/register_faq.htm>
- NEW: 0632 [Neue HBCI4Java-Version](https://github.com/hbci4j/hbci4java/commit/6490158f2a7d0a39480fbf622c96ef5bfe594bd9)
- NEW: 0631 Geprüft-Markierung von Umsätzen mit den korrespondierenden Buchungen in SynTAX synchronisieren
- BUG: 0630 [BUGZILLA 1836](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1836) - Ausgeführt-Markierung eines Auftrages kann fehlschlagen, wenn unbekannte Bankverbindung enthalten ist und Checksummenprüfung aktiv
- NEW: 0629 [BUGZILLA 1782](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1782) - Neues Feld "Notiz" in Umsatz-Kategorien
- BUG: 0628 [BUGZILLA 1835](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1835) - Erstellen einer Überweisung aus einem Umsatz - wenn Umsatz noch BLZ statt BIC enthält, dann automatisch in BIC konvertieren
- NEW: 0627 Umbrechen langer Verwendungszwecke und Prüfen der Länge erst beim Bearbeiten von Umsätzen, nicht beim Anzeigen
- NEW: 0626 Beim Daten-Export nur die für das ausgewählte Format zulässigen Export-Optionen aktivieren
- NEW: 0625 Überlange Verwendungszweck-Zeilen beim CSV-Import neu umbrechen
- NEW: 0624 [BUGZILLA 1317](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1317) - MySQL-Datenbank-Passwort in Config-Datei automatisch verschluesseln
- NEW: 0623 Abrufen der Banknachrichten in den Synchronisierungsoptionen pro Konto abschaltbar (Option "Banknachrichten abrufen")
- NEW: 0622 Hinweis-Text anzeigen, wenn Ausführungsdatum einer Terminüberweisung in Vergangenheit liegt
- NEW: 0621 Überlange Geldinstitut-Bezeichnungen verkürzt anzeigen
- NEW: 0620 Möglichkeit, Sammelaufträge zurück in Einzelaufträge zu teilen (per Contextmenu)
- NEW: 0619 [Neue HBCI4Java-Version](https://github.com/hbci4j/hbci4java/commit/a43967b6385dc2a13dac7a778f014e88d7a7fd41)
- NEW: 0618 [Neue HBCI4Java-Version](https://github.com/hbci4j/hbci4java/commit/5516eef788a5c69727f8b27473b00a707e619c43)
- NEW: 0617 [BUGZILLA 1834](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1834) - Erzeugen von Gegenbuchungen auch auf dem selben Konto erlauben
- BUG: 0616 [BUGZILLA 1833](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1833) - Gegenbuchung erzeugen aktualisiert nicht Saldo
- NEW: 0615 Neue obantoo-Version mit aktualisierter BLZ-Datei gültig ab 04.12.2017
- NEW: 0614 Zwei neue Zeiträume in der Auswahlliste (letzte 7 und letzte 30 Tage)
- NEW: 0613 FinTS 3 bei Erstellung eines neuen PIN/TAN-Bankzugangs per Default vorauswaehlen
- NEW: 0612 Langen Text in ChipTAN-Dialog bei kleinen Displays scrollbar machen. Siehe <http://www.onlinebanking-forum.de/forum/topic.php?t=21572&highlight=&page=last#last_post>
- NEW: 0611 [Neue HBCI4Java-Version](https://github.com/hbci4j/hbci4java/commit/3c21011d52075c3d2afe0ce5043d187f432834cd)
- NEW: 0610 [BUGZILLA 1827](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1827) - Automatisches Cachen von PIN-Eingaben für die Dauer der Synchronisierung
- NEW: 0609 [BUGZILLA 1826](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1826) - Beim Erstellen eines INI-Briefes prüfen, dass sich dieser nicht im Programm-Ordner befindet
- BUG: 0608 Enthaltene Buchungen von Sammelaufträgen liessen sich nicht nach Betrag sortieren (wurden stattdessen nach Auftrag sortiert)
- NEW: 0607 [Neue HBCI4Java-Version](https://github.com/hbci4j/hbci4java/commit/b4311a4345c91cc84ddf835de9776d5997c11f46)
- NEW: 0606 Offene Aufträge ohne Ausführungsdatum bei Sortierung nach "Ausführungsdatum" oben vor den aktuellen Aufträgen einsortieren statt unten bei den alten
- NEW: 0605 Zwei neue Optionen im PDF-Export ("Im Verwendungszweck 'SVWZ+' extrahieren" und "Zeile 'Summe' in Export anfügen") - <https://github.com/willuhn/hibiscus/pull/32>

### Vorherige Versionen { #vorherige_versionen }

[Siehe hier](hibiscus_2.6.md)

### Jameica 2.10.3 (25.01.2023) { #jameica_2103_25012023 }

- NEW: 0161 Optionales Logo-Part für mehr Customizing-Möglichkeiten. Empfang der Statusbar-Messages direkt durch das Notification-Panel. Hat den Vorteil, dass man das Notification-Panel auch an anderer Stelle verwenden kann.
- NEW: 0160 Anzahl der Einträge in Auswahldialog der Jameica-Benutzerverzeichnisse auf 8 erhöht
- NEW: 0159 Titelleisten der Panel etwas höher darstellen
- NEW: 0158 Seriennummern der Zertifikate in HEX-Schreibweise anzeigen
- NEW: 0157 Support für Subject-Alt-Name im Hostname-Verifier
- CHG: 0156 Repository-URL von JVerein auf die neue URL des Forks "OpenJVerein" umgestellt: <https://openjverein.github.io/jameica-repository>
- BUG: 0155 Systemsprache en_GB/en_US korrekt in der Auswahlbox unter Datei→Einstellungen erkennen
- NEW: 0154 Neuer Customizing-Parameter "application.zoom.image=150/200/300", um in Wayland Icons mit höherer Auflösung auch dann zu verwenden, wenn -"Dswt.autoScale=false" gesetzt ist
- BUG: 0153 Bei CTRL+A in Tabellen unter Windows wurde anschließend das Refresh-Event nicht ausgelöst, um z.Bsp. die Summenzeile zu aktualisieren

### Jameica 2.10.2 (03.05.2022) { #jameica_2102_03052022 }

- NEW: 0152 JRE-Update auf 11.0.15 (Windows 32/64Bit und MacOS 64Bit)
- BUG: 0151 Macos AArch64 Pfade korrigiert
- NEW: 0150 Kalender auf dunklen Themes farbig passend gestalten
- NEW: 0149 Support für Java 18 - Security-Manager nicht mehr im System registrieren. Java 18+ unterstützt keinen Security-Manager mehr
- NEW: 0148 Support für CTRL+A in Tabellen und Trees unter Windows zum Markieren aller Datensätze (funktionierte bisher nur unter Linux)
- BUG: 0147 Scripting-Plugins bei der Wiederherstellung eines Backups korrekt anzeigen
- NEW: 0146 Trust-Manager-Implementierung nicht mehr anhand "java.vendor" auswählen sondern erst SunX509 versuchen. Wenn das fehlschlägt, dann Fallback auf IbmX509
- NEW: 0145 Nachtrag zu #0144 - CMD-Taste statt STRG unter MacOS und Timeout für Logfenster von 30 auf 60 Sekunden erhöht
- NEW: 0144 STRG+A im Logfenster möglich sowie Button "Text kopieren"
- NEW: 0143 Referenz auf JAR-File in jameica-macosaarch64.sh falsch

### Jameica 2.10.1 (19.11.2021) { #jameica_2101_19112021 }

- NEW: 0142 Update auf SWT 4.20 für linux64, linux-arm64, win64, macos64
- NEW: 0141 Support für Macos-aarch64 (SWT 4.20)
- NEW: 0140 JRE-Update für Windows und Mac auf 11.0.13_8
- NEW: 0139 MySQL-Treiber auf 5.1.49 aktualisiert - siehe <https://homebanking-hilfe.de/forum/topic.php?t=24614>
- NEW: 0138 Update auf SWT 4.19M3 für macos64 - das Druckproblem <https://bugs.eclipse.org/bugs/show_bug.cgi?id=569185> scheint dort behoben zu sein
- NEW: 0137 Update auf SWT 4.18 für linux64, linux-arm64, win64 und macos64

### Jameica 2.10.0 (27.11.2020) { #jameica_2100_27112020 }

- NEW: 0136 Neue Launcher für Windows mit aktualisierter Versionsnummer
- NEW: 0135 JRE-Update für Windows und Mac auf 11.0.9.1_1
- NEW: 0134 Update auf SWT 4.17 für für linux64, linux-arm64 (jetzt offiziell von Eclipse untestützt), win64 und macos64
- NEW: 0133 Parameter "-Dsun.security.smartcardio.library" zu jameica-macos64.sh hinzugefügt - für MacOS Big Sur nötig - siehe <https://homebanking-hilfe.de/forum/topic.php?p=157884#real157884>
- NEW: 0132 Fenster-Position auch im Maximiert-Zustand speichern - siehe <https://homebanking-hilfe.de/forum/topic.php?p=157397#real157397>
- NEW: 0131 Sprache wieder per Datei→Einstellungen konfigurierbar
- NEW: 0130 Update auf SWT 4.14 für linux64, win64 und macos64 - für die 32Bit-Plattformen gibt es keine neueren SWT-Versionen mehr (mit dieser Version werden in GTK3 auch endlich die Theme-Farben auf dem Plasma-Desktop korrekt berücksichtigt)
- BUG: 0129 Fehlender Scrollbalken in der Liste der Zertifikate unter Datei→Einstellungen
- NEW: 0128 Funktion zum Ein-/Ausblenden der Navigation
- NEW: 0127 Neues Plugin-Repository <https://hibiscus.tvbrowser.org> aufgenommen

### Jameica 2.8.6 (01.11.2019) { #jameica_286_01112019 }

- DEL: 0126 Support für 32Bit MacOS entfernt
- NEW: 0125 Unterstützung für Linux ARM64
- NEW: 0124 Bei Win32, Win64 und MacOS64 ist jetzt eine embedded JRE mit enthalten

### Jameica 2.8.5 (06.09.2019) { #jameica_285_06092019 }

- BUG: 0123 Fehler werfen, wenn ein Plugin zwar signiert ist, die zugehörige Plugin-Gruppe im Repository aber kein Zertifikat zur Validierung enthält
- NEW: 0122 Shortcut "CTRL+Q" zum Beenden des Programms
- NEW: 0121 Repository-URL von JVerein auf HTTPS umgestellt
- CHG: 0120 Aktualisiere Windows-Launcher mit Launch4J 3.12 und optionaler Suche in "%JAVA_HOME%" (nötig für OpenJDK, weil das nicht installiert sondern nur entpackt wird und damit nicht in der Windows-Registry registriert wird)
- CHG: 0119 Button-Beschriftung beim erneuten Installieren nochmal angepasst. "Aktualisieren..." wenn die verfügbare Version neuer ist, sonst "Erneut installieren..."
- NEW: 0118 Aktualisierte H2-Version h2-1.4.199
- BUG: 0117 Dialog "Über..." konnte u.U. wegen falschem XML-Escaping nicht angezeigt werden
- CHG: 0116 Button-Beschriftung beim erneuten Installieren eines bereits installierten Plugins geändert von "Aktualisieren..." zu "Erneut installieren..."
- NEW: 0115 Aktualisierte H2-Version h2-1.4.198

### Jameica 2.8.4 (11.02.2019) { #jameica_284_11022019 }

- BUG: In der Liste der verfügbaren Plugins kam es zu einem Fehler, wenn dort Scripting-Plugins enthalten waren - Proxy.newProxyInstance hat scheinbar in Java das Verhalten geändert, wenn der Classloader NULL ist

### Jameica 2.8.3 (29.01.2019) { #jameica_283_29012019 }

- CHG: Popups verwenden jetzt als Fallback eigene Farben für Vorder- und Hintergrund, wenn keine Systemfarben vorgegeben sind oder Vorder- und Hintergrund identisch wären
- CHG: Jameica verwendet jetzt unter Linux per Default GTK3 (siehe "SWT_GTK3=1" in jameica.sh)
- NEW: Update auf SWT 4.9 (in 4.10 gibt es keine 32Bit-Unterstützung mehr)
- NEW: Hostname für das beim ersten Start zu erstellende System-Zertifikat kann jetzt per Konfigurationsdatei vorgegeben werden (Parameter "jameica.hostname" in "de.willuhn.jameica.system.ApplicationCallback.properties") - siehe <https://homebanking-hilfe.de/forum/topic.php?p=141994#real141994>
- CHG: JVM-Parameter "-Dswt.autoScale=quarter" bei den Windows-Launchern hinzugefuegt - siehe <https://github.com/willuhn/jameica/commit/82d253c0e1aec918b98eb378027ebf2d2e5fb411>
- BUG: Kleiner Darstellungsfehler: Beim mehrfachen Überfahren der Panelbuttons mit der Maus oben rechts wurde unter dem Button eine 1 Pixel schmale dunkle Linie angezeigt
- BUG: Die Bibliothek "oro" fehlte im Ordner "lib/velocity". Dadurch kam es zu einer ClassNotFoundException in SynTAX beim Erstellen der IDEA-Auswertung
- BUG: Zoom-Faktor bei HiDPI-Displays wurde beim Druck von Dokumenten via de.willuhn.jameica.gui.internal.action.Print nicht deaktiviert, sodass Dokumente zu gross gedruckt wurden
- NEW: MySQL-Treiber von 5.1.41 auf 5.1.47 aktualisiert
- CHG: Settings nur noch maximal 1 mal pro Sekunde neu laden
- NEW: Annotation "@Resource" unterstützt jetzt auch Services des Typs "Bootable".
- NEW: 0102 BUGZILLA 1867 - HTTP-Redirects (für Wechsel von HTTP auf HTTPS) berücksichtigen

### Jameica 2.8.2 (17.09.2018) { #jameica_282_17092018 }

- NEW: 0101 Support für Java 11 (Umgebungsvariable "JDK_JAVA_OPTIONS='--add-modules=java.se.ee'" entfernt, Jameica liefert die nötigen JAR-Dateien in lib/java_ee jetzt selbst mit)
- BUG: 0100 Aktualisierte H2-Version h2-1.4.197. Version 1.4.193 konnte beim Update auf Hibiscus 2.8.4 u.U. den Fehler "Concurrent update in table "SYS_ID": another transaction has updated or deleted the same row \[90131-193\]" auslösen.

### Jameica 2.8.1 (13.07.2018) { #jameica_281_13072018 }

- BUG: 0099 [BUGZILLA 1856](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1856) - Änderung in Bug 1852 betraf zu viele Plugins, Interpretation der abhängigen Versionsnummern nochmal so angepasst, dass das neue Verhalten nur gilt, wenn das "+"/"-" in Klammern angegeben ist, ansonsten gilt wieder das vorherige Verhalten
- BUG: 0098 Button "Übernehmen" im Auswahlfenster für den Benutzerordner wurde nicht korrekt freigegeben
- BUG: 0097 Jameica-Fenster wurde bei Dualscreen-Setup unter bestimmten Bedingungen nicht auf dem tatsächlichen sondern auf dem primären Monitor wiederhergestellt
- NEW: 0096 [BUGZILLA 1852](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1852) - Definition der Versionsnummern von abhängigen Plugins erweitert. Wenn z.Bsp. "1.1.2+" definiert ist, erlaubt das nur noch "1.1.2" - "1.1.(x>2)". Vorher war z.Bsp. auch "1.2" erlaubt
- BUG: 0095 Die Prüfung, ob sich der Benutzerordner innerhalb des Programmordners befindet, war zu streng (schlug auch an, wenn der Name des Benutzerordners mit dem Namen des Programmordners beginnt)
- BUG: 0094 Fortschrittsfenster mit Logausgaben wurde u.U. zu früh automatisch geschlossen, wenn mehrere Tasks direkt nacheinander ausgeführt werden
- BUG: 0093 Bei der Frage "Jameica scheint bereits zu laufen..." wurde ein zusätzliches leeres Fenster angezeigt (siehe 0079 und 0074)
- NEW: 0092 Default-Größe und Position des Hauptfensters optimiert

### Jameica 2.8.0 (17.05.2018) { #jameica_280_17052018 }

- NEW: 0091 BUGZILLA 1731 - Besserer Support für HiDPI-Monitore
- DEL: 0090 Logo-Panel oben rechts entfernt - kostete nur Platz
- NEW: 0089 Globale Suche nach oben rechts verlegt und mit Notification-Panel zusammengefasst
- NEW: 0088 Komplettes Redesign der Dialoge für Plugins, Updates, Verwaltung der Repositories, usw.
- CHG: 0087 JVM-Parameter "-Xss" in jameicaserver.sh wieder entfernt. Siehe <http://www.onlinebanking-forum.de/forum/topic.php?p=136651#real136651>
- NEW: 0086 Beim Herunterladen mehrere abhängiger Plugins erst am Ende den Hinweis zum Neustart anzeigen
- NEW: 0085 Beim Installieren von Plugins per "Datei→Plugins online suchen..." nur dann nach Zielordner fragen, wenn mehrere zur Wahl stehen
- NEW: 0084 Langen Text in Passwort-Dialog bei kleinen Displays scrollbar machen. Siehe <http://www.onlinebanking-forum.de/forum/topic.php?t=21572&highlight=&page=last#last_post>
- NEW: 0083 Support für Java 9
- NEW: 0082 Überschreiben der Sortierung von Werten in abgeleiteten Klassen von "Column" erlauben

### Vorherige Versionen { #vorherige_versionen1 }

[Siehe hier](hibiscus_2.6.md#jameica_266_11072017)
