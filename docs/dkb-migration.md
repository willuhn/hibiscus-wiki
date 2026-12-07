---
title: "DKB - Umstellung auf neue Server-URL"
---

## DKB - Umstellung auf neue Server-URL { #dkb_-_umstellung_auf_neue_server-url }

Die DKB änderte die am Wochenende 23./24.11.2024 die URL des Bank-Servers.

<table markdown>
<tr markdown>
<td markdown="span">Bisherige Adresse</td>
<td markdown="span">banking-dkb.s-fints-pt-dkb.de/fints30</td>
<td markdown="span">Endgültig abgeschaltet: 30. September 2025</td>
</tr>
<tr markdown>
<td markdown="span">Neue Adresse</td>
<td markdown="span" colspan="2">**fints.dkb.de/fints**</td>
</tr>
</table>

!!! note ""

    **Hinweis** Stelle sicher, dass du eine aktuelle Hibiscus-Version ab 2.10.23 verwendest. Aktualisiere Hibiscus ggf. über "Datei→Einstellungen→Plugins→Updates" (bei Nightly-Build per "Datei→Einstellungen→Plugins→Verfügbare Plugins→Erneut installieren...").

### Aktuelle Hibiscus-Version ab 2.10.23 { #aktuelle_hibiscus-version_ab_21023 }

Auf der Startseite wird automatisch ein Hinweis angezeigt, wenn zu migrierende Bankzugänge existieren. Wähle die gewünschten Bankzugänge *(1)* und klicke auf "Ausgewählte Bankzugänge aktualisieren" *(2)*. Du kannst die Server-Adresse jederzeit auch in der Detailansicht des Bankzugangs manuell ändern.

**Wichtig**: Synchronisiere anschließend den Bankzugang neu wie [hier](support/list/tan-verfahren.md) beschrieben. 

![](media/support/dkb-01.png){ width="800" }

<br>
<br>

### Hibiscus Server { #hibiscus_server }

Beim Hibiscus Server ist in älteren Versionen keine Aktualisierung existierender Bankzugänge möglich. Lösche entweder die Bankzugänge und lege sie anschließend mit der neuen Adresse wieder an oder führe ein Update auf die Version 2.10.23 durch. Hier ist eine automatische Migration für PIN/TAN-Zugänge enthalten. Beim Start des Hibiscus-Servers werden diese automatisch aktualisiert. Die Migration wird in der Logdatei "jameica.log" protokolliert.

### Ältere Hibiscus-Versionen (2.10.22 und älter) { #aeltere_hibiscus-versionen_21022_und_aelter }

Die folgende Anleitung kann für ältere Hibiscus-Versionen genutzt werden, um die Umstellung manuell durchzuführen.

Hierbei wird ein neuer PIN/TAN-Bankzugang erstellt. Die existierenden Konten werden vom alten Bankzugang getrennt und dem neuen Bankzugang zugeordnet. Anschließend kann der alte Bankzugang gelöscht werden. Die Konten und Umsätze gehen hierbei nicht verloren. Die Umstellung ist "nahtlos".

*(Abbildung 1)* Starte Hibiscus und wähle links in der Navigation "Bank-Zugänge" *(1)*. Klicke danach doppelt auf den existierenden GAD/Fiducia-Bankzugang, um die Detailansicht zu öffnen *(2)*.

![](media/support/dkb-02.png){ width="800" }

<br>
<br>

*(Abbildung 2)* Stelle sicher, dass die Konten dem Bankzugang nicht mehr fest zugeordnet sind *(1)*. Entferne ggf. alle vorhandenen Häkchen und klicke danach auf "Speichern" *(2)*.

![](media/support/dkb-03.png){ width="800" }

<br>
<br>

*(Abbildung 3)* Klicke links in der Navigation auf "Bank-Zugänge" und anschließend oben rechts auf "Neuer Bank-Zugang..." *(1)*. Wähle im folgenden Dialog-Fenster das Verfahren "PIN/TAN" *(2)*. Klicke auf "Übernehmen".

![](media/support/dkb-04.png){ width="800" }

<br>
<br>

*(Abbildung 4)*  Gib als Benutzer- und Kundenkennung den Anmeldenamen ein *(1)*. Nach Eingabe der BLZ wird das Eingabefeld "Hostname/URL des Bankservers" automatisch mit der Adresse des FinTS-Servers vorbefüllt. Die neue Adresse *(2))* lautet **fints.dkb.de/fints**
<br>

Klicke danach auf "Übernehmen" *(3)*.

![](media/support/dkb-05.png){ width="800" }

<br>
<br>

*(Abbildung 5)*  Klicke anschließend auf "Speichern" *(1)* sowie "Synchronisieren" *(2)*, um die Funktionsfähigkeit des Bankzugangs zu prüfen.

Wähle bei der Synchronisierung das gewünschte TAN-Verfahren aus. Auf die Frage, ob die Konten automatisch angelegt werden sollen, antworte mit **Nein**. Die Konten sind ja bereits vorhanden und sollen lediglich auf den neuen Bankzugang umgestellt werden.

![](media/support/dkb-06.png){ width="800" }

<br>
<br>

*(Abbildung 6)*  Nachdem der Bankzugang erfolgreich synchronisiert wurde, aktiviere die Häkchen in der Tabelle "Fest zugeordnete Konten" bei den umzustellenden Konten *(1)*. Gib außerdem in "Alias-Name" *(2)* eine sprechende Bezeichnung für den neuen Bankzugang an, damit du ihn vom alten Bankzugang unterscheiden kannst. Klicke anschließend auf "Speichern" *(3)*.

![](media/support/dkb-07.png){ width="800" }

<br>
<br>

*(Abbildung 7)*  Klicke in der Liste der Bankzugänge mit der rechten Maustaste auf den alten Bankzugang und wähle im Kontextmenü "Löschen" *(1)*.

![](media/support/dkb-08.png){ width="800" }

<br>
<br>

Die Migration ist damit abgeschlossen.
