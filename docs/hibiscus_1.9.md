# Hinweise zu Hibiscus 1.9 { #hinweise_zu_hibiscus_19 }

## Neuinstallation? { #neuinstallation }

1. Installiere Hibiscus entsprechend der [Anleitung zu Neuinstallation](http://www.willuhn.de/projects/hibiscus/?page=install)

## Update einer existierenden Installation? { #update_einer_existierenden_installation }

1. Erstelle ein [Backup](support/backup.md)
1. Aktualisiere Hibiscus entsprechend der [Anleitung zum Update](support/update.md)

## Was ist neu? { #was_ist_neu }

Im Folgenden die Liste der Neuerungen in Hibiscus 1.9

- NEW: Unterstützung für erweiterte Verwendungszweckzeilen (bisher unterstützte Hibiscus lediglich zwei Zeilen). [Bug-Report #188](http://www.willuhn.de/bugzilla/show_bug.cgi?id=188), [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/429-Erweiterte-Verwendungszwecke-in-Hibiscus.html)
- NEW: Integrierte Suchmaschine in Jameica. [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/413-Jameica-Integrierte-Suchmaschine.html)
- NEW: Neue HBCI4Java-Version [2.5.10](http://hbci4java.kapott.org), behebt unter anderem den Fehler "unconnected sockets not implemented". [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/422-Hibiscus-Unconnected-sockets-not-implemented.html), [Bug-Report #628](http://www.willuhn.de/bugzilla/show_bug.cgi?id=628)
- NEW: Überarbeitung des CSV-Imports. [Bug-Report #304](http://www.willuhn.de/bugzilla/show_bug.cgi?id=304)
- NEW: Neue Icons in Navigation und in Contextmenus
- NEW: Hervorheben von nicht-regelmäßigen Synchronisierungsaufgaben (wie etwa überfällige Überweisungen). [Bug-Report #583](http://www.willuhn.de/bugzilla/show_bug.cgi?id=583)
- NEW: Unterstützung von sog. "Textschlüsseln" in Überweisungen. [Bug-Report #587](http://www.willuhn.de/bugzilla/show_bug.cgi?id=587)
- NEW: Unterstützung für "typlose" Umsatz-Kategorien (weder Einnahme noch Ausgabe). [Bug-Report #616](http://www.willuhn.de/bugzilla/show_bug.cgi?id=616)
- CHG: Überarbeitung der automatischen Zuordnung von Umsätzen zu Kategorien. [Bug-Report #614](http://www.willuhn.de/bugzilla/show_bug.cgi?id=614)
- CHG: Bequemeres Einfügen von Bankverbindungen via Zwischenablage. [Bug-Report #310](http://www.willuhn.de/bugzilla/show_bug.cgi?id=310)
- CHG: MacOS: Benutzerverzeichnis verschoben nach "/Users/&lt;username>/Library/jameica", da MacOS Verzeichnisse ausblendet, deren Name mit einem Punkt beginnt (das neue Verzeichnis wird wegen der Abwärtskompatibilität jedoch nur bei Neuinstallationen verwendet). [Wiki-Seite](support/macos.md#ich_kann_das_benutzerverzeichnis_jameica_nicht_finden), [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/388-Mac-Das-Problem-mit-dem-versteckten-Benutzerverzeichnis.html)
- BUG: Nächster Ausführungstermin von Daueraufträgen wurde unter Umständen falsch berechnet. [Bug-Report #617](http://www.willuhn.de/bugzilla/show_bug.cgi?id=617)
- BUG: Windows: SWT-Ressourcen wurden beim Zuweisen von Umsatzkategorien nicht korrekt freigegeben, was zu einem Absturz führen konnte. [Bug-Report #670](http://www.willuhn.de/bugzilla/show_bug.cgi?id=670)
- BUG: MacOS: Master-Passwort konnte unter Umständen nicht eingegeben werden. [Bug-Report #275](http://www.willuhn.de/bugzilla/show_bug.cgi?id=275). [Wiki-Seite](support/macos.md#jameica_verlangt_beim_start_ein_master-passwort_welches_ich_jedoch_nie_vergeben_habe), [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/385-Mac-Das-Problem-mit-dem-Master-Passwort.html)

- [Alle gefixten Bug-Reports seit der letzten Version](http://www.willuhn.de/bugzilla/buglist.cgi?query_format=advanced&short_desc_type=allwordssubstr&product=Hibiscus&product=Jameica&long_desc_type=substring&bug_file_loc_type=allwordssubstr&bug_status=RESOLVED&bug_status=VERIFIED&resolution=FIXED&bug_status=CLOSED&emailassigned_to1=1&emailtype1=substring&emailassigned_to2=1&emailreporter2=1&emailcc2=1&emailtype2=substring&bugidtype=include&chfieldfrom=2008-03-25&chfieldto=Now&cmdtype=doit&order=Reuse+same+sort+as+last+time&field0-0-0=noop&type0-0-0=noop&value0-0-0=)

## Bekannte Fehler/Einschränkungen { #bekannte_fehler_einschraenkungen }

-

## Es treten Fehler auf? { #es_treten_fehler_auf }

1. Befolge die [Anleitung zum Lösen und Melden von Fehlern](support/fehlermelden.md)
