# Hinweise zu Hibiscus 1.12 { #hinweise_zu_hibiscus_112 }

## Neuinstallation? { #neuinstallation }

1. Installiere Hibiscus entsprechend der [Anleitung zu Neuinstallation](support/install/index.md)

## Update einer existierenden Installation? { #update_einer_existierenden_installation }

1. Erstelle ein [Backup](support/backup.md)
1. Aktualisiere Hibiscus entsprechend der [Anleitung zum Update](support/update.md)
1. **Wichtig**: Wenn du noch ein sehr alte Hibiscus-Version (1.7 oder älter) verwendest oder noch das alte McKoi-Datenbank-Format nutzt, lies bitte die [Hinweise zu McKoi](#hinweise_zu_mckoi) unten auf dieser Seite. Keine Panik, das betrifft vermutlich nur einen sehr kleinen Teil der User ;)

## Was ist neu? { #was_ist_neu }

Im Folgenden die Liste der Neuerungen in Hibiscus 1.12

- NEW: Support für Offline-Konten [Bug-Report 586](https://www.willuhn.de/bugzilla/show_bug.cgi?id=586)
- NEW: Bessere Unterstützung für die Kontoauszüge von Netbank, Spardabank und Deutsche Bank [Bug-Report 244](https://www.willuhn.de/bugzilla/show_bug.cgi?id=244), [Bug-Report 887](https://www.willuhn.de/bugzilla/show_bug.cgi?id=887), [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/519-Neues-in-Hibiscus.html)
- NEW: Anzeige des "verfügbaren Betrages" falls die Bank das unterstützt [Bug-Report 530](https://www.willuhn.de/bugzilla/show_bug.cgi?id=530), [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/519-Neues-in-Hibiscus.html)
- NEW: Unterstützung für das Ändern der Benutzer-Kennung und Server-Adresse auf Chipkarten [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/519-Neues-in-Hibiscus.html)
- NEW: Abruf von Paypal-Kontoauszügen via [Scripting-Plugin](support/list/banken/scripting.md) [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/520-Hibiscus-goes-Paypal.html)
- NEW: Abruf von DKB-VISA-Kontoauszügen via [Scripting-Plugin](support/list/banken/scripting.md) [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/522-Hibiscus-und-DKB-VISA.html)
- NEW: Neue integrierte Spenden-Funktion [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/523-Ich-habe-eine-Idee-....html)
- NEW: Unterstützung für mehrere parallele Kartenleser und Chipkarten [Bug-Report 391](https://www.willuhn.de/bugzilla/show_bug.cgi?id=391), [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/529-Neue-Kartenleser-Verwaltung-in-Hibiscus.html)
- NEW: EXE-Launcher für Windows [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/530-EXE-Launcher-fuer-Jameica.html)
- NEW: Kategorien im Adressbuch [Bug-Report 83](https://www.willuhn.de/bugzilla/show_bug.cgi?id=83)
- NEW: Passwörter von Schlüsseldisketten sind jetzt änderbar [Bug-Report 312](https://www.willuhn.de/bugzilla/show_bug.cgi?id=312)
- NEW: Chart "Saldo-Verlauf" überarbeitet [Bug-Report 775](https://www.willuhn.de/bugzilla/show_bug.cgi?id=775)
- NEW: Anzeige des Gesamt-Saldos über alle Konten [Bug-Report 886](https://www.willuhn.de/bugzilla/show_bug.cgi?id=886)
- NEW: Datums-Eingaben ohne Punkt zulässig [Bug-Report 865](https://www.willuhn.de/bugzilla/show_bug.cgi?id=865)
- NEW: Netbook-Mode (blendet zusätzliche Scrollbalken auf kleinen Displays ein)
- NEW: Textschlüssel in Daueraufträgen
- NEW: Import von Buchungen aus Moneyplex

- CHG: Doppler-Prüfung beim Umsatz-Abruf überarbeitet [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/518-Hinweis-zu-den-Nightly-Builds-von-Hibiscus-ab-morgen.html). Nach dem Update auf Hibiscus 1.12 kann es unter Umständen für einen Übergangszeitraum von ein paar Tagen eventuell nochmal zu Dopplern kommen. Löscht die dann bitte einfach weg.

- BUG: Berücksichtigung von "Null-Umsätzen" [Bug-Report 804](https://www.willuhn.de/bugzilla/show_bug.cgi?id=804)

- DEL: Unterstützung für McKoi-Datenbank entfernt.

- [Alle gefixten Bug-Reports seit der letzten Version](https://www.willuhn.de/bugzilla/buglist.cgi?query_format=advanced&short_desc_type=allwordssubstr&short_desc=&product=Hibiscus&product=Jameica&long_desc_type=substring&long_desc=&bug_file_loc_type=allwordssubstr&bug_file_loc=&bug_status=RESOLVED&bug_status=VERIFIED&bug_status=CLOSED&resolution=FIXED&emailassigned_to1=1&emailtype1=substring&email1=&emailassigned_to2=1&emailreporter2=1&emailcc2=1&emailtype2=substring&email2=&bugidtype=include&bug_id=&chfieldfrom=2010-04-10&chfieldto=Now&chfieldvalue=&cmdtype=doit&order=Reuse+same+sort+as+last+time&field0-0-0=noop&type0-0-0=noop&value0-0-0=)

## Bekannte Fehler/Einschränkungen { #bekannte_fehler_einschraenkungen }

- Noch keine Unterstützung für optisches chipTAN ("chipTAN comfort" bzw. "sm@rtTAN optic") enthalten sondern lediglich manuell chipTAN ("chipTAN manuell" bzw. "sm@rtTAN-Plus")
- Unterstützung nur für die vereinfachte Variante von smsTAN/mTAN (ohne explizite Auswahl der Telefonbezeichnung) - siehe [Bug-Report 827](https://www.willuhn.de/bugzilla/show_bug.cgi?id=827) bzw. [HBCI4Java Bug-Report 191](https://bugzilla.kapott.org/show_bug.cgi?id=191)

## Hinweise zu McKoi { #hinweise_zu_mckoi }

Mit Hibiscus 1.12 wurde das alte Datenbank-Format "McKoi" entgültig entfernt. Bereits seit Hibiscus 1.8 (2008) wurde dieses bei Neuinstallationen nicht mehr verwendet. Aus Gründen der Abwärtskompatibilität war es jedoch noch bis Hibiscus 1.11 enthalten. In Hibiscus 1.12 wurde es nun entfernt.

**Wer ist davon betroffen?**

- User, die noch Jameica 1.5/Hibiscus 1.7 (oder älter) verwenden
- oder Hibiscus bereits seit Jameica 1.5/Hibiscus 1.7 (oder älter) nutzen, aber nie die mit Hibiscus 1.8 eingeführte Migration auf das H2-Format durchgeführt haben

**Wer ist NICHT betroffen?**

- Alle User, die Hibiscus seit Jameica 1.6/Hibiscus 1.8 (oder neuer) nutzen. Diese Version erschien am [25.03.2008](#versionen)
- Alle User, die [MySQL](support/mysql.md) oder PostgreSQL als Datenbank nutzen

**Was kann ich tun, wenn ich davon betroffen bin?**

#### Kurzfassung { #kurzfassung }

Aktualisiere NOCH NICHT auf Jameica 1.10/Hibiscus 1.12 sondern führe erst die Migration auf das H2-Format durch.

#### Langfassung { #langfassung }

Falls du noch **Jameica 1.5/Hibiscus 1.7 (oder älter)** nutzt:

Lade dir [Jameica 1.6](http://www.willuhn.de/products/jameica/releases/1.6/jameica/jameica.zip) und [Hibiscus 1.8](http://www.willuhn.de/products/hibiscus/releases/1.8/hibiscus/hibiscus.zip) herunter und aktualisiere erst auf diese Version. Beim ersten Start von Hibiscus wird ein Assistent geöffnet, der die Migration vornimmt. Anschließend kannst du auf Jameica 1.10/Hibiscus 1.12 aktualisieren.

Falls du seit **Jameica 1.5/Hibiscus 1.7 (oder älter)** dabei bist, inzwischen zwar eine aktuellere Version nutzt, aber **nie die mit Hibiscus 1.8 eingeführte Migration durchgeführt hast**:

In dem Fall wurde dir wahrscheinlich irgendwann mal nach einem Update ein Dialog mit dem Text

```
Das Datenbank-Format von Hibiscus wird umgestellt. [...]
Möchten Sie jetzt die Übernahme der Daten in das neue Format durchführen?
```

angezeigt. Du hast jedoch auf "Nein" geklickt und ausserdem die Option "Diese Frage künftig nicht mehr anzeigen" aktiviert, sodass die Migration nie durchgeführt werden konnte. Öffne die Konfigurationsdatei "de.willuhn.jameica.system.ApplicationCallback.properties" im Ordner "cfg" des [Benutzerverzeichnisses](support/backup.md#benutzerverzeichnis) mit einem Text-Editor. Darin findest du eine Zeile, die den oben genannten Dialog-Text enthält. Lösche diese Zeile und speichere die Datei wieder ab. Beim nächsten Start von Hibiscus wird der Assistent nun wieder starten. Folge dessen Anweisungen. Die Datenbank ist nun auf das neue H2-Format migriert und du kannst auf Jameica 1.10/Hibiscus 1.12 aktualisieren.

## Es treten Fehler auf? { #es_treten_fehler_auf }

1. Befolge die [Anleitung zum Lösen und Melden von Fehlern](support/fehlermelden.md)
