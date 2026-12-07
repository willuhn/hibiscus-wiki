# Hinweise zu Hibiscus 1.11 { #hinweise_zu_hibiscus_111 }

## Neuinstallation? { #neuinstallation }

1. Installiere Hibiscus entsprechend der [Anleitung zu Neuinstallation](support/install/index.md)

## Update einer existierenden Installation? { #update_einer_existierenden_installation }

1. Erstelle ein [Backup](support/backup.md)
1. Aktualisiere Hibiscus entsprechend der [Anleitung zum Update](support/update.md)

## Was ist neu? { #was_ist_neu }

Im Folgenden die Liste der Neuerungen in Hibiscus 1.11

- NEW: SEPA-Überweisungen [Bug-Report #159](http://www.willuhn.de/bugzilla/show_bug.cgi?id=159), [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/480-Support-fuer-SEPA-UEberweisungen.html)
- NEW: Hierarchische Umsatzkategorien [Bug-Report #686](http://www.willuhn.de/bugzilla/show_bug.cgi?id=686)
- NEW: CSV-Import von Überweisungen und Lastschriften
- NEW: Support für Win64 ([Bug-Report #777](http://www.willuhn.de/bugzilla/show_bug.cgi?id=777)) und Mac OS 10.6 (64 Bit) ([Bug-Report #751](http://www.willuhn.de/bugzilla/show_bug.cgi?id=751), [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/471-Jameica-und-Mac-OS-10.6-Snow-Leopard.html))
- NEW: Update auf [HBCI4Java 2.5.12](http://hbci4java.kapott.org)
- NEW: Nicht mehr benötigte Konten deaktivierbar [Bug-Report #745](http://www.willuhn.de/bugzilla/show_bug.cgi?id=745)
- NEW: Option zur Anzeige eines Scrollbalkens auf kleinen Displays (z.Bsp. für Netbooks) ([FAQ](support/faq.md#hibiscus_auf_netbooks))
- BUG: Rendering-Fehler in GTK 2.18 [Bug-Report #774](https://www.willuhn.de/bugzilla/show_bug.cgi?id=774), [Blog-Beitrag](http://www.willuhn.de/blog/index.php?/archives/484-Jameica-1.8-Rendering-Fehler-unter-Ubuntu-9.10-Karmic-Koala.html)
- BUG: Hibiscus kann unter Umständen beim Abruf von Daueraufträgen hängen bleiben [Bug-Report #698](https://www.willuhn.de/bugzilla/show_bug.cgi?id=698), [Bug-Report #89](https://bugzilla.kapott.org/show_bug.cgi?id=89)
- BUG: IPv6-Fehler beim Start auf einigen Linux-Systemen [Bug-Report #798](https://www.willuhn.de/bugzilla/show_bug.cgi?id=798)

- [Alle gefixten Bug-Reports seit der letzten Version](https://www.willuhn.de/bugzilla/buglist.cgi?query_format=advanced&short_desc_type=allwordssubstr&short_desc=&product=Hibiscus&product=Jameica&long_desc_type=substring&long_desc=&bug_file_loc_type=allwordssubstr&bug_file_loc=&bug_status=RESOLVED&bug_status=VERIFIED&bug_status=CLOSED&resolution=FIXED&emailassigned_to1=1&emailtype1=substring&email1=&emailassigned_to2=1&emailreporter2=1&emailcc2=1&emailtype2=substring&email2=&bugidtype=include&bug_id=&chfieldfrom=2009-08-25&chfieldto=Now&chfieldvalue=&cmdtype=doit&order=Reuse+same+sort+as+last+time&field0-0-0=noop&type0-0-0=noop&value0-0-0=)

## Bekannte Fehler/Einschränkungen { #bekannte_fehler_einschraenkungen }

- Unter Umständen Startprobleme unter Mac OS X. Siehe [Hibiscus auf Mac OS X](support/macos.md#jameica_startet_nicht)

## Es treten Fehler auf? { #es_treten_fehler_auf }

1. Befolge die [Anleitung zum Lösen und Melden von Fehlern](support/fehlermelden.md)
