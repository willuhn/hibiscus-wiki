# Hinweise zu Hibiscus 2.6 { #hinweise_zu_hibiscus_26 }

## Neuinstallation? { #neuinstallation }

1. Installiere Hibiscus entsprechend der [Anleitung zu Neuinstallation](handbuch/sonstiges/install.md)

## Update einer existierenden Installation? { #update_einer_existierenden_installation }

1. Erstelle ein [Backup](support/backup.md)
1. Aktualisiere Hibiscus entsprechend der [Anleitung zum Update](support/update.md)

## Was ist neu? { #was_ist_neu }

### Hibiscus 2.6.20 (27.06.2017) { #hibiscus_2620_27062017 }

- NEW: 0604 HBCI-Protokolle können jetzt auch ohne Konto-Bezug exportiert werden - z.Bsp. nach dem Testen eines Bankzugangs (BPD-Abruf)
- NEW: 0603 Neue obantoo-Version mit aktualisierter BLZ-Datei gültig ab 05.06.2017
- NEW: 0602 [Neue HBCI4Java-Version](https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.0.11-SNAPSHOT) - 3.0.11-SNAPSHOT
- NEW: 0601 [BUGZILLA 1809](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1809) - PIN-Cache nicht mehr leeren sondern als dirty markieren. PIN-Abfrage erscheint nach Fehler zwar immer noch, PIN ist dann aber bereits vorbelegt und muss nicht neu eingegeben werden
- CHG: 0600 Wenn in den Umsaetzen IBAN/BIC vorhanden sind, dann Kontonummer/BLZ ignorieren (bisher wurden IBAN/BIC nur verwendet, wenn Kontonummer/BLZ fehlten - was in aller Regel auch zutraf)
- NEW: 0599 HBCI4Java neu compiliert wegen <http://www.onlinebanking-forum.de/forum/topic.php?t=21163&page=last#last_post>
- CHG: 0598 MySQL-Treiber wieder zurueck von  com.mysql.cj.jdbc.Driver auf com.mysql.jdbc.Driver migriert
- NEW: 0597 [Neue HBCI4Java-Version](https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.0.10) - 3.0.10
- CHG: 0596 Beim Bearbeiten eines Umsatzes je nach Kontext im Eingabefeld automatisch zwischen BLZ und BIC umschalten
- NEW: 0595 [Neue HBCI4Java-Version](https://github.com/hbci4j/hbci4java/releases/tag/hbci4j-core-3.0.9) - 3.0.9
- BUG: 0594 [BUGZILLA 1806](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1806) - Abrufen der Daueraufträge kann fehlschlagen, wenn die Bank die SEPA-Daten mit einer anderen PAIN-Version sendet, als im SEPA-Deskriptor angegeben - siehe <https://github.com/hbci4j/hbci4java/commit/23246977919502faf5a93d705266dd2ce9971f7f>
- CHG: 0593 Der MySQL-JDBC-Treiber verlangt jetzt die explizite Angabe der Zeitzone per "&serverTimezone=Europe/Paris" in der JDBC-URL, wenn der Server mit Zeitzone CEST läuft - siehe <http://stackoverflow.com/questions/26515700/mysql-jdbc-driver-5-1-33-time-zone-issue>
- CHG: 0592 Neuer HBCI4Java-Snapshot 3.0.9
- CHG: 0591 Migration des MySQL-Treibers von com.mysql.jdbc.Driver auf com.mysql.cj.jdbc.Driver
- NEW: 0590 Umstellung auf neue HBCI4Java-Version von <https://github.com/hbci4j/hbci4java>
- NEW: 0589 Neue obantoo-Version mit aktualisierter BLZ-Datei gültig ab 07.03.2017
- BUG: 0588 MT940 immer mit deutsch formatierten Dezimalzahlen exportieren, auch wenn ein anderes Locale eingestellt ist.
- BUG: 0587 Wenn man eine Konto-Gruppe in den Umsaetzen ausgewaehlt, einen Umsatz oeffnet und dann zurueckkehrt, war die Gruppe nicht mehr ausgewaehlt
- NEW: 0586 Deutsche Umlaute in SEPA-Aufträgen freigegeben
- BUG: 0585 [BUGZILLA 1792](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1792) - Beim Kopieren von Überweisungsdaten aus der Zwischenablage wurden Windows-Zeilenumbrüche nicht korrekt erkannt
- BUG: 0584 Ziel-Termin nur checken, wenn der Auftrag nicht schon als ausgefuehrt markiert ist - siehe <http://www.onlinebanking-forum.de/forum/topic.php?t=20874&page=last#last_post>
- NEW: 0583 [Neue HBCI4Java-Version](https://github.com/willuhn/hbci4java/commit/62569a8cc0a2aa408c36d72e3f408ae3041e9f8b)
- BUG: 0582 [BUGZILLA 1783](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1783) - Daueraufträge: Hinweis zur ersten Zahlung beim Ändern existierender DA nur anzeigen, wenn in BPD erlaubt
- NEW: 0581 Summe der selektiv markierten Buchungen in Sammelaufträgen anzeigen, siehe Kommentar 23 in <https://www.willuhn.de/bugzilla/show_bug.cgi?id=1097>
- NEW: 0580 IBAN des eigenen Kontos im PDF-Umsatz-Export ungekürzt anzeigen
- BUG: 0579 Im Bestätigungsdialog zur Ausführung einer Termin-Überweisung stand "Erinnerungstermin" statt "Ausführungstermin"
- BUG: 0578 [BUGZILLA 1778](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1778) - Das Label "Erinnerungstermin/Ausführungstermin" wurde auf manchen Systemen nicht sofort aktualisiert (siehe Change-ID 529)
- NEW: 0577 [BUGZILLA 1779](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1779) - Sync-Defaults per Konfig-Datei vorkonfigurierbar

### Hibiscus 2.6.19 (08.12.2016) { #hibiscus_2619_08122016 }

- NEW: 0576 SWTChart aktualisiert auf 0.10.0
- NEW: 0575 [Neue HBCI4Java-Version](https://github.com/willuhn/hbci4java/commit/4db3326abef3a30d9e3f3193f49f8082d7af9c5b) - Support für neues Sparda chipTAN
- NEW: 0574 [Neue HBCI4Java-Version](https://github.com/willuhn/hbci4java/commit/d142fafccfea7154824c4839f5ed91d3d6604b1e)
- NEW: 0573 Neue obantoo-Version mit aktualisierter BLZ-Datei gültig vom 05.12.2016 bis 05.03.2017
- NEW: 0572 Default-HBCI-Version beim Suchen nach Kartenlesern von HBCI 2.1 auf FinTS3 erhöht
- BUG: 0571 [BUGZILLA 1740](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1740) - Nachtrag: Datum der ersten Zahlung beim Ändern nur dann auf nächstes Datum setzen, wenn es in der Vergangenheit liegt
- NEW: 0570 [Neue HBCI4Java-Version](https://github.com/willuhn/hbci4java/commit/2f6e3d19373fc0e18be5d05e9193a1e2628932e9) - Unterstützung für SEPA 3.0
- NEW: 0569 Saldo-Chart: Trend nur noch basierend auf den letzten 30 Tagen berechnen (nicht mehr 15 Vergangenheit + 15 Zukunft)
- NEW: 0568 BIC bei der Erfassung von Aufträgen jetzt optional
- NEW: 0567 [BUGZILLA 1771](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1771) - Anzeige der IBAN des eigenen Kontos im TAN-Dialog beim Löschen eines Dauerauftrages
- NEW: 0566 Imports können jetzt abgebrochen werden
- NEW: 0565 Hibiscus-Datenbank automatisch neu anlegen, wenn sie nicht existiert (auch wenn das Plugin schon installiert ist)
- NEW: 0564 Erster Code für optionale BIC. Ist bei Zahlungen nicht mehr Pflicht, wird aber noch automatisch aus der IBAN vervollständigt
- NEW: 0563 Fehlerhafte Aufträge beim Import von SEPA-Dateien überspringen statt abzubrechen
- NEW: 0562 [Neue HBCI4Java-Version](https://github.com/willuhn/hbci4java/commit/31a2d26fdd931d67e94527b221a9c071156a2891)
- NEW: 0561 Anzeige des Banknamens hinter der BIC beim Druck von Aufträgen
- NEW: 0560 [BUGZILLA 1279](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1279) - Ein- und Ausblenden einzelner Datenreihen in den Charts per Doppelklick in der Legende
- NEW: 0559 [BUGZILLA 1230](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1230) - Anzeige der Summenzeile auch in "Umsätze nach Kategorien"
- NEW: 0558 [BUGZILLA 1146](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1146) - Erzeugung von Gegenbuchungen bei Offline-Konten
- NEW: 0557 [Neue HBCI4Java-Version](https://github.com/willuhn/hbci4java/commit/75eee0b351077cc7dd287fca483e520b5685a600)
- NEW: 0556 Shortcut-Feature jetzt auch in UmsatzTree (erfordert Jameica ab 07.10.2016)
- NEW: 0555 Umsätze nach Kategorien nur dann neu laden, wenn an Konto-Auswahl, Suchbegriff oder Zeitraum etwas geändert wurde
- NEW: 0554 [BUGZILLA 1180](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1180) - MT940-Export um die Möglichkeit ergänzt, alle Umsätze in einer logischen MT940-Datei zu exportieren (u.a. für Import in Collmex)
- NEW: 0553 [BUGZILLA 1513](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1513) - Umsaetze: Kategorie-Filter "Nicht zugeordnet"
- NEW: 0552 Automatische Vervollständigung von Valuta/Datum mit dem jeweils anderen Datum beim Bearbeiten von Buchungen, wenn das jeweils andere Datum fehlt
- NEW: 0551 Funktion "Salden neu berechnen..." im Kontextmenu von Offline-Konten
- NEW: 0550 Neuer Button "Speichern und weiteren Umsatz anlegen" bei Offline-Konten
- NEW: 0549 Im Kontextmenu von Konten nur für Online/Offline-Konten erlaubte Aktionen aktivieren
- NEW: 0548 Reload in Range-Input nur auslösen, wenn etwas geändert wurde
- NEW: 0547 [Neue HBCI4Java-Version](https://github.com/willuhn/hbci4java/commit/476d6459050f1e483590686c014d59922d986da1)

### Hibiscus 2.6.18 (06.09.2016) { #hibiscus_2618_06092016 }

- NEW: 0546 Noch eine Exception beim UPD-Abruf gefixt - [neue HBCI4Java-Version](https://github.com/willuhn/hbci4java/commit/8ba77ee8761930dd15810674f70bd4e23beb1fca)
- NEW: 0545 Ein paar Log-Texte übersetzt - [neue HBCI4Java-Version](https://github.com/willuhn/hbci4java/commit/bab6ae9e1ba6813292f2c933eb0b50deaece445d)
- BUG: 0544 Bugfix für den langsamen Konto-Abruf bei Sparkassen mit FinTS3 - siehe <http://www.onlinebanking-forum.de/forum/topic.php?t=19879&page=last#last_post> - [neue HBCI4Java-Version](https://github.com/willuhn/hbci4java/commit/9833d852141c02a7c2898d7d064d26920f37fd7f)
- BUG: 0543 [BUGZILLA 1762](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1762) - Sortierreihenfolge von Umsatzkategorien konnte falsch sein, wenn die Nummer NULL- und Leer-Werte enthielt
- NEW: 0542 [neue HBCI4Java-Version](https://github.com/willuhn/hbci4java/commit/30319d7dba86e53117084de47fd0e5a410de1158)
- NEW: 0541 [neue HBCI4Java-Version](https://github.com/willuhn/hbci4java/commit/632bd88ce462037a5f82e087bc6bb9b01180f403)
- BUG: 0540 NPE, wenn man in einer PIN/TAN-Config Benutzer- oder Kundenkennung ändern wollte, bevor UPD vorlagen
- NEW: 0539 [BUGZILLA 1760](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1760) - IBAN beim Druck von Aufträgen formatieren
- NEW: 0538 [neue HBCI4Java-Version](https://github.com/willuhn/hbci4java/commit/f963d54d9cb0cc11948c9f7531c36437b6f2e108)
- NEW: 0537 [neue HBCI4Java-Version](https://github.com/willuhn/hbci4java/commit/84397df6e9ad0442173ca32f0afed37108afa299)
- NEW: 0536 Spalte "#" beim CSV-Export von Umsätzen mit exportieren
- NEW: 0535 [BUGZILLA 1750](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1750) - Beim Export von Umsätzen aus "Umsätze nach Kategorien" auch rekursiv Umsätze aus Kind-Kategorien exportieren
- BUG: 0534 Beim Export von bankseitig terminierten Überweisungen nach SEPA-XML den Zieltermin als "requested execution date" mit exportieren
- NEW: 0533 [neue HBCI4Java-Version](https://github.com/willuhn/hbci4java/commit/c06e43a56ef365e83e2c9d333b27a1564c7c46bd)
- NEW: 0532 Aktualisierte englische Sprach-Bundles von Christian
- NEW: 0531 Button "Synchronisierung starten" während der Synchronisierung deaktivieren
- BUG: 0530 Beim Duplizieren von Lastschriften den Ziel-Termin in die Zukunft (morgen) verschieben, wenn er sich in der Vergangenheit befindet. Duplizieren schlägt sonst wegen BUGZILLA 1736 fehl
- NEW: 0529 Label "Erinnerungstermin" bei Erfassung einer Überweisung in "Ausführungstermin" ändern, wenn als Auftragstyp "Bankseitige SEPA-Terminüberweisung" gewählt wird
- NEW: 0528 [BUGZILLA 1740](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1740) - Beim Aktualisieren eines existierenden Dauerauftrages das Datum der ersten Zahlung automatisch auf den nächsten Termin setzen

### Hibiscus 2.6.17 (03.06.2016) { #hibiscus_2617_03062016 }

- BUG: 0527 [BUGZILLA 1736](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1736) - Zieltermin in Lastschriften ist jetzt Pflichtfeld
- NEW: 0526 [Neue HBCI4Java-Version](https://github.com/willuhn/hbci4java/commit/88e04a5c81e81a452d6300c74e4fc50f4c7c8012)
- NEW: 0525 [BUGZILLA 1592](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1592) - erster Code für photoTAN-Support
- NEW: 0524 Umsatz-Kategorien effizienter laden, ebenfalls performance-relevant: Monatssummen der Kategorie nur dann laden, wenn Kommentar an Kategorie-Auswahl sichtbar
- NEW: 0523 Bei der Erstellung von SEPA-Aufträgen in der Kontoliste nur noch Konten anzeigen, deren Sync-Backend den angegebenen Job unterstützt. Das filtert Konten aus 3rd-Party-Plugins (Scripting/Mashup) aus
- CHG: 0522 Parameter "usage.list.all=true" auch in "Umsätze nach Kategorien" berücksichtigen
- CHG: 0521 Reihenfolge der Felder "Suchbegriff" und "Konto" in Auftragslisten getauscht, damit es einheitlich zu den Auswertungen ist
- BUG: 0520 [BUGZILLA 1724](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1724) - Die Sortier-Reihenfolge in der Umsatzliste wurde nicht mehr gespeichert (das asynchrone initiale Laden führte dazu, dass es nach dem pain() stattfand)
- CHG: 0519 [BUGZILLA 1726](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1726) - mit dem neuen Parameter "usage.list.all=true" in ".jameica/cfg/de.willuhn.jameica.hbci.HBCI.properties" kann man jetzt auch in der Umsatzliste wieder auf die alte Ansicht der Verwendungszwecke (unformatierte Anzeige der "rohen Verwendungszwecke") zurückschalten
- BUG: 0518 Unter Konto-Details→Umsätze wurden nur maximal die letzten 30 Tage angezeigt, auch wenn mit dem Schieberegler ein größerer Zeitraum gewählt wurde

### Hibiscus 2.6.16 (02.05.2016) { #hibiscus_2616_02052016 }

- BUG: 0517 Umsatzliste: Automatische Erkennung der Rechtsbündigkeit funktionierte nicht mehr, für Betrag und Zwischensumme fest auf rechtsbündig gestellt.
- NEW: 0516 [Neue HBCI4Java-Version](https://github.com/willuhn/hbci4java/commit/34ea928ea475dae9afb6a909895c07a531c4cb96)
- NEW: 0515 Neuen Reiter "Suchbegriff" in Hibiscus→Umsätze eingefügt, um die alte Suche (Suchbegriff komplett übergreifend und Regex-Support) auch hier zu haben.
- NEW: 0514 Alle Umsatzlisten mit Zeitschieber versehen (vorher wurden dort immer nur die letzten 30 Tage angezeigt)
- BUG: 0513 Weitere unnoetige NPE entfernt, wenn die Session noch nicht existiert
- CHG: 0512 Begriff "Fällig am" überall gegen "Erinnerungstermin" ersetzt, um Missverständnisse zu vermeiden. Siehe <http://www.onlinebanking-forum.de/forum/topic.php?t=20006&page=last#last_post>
- BUG: 0511 [BUGZILLA 1708](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1708) - SQL-Fehler bei Postgres
- BUG: 0510 [BUGZILLA 1707](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1707) - Zeichen ß°§üÜöäÖÄ nicht mehr in dem Passworten von Schluesseldateien erlauben
- NEW: 0509 Neue HBCI4Java-Version <https://github.com/willuhn/hbci4java/commit/5753ef50acf5e1ebba42b41964d867f656f2053d>
- BUG: 0508 [BUGZILLA 1705](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1705) - Ignorieren der Leerzeichen in der Kategorie-Suche auch im Namen des Gegenkonto-Inhabers
- NEW: 0507 [BUGZILLA 1696](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1696) - Formatierung wurde u.U. doppelt durchgeführt

### Hibiscus 2.6.15 (29.03.2016) { #hibiscus_2615_29032016 }

- NEW: 0506 Gegenkonten alter Überweisungen und Lastschriften aus Archiv per Kontextmenu in Adressbuch übernehmen
- NEW: 0505 [Neue HBCI4Java-Version](https://github.com/willuhn/hbci4java/commit/5bd4eda98283a6b37e2ee78ea6da3094ef4a0494)
- NEW: 0504 [Neue HBCI4Java-Version](https://github.com/willuhn/hbci4java/commit/195e2729395774e9b1dd42882f961bfd1645cfe2)
- NEW: 0503 BPD/UPD Caching überarbeitet, Cleanup alle 14 Tage, UPD-Cache gelöscht, bei BPD nur noch die wirklich verwendeten Properties cachen
- NEW: 0502 Aktualisierte englische Sprach-Bundles von Christian
- NEW: 0501 Leerzeichen am Anfang und Ende vom Namen des Gegenkonto-Inhabers bei Umsatzbuchungen entfernen
- NEW: 0500 [BUGZILLA 1701](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1701) - Umschaltmöglichkeit zur Anzeige aller oder der geparsten Verwendungszweck-Infos in der Detailansicht
- NEW: 0499 Update auf SuperCSV 2.4.0 (braucht Heiner in JVerein)
- NEW: 0498 [Neue HBCI4Java-Version](https://github.com/willuhn/hbci4java/commit/aee96b80c244d49312894b853c03102ba2ee9685)
- NEW: 0497 Höhe der Box mit den Bank-Nachrichten reduziert und konfigurierbar gemacht
- NEW: 0496 [BUGZILLA 1696](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1696) - IBAN auch beim Einfügen aus Adressbuch formatieren
- NEW: 0495 Ausgewählte Kategorie als Parent beim Anlegen einer neuen Kategorie in "Umsätze nach Kategorien" vorauswählen
- CHG: 0494 Keine Leerzeichen mehr als Zeilentrenner im Verwendungszweck
- NEW: 0493 Parameter "hbci.sepa.parsetags=false" in .jameica/cfg/de.willuhn.jameica.hbci.HBCIProperties.properties) zum Deaktivieren des SEPA-Tag-Parser
- BUG: 0492 Gegenkonto-Name wurde mit Wert aus ABWA überschrieben (auch wenn dort nichts drin stand)
- NEW: 0491 SEPA-Tag-Parser: Leerzeichen in IBAN und BIC entfernen
- NEW: 0490 SEPA-Tag ABWA bei Bedarf in Gegenkontoname übernehmen
- NEW: 0489 Schnelleres Laden der Kategorien in der Auswahlbox (Tree wird jetzt komplett im Speicher aufgebaut statt durch rekursive DB-Abfragen erzeugt)
- NEW: 0488 Aktualisierte englische Sprach-Bundles von Christian
- NEW: 0487 SEPA Tag-Parser: Sonderfall "SVWZ+BIC:...."
- BUG: 0486 SEPA Tag-Parser: Sonderfall "BIC" - das Tag ist nur 3 Zeichen lang. Ausserdem IBAN nur übernehmen, wenn sie gültig ist
- NEW: 0485 [BUGZILLA 1533](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1533) - Verlängerung des Namens (Adressbuch und Gegenkonto-Inhaber) von 27 auf 70 Zeichen
- BUG: 0484 Wenn Whitespaces im Verwendungszweck bei der Suche ignoriert werden, müssen sie auch im Suchbegriff selbst ignoriert werden
- BUG: 0483 Überlange Namen von Gegenkonto-Inhabern auf 27 Zeichen kürzen, damit die Umsätze gespeichert werden können. - siehe <http://www.onlinebanking-forum.de/forum/topic.php?p=121802#real121802>
- NEW: 0482 Weitere Verbesserungen im SEPA-Tag Parser. Geht jetzt auch mit ":" als Trenner und kann IBAN/BIC extrahieren
- NEW: 0481 HVB-Problematik (siehe auch Change-Id 0459) - alle PIN/TAN-Konfigurationen anzeigen, wenn keine passende gefunden wurde - siehe <http://www.onlinebanking-forum.de/forum/topic.php?p=121430#real121430>
- NEW: 0480 Zeilenumbrüche im Verwendungszweck bei der Suche ignorieren - siehe <http://www.onlinebanking-forum.de/forum/topic.php?t=17348>
- NEW: 0479 [BUGZILLA 1510](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1510) - Parser fuer SEPA-Tags und Tag SVWZ on-the-fly extrahieren und als Verwendungszweck anzeigen, wenn es gefunden wird
- NEW: 0478 Leerzeichen im Verwendungszweck auch bei Suchbegriff in Kategorie ignorieren (aber nur, wenn es kein Regex ist)
- BUG: 0477 Im Kalender wurde bei wiederholten Aufträgen ggf. die letzte Wiederholung nicht angezeigt, wenn das Intervall in diesem Monat endete
- NEW: 0476 Leerzeichen im Verwendungszweck bei der Suche ignorieren - siehe <http://www.onlinebanking-forum.de/forum/topic.php?t=17348>
- NEW: 0475 IBAN von fälligen Aufträgen in Synchronisationsaufgaben und im TAN-Dialog anzeigen
- BUG: 0474 [BUGZILLA 1682](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1682) - Einnahmen/Ausgaben: Endsaldo falsch berechnet, wenn keine Umsätze im Auswertungszeitraum
- NEW: 0473 [BUGZILLA 1679](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1679) - Zeitraum nicht mehr zurücksetzen, stattdessen Start/Ende auf den den ausgewählten Zeitraum zurücksetzen. Sonst werden ALLE Umsätze geladen
- BUG: 0472 [BUGZILLA 1679](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1679) - Zeitraum wurde bei Klick auf "Zurücksetzen" nicht zurückgesetzt, Start/Ende aber schon
- CHG: 0471 Keine Vorauswahl des Verfahrens mehr bei der Erstellung eines neuen Bankzugangs. Irritierte User.
- NEW: 0470 Prüfung des SEPA PAIN-Typs beim Import von SEPA-XML-Dateien. Siehe <https://github.com/willuhn/hibiscus/pull/11>
- NEW: 0469 Aktualisierte englische Sprach-Bundles von Christian
- NEW: 0468 Anzeige des zugehörigen Auftrages im TAN-Dialog
- NEW: 0467 [BUGZILLA 1661](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1661) - Export der Umsätze mehrerer Kategorien
- BUG: 0466 [BUGZILLA 1672](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1672) - Einnahmen/Ausgaben: Von/Bis Cursor springt unter Windows an Anfang des Eingabefeldes
- NEW: 0465 IBAN beim Speichern immer in Grossbuchstaben umwandeln, damit auch bei importierten Aufträgen immer gültige Buchstaben drin stehen.
- NEW: 0464 [BUGZILLA 1661](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1661) - Export der Umsätze einer Kategorie
- NEW: 0463 [Neue HBCI4Java-Version](https://github.com/willuhn/hbci4java/commit/a9132895c1fa9c5da59a572ffa254c8a000e2847)
- NEW: 0462 [Neue HBCI4Java-Version](https://github.com/willuhn/hbci4java/commit/efbea86e815361fff1cb7a9c2b0ff7d5ad7a87a1)

### Hibiscus 2.6.14 (21.09.2015) { #hibiscus_2614_21092015 }

- NEW: 0461 [Neue HBCI4Java-Version](https://github.com/willuhn/hbci4java/commit/0e0fddca0e432d6d97d30bd2c01aafae57eae158)
- CHG: 0460 Auswahlfeld für Batch-Booking umbenannt
- **NEW: 0459 Bei mehreren möglichen PIN/TAN-Konfigurationen nur die plausiblen (gleiche BLZ) anzeigen**
- NEW: 0458 Im Fortschrittsfenster bei der Synchronisierung in Loglevel INFO weniger Ausgaben loggen
- NEW: 0457 HBCI-Medium in Verfahren umbenannt
- NEW: 0456 Aktualisierte englische Sprach-Bundles von Christian
- BUG: 0455 Passport-Auswahl war auch bei Nicht-HBCI-Backend Pflicht
- NEW: 0454 HBCI-Passports nur bei Auswahl des HBCI-Backends anbieten
- NEW: 0453 [Neue HBCI4Java-Version](https://github.com/willuhn/hbci4java/commit/e3b6bb9b6e64b7549175f579451ba4f46708357e)
- **CHG: 0452 IBAN-Formatierung nur durchführen, wenn Text wie IBAN aussieht**
- NEW: 0451 [Neue HBCI4Java-Version](https://github.com/willuhn/hbci4java/commit/203df0528dca0be48f39f415ef86b298ce4e07d8)
- NEW: 0450 Aktualisiertes englisches Sprach-Bundle von Christian
- NEW: 0449 Saldo des Kontos als Start-/Endwert in Einnahmen/Ausgaben verwenden, wenn keine Buchungen vorhanden sind - siehe <http://www.onlinebanking-forum.de/forum/topic.php?t=19225>
- NEW: 0448 Englisches Sprach-Bundle von Christian
- NEW: 0447 [Neue HBCI4Java-Version](https://github.com/willuhn/hbci4java/commit/6dec132ce507c54243d96cb1256e025ff57dd645) - die Sparkassen haben offensichtlich alle auf FinTS3 umgestellt!
- NEW: 0446 [Neue HBCI4Java-Version](https://github.com/willuhn/hbci4java/commit/baf3cdfc55e02146c3734ba3c864094eb22f088a) - neue Consors-URL
- NEW: 0445 Sicherstellen, dass CheckOfflineUmsatzMessageConsumer NACH OfflineSaldoMessageConsumer ausgefuehrt wird
- **NEW: 0444 [BUGZILLA 1633](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1633) - ALT+S als Shortcut zum Speichern in allen Dialogen mit "Speichern"-Button**
- BUG: 0443 Folgefehler von BUGZILLA 1283 - unabhängig vom Auftragsstatus wurde immer mit Fehler abgebrochen
- BUG: 0442 [BUGZILLA 1283](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1283) - Beim Sync-Abbruch mittendrin konnte es passieren, dass die bis dahin ausgeführten Aufträge nicht als ausgeführt markiert wurden.
- CHG: 0441 Überlange Textschlüssel (über 3 Zeichen) beim Umsatzabruf ignorieren (die OLB liefert bei einigen Konten sowas)
- NEW: 0440 [Neue HBCI4Java-Version](https://github.com/willuhn/hbci4java/commit/9b15c05dbbf370fd4659dc235ef443ae80e9ea78)
- **NEW: 0439 [BUGZILLA 1093](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1093) - Ungelesen-Markierung in der Navigation endlich auch für überfällige Aufträge**
- NEW: 0438 [Neue HBCI4Java-Version](https://github.com/willuhn/hbci4java/commit/06341e2cf42cd1d74553a7707c561fd67a6ecdaa)
- BUG: 0437 Ungelesen-Markierung funktionierte durch Änderung 0435 nicht mehr
- NEW: 0436 [Neue HBCI4Java-Version](https://github.com/willuhn/hbci4java/commit/a329b2773edcde5699219751b7539a4ebb38bf64)
- **NEW: 0435 Element "Umsätze" in der Navigation in die oberste Ebene verschoben, damit das besser gefunden wird.**
- **NEW: 0434 Alte Ansicht "Alle Umsätze des Kontos" entfernt - leitet jetzt auf "Auswertungen→Umsätze" mit Filter auf dieses Konto weiter. Die Auswertung ist erheblich flexibler als die alte Ansicht**
- NEW: 0433 [Neue HBCI4Java-Version](https://github.com/willuhn/hbci4java/commit/45cdf716c997865f049e99c34d53eeaef4748218)
- NEW: 0432 Neue obantoo-Version 2.1.12
- NEW: 0431 Warnhinweis anzeigen, wenn SEPA-Termin-Überweisungen gelöscht werden sollen, die bereits an die Bank übertragen wurden
- **NEW: 0430 chipTAN-Tester (zu finden im Menu unter Erweitert→chipTAN-Generator testen...)**

### Hibiscus 2.6.12 (01.03.2015) { #hibiscus_2612_01032015 }

- NEW: 0429 Neue obantoo-Version 2.1.11
- BUG: 0428 Fehler beim Parsen von MT940-Dateien - siehe <http://www.onlinebanking-forum.de/forum/topic.php?t=18677>
- BUG: 0427 [BUGZILLA 1611](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1611) - Zeilenumbrüche aus Umsatz-Attributen entfernen, die da nicht enthalten sein sollten
- BUG: 0426 [BUGZILLA 1610](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1610) - Neue HBCI4Java-Version <https://github.com/willuhn/hbci4java/commit/7d858fc4b383dcca5937aa6dc1280ed1ebf8949d>
- NEW: 0425 Weitere Purpose-Codes hinzugefügt - siehe <http://www.onlinebanking-forum.de/forum/topic.php?p=114627#real114627>
- NEW: 0424 SEPA Purpose Codes jetzt auch bei Daueraufträgen
- NEW: 0423 Automatische Vervollständigung von Konto/BLZ nach Eingabe von IBAN/BIC auch im Adressbuch
- NEW: 0422 [BUGZILLA 1605](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1605) - Automatische Vervollständigung von Konto/BLZ in Kontodetails nach Eingabe von IBAN/BIC
- BUG: 0421 [BUGZILLA 1604](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1604) - Anzahl der Monate in "Umsätze nach Kategorien" auf 1200 (=100 Jahre) begrenzen
- NEW: 0420 Purpose-Code "NOWS" hinzugefügt - siehe <http://www.onlinebanking-forum.de/forum/topic.php?t=18571>
- CHG: 0419 Prüfen, dass in Name des Auftraggebers und Auftragnehmers nicht nur ein Leerzeichen steht. Siehe Mail vom Bank-Verlag vom 16.01. - denen war das bei einigen Kunden aufgefallen
- BUG: 0418 Nullpointer-Exception, wenn man in Einnahmen/Ausgaben das Start- oder End-Datum entfernt hat
- NEW: 0417 [BUGZILLA 1599](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1599) - Alphanumerische Zeichen in Auswertungen→Umsätze bei Gegenkonto Nummer und BIC/BLZ zulassen
- BUG: 0416 Zeilenumbruch zuviel in MT940-Export - führte zu Fehler bei erneutem Import
- NEW: 0415 Aktualisierte obantoo-Version 2.1.9 (Mail von Heiner vom 05.01.2015)
- NEW: 0414 Automatisches Mitwandern des Zeitraumes (insofern Von/Bis-Datum nicht manuell vom Benutzer geändert werden) - siehe <http://www.onlinebanking-forum.de/forum/topic.php?p=113598#real113598>
- NEW: 0413 Automatisches Abrufen der TAN-Medienbezeichnungen von der Bank und Auswahldialog entsprechend vorbefüllen. Wenn zum Bankzugang nur eine TAN-Medienbezeichnung hinterlegt ist, wird diese automatisch und ohne weitere Rückfrage verwenden. Neue HBCI-Version <https://github.com/willuhn/hbci4java/commit/6d6831cfa7e4230fb64f90cf89abc688423fa276>
- NEW: 0412 Methoden-Signaturen in AbstractHBCIJob von Package-private auf protected geändert, damit Sync-Plugins von Dritt-Anbietern von der Klasse ableiten können.

### Hibiscus 2.6.11 (22.12.2014) { #hibiscus_2611_22122014 }

- NEW: 0411 Neue obantoo-Version 2.1.9
- BUG: 0410 Sortierung nach Monat in Sparquote korrigiert (war seit BUGZILLA 1587 falsch)
- NEW: 0409 Nicht mehr nachfragen, wenn eine Adresse bereits im Adressbuch ist sondern diese überspringen
- NEW: 0408 Neue HBCI4Java-Version <https://github.com/willuhn/hbci4java/commit/5febbbba6d780c6a11f7bcf64e066a2b3cb6bb68>
- NEW: 0407 [BUGZILLA 1587](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1587) - Export der Sparquote als CSV-Datei
- BUG: 0406 [BUGZILLA 1585](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1585) - Ende-Datum einer Wiederholung auf Tagesende setzen, um sicherzustellen, dass der Termin im Laufe dieses Tages noch gilt
- NEW: 0405 [BUGZILLA 1470](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1470) - Support für SEPA Purpose-Codes
- NEW: 0404 Support für erweiterte Sync-Optionen jetzt auch im HBCI-Backend
- NEW: 0403 Neue HBCI4Java-Version <https://github.com/willuhn/hbci4java/commit/a98560e03816bf8ad2399111506d1c7585d282ae>
- NEW: 0402 Fehler in Prüfziffern-Methode 51c - siehe <https://github.com/willuhn/hbci4java/commit/ba4a91c7064ba6d4f6e30767cc93d2a977768da4>
- NEW: 0401 Beim "als geprüft markieren" eine Option anbieten, um dynamische Umsatzkategorien hierbei fest zuzuordnen
- NEW: 0400 Support für alternative Synchronize-Jobs im selben Backend mittels Account-Types.
- NEW: 0399 Bei der Auto-Formatierung einer IBAN wurde nur der erste Buchstabe groß geschrieben
- NEW: 0398 Summen der Beträge der markierten Zeilen nicht nur bei Umsätzen anzeigen sondern auch bei Aufträgen
- NEW: 0397 Logik des Lastschrift-Merge in separate Klasse ausgelagert, damit das von JVerein besser genutzt werden kann.
- NEW: 0396 Neue obantoo-Version 2.1.8
- CHG: 0395 Alten IZV-Zahlungsverkehr in Archiv verschoben
- NEW: 0394 Optional konfigurierbares Zugangsverfahren (SynchronizeBackend) pro Konto

### Hibiscus 2.6.10 (18.10.2014) { #hibiscus_2610_18102014 }

- CHG: 0393 Im Adressbuch die Sammel-Aufträgen von/an diese Adresse auf Anzeige der SEPA-Aufträge umgestellt
- BUG: 0392 ChipTAN-Dialog wurde zu breit angezeigt und konnte nicht verkleinert werden
- BUG: 0391 Datenbank-Update 0055 konnte auf Postgres nicht ausgeführt werden
- BUG: 0390 [BUGZILLA 1569](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1569) - IBANs aus unbekannten Ländern tolerieren

### Hibiscus 2.6.9 (07.10.2014) { #hibiscus_269_07102014 }

- BUG: 0389 [BUGZILLA 1567](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1567) - BPD-Auto-Expiry konnte zu Problemen bei Banken führen, die keinen anonymen BPD-Abruf unterstützen
- NEW: 0388 [BUGZILLA 1565](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1565) - DPI-Zahl jetzt per Customizing konfigurierbar, maximale Breite von Flicker-Code verdreifacht
- BUG: 0387 Verwendungszweck wurde nicht vervollständigt - siehe <http://www.onlinebanking-forum.de/forum/topic.php?t=18087&page=last#last_post>
- CHG: 0386 Bei der Erstellung von INI-Briefen nur noch das HBCI4Java/Hibiscus-Format anbieten. Das RDH2-Format unterstützen wir nicht komplett.
- NEW: 0385 Automatische Vervollständigung der BIC bei Eingabe der IBAN
- NEW: 0384 Umfangreichere Prüfung der IBAN bei der Eingabe mittels obantoo. Detailliertere Fehlermeldungen.
- NEW: 0383 GV-spezifische PAIN-Versionen berücksichtigen. Siehe <http://www.onlinebanking-forum.de/forum/topic.php?t=18038&page=last#last_post>
- NEW: 0382 Beim Import eines Datenbank-Backups die Meldungen der Protokolle nur mit DEBUG-Level loggen. Dort dürfen Fehler auftreten, denn beim Import der Datei werden vorher die Konten importiert. Und deren Anlage führt auch bereits zur Erstellung von Protokollen, deren IDs dann im Konflikt zu diesen hier stehen.
- NEW: 0381 BPD-Auto-Expiry - siehe <https://github.com/willuhn/hbci4java/commit/9183772c20240aeb75a5710ba28abc4a2d81fba8>
- NEW: 0380 Anzeigen/Löschen der BPD jetzt auch bei Chipkarte
- NEW: 0379 Support für SEPA-Umbuchungen
- NEW: 0378 SEPA-Lastschrift-Art automatisch auf CORE setzen, wenn es nicht angegeben wurde (z.Bsp. wenn die Daten als Hibiscus-XML importiert wurden)
- NEW: 0377 Moegliche NullpointerException, wenn man SEPA-Daueraufträge abruft aber gar keine eingerichtet sind.
- NEW: 0376 Neue obantoo-Version 2.1.7

### Hibiscus 2.6.8 (04.08.2014) { #hibiscus_268_04082014 }

- NEW: 0375 Neue obantoo-Version 2.1.6
- NEW: 0374 Verwendungszweck auf bei Sammelauftragsbuchungen nicht mehr Pflicht
- NEW: 0373 Support für Payment-Information ID
- NEW: 0372 Neue obantoo-Version 2.1.5
- NEW: 0371 Neue HBCI4Java-Version - Verwendungszweck ist jetzt optional. Siehe <http://www.onlinebanking-forum.de/forum/topic.php?t=17870&page=last#last_post> - Ausserdem: String "hbci4java-" aus SEPA-Message-ID entfernt. Das sieht unschoen aus, wenn es auf dem Kontoauszug mit erscheint.
- NEW: 0370 [BUGZILLA 1538](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1538) - Sparquote: Auswahl des Stichtags und der Monate speichern
- BUG: 0369 Startseite nach der Synchronisierung neu laden um neu eingetroffene Nachrichten sofort anzuzeigen. Siehe <http://www.onlinebanking-forum.de/forum/topic.php?t=17376&page=last#last_post>
- BUG: 0368 [BUGZILLA 1537](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1537) - Check auf Offline-Konto beim Anlegen automatischer Gegenkonten war falsch
- BUG: 0367 Anzeige der nächsten Zahlung in Detailansicht eines Dauerauftrages war falsch (bezog sich nicht auf heute sondern auf das Datum der ersten Zahlung)
- NEW: 0366 IBAN formatiert anzeigen (in Vierer-Gruppen)
- NEW: 0365 Beim Senden einer DA-Aenderung direkt im Anschluss automatisch auch nochmal die Dauerauftraege abrufen, um die Aenderungen gleich abzugleichen. Siehe <http://www.willuhn.de/blog/index.php?/archives/695-Hibiscus-2.6.7-ist-da!.html#c2109>
- NEW: 0364 Default-HBCI-Version pro Kartenleser-Preset. Wird fuer RDH-Kartenleser gebraucht, weil dort typischerweise FinTS3 verwendet wird statt HBCI 2.1 wie bei DDV-Kartenlesern.
- CHG: 0363 Entfernung von altem Migrationscode
- BUG: 0362 Bugfixes bei RDH-Chipkarten (Parameter Entry-Index wurde ignoriert)
- NEW: 0361 Spendenfunktion auf SEPA umgestellt
- NEW: 0360 [BUGZILLA 1529](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1529) - Syntax-Fehler im Postgres SQL-Script

### Hibiscus 2.6.7 (17.06.2014) { #hibiscus_267_17062014 }

- NEW: 0359 Bugfixing Creditor-ID bei Import von SEPA-XML
- NEW: 0358 Bugfixes bei RDH-Chipkarten
- NEW: 0357 Import von SEPA-Einzel- und Sammel-Lastschriften aus SEPA-XML
- NEW: 0356 Neue obantoo-Version 2.1.2
- NEW: 0355 [BUGZILLA 1484](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1484) - Import von SEPA-Einzel- und Sammel-Überweisungen aus SEPA-XML
- NEW: 0354 Neue Exporter-Infrastruktur fuer SEPA-Auftraege, Umstellung des bisherigen Exports von SEPA-Aufträgen auf den Standard-Export-Mechanismus von Hibiscus.
- NEW: 0353 Erweiterte SEPA-Zeichen (insb. Umlaute) in Daueraufträgen erlauben.
- NEW: 0352 Neue HBCI4Java-Version (falsches Encoding beim Parsen des SEPA-XML), Stand <https://github.com/willuhn/hbci4java/commit/90e5b37791643a91f9943db27f6f9b9f778af9c2>
- NEW: 0351 [BUGZILLA 1266](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1266) - Unterstützung für SEPA-Daueraufträge
- NEW: 0350 Neue HBCI4Java-Version (Unterstützung für SEPA-Bezeichner in VWZ), Stand <https://github.com/willuhn/hbci4java/commit/9cf329c3d4eb22ed97aa8c4f120b6a70a414dff7>
- NEW: 0349 Experimentelle Unterstützung für Kartenleser-Preset "RDH-Karte via PC/SC-Kartenleser"

### Hibiscus 2.6.6 (04.05.2014) { #hibiscus_266_04052014 }

- NEW: 0348 Detailansicht der Konten überarbeitet - mehr Platz für Umsätze und Saldoverlauf
- BUG: 0347 [BUGZILLA 1512](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1512) - Quartal in Zeitraum-Preset ein Monat zu lang
- NEW: 0346 HBCI-Version "2.2" nicht mehr anbieten (es sei denn, sie wurde vorher explizit ausgewählt). <http://www.onlinebanking-forum.de/forum/topic.php?p=106066#real106066>
- BUG: 0345 Fehlermeldung über fehlendem Schreibzugriff beim Erstellen eines INI-Briefes wurde nicht angezeigt. <http://www.onlinebanking-forum.de/forum/topic.php?p=106085#real106085>
- NEW: 0344 Unterstützung für Suchbegriffe in Umsätze nach Kategorie
- NEW: 0343 Zeitraum-Presets auch in Umsätze nach Kategorie und in Einnahmen/Ausgaben
- NEW: 0342 Erster Code für Zeitraum-Presets
- BUG: 0341 Beim Einreichen von Aufträgen via XML-RPC/SOAP konnte es zu einer "java.lang.ArithmeticException: Rounding necessary" kommen
- NEW: 0340 Benutzer- und Kundenkennung bei PIN/TAN und Schlüsseldatei änderbar. <http://www.onlinebanking-forum.de/forum/topic.php?t=16263>
- NEW: 0339 [BUGZILLA 1473](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1473) - Support für das automatische Anlegen von Gegenbuchungen auf Offline-Konten für SEPA-Buchungen
- NEW: 0338 Textsuche in Verwendungszwecken von Umsätzen nicht an Wortgrenze/Leerzeichen stoppen. <http://www.onlinebanking-forum.de/forum/topic.php?t=17348>
- NEW: 0337 [BUGZILLA 1503](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1503) - Zusammenführen von SEPA-Überweisungen zu Sammelaufträgen. War schon implementiert. Nur der Menupunkt fehlte noch.
- CHG: 0336 Druck von SEPA-Einzelaufträgen überarbeitet
- NEW: 0335 Neue HBCI4Java-Version, Stand <https://github.com/willuhn/hbci4java/commit/b788aadcc03df5d8d84ac84010e0211b07c3ab68>

### Hibiscus 2.6.5 (01.04.2014) { #hibiscus_265_01042014 }

- BUG: 0333 IZV-Sammelaufträge konnten nicht mehr ausgeführt werden. Fehlermeldung "ungültiger Indikator für Binärdatenformat: 0"
- NEW: 0332 Creditor-ID auf Plausibilität prüfen, Neue HBCI4Java-Version, Stand <https://github.com/willuhn/hbci4java/commit/31e9842347aa13893a252bad54d6a7ee8e4789cd>
- NEW: 0331 SEPA-Batchbook-Modus in Sammelaufträgen auswählbar
- NEW: 0330 Neue HBCI4Java-Version, Stand <https://github.com/willuhn/hbci4java/commit/1c14431d172697b1afd06c9f936aafa028cf24da>
- NEW: 0329 Support für Checkboxen in erweiterten Sync-Optionen von Offline-Konten
- NEW: 0328 Beim Ändern der HBCI-Version in einer PIN/TAN-Config das Neuladen der BPD forcieren. Siehe <http://www.onlinebanking-forum.de/forum/topic.php?t=17285&highlight=&page=last#last_post>
- NEW: 0327 Vervollständigen des Verwendungszweck bei Auswahl einer Adresse in SEPA-Aufträgen basierend auf vorherigen Zahlungen an diese Adresse
- NEW: 0326 Tolerieren von kaputten MT940-Daten (Zeile, die mit "-:61:" beginnt). Das "-" ist da eigentlich nicht erlaubt, einige Banken senden das aber so.
- NEW: 0325 Unterstützung für SEPA-Sammelüberweisungen

### Hibiscus 2.6.4 (09.03.2014) { #hibiscus_264_09032014 }

- NEW: 0324 [BUGZILLA 1419](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1419) - Unterstützung für SEPA-Termin-Überweisungen
- NEW: 0323 Export von SEPA-Sammellastschriften im PAIN-XML-Format
- NEW: 0322 HTML-Export für SEPA-Sammellastschriften
- NEW: 0321 XML-Export und -Import für SEPA-Sammellastschriften
- NEW: 0320 Support für Suche in SEPA-Sammellastschriften
- NEW: 0319 Druck-Support für SEPA-Sammellastschriften
- NEW: 0318 Funktion zum Zusammenfassen von SEPA-Einzellastschriften zu ein oder mehreren SEPA-Sammelaufträgen
- NEW: 0317 Beta-Markierung bei SEPA-Sammellastschriften entfernt
- NEW: 0316 Neue HBCI4Java-Version, Stand, <https://github.com/willuhn/hbci4java/commit/04ec58ac90510aae6707643a05acb536b1f0e9c3>
- NEW: 0315 Neue HBCI4Java-Version, Stand, <https://github.com/willuhn/hbci4java/commit/92443f340bb5fa5cc96f713b7e4a4dde1d40b0a0>
- NEW: 0314 Allererster Code für SEPA-Sammellastschriften

### Hibiscus 2.6.3 (23.02.2014) { #hibiscus_263_23022014 }

- NEW: 0313 Kontroll-Buttons in Flicker-Dialog oberhalb des Flicker-Codes anzeigen, damit man die besser bedienen kann, während man den TAN-Generator an den Bildschirm hält.
- NEW: 0312 Neue HBCI4Java-Version, Stand <https://github.com/willuhn/hbci4java/commit/bc2108ad8dabe468e3fca314c4314d63d9a036ef>
- NEW: 0311 Neue obantoo-Version 2.1.1
- NEW: 0310 Neue HBCI4Java-Version, Stand <https://github.com/willuhn/hbci4java/commit/cd130fb06e910f915ea3c5feab1376006ca88131>
- BUG: 0309 [BUGZILLA 1477](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1477) - Parameter "Index des HBCI-Zugangs" wurde bei PCSC-Kartenlesern nicht gespeichert und Parameter "PIN-Eingabe über Tastatur" war nicht auswählbar. Beide Index-Parameter geändert in Spinner (war vorher Freitext)
- NEW: 0308 Überlange Verwendungszwecke (mehr als 35 Zeichen) beim Umsatz-Abruf auf maximal erlaubte Länge umbrechen
- NEW: 0307 Abgerufene Vormerkbuchungen gegen alle in der DB vorhanden abgleichen. Andernfalls könnten alte in der DB liegen bleiben.
- BUG: 0306 Umsatzliste des Kontos: Beim Eintreffen neuer Umsätze zusätzlich Konto checken
- NEW: 0305 Neue HBCI4Java-Version, Stand <https://github.com/willuhn/hbci4java/commit/b4694672b9feadfc6ff17e8810e6482cb7d80113>
- NEW: 0305 Leerzeichen in Mandate-ID nicht zulassen
- NEW: 0304 Neue HBCI4Java-Version, Stand <https://github.com/willuhn/hbci4java/commit/bdc1e61c4a6f5f16d9c756b175768ef1482b9d19>
- NEW: 0303 Neue HBCI4Java-Version, Stand <https://github.com/willuhn/hbci4java/commit/6c4c642949aee1dafec835689e1db9f3241548dd>
- NEW: 0302 Neue HBCI4Java-Version, Stand <https://github.com/willuhn/hbci4java/commit/e87f5a8186acf55e80da7effca0f6d82554bbb33>
- NEW: 0301 Bei der Ermittlung des Merge-Window auch die Vormerkbuchungen berücksichtigen. Siehe 0293.
- NEW: 0300 Tracen der HBCI-Kommunikation unabhängig vom Log möglich. Die HBCI-Prptokolle können im Menu über Hibiscus→Erweitert gespeichert werden
- BUG: 0299 [BUGZILLA 1458](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1458) - Enum falsch aufgelöst in org.kapott.hbci.sepa.jaxb.pain_008_002_02.LocalInstrumentSEPACode.B2B
- CHG: 0298 Alte Konfiguration der Sicherheitsmedien unter Hibiscus→Einstellungen entfernt, wurde durch "Bankzugänge" in der Navi abgelöst
- NEW: 0297 [BUGZILLA 1272](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1272) - Shortcuts für neue SEPA-Überweisung/-Lastschrift im Menu (löst die für die IZV-Überweisung/-Lastschrift ab)

### Hibiscus 2.6.2 (09.01.2014) { #hibiscus_262_09012014 }

- NEW: 0296 Neue HBCI4Java-Version, Stand <https://github.com/willuhn/hbci4java/commit/2ad509db2cbad2079efad8759ecb490f96b05eab>
- NEW: 0295 Konten immer gleich sortieren - erst nach Kategorie, dann nach BLZ, dann Konto, dann Bezeichnung
- NEW: 0294 Support für Addon-Optionen von Scripting-Konten
- NEW: 0293 Beginn des Merge-Window nicht mehr hart basierend auf dem Datum des letzten Abrufes ermitteln sondern basierend auf dem ältesten zurückgemeldeten Umsatz (insofern ermittelbar). Damit kommt es nicht zu Umsatz-Dopplern wenn die Bank beim Umsatz-Abruf das Start-Datum ignoriert und sehr alte Umsaetze liefert, die ausserhalb des Merge-Window (letzter Abruf minus 30 Tage) liegen
- NEW: 0292 Neue HBCI4Java-Version mit Berücksichtigung für "cannationalacc" (<https://github.com/willuhn/hbci4java/commit/1117898c8a5fc9fe203860046ce7021fd7c1ce05>)
- BUG: 0291 Wenn aus den Kontodetails den Button "Alle Umsaetze" klickt und dort Umsätze abruft, wurden die nicht live hinzugefügt. Siehe <http://www.onlinebanking-forum.de/forum/topic.php?t=16672>

### Hibiscus 2.6.1 (30.12.2013) { #hibiscus_261_30122013 }

- BUG: 0290 [BUGZILLA 1446](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1446) - beim erneuten Öffnen einer Überweisung war u.U. fälschlicherweise das Default-Konto vorausgewählt
- NEW: 0289 Druck-Button auch in Detailansicht eines Umsatzes anzeigen
- NEW: 0288 Vormerkbuchungen beim Export nach CSV, HTML und PDF kenntlich machen
- CHG: 0287 "Kontoauszug" umbenannt in "Umsätze" - siehe <http://www.onlinebanking-forum.de/forum/topic.php?t=16617>
- CHG: 0286 Changeset 0273 wieder rückgängig gemacht - ist sicherer so, damit nicht versehenltich jemand eine Überweisung absendet
- NEW: 0285 [BUGZILLA 1442](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1442) - gruppierte Darstellung der IBAN in Bestätigungsdialog von SEPA-Überweisung und -Lastschrift
- BUG: 0284 Export von SEPA-Lastschriften in PAIN-XML schlug u.U. fehl - siehe <http://www.onlinebanking-forum.de/forum/topic.php?t=16600>

### Hibiscus 2.6.0 (18.12.2013) { #hibiscus_260_18122013 }

- BUG: 0283 [BUGZILLA 1437](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1437) - Beim Erstellen von SEPA-Aufträgen aus dem Adressbuch oder aus einem Umsatz heraus wurde Kto/BLZ statt BIC/IBAN übernommen
- NEW: 0282 Bei IBANs die ersten beiden Buchstaben automatisch gegen Grossbuchstaben ersetzen
- NEW: 0281 Neue HBCI4Java-Version - <https://github.com/willuhn/hbci4java/pull/14>
- NEW: 0280 [BUGZILLA 1431](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1431) - Kleinbuchstaben in BIC automatisch gegen Gross-Buchstaben ersetzen
- NEW: 0279 IBAN-Dialog nicht-modal, damit man BIC und IBAN rauskopieren kann
- NEW: 0278 Neue HBCI4Java-Version
- NEW: 0277 Beim Anlegen einer neuen PIN/TAN-Config sofort den Dialog für die Benutzerdaten öffnen, spart den zusätzlichen Klick auf "Neue Config"
- **NEW: 0276 Batch-SEPA-Konvertierung von Adressen (Rechtsklick in Adressliste "Nach SEPA konvertieren..."**
- NEW: 0275 Bei Chipkarte per Default jetzt FinTS3 statt HBCI 2.1 verwenden, wenn keine Version ermittelbar oder explizit angegeben
- NEW: 0274 Bei PIN/TAN per Default jetzt FinTS3 statt HBCI+ verwenden, wenn keine Version ermittelbar oder explizit angegeben
- NEW: 0273 Sync-Optionen künftig für alles (ausser Daueraufträge abrufen) per Default aktiv
- NEW: 0272 Neue obantoo-Version 2.0.9 (2.0.8 enthielt eine kaputte BLZ.txt)
- NEW: 0271 Neues Build von HBCI4Java mit zusammengefassten Generatoren für CORE/COR1/B2B Lastschrift via "getPainJobName"
- NEW: 0270 Neue obantoo-Version 2.0.8
- **NEW: 0269 Behandlung des 3072-Rückmelde-Codes von GAD-Banken für die Übermittlung geänderter Anmelde-Daten**
- NEW: 0268 Neue obantoo-Version 2.0.7
- NEW: 0267 Neue obantoo-Version 2.0.5
- NEW: 0266 [BUGZILLA 1245](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1245) - Lastschrift-Art (CORE, COR1, B2B) sowie Fälligkeitstermin auswählbar
- **NEW: 0265 [BUGZILLA 1245](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1245) - Erster Support für SEPA-Lastschriften - [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/664-Hibiscus-Erster-Code-fuer-SEPA-Lastschriften.html)**
- NEW: 0264 Kontoauszüge: Option "Nur ungeprüfte Umsätze anzeigen" persistent speichern, nicht nur für die Session
- NEW: 0263 [BUGZILLA 1393](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1393) - In neueren SEPA-Versionen als "SEPA-Descriptor" die URN senden
- NEW: 0262 In SEPA nicht zulässige Sonderzeichen im Inhabernamen des eigenen Kontos beim Versand einer SEPA-Überweisung ersetzen
- NEW: 0261 [BUGZILLA 1265](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1265) - Support für End-to-End ID in SEPA-Überweisungen
- BUG: 0260 [BUGZILLA 1396](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1396) - Hinweistext geändert, dass nur die BIC wurde vervollständigt wurde
- BUG: 0259 [BUGZILLA 1395](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1395) - Wenn Adressbuch-Eintrag nur IBAN hat, dann nicht zusätzlich nach Konto/BLZ in Umsätzen suchen
- **NEW: 0258 [BUGZILLA 1368](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1368) - Support für die pain-Versionen 001.001.02, 001.002.02, 001.002.03, 001.003.03 - [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/660-Hibiscus-Neue-Pain-Versionen-fuer-SEPA-UEberweisungen.html)**
- NEW: 0257 [BUGZILLA 1362](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1362) - Feature "Standardkonto" entfernt. Seit sich das Kontoauswahlfeld das zuletzt ausgewählte Konto merken kann, kollidiert das regelmäßig mit dem Standardkonto. Siehe auch <http://www.onlinebanking-forum.de/forum/topic.php?p=93624#93624>
- BUG: 0256 Dauerauftrag - nächste Zahlung: Als Valuta nicht das aktuelle Datum nehmen sondern den ersten Ausführungstermin. Beim Anlegen von neuen Daueraufträgen weit in der Zukunft ist der nächste Termin sonst zu früh
- NEW: 0255 Deutsche Bank Ludwigshafen (BLZ 54570024) zu Deutsche-Bank-Rewriter hinzugefügt
- NEW: 0254 Spalte "Notiz" auch in "Umsätze nach Kategorien" anzeigen
- BUG: 0253 [BUGZILLA 1381](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1381) - Umsatz-Doppler wenn lokal und bei Bank je MEHRERE identische Umsätze vorliegen
- NEW: 0252 [BUGZILLA 789](https://www.willuhn.de/bugzilla/show_bug.cgi?id=789) - Saldo beim Export von Umsätzen ausblendbar
- BUG: 0251 ClassCastException (hatte keine weiteren Folgen - wurde nur geloggt)
- BUG: 0250 [BUGZILLA 879](https://www.willuhn.de/bugzilla/show_bug.cgi?id=879) - Eingabefelder in Lastschrift+Überweisung wurden nach Ausführung nicht unmittelbar auf readonly gesetzt
- NEW: 0249 Übernehmen der Warnungen von nicht ausgeführten Auftägen in einem Sammler
- **NEW: 0248 Erster Support für PCSC-Kartenleser. Plus: Kartenleser-Preset für pcsc-ctapi-wrapper basierende Kartenleser - [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/655-Hibiscus-PCSC-Support-funktioniert.html)**
- NEW: 0247 Neue obantoo-Version 2.0.3
- BUG: 0246 [BUGZILLA 1362](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1362) - Standard-Konto kam nicht mehr zu Anwendung, wenn in KontoInput "setRememberSelection" verwendet wurde. Ausserdem: In Auftragserstellung Konto aus vorheriger Liste vorauswählen
- NEW: 0245 Svens Patch (vom 12.05.2013) für die Auswertung der Konto-Gruppen in Auswertungen und Listen  - [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/647-Hibiscus-Support-fuer-Konto-Gruppen-in-Listen-und-Auswertungen.html)
- NEW: 0244 [BUGZILLA 1358](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1358) - Encoding beim CSV/HTML-Export konfigurierbar
- NEW: 0243 [BUGZILLA 1138](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1138) - Unterkategorien in Chartverlauf berücksichtigen, Patch von Felix
- NEW: 0242 [BUGZILLA 1356](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1356) - Combobox mit Konten auch aktualisieren, wenn z.Bsp. der Name geändert wird
- BUG: 0241 [BUGZILLA 1355](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1355) - StringIndexOutOfBoundsException beim Ermitteln der IBAN
- NEW: 0240 Erster Code für Konto-Gruppen. Dienen erstmal nur der Übersicht in der Liste, werden in Auswertungen noch nicht unterstützt - [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/645-Hibiscus-Erster-Code-fuer-Konto-Gruppen.html)
- NEW: 0239 IBAN/BIC im Adressbuch und bei Konten automatisch vervollständigen, wenn Kto/BLZ vorhanden
- **NEW: 0238 IBAN-Rechner im Menu unter "Erweitert" - [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/644-Hibiscus-Integrierter-IBAN-Rechner.html)**
- NEW: 0237 neue HBCI4Java Version mit kleinem IBAN-Rechner
- NEW: 0236 Ausdruck von Einzelaufträgen etwas platzsparender und ohne Seitennummer unten rechts
- NEW: 0235 [BUGZILLA 1346](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1346) Sync-fähige Offline-Konten in Kontoauswahl der Sync-Optionen anbieten
- **NEW: 0234 [BUGZILLA 1018](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1018) Neues Synchronize-Backend für Scripting - [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/641-Javascript-Support-in-der-Hibiscus-Synchronisierung.html)**
- NEW: 0233 [BUGZILLA 1346](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1346) Umbau des HBCI-Backends auf ein generisches Synchronize-Backend - [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/639-Hibiscus-Konten-Synchronisierung-intern-umgebaut.html)
- BUG: 0232 Beim Löschen eines Sammelauftrages in der Detailansicht wurden die enthaltendenen Buchungen auch dann aus der Tabelle entfernt (nicht gelöscht, nur in der Anzeige entfernt), wenn man in der Sicherheitsabfrage mit Nein geantwortet hat.
- NEW: 0231 [BUGZILLA 1336](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1336) Escaping von Double-Quotes und Entfernen von Zeilenumbrüchen beim CSV-Export
- NEW: 0230 neue Checkbox "Nur offene Aufträge anzeigen" in den Auftragslisten - [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/635-Hibiscus-Neuer-Filter-in-den-Auftragslisten.html)
- NEW: 0229 47-blz-updates.patch
- NEW: 0228 [BUGZILLA 1334](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1334) Summen- und Trend-Linie im Salden-Chart nicht mehr füllen - für bessere Übersichtlichkeit
- BUG: 0227 [BUGZILLA 1333](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1333) NPE beim Export der Umsatzkategorien, wenn kein Datumsbereich angegeben ist
- NEW: 0226 [BUGZILLA 1328](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1328) Im Adressbuch unter "Buchungen von/an diese Adresse" wurden Umsätze nicht gefunden, wenn sie die IBAN statt der nationalen Kontonummer verwenden.
- NEW: 0225 Bezeichner "Ausländische Bankverbindung" in "Europäische Bankverbindung (SEPA)" geändert
- NEW: 0224 Beim Klick auf "Exportieren" in Auswertungen→Umsätze nach Kategorien nur die markierten Kategorien exportieren, insofern welche markiert sind
- NEW: 0223 [BUGZILLA 1322](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1322) Unterstützung für überlanges HIVISS Segment in GAD BPD
- NEW: 0222 [BUGZILLA 1321](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1321) Beim Anlegen der Konten die nicht unterstützten explizit ausweisen
- NEW: 0221 [BUGZILLA 1312](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1312) Bezeichnung "Kommentar" einheitlich gegen "Notiz" ersetzt
- NEW: 0220 [BUGZILLA 1315](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1315) Auswahldialog für Kategorie-Zuordnung etwas höher
- NEW: 0219 [BUGZILLA 1311](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1311) Breiteres Eingabefeld für Suchbegriff der Kategorie
- NEW: 0218 [BUGZILLA 1313](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1313) Selektierte Kategorie merken
- BUG: 0217 [BUGZILLA 1309](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1309) CSV-Export Umsatzliste - doppeltes Semikolon vor letzter Spalte
- CHG: 0216 Konto-Filter in AbstractTransferList verschoben (war redundant)
- NEW: 0215 Bei Kategorie-Zuordnung anhand Suchbegriff auch in "Art" (Textschlüssel) suchen <http://www.onlinebanking-forum.de/forum/topic.php?t=14993>
- NEW: 0214 [BUGZILLA 887](https://www.willuhn.de/bugzilla/show_bug.cgi?id=887) - 76090500 hinzugefügt
- CHG: 0213 [BUGZILLA 1303](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1303) - Bezeichnung "Kundennummer" einheitlich gehen "Kundenkennung" ersetzt
- NEW: 0212 [BUGZILLA 1299](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1299) - Konto beim Öffnen neu Laden, um sicherzustellen, dass der Saldo aktuell ist
- NEW: 0211 [BUGZILLA 887](https://www.willuhn.de/bugzilla/show_bug.cgi?id=887) - 70090500 hinzugefügt
- NEW: 0210 Support für Blacklisting einzelner BLZ und/oder Konten vom Umsatz-Rewriting

- [Alle gefixten Bug-Reports seit der letzten Version](https://www.willuhn.de/bugzilla/buglist.cgi?chfieldto=Now&query_format=advanced&chfieldfrom=2013-02-15&bug_status=RESOLVED&bug_status=VERIFIED&bug_status=CLOSED&resolution=FIXED&product=Hibiscus)

### Jameica 2.6.6 (11.07.2017) { #jameica_266_11072017 }

- BUG: 0081 McKoi-Treiber fehlte im Boot-Classpath - siehe <http://www.onlinebanking-forum.de/forum/topic.php?t=21320>

### Jameica 2.6.5 (27.06.2017) { #jameica_265_27062017 }

- BUG: 0080 Jameica bot Online-Updates fuer Plugins an, die die Jameica-Version gar nicht unterstützen (z.Bsp. Hibiscus 2.7.0-nightly)
- BUG: 0079 Anzeige eines leeren Fensters beim ersten Programmstart (siehe 0074)
- NEW: 0078 Support für automatische Mit-Installation abhängiger Plugins.
- NEW: 0077 Generische Funktion zum Kopieren von Text aus Tabellen und Trees als CSV in Zwischenablage
- NEW: 0076 Direkt bei der Auswahl des Benutzerordners auf falschen Ordner (innerhalb des Programmordners) hinweisen
- CHG: 0075 [Neue Datasource-Version](https://github.com/willuhn/datasource/commit/a6c3c2d9e8a476258142d4c1f6ccc79f0a28e4f9)
- BUG: 0074 Unter Linux wurde auf manchen Systemen im Login-Dialog ein weiteres leeres Fenster angezeigt. Siehe <http://www.onlinebanking-forum.de/forum/topic.php?t=20695>
- NEW: 0073 Letzten Fixierungsstatus des Task-Monitors merken
- NEW: 0072 Icon zum Fixieren des Task-Monitors, damit sich dieser nicht automatisch nach 30 Sekunden ausblendet
- NEW: 0071 Text-Farbe von Kommentaren aus Mittelwert von Vorder- und Hintergrund errechnen
- NEW: 0070 Neue SWT-Version 4.6.1 (ausser macOS 32Bit, dafür gibt es keine aktuellen SWT-Versionen mehr)
- NEW: 0069 Summary-Funktion in TablePart auf Feature-Basis umgestellt.
- NEW: 0068 Support für Table-Features in Basis-Klasse "AbstractTablePart" verschoben, damit es auch von TreePart genutzt werden kann
- NEW: 0067 [BUGZILLA 1766](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1766) - Bin-Ordner auch in "target/classes" unterstützen (Maven-Kompatibilität)
- NEW: 0066 [BUGZILLA 1765](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1765) - Unterstützung für Tooltips in Input-Feldern
- NEW: 0065 [Neue Util-Version](https://github.com/willuhn/util/commit/1180b2c82dcdd9e3a2414f60730461b2d6a1818c)
- BUG: 0064 In PopupList Element nur noch übernehmen, wenn explizit angeklickt oder ENTER gedrückt. Siehe <http://www.onlinebanking-forum.de/forum/topic.php?p=127022#real127022>
- NEW: 0063 [Neue Util-Version](https://github.com/willuhn/util/commit/ac2a759cc439d1a833ef104ad02270e73d1b3fa8)
- BUG: 0062 Current Object wurde im Contextmenu eines Tree nicht korrekt gesetzt, wenn dessen State restored wurde
- NEW: 0061 Aktualisierte englische Sprach-Bundles von Christian
- NEW: 0060 Label auch in DateInput zur Laufzeit änderbar
- NEW: 0059 Alle Start-Scripts auf 512MB umgestellt und EXE-Launcher für Windows neu generiert

### Jameica 2.6.4 (02.05.2016) { #jameica_264_02052016 }

- NEW: 0058 [BUGZILLA 1576](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1576) - Update auf BouncyCastle 1.54
- BUG: 0057 Der Fortschrittsbalken im Wartedialog ging nicht bis ganz auf 100% und schloss das Fenster nicht nach Ablauf

### Jameica 2.6.3 (29.03.2016) { #jameica_263_29032016 }

- NEW: 0056 [BUGZILLA 1704](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1704) - Inline-Bearbeiten in Tabelle nur dann, wenn man mit der rechten Maustaste klickt
- NEW: 0055 Neues datasource-Paket mit Support für Generics
- NEW: 0054 Unterstützung für Zertifikatsketten bei Plugin-Repositories, Jameica-CA noch zu den Stammzertifikaten hinzugefügt - wird für die Prüfung der gesamten Kette benötigt
- NEW: 0053 Neues Jameica-eigenes System-Zertifikat, mit dem kuenftig die Zertifikate der Plugin-Repositories signiert sein werden
- NEW: 0052 Aktualisierte englische Sprach-Bundles von Christian
- CHG: 0051 scripting-updates.derrichter.de aus der Liste der Repositories gelöscht, schon seit langem nicht mehr verfügbar (zwischenzeitlich wieder hinzugefügt)
- BUG: 0050 In der Suchbox links nur auf Enter reagieren (Feld liess sich mit Tab-Taste nicht verlassen)
- BUG: 0049 [BUGZILLA 1688](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1688) - Fehler-Handling bei Klick auf Zurück kürzte fälschlicherweise die History
- NEW: 0048 Aktualisierte englische Sprach-Bundles von Christian
- BUG: 0047 [BUGZILLA 1679](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1679) - Xmx256m auf Xmx512m erhoeht
- BUG: 0046 [BUGZILLA 1679](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1679) - textTable wurde nicht geleert, Memory Leak
- NEW: 0045 [BUGZILLA 1672](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1672) - Cursor springt nach Datumsauswahl
- NEW: 0044 Abfrage "Plugin wurde vom Herausgeber nicht signiert." nicht mehr speicherbar (siehe Change 0043)
- NEW: 0043 Option "Diese Frage künftig nicht mehr anzeigen" konfigurierbar.
- NEW: 0042 Aktualisiertes englisches Sprach-Bundle von Christian
- NEW: 0041 Aktualisiertes englisches Sprach-Bundle von Christian und aktualisiertes Init-Script fuer CentOS
- NEW: 0040 Support fuer Custom-Shell in AbstractDialog
- NEW: 0039 Aktualisiertes englisches Sprach-Bundle von Christian, Jameica so umgebaut, dass das englische Sprachbundle automatisch verwendet wird, wenn das die Systemsprache ist
- NEW: 0038 Englisches Sprach-Bundle von Christian
- DEL: 0037 Automatisches Setzen des System-Property "javax.net.debug" komplett entfernt
- NEW: 0036 System-Property "javax.net.debug" im Loglevel TRACE nur dann setzen, wenn nicht bereits gesetzt
- NEW: 0035 Message-Consumer per Manifest auch in Default-Queue registrierbar.
- NEW: 0034 [BUGZILLA 1636](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1636) - Whitespaces beim Einfügen in Dezimalzahlen erlauben aber automatisch entfernen
- NEW: 0033 [BUGZILLA 1580](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1580) - neue SWT-Version 4.4.2, welche das OSX-Problem mit der unsichtbaren ersten Zeile lösen soll (siehe auch <https://bugs.eclipse.org/bugs/show_bug.cgi?id=446534>)
- NEW: 0032 [BUGZILLA 1623](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1623) - Zeichen "&" in NotificationPanel escapen. Wird sonst als Unterstrich angezeigt
- NEW: 0031 Pfadangaben der Scripts als relative Pfade speichern, falls moeglich (besser portierbar bei Roaming-Workdir)
- NEW: 0030 Noch zu Pull-Request #6 - [BUGZILLA 1618](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1618) - da fehlten noch ein paar JARs fuer die neue JFace-Version im Classpath
- NEW: 0029 Refactoring des CalendarDialogs, Option zum Wechsel auf heutiges Datum hinzugefügt
- BUG: 0028 [BUGZILLA 1613](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1613) - NPE beim Klicken auf \[x\] in der Kalenderauswahl statt auf "Abbrechen"
- NEW: 0027 Weiterer Sicherheitscheck bei der Wiederherstellung eines Backups
- CHG: 0026 Such-Reihenfolge der Java-Version bei OSX geändert (siehe Mail von Volker vom 31.12.2014)
- BUG: 0025 [BUGZILLA 1607](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1607) - Moegliche Fehlerquelle "Comparison method violates its general contract!" beim Sortieren
- NEW: 0024 Neue Datasource-Version <https://github.com/willuhn/datasource/commit/2365a2185b6030121e5f9ce343e61f42f8586d8f>
- NEW: 0023 Hilfe-Box auf der linken Seite ausblenden, wenn die aktuelle View keine Hilfe mitbringt.

### Jameica 2.6.2 (06.01.2015) - Bugfix-Release, Build-Nummer 440 { #jameica_262_06012015_-_bugfix-release_build-nummer_440 }

- BUG: 0022 Änderung 0020 verursachte den Fehler, dass im Dialog zum Hinzufügen eines neuen Repository die Eingabe nicht mehr übernommen wurde. Andere Plugins, die den selben Dialog verwenden, waren ebenfalls betroffen.
- NEW: 0021 Neue Version des MySQL-Treibers 5.1.34

### Jameica 2.6.2 (22.12.2014) { #jameica_262_22122014 }

- NEW: 0020 Eine Reihe UI-Tweaks für initiales Setup der Online-Updates
- NEW: 0019 [BUGZILLA 1586](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1586) - Repositories werden jetzt nach 5 Zugriffsfehlern automatisch deaktiviert und können auch vom User manuell deaktiviert werden
- NEW: 0018 [BUGZILLA 1577](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1577) - Skalierung aller Dialoge mit fester Höhe/Breite passend für die DPI-Zahl (HighDPI-Support)
- BUG: 0017 Da wurden ein paar Datei-Handles nicht korrekt geschlossen
- NEW: 0016 [BUGZILLA 1565](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1565) - DPI-Zahl jetzt per Customizing konfigurierbar
- NEW: 0015 Nach neuen Updates nur suchen, wenn auch wirklich Plugins installiert sind
- MIN: 0014 [BUGZILLA 1509](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1509) SSL-Zertifikate unter Datei→Einstellungen liessen sich nicht nach Datum sortieren
- NEW: 0013 Regelmässige Prüfung nach Updates per Default aktiv
- NEW: 0012 Bei deaktiviertem Backup-Support war auch kein Restore möglich
- NEW: 0011 System-Property "java.net.preferIPv4Stack" auch in SysPropertyService setzen
- NEW: 0010 [BUGZILLA 1479](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1479) - Shortcuts wurden unter Windows nicht angezeigt
- NEW: 0009 Support für Rekursion in BeanUtil.get()

### Jameica 2.6.1 (09.01.2014) { #jameica_261_09012014 }

- BUG: 0008 "equals"-Funktion von URL nicht verwenden, da die true fuer vHosts mit gleicher IP liefern kann
- CHG: 0007 Scripts erst initialisieren, wenn das GUI-Fenster da ist (per SystemMessage)
- BUG: 0006 ungewollte Tab-Wechsel unter Datei→Einstellungen
- CHG: 0005 Ins Log schreiben, warum ein Plugin nicht installiert werden kann
- BUG: 0004 Layout-Fix in der Darstellung der verfügbaren Updates (Button sollte unter und nicht neben der Liste der Updates angezeigt werden)
- BUG: 0003 [BUGZILLA 1447](https://www.willuhn.de/bugzilla/show_bug.cgi?id=1447) Foreign-Key-Properties in DBObject wurden in hasChanged(String) u.U. fälschlicherweise als geändert angesehen
- CHG: 0002 System-Property "java.net.useSystemProxies" nicht mehr per Default setzen
- CHG: 0001 System-Properties für PCSC aus jameica.sh wieder entfernt - siehe <https://www.willuhn.de/blog/index.php?/archives/654-Hibiscus-Experimenteller-PCSC-Support!.html#c1958>

### Jameica 2.6.0 (18.12.2013) { #jameica_260_18122013 }

- **NEW: Support für Lesezeichen - [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/672-Jameica-Jetzt-mit-Lesezeichen.html)**
- **NEW: Support für Online-Updates direkt in Jameica integriert - [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/670-Jameica-Separates-Update-Plugin-jameica.update-nicht-mehr-noetig.html)**
- **NEW: Scripting-Support jetzt direkt in Jameica integriert - [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/666-Hibiscus-Fuer-Scripting-Support-kein-extra-Plugin-mehr-noetig.html)**
- NEW: Besserer Support für dunkle Themes unter Linux - [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/665-Jameica-Support-fuer-dunkle-Themes-ueberarbeitet.html)
- NEW: Elemente auf Startseite höhenverstellbar - [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/633-Jameica-Elemente-auf-Startseite-hoehenverstellbar.html)

- [Alle gefixten Bug-Reports seit der letzten Version](https://www.willuhn.de/bugzilla/buglist.cgi?chfieldto=Now&query_format=advanced&chfieldfrom=2013-02-15&bug_status=RESOLVED&bug_status=VERIFIED&bug_status=CLOSED&resolution=FIXED&product=Jameica)

## Es treten Fehler auf? { #es_treten_fehler_auf }

1. Befolge die [Anleitung zum Lösen und Melden von Fehlern](support/fehlermelden.md)
