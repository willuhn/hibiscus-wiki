# Fehler melden { #fehler_melden }

Wenn bei der Installation oder Benutzung von Hibiscus Fehler auftreten, gehe bitte in folgenden Schritten vor:

**1.** Prüfe die Jameica-Log-Datei auf Fehlermeldungen:

Klicke unten rechts in der Statusleiste des Programms auf die beiden schwarzen Dreiecke, um die System-Meldungen einzublenden.

![](../media/support/syslog-01.png)

Klicke doppelt auf eine Zeile der System-Meldungen, um deren Details anzuzeigen. Du hast dort auch die Möglichkeit, den Fehlertext in die Zwischenablage zu kopieren.

Wenn du die gesamte Log-Datei abspeichern möchtest, dann klicke auf das "Speichern"-Symbol links neben dem Button zum Schließen der System-Meldungen.

![](../media/support/syslog-02.png)

Alternativ kannst du die Log-Datei auch in einem Texteditor deiner Wahl öffnen. Suche dort nach Zeilen, die den Text "ERROR" enthalten. Du findest die Datei im [Jameica-Benutzerverzeichnis](backup.md#benutzerverzeichnis)

**2.** Konsultiere folgende Seiten:

| Problem | Mögliche Hilfeseite |
| --- | --- |
| Hibiscus ist ggf. nicht richtig installiert | [Installationsanleitung](../handbuch/sonstiges/install.md) |
| Eventuell handelt es sich um ein bekanntes Problem | [FAQ-Seite](faq.md), [Forum](https://homebanking-hilfe.de/forum/index.php?f=33) |
| Der Zugang zur Bank ist nicht korrekt konfiguriert | [Liste der getesteten Banken](list/banken/index.md) |
| Der Chipkartenleser funktioniert nicht | [Liste der getesteten Kartenleser](list/kartenleser/index.md) |
| Die Chipkarte funktioniert nicht | [Liste der funktionierenden Karten](list/hbci-karten.md) |

**3.** Sollte sich der Fehler damit nicht lösen lassen, dann besuche bitte das Forum [homebanking-hilfe.de](https://homebanking-hilfe.de/forum/index.php?f=33). Zu vielen typischen Problemen sind dort Lösungen dokumentiert. Gib hierzu in der [Such-Maske](https://homebanking-hilfe.de/forum/search.php) die aufgetretene Fehlermeldung ein. Sollte kein entsprechender Beitrag existieren, der auf das Problem eingeht, kannst du dich dort kostenlos anmelden und deine Frage stellen. Das Forum wird von vielen Experten besucht. In nahezu allen Fällen wird dir geholfen werden können.

**4.** Führe ein Update auf das aktuelle [Nightly-Build](faq.md#nightly-builds_nutzen) durch. Unter <https://github.com/willuhn/hibiscus/blob/master/build/ChangeLog> kannst du nachsehen, ob der Fehler dort eventuell schon behoben ist.

**5.** Sollte das Problem immer noch bestehen, kannst du dich auch direkt per Mail an den Autor wenden. Schreibe hierzu an [hibiscus@willuhn.de](mailto:hibiscus@willuhn.de). Beachte hierbei jedoch bitte folgende Hinweise:

1. Beschreibe den Fehler möglichst exakt - am besten mit dem wortwörtlichen Fehlertext oder einem Screenshot
1. Gib die Versionsnummer von Hibiscus und Jameica sowie das verwendete Betriebssystem an
1. Hänge der Mail als Attachment die Log-Datei `jameica.log` (nach Möglichkeit gezippt) an. Öffne die Log-Datei vorher noch in einem Texteditor und schwärze ggf. vorhandene persönliche oder sensible Daten durch das Zeichen `X`.
1. Sende die Mail an [hibiscus@willuhn.de](mailto:hibiscus@willuhn.de)
