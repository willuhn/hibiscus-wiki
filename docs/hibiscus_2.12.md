# Hinweise zu Hibiscus 2.12 { #hinweise_zu_hibiscus_212 }

## Neuinstallation? { #neuinstallation }

1. Installiere Hibiscus entsprechend der [Anleitung zu Neuinstallation](handbuch/sonstiges/install.md)

## Update einer existierenden Installation? { #update_einer_existierenden_installation }

1. Erstelle ein [Backup](support/backup.md)
1. Aktualisiere Hibiscus entsprechend der [Anleitung zum Update](support/update.md)

## Es treten Fehler auf? { #es_treten_fehler_auf }

1. Befolge die [Anleitung zum Lösen und Melden von Fehlern](support/fehlermelden.md)

## Was ist neu? { #was_ist_neu }

### Hibiscus 2.12.4 (05.05.2026) { #hibiscus_2124_05052026 }

- BUG: 1178 Update auf HBCI4Java 4.1.10 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-4.1.10>

### Hibiscus 2.12.3 (04.05.2026) { #hibiscus_2123_04052026 }

**Zurückgezogen wegen eines [Fehlers](https://homebanking-hilfe.de/forum/topic.php?t=28272)**

- NEW: 1177 Update auf HBCI4Java 4.1.9 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-4.1.9>
- NEW: 1176 Button "Als neue Überweisung anlegen..." auch in Detailansicht von Umsatzbuchungen - siehe <https://homebanking-hilfe.de/forum/topic.php?t=28237>
- NEW: 1175 Update auf HBCI4Java 4.1.8 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-4.1.8>
- NEW: 1174 Beim Ausführen eines Auftrages die Platzhalter auch in der lokalen Kopie ersetzen, originalen Verwendungszweck aber in Meta-Daten speichern, damit die Platzhalter beim Duplizieren des Auftrages wieder vorhanden sind
- NEW: 1173 Neue obantoo-Version mit aktualisierter BLZ-Datei gültig ab 09.03.2026
- NEW: 1172 Update auf HBCI4Java 4.1.7 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-4.1.7>
- NEW: 1171 Automatische Migration des internen BPD-Cache

### Hibiscus 2.12.2 (16.01.2026) { #hibiscus_2122_16012026 }

- NEW: 1170 Update auf HBCI4Java 4.1.6 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-4.1.6>
- NEW: 1169 Verwendungszweck-Platzhalter in der Liste der Synchronisierungsaufgaben sowie im Ausführungsdialog evaluieren
- NEW: 1168 PIN-Längen-Limits aus HIPINS anwenden
- NEW: 1167 Neuer Platzhalter "$quartal" im Verwendungszweck
- BUG: 1166 Durch neue Spalten in den Auftragslisten waren Fett-Formatierungen und Infos zum Intervall falsch in der falschen Spalte - siehe <https://homebanking-hilfe.de/forum/topic.php?t=27950>
- BUG: 1165 CAMT-Support wurde u.U. nicht korrekt erkannt, wenn sich die Kundenkennung des Kontos früher mal geändert hatte
- BUG: 1164 VoP: Beim Übernehmen der Namensänderung in den Auftrag wurde die Anzeige nicht korrekt aktualisiert
- CHG: 1163 VoP nicht mehr über Einstellungen abschaltbar

### Hibiscus 2.12.1 (20.11.2025) { #hibiscus_2121_20112025 }

- NEW: 1162 Vorgabewert für Auftragsart pro Konto speichern (pro Konto per Option aktivierbar)
- NEW: 1161 In den Auftragslisten auch die IBAN des Gegenkontos mit anzeigen
- NEW: 1160 Option zum Übernehmen des VoP-Namensvorschlages in den Auftrag und in das Adressbuch
- NEW: 1159 Neue obantoo-Version mit aktualisierter BLZ-Datei gültig ab 08.12.2025
- NEW: 1158 Update auf HBCI4Java 4.1.4 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-4.1.4>
- NEW: 1157 Unterstützung für Platzhalter im Verwendungszweck ($jjjj,$mm,$tt)

### Hibiscus 2.12.0 (29.10.2025) { #hibiscus_2120_29102025 }

- NEW: 1156 Update auf HBCI4Java 4.1.3 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-4.1.3>
- NEW: 1155 Hinweis-Box zu VoP
- NEW: 1154 Update auf HBCI4Java 4.1.2 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-4.1.2>
- NEW: 1153 Support für die neue Segment-Version 2 beim Abrufen und Löschen von SEPA-Daueraufträgen
- CHG: 1152 Summenzeile in Umsatzliste wurde unnötig oft neu berechnet
- BUG: 1151 Reguläre Überweisungen wurden beim Duplizieren zu Echtzeit-Überweisungen
- NEW: 1150 Update auf HBCI4Java 4.1.0 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-4.1.0>
- NEW: 1149 Erste experimentelle Version mit VoP
- NEW: 1148 Neuer Extra-toleranter Datums-Parser beim Import von CSV-Dateien. Akzeptiert quasi alle bekannten Datumsformate.
- NEW: 1147 Update auf HBCI4Java 4.0.2 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-4.0.2>
- BUG: 1146 Bei der Synchronisierung über mehrere Plugins konnte es zu einem Fehler kommen, dass die Synchronisierung bereits läuft
- NEW: 1145 Update auf HBCI4Java 4.0.1 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-4.0.1>
- NEW: 1144 Update auf HBCI4Java 3.1.91 - <https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.1.91> - mit neuen Sparda-URLs (Sparda-Bank West)
- NEW: 1143 Neue Überweisungen per Default als Echtzeitüberweisungen erstellen
- NEW: 1142 Beim Import von Umsätzen im CSV-Format auch Kategoriebäume unterstützen. Die Kategorien müssen in der Form "Oberkategorie/Unterkategorie/Kategorie" (beliebige Verschachtelungstiefe) angegeben sein
- NEW: 1141 Neue obantoo-Version mit aktualisierter BLZ-Datei gültig ab 08.09.2025

### Vorherige Versionen { #vorherige_versionen }

- [ab Hibiscus 2.10.x](hibiscus_2.10.md)
- [ab Hibiscus 2.8.x](hibiscus_2.8.md)
- [ab Hibiscus 2.6.x](hibiscus_2.6.md)

### Jameica 2.12.0 (29.10.2025) { #jameica_2120_29102025 }

- CHG: 0192 Support für 32Bit-Windows, 32Bit-Linux und OpenBSD entfernt, Build-Script vereinfacht
- NEW: 0191 Update auf SWT 4.37 für linux64, linux-arm64, win64, macos64, macos64-aarch64
- BUG: 0190 Das horizontale Skalieren des Hintergrundbildes war falsch - wirkt sich erst in SWT 4.37 aus
- BUG: 0189 Die Bilder für die Zoom-Stufen hatten nicht die selben Seitenverhältnisse wie das Original-Bild. Führt in SWT 4.37 zu einer SWTException
- NEW: 0188 lib/jakarta_ee/\* hinzugefügt
- BUG: 0187 Lock-File nur noch löschen, wenn wir es selbst erzeugt haben - siehe <https://homebanking-hilfe.de/forum/topic.php?t=27446>
- NEW: 0186 Erster Code für H2-Migration (mehrere Versionen des H2-Treibers im Classpath, kann per "migration-h2=true/false" in de.willuhn.jameica.system.Config.properties umgeschaltet werden

### Vorherige Versionen { #vorherige_versionen1 }

- [ab Jameica 2.10.x](hibiscus_2.10.md#jameica_2105_11022025)
- [ab Jameica 2.8.x](hibiscus_2.8.md#jameica_286_01112019)
- [ab Jameica 2.6.x](hibiscus_2.6.md#jameica_266_11072017)
