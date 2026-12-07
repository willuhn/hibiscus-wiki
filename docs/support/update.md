# Hibiscus und Jameica updaten { #hibiscus_und_jameica_updaten }

Die Anleitung zur [Neu-Installation](../handbuch/sonstiges/install.md) von Jameica und Hibiscus befinden sich [hier](../handbuch/sonstiges/install.md). Die folgenden Hinweise beziehen sich auf die Aktualisierung einer existierenden Installation.

#### Allgemeine Hinweise beim Update { #allgemeine_hinweise_beim_update }

- Um die Versionskompatibilität zwischen Hibiscus und Jameica zu gewährleisten, dürfen die Versionen nicht gemischt werden. Bei der Verwendung eines Nightly-Build von Hibiscus muss zwingend auch das Nightly-Build von Jameica verwendet werden. Wird hingegen das aktuelle Release genutzt, muss sowohl für Jameica als auch für Hibiscus das aktuelle Release installiert werden.
- Beim Update werden Benutzerdaten/Datenbanken automatisch aktualisiert. Ein "Downgrade" (also das Zurückwechseln auf die Vorversion) ist daher nicht möglich. Erstelle also vor dem Update unbedingt ein [Backup des Benutzerverzeichnisses](backup.md)

!!! warning ""

    **ACHTUNG** Kopiere **niemals** eine neue Programmversion über die alte Version. Da einige Programmbibliotheken Versionsnummern im Dateinamen tragen, würden sie nicht überschrieben werden und existieren anschliessend parallel in mehreren Versionen. Das führt anschliessend zu einem Versionsdurcheinander und Fehlern beim Programmstart. Lösche daher vorher erst das Programmverzeichnis von Jameica (nicht das [Benutzerverzeichnis](backup.md)) und gehe anschließend wie bei einer Neuinstallation vor. Da die Benutzerdaten getrennt vom Programm gespeichert werden, gehen hierbei keine Daten verloren.

## Aktualisierung { #aktualisierung }

- Zur Aktualisierung von Hibiscus genügt es in der Regel, oben im Menü auf "Datei→Einstellungen→Plugins →Updates" zu klicken und dort die aktuellste Hibiscus-Version auszuwählen. Nach einem Neustart von Jameica wird die neue Version automatisch installiert.
- Wenn dir das erwartete Update dort nicht angezeigt wird, ist deine Jameica-Version eventuell zu alt.

Wenn du zusätzlich auch Jameica aktualisieren möchtest oder Jameica aktualisiert werden muss, weil ein Plugin eine neuere Version erfordert, gehe wie folgt vor.

- Lösche das Programm-Verzeichnis der alten Programm-Version (oder benenne es um). Die Benutzerdaten gehen hierbei nicht verloren, da sie sich ja getrennt vom Programm im [Benutzerverzeichnis](backup.md) befinden. Das [Benutzerverzeichnis](backup.md) bitte NICHT umbenennen oder löschen - dort drin sind ja alle Konten, Umsätze usw. gespeichert.
- Installiere/Entpacke nun Jameica wie bei einer [Neuinstallation](../handbuch/sonstiges/install.md).
- Wenn du deine bisherigen Plugins nicht im Benutzerverzeichnis sondern im Programmordner installiert hattest, sind diese nach dem Start der neuen Jameica-Version erstmal verschwunden, da sie ja in Schritt 1 gelöscht wurden. In dem Fall:
    - Keine Panik! Es ist NICHT erforderlich, ein Backup einzupielen. Alle Daten sind nach wie vor vorhanden. Sie werden nur im Moment nicht angezeigt, weil die neue Plugin-Version noch nicht installiert ist.
- Installiere nun Hibiscus wie bei einer [Neuinstallation](../handbuch/sonstiges/install.md). Also klicke im Wesentlichen in Jameica oben im Menü auf "Datei→Plugins online suchen..." und installiere dort deine Plugins im Reiter "Verfügbare Plugins".
- Nach einem Neustart von Jameica sind alle Daten wieder vorhanden. Das Einspielen eines Backups ist nicht erforderlich.
- Falls neben Hibiscus noch andere Plugins verwendet werden (z.Bsp. XML-RPC, SynTAX, JVerein, Jollina, etc.), so müssen diese ggf. auch aktualisiert werden. Wende dich hierzu bitte an den Autor/die Projektwebseite des jeweiligen Plugins, um zu erfahren, mit welcher Jameica-Version das Plugin kompatibel ist.
- Starte nun die Anwendung wie gewohnt. Beim ersten Start werden die Benutzerdaten automatisch übernommen und ggf. aktualisiert.

## Automatische Updates { #automatische_updates }

Jameica ist standardmäßig so konfiguriert, dass es einmal pro Woche automatisch nach neuen Versionen der installierten Plugins sucht und einen Hinweis anzeigt, wenn Updates vorliegen. Zum Ändern der Einstellungen für die automatischen Updates klicke oben im Menü auf "Datei→Einstellungen→Plugins". Du findest dort unten rechts einen Button "Automatische Updates konfigurieren...". Dort können folgende Einstellungen vorgenommen werden:

- Automatische Suche nach Updates aktivieren/deaktivieren
- Intervall für die Suche nach neuen Updates in Tagen
- Auszuführende Aktion bei Vorhandensein von Updates:
    - Nur benachrichtigen
    - Automatisch herunterladen und installieren

## Nightly-Builds { #nightly-builds }

Die Versionsnummern der Nightly-Builds von Jameica, Hibiscus, SynTAX, usw. werden nicht geändert, da es hier keine Releases in dem Sinne gibt. Das bewirkt jedoch, dass Jameica neuere Versionen von Nightly-Builds nicht selbst erkennt. Wenn du also das Nightly-Build eines Plugins verwendest, wird dir unter "Datei→Einstellungen→Plugins→Updates" nie eine neuere Version dieses Plugins angezeigt. Auch dann, wenn dein Nightly-Build schon Monate alt ist. Aktualisiere es daher manuell, indem du unter "Datei→Einstellungen→Plugins→Verfügbare Plugins" das Plugin auswählst und auf "Erneut installieren..." klickst.

## Im Fehlerfall { #im_fehlerfall }

Sollte die neue Version nicht/nicht zufriedenstellend funktionieren, kann das Update problemlos rückgängig gemacht werden, indem wieder die alten Programmversionen installiert und das Backup des Benutzerverzeichnisses zurückgespielt wird.
