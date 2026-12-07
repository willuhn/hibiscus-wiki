# Hinweise zu Hibiscus 1.10 { #hinweise_zu_hibiscus_110 }

## Neuinstallation? { #neuinstallation }

1. Installiere Hibiscus entsprechend der [Anleitung zu Neuinstallation](support/install/index.md)

## Update einer existierenden Installation? { #update_einer_existierenden_installation }

1. Erstelle ein [Backup](support/backup.md)
1. Aktualisiere Hibiscus entsprechend der [Anleitung zum Update](support/update.md)

## Was ist neu? { #was_ist_neu }

Im Folgenden die Liste der Neuerungen in Hibiscus 1.10

- NEW: Update auf [HBCI4Java 2.5.11](http://hbci4java.kapott.org) - für RDH-10-Support [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/463-Erster-RDH-10-Code-ab-morgen-im-Nightly-Build.html)
- NEW: Unterstützung für "vorgemerkte" Umsätze [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/440-Vorgemerkte-Umsaetze-in-Hibiscus.html)
- NEW: Überweisung als bankinterne Umbuchung [Bug-Report #189](http://www.willuhn.de/bugzilla/show_bug.cgi?id=189)
- NEW: Benutzerdefinierte Farben fuer Umsatz-Kategorien
- NEW: Umsätze als "geprüft" markieren [Bug-Report #308](http://www.willuhn.de/bugzilla/show_bug.cgi?id=308)
- NEW: Umsätze sind jetzt frei editierbar [Bug-Report #600](http://www.willuhn.de/bugzilla/show_bug.cgi?id=600)
- NEW: Für HTTPS kann nun ebenfalls ein Proxy definiert werden [Bug-Report #44](http://www.willuhn.de/bugzilla/show_bug.cgi?id=44)
- NEW: verbesserter Dual-Head-Support [Bug-Report #183](http://www.willuhn.de/bugzilla/show_bug.cgi?id=183)
- NEW: Tabellen "merken" sich nun die aktuelle Scroll-Positionen - gerade wenn man aus den Umsatz-Details in die lange Umsatzliste zurückkehrt, ist das sinnvoll [Bug-Report #468](http://www.willuhn.de/bugzilla/show_bug.cgi?id=468)
- NEW: In Hibiscus kann nun ein Konto als "Default-Konto" definiert werden. Es ist anschließend bei allen Aufträgen vorausgewählt [Bug-Report #523](http://www.willuhn.de/bugzilla/show_bug.cgi?id=523)
- NEW: Die Detail-Ansicht des Kontos wurde um ein Notizfeld erweitert [Bug-Report #532](http://www.willuhn.de/bugzilla/show_bug.cgi?id=532)
- CHG: Kontoauswahl geschieht nicht mehr über einen modalen Dialog sondern über eine Combo-Box [Bug-Report #681](http://www.willuhn.de/bugzilla/show_bug.cgi?id=681)
- CHG: Feld zur Auswahl des Empfängers bei einer Überweisung ist nun ein Auto-Suggest-Feld
- BUG: Konto-Umsätze wurden beim Abruf nicht korrekt in der Datenbank gespeichert, wenn es sich um Auslandsbuchungen mit überlangen Kontonummer (mehr als 13 Stellen) handelte
- BUG: Eine Überweisung wurde unter Umständen falsch als ausgeführt markiert, wenn der Sende-Vorgang im Dialog zur TAN-Eingabe manuell abgebrochen wurde [Bug-Report #690](http://www.willuhn.de/bugzilla/show_bug.cgi?id=690)
- BUG: Sparquote wurde falsch berechnet, wenn der Stichtag über das Monatsende reichte [Bug-Report #691](http://www.willuhn.de/bugzilla/show_bug.cgi?id=691)
- BUG: Beim Export von Sammelaufträgen im XML-Format wurden die enthaltenen Buchungen nicht berücksichtigt [Bug-Report #700](http://www.willuhn.de/bugzilla/show_bug.cgi?id=700)
- BUG: Erweiterte Verwendungszweckzeilen (Zeilen 3 ff.) wurden im CSV-Export nicht berücksichtigt [Bug-Report #713](http://www.willuhn.de/bugzilla/show_bug.cgi?id=713)

- [Alle gefixten Bug-Reports seit der letzten Version](https://www.willuhn.de/bugzilla/buglist.cgi?query_format=advanced&short_desc_type=allwordssubstr&short_desc=&product=Hibiscus&product=Jameica&long_desc_type=substring&long_desc=&bug_file_loc_type=allwordssubstr&bug_file_loc=&bug_status=RESOLVED&bug_status=VERIFIED&bug_status=CLOSED&resolution=FIXED&emailassigned_to1=1&emailtype1=substring&email1=&emailassigned_to2=1&emailreporter2=1&emailcc2=1&emailtype2=substring&email2=&bugidtype=include&bug_id=&chfieldfrom=2008-12-31&chfieldto=Now&chfieldvalue=&cmdtype=doit&order=Reuse+same+sort+as+last+time&field0-0-0=noop&type0-0-0=noop&value0-0-0=)

## Bekannte Fehler/Einschränkungen { #bekannte_fehler_einschraenkungen }

-

## Es treten Fehler auf? { #es_treten_fehler_auf }

1. Befolge die [Anleitung zum Lösen und Melden von Fehlern](support/fehlermelden.md)
