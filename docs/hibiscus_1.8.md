# Hinweise zu Hibiscus 1.8 { #hinweise_zu_hibiscus_18 }

## Neuinstallation? { #neuinstallation }

1. Installiere Hibiscus entsprechend der [Anleitung zu Neuinstallation](http://www.willuhn.de/projects/hibiscus/?page=install)

## Update einer existierenden Installation? { #update_einer_existierenden_installation }

1. Erstelle ein [Backup](support/backup.md)
1. Aktualisiere Hibiscus entsprechend der [Anleitung zum Update](support/update.md)

## Was ist neu? { #was_ist_neu }

Im Folgenden die Liste der Neuerungen in Hibiscus 1.8

- Umstellung der internen Datenbank auf [H2](http://www.h2database.com).
- Integriertes [Backup-System in Jameica](http://www.willuhn.de/blog/index.php?/archives/370-Integriertes-Backup-in-Jameica.html). Siehe auch [Backups erstellen](support/backup.md)
- Neue HBCI4Java-Version [2.5.7](http://hbci4java.kapott.org) mit verbessertem FinTS3-Support
- Hibiscus speichert Pfadangaben nun nicht mehr absolut sondern nur noch als relative Pfade ausgehend vom aktuellen Benutzerverzeichnis. Damit kann ein Benutzerverzeichnis auch auf einem USB-Stick gespeichert und auf mehreren Computern (selbst mit unterschiedlichen Betriebssystemen) gemeinsam genutzt werden. Siehe auch [FAQ](support/faq.md#abweichendes_benutzerverzeichnis_nutzen) und zugehöriger [Bug-Report #276](http://www.willuhn.de/bugzilla/show_bug.cgi?id=276)
- Bei der Erfassung einer neuen Überweisung oder Lastschrift durchsucht Hibiscus automatisch die bisherigen Zahlungen an den ausgewählten Empfänger/Zahlungspflichtigen und übernimmt den Verwendungszweck der letzten Zahlung automatisch als Vorschlag für die neue Zahlung. Siehe [Bug-Report #408](http://www.willuhn.de/bugzilla/show_bug.cgi?id=408)
- Neu eingetroffene Umsätze werden durch Fett-Druck hervorgehoben. [Bug-Report #302](http://www.willuhn.de/bugzilla/show_bug.cgi?id=302)
- Befindet sich in der Zwischenablage eine Bankverbindung, deren Zeilen mit "Konto" oder "BLZ" beginnen, dann werden diese Informationen bei der Erfassung einer neuen Zahlung automatisch übernommen. Siehe [Onlinebanking-forum.de](http://www.onlinebanking-forum.de/forum/topic.php?t=7978)
- Unterkontonummern werden nun korrekt berücksichtigt. [Bug-Report #355](http://www.willuhn.de/bugzilla/show_bug.cgi?id=355)
- Bereits erfasste Einzelaufträge können nun zu einem Sammel-Auftrag zusammengeführt werden. [Bug-Report #402](http://www.willuhn.de/bugzilla/show_bug.cgi?id=402)
- Zum schnelleren Erfassen neuer Zahlungen können nun die Tastenkombinationen &lt;ALT>&lt;U> (neue Überweisung) und &lt;ALT>&lt;L> (neue Lastschrift) verwendet werden. [Bug-Report #500](http://www.willuhn.de/bugzilla/show_bug.cgi?id=500)
- Die von Hibiscus verwendete Bibliothek "Birt" zum Zeichnen der Diagramme wurde aktualisiert und unterstützt nun Anti-Aliasing. Außerdem enthält Hibiscus eine neue grafische Auswertung zur Anzeige der Umsätze pro Kategorie im zeitlichen Verlauf. [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/365-Hibiscus-Update-auf-Birt-2.2.1-und-neuer-Chart.html)
- [Alle gefixten Bug-Reports seit der letzten Version](http://www.willuhn.de/bugzilla/buglist.cgi?query_format=advanced&short_desc_type=allwordssubstr&product=Hibiscus&product=Jameica&long_desc_type=substring&bug_file_loc_type=allwordssubstr&bug_status=RESOLVED&bug_status=VERIFIED&resolution=FIXED&bug_status=CLOSED&emailassigned_to1=1&emailtype1=substring&emailassigned_to2=1&emailreporter2=1&emailcc2=1&emailtype2=substring&bugidtype=include&chfieldfrom=2007-07-18&chfieldto=Now&cmdtype=doit&order=Reuse+same+sort+as+last+time&field0-0-0=noop&type0-0-0=noop&value0-0-0=)

## Bekannte Fehler/Einschränkungen { #bekannte_fehler_einschraenkungen }

- Mit Hibiscus 1.8 wird das Format der internen Datenbank vollständig umgestellt (von McKoi auf H2). Beim ersten Start der neuen Version erscheint hierzu eine entsprechende Abfrage. Nach Bestätigung eben dieser erfolgt die Konvertierung der Datenbank vollautomatisch. Starte Hibiscus anschließend neu, um die Änderungen zu übernehmen.
- Ein direktes Update von Hibiscus 1.6 zu Hibiscus 1.8 (also das Überspringen der Version 1.7) ist nicht möglich. Vor dem Update auf Jameica 1.6/Hibiscus 1.8 muss daher erst ein Update auf Jameica 1.5/Hibiscus 1.7 durchgeführt werden. Nach einem einmaligen Start dieser Zwischen-Version kann dann jedoch sofort das Update auf die aktuelle Version durchgeführt werden.
- Bei der Verwendung einer externen [MySQL-Datenbank](support/mysql.md) muss das Datenbank-Update "plugins/hibiscus/sql/mysql-update_1.7-1.8.sql" **vor dem ersten Start der neuen Version** manuell ausgeführt werden. Alle folgenden Datenbank-Updates werden dann automatisch übernommen
- Laut User-Berichten wird bei der Installation der aktuellen Jameica/Hibiscus-Version auf MacOS kein Icon erzeugt. Da ich keinen Mac habe, um das zu testen, kann ich den Fehler derzeit leider nicht beheben. Es sollte dennoch problemlos möglich sein, manuell ein Icon anzulegen. Es muss lediglich auf das Startscript "jameica-macos.sh" verweisen.
- Passende Hibiscus-Icons befinden sich im Verzeichnis "plugins/hibiscus/icons"

## Es treten Fehler auf? { #es_treten_fehler_auf }

1. Befolge die [Anleitung zum Lösen und Melden von Fehlern](support/fehlermelden.md)
