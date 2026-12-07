# Hinweise zu Hibiscus { #hinweise_zu_hibiscus }

## Neuinstallation? { #neuinstallation }

1. Installiere Hibiscus entsprechend der [Anleitung zu Neuinstallation](handbuch/sonstiges/install.md)

## Update einer existierenden Installation? { #update_einer_existierenden_installation }

1. Erstelle ein [Backup](support/backup.md)
1. Aktualisiere Hibiscus entsprechend der [Anleitung zum Update](support/update.md)

## Es treten Fehler auf? { #es_treten_fehler_auf }

1. Befolge die [Anleitung zum Lösen und Melden von Fehlern](support/fehlermelden.md)

## Was ist neu? { #was_ist_neu }

### Hibiscus 2.10.27 (31.07.2025) { #hibiscus_21027_31072025 }

- NEW: 1140 Update auf HBCI4Java 3.1.90 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.1.90> - mit einem Bugfix beim Lesen von FinTS-Antwort-Nachrichten

### Hibiscus 2.10.26 (30.07.2025) { #hibiscus_21026_30072025 }

- NEW: 1140 Update auf HBCI4Java 3.1.89 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.1.89> - mit neuen Sparda-URLs
- NEW: 1139 In der Umsatzliste bei "Name des Kontoinhabers enthält" auch in Name 2 suchen
- NEW: 1138 Neue obantoo-Version mit aktualisierter BLZ-Datei für Österreich
- BUG: 1137 Box "Erster Start" unter Linux nicht mehr explizit mit weissem Hintergrund darstellen
- NEW: 1136 Liste der Daueraufträge: Bei Auswahl mehrerer Daueraufträge Anzahl und Summe anzeigen
- BUG: 1135 Einnahmen/Ausgaben: Wenn ein deaktiviertes Konto ausgewählt aber anschließend die Option "Nur aktive Konten" aktiviert wurde, kam es zu einem Fehler
- NEW: 1134 XRechnung: Beachten von Gutschriftsmerkmalen in ExchangedDocument/TypeCode
- NEW: 1133 XRechnung: Unterstützung weiterer Dialekte. Außerdem Warnung anzeigen, wenn Betrag negativ ist

### Hibiscus 2.10.25 (02.04.2025) { #hibiscus_21025_02042025 }

- NEW: 1132 Update auf HBCI4Java 3.1.88 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.1.88> - mit neuen Sparda-URLs (Hessen und München)
- NEW: 1131 itext-Update auf 5.5.13.4
- NEW: 1130 Default-Cipher der H2-Datenbank bei neuen Datenbanken von XTEA auf AES umgestellt
- NEW: 1129 Update auf HBCI4Java 3.1.87 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.1.87> - siehe <https://homebanking-hilfe.de/forum/topic.php?p=176201#real176201>
- NEW: 1128 Update auf HBCI4Java 3.1.86 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.1.86> - siehe <https://homebanking-hilfe.de/forum/topic.php?p=176073#real176073>

### Hibiscus 2.10.24 (04.02.2025) { #hibiscus_21024_04022025 }

- NEW: 1127 Passenden MariaDB/MySQL-Treiber automatisch ermitteln
- BUG: 1126 Casts auf Double aus dem Resultset vermeiden
- NEW: 1125 Neue obantoo-Version mit aktualisierter BLZ-Datei gültig ab 03.03.2025
- NEW: 1124 Wenn unmittelbar vor dem Anzeigen des ChipTAN-USB-Dialogs der Kartenleser nicht gefunden wird, den User bitten, den Leser anzuschliessen und die Karte einzulegen
- NEW: 1123 Neue Option "Gesamten Pfad der Umsatzkategorie anzeigen" in den Einstellungen der Umsatzliste - siehe <https://homebanking-hilfe.de/forum/topic.php?p=174818#real174818>
- NEW: 1122 XRechnung: Import auch direkt im XML-Format, außerdem eine Reihe weiterer XML-Varianten unterstützen
- NEW: 1121 XRechnung: Alternativ "ExchangedDocument/ID" als Verwendungszweck verwenden - siehe <https://homebanking-hilfe.de/forum/topic.php?p=174533#real174533>
- NEW: 1120 Neue obantoo-Version mit <https://github.com/willuhn/obantoo/pull/4>
- NEW: 1061 Umstellung von MySQL auf MariaDB

### Hibiscus 2.10.23 (25.11.2024) { #hibiscus_21023_25112024 }

- NEW: 1119 Update auf HBCI4Java 3.1.85 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.1.85> - siehe <https://homebanking-hilfe.de/forum/topic.php?p=174231#real174231>

### Hibiscus 2.10.22 (22.11.2024) { #hibiscus_21022_22112024 }

- NEW: 1118 Neue obantoo-Version mit aktualisierter BLZ-Datei gültig ab 09.12.2024
- NEW: 1117 Update auf HBCI4Java 3.1.84 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.1.84>
- CHG: 1116 Postbank-Kundenkennungen können ein "@" enthalten

### Vorherige Versionen { #vorherige_versionen }

- [ab Hibiscus 2.8.x](hibiscus_2.8.md)
- [ab Hibiscus 2.6.x](hibiscus_2.6.md)

### Jameica 2.10.5 (11.02.2025) { #jameica_2105_11022025 }

- NEW: 0185 Wir liefern jetzt sowohl MariaDB- als auch MySQL-Treiber mit
- NEW: 0184 Wenn Anwendung im Maximiert-Zustand beendet, dann Fenster-Größe nicht speichern. Beim Start auch dann Fenster-Größe setzen, wenn im Maximiert-Zustand gestartet wird
- BUG: 0183 Pfad zur Jameica JAR-Datei in jameica-macos-aarch64.sh falsch
- NEW: 0182 Update auf SWT 4.33 für linux64, linux-arm64, win64, macos64, macos64-aarch64 sowie Java 21 auf win64, macos64, macos64-aarch64
- NEW: 0181 Nur einen Hintergrund-Task in der GUI zur gleichen Zeit zulassen
- BUG: 0180 Selectboxen wurden nicht farbig hervorgehoben, wenn sie als Pflichtfelder markiert waren
- BUG: 0179 CTRL+A und CTRL+C funktionierte nicht bei Tabellen, die kein Kontextmenü besitzen
- NEW: 0178 Drag'n'Drop-Support für Attachments
- NEW: 0177 Ordner für Dateianhänge kann jetzt auch wieder auf System-Default zurückgesetzt werden. Außerdem wird der aktuell verwendete Ordner angezeigt
- NEW: 0176 Auf der Startseite einen Hinweis anzeigen, wenn in der letzten Sitzung Fehler dazu führten, dass kein automatisches Backup erstellt werden konnte
- BUG: 0175 Beim Restore aus dem Systray Fenster forciert in Vordergrund bringen
- NEW: 0174 Wenn Minimieren in Systray aktiviert ist, dann auch beim Klick auf Schliessen-Kreuz im Fenster-Titel nicht beenden sondern in Systray minimieren
- CHG: 0173 Umstellung des JDBC-Treibers von MySQL auf MariaDB
- CHG: 0172 Rahmen um Slider unter Windows entfernt - das Problem mit der Hintergrundfarbe existiert in aktuellen Windows-/SWT-Versionen nicht mehr

### Jameica 2.10.4 (14.04.2023) { #jameica_2104_14042023 }

- NEW: 0171 Update auf SWT 4.27 für linux64, linux-arm64, win64, macos64, macos64-aarch64
- NEW: 0170 Hinweisbox, wenn Repositories von Drittanbietern aktiviert sind
- NEW: 0169 Neue Option, um die Anwendung in das System-Tray zu minimieren
- NEW: 0168 Support für Java 15+ (Jameica liefert jetzt JavaScript Engine Rhino mit)
- NEW: 0167 Update auf SWT 4.26 für linux64, linux-arm64, win64, macos64, macos64-aarch64 sowie Update von JFace auf 3.28
- NEW: 0166 F5 als Shortcut zum Reload einer View
- NEW: 0165 An nahezu alle Dialoge können jetzt Dateien angehängt werden (mit dem Büroklammer-Symbol oben rechts)
- NEW: 0164 Update auf BouncyCastle 1.72. Bisherige Version ist von CVE-2020-15522 betroffen.
- NEW: 0163 TXW2 gegen die zu JAXB Runtime passende, versionsgleiche Bibliothek austauschen
- BUG: 0162 In Selectboxen nicht mehr auf FocusIn- und FocusOut-Events bei Listenern reagieren

### Vorherige Versionen { #vorherige_versionen1 }

- [ab Jameica 2.8.x](hibiscus_2.8.md#jameica_286_01112019)
- [ab Jameica 2.6.x](hibiscus_2.6.md#jameica_266_11072017)
