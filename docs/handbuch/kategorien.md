---
title: "Umsatz-Kategorien"
---

# Hibiscus Benutzer-Handbuch { #hibiscus_benutzer-handbuch }

## Umsatz-Kategorien { #umsatz-kategorien }

[![](../media/handbuch/umsatz-kategorien.png){ width="70" align=right }](../media/handbuch/umsatz-kategorien.png)
Mit Hilfe von Umsatz-Kategorien haben Sie die Möglichkeit Ihre Einnahmen und Ausgaben zu analysieren und zu kategorisieren für eine spätere Auswertung. Sie erreichen das Fenster zum Verwalten der Kategorien über den Menüpunkt **"Hibiscus" → "Einstellungen"** und dann die 4.Registerkarte **"Umsatz-Kategorien"**. (nicht verwechseln mit "Hibiscus" im Navigationsmenü auf der linken Seite; hier geht es um die Textzeile darüber "Datei-Hilfe-Hibiscus")

### Anlegen neuer Umsatz-Kategorien { #anlegen_neuer_umsatz-kategorien }

[![](../media/handbuch/kategorie-anlegen.png){ width="70" align=right }](../media/handbuch/kategorie-anlegen.png)
Um eine neue Kategorie anzulegen, klicken Sie unten rechts auf den Button "Neue Umsatz-Kategorie".  Hier können Sie nun die Bezeichnung der Kategorie eingeben, falls gewünscht auch eine eigene Farbe für die Kategorie angeben. Des weiteren haben Sie die Möglichkeit Werte für Sortierung anzugeben oder aber auch die Über-Kategorie festzulegen. Im unteren Bereich können Sie noch festlegen, ob es sich um eine Einnahmen- oder Ausgaben-Kategorie handelt. Dies ist später hilfreich, wenn Sie Ihren Kontoumsätzen Kategorien zuordnen wollen, da Sie bei einer Einnahme-Buchung dann automatisch auch nur Einnahme-Kategorien angezeigt bekommen.

!!! note ""

    Wenn Sie eine Kategorie für Einnahmen und Ausgaben verwenden möchten, so wählen Sie bitte bei Art des Umsatzes "egal".

### Bearbeiten/Löschen von Umsatz-Kategorien { #bearbeiten_loeschen_von_umsatz-kategorien }

Sie können bestehende Umsatz-Kategorien nach bearbeiten, in dem Sie in der Kategorienliste auf diese doppelt klicken zum Öffnen oder aber mit der rechten Maustaste darauf klicken und auf "Öffnen" klicken. Ebenso können Sie nicht mehr benötigte Kategorien mit Rechtsklick und dann auf "Löschen" wieder entfernen.

### Suchbegriffe für automatische Kategorisierung { #suchbegriffe_fuer_automatische_kategorisierung }

Sie können im Feld "Suchbegriff" bei jeder Kategorie einen Suchschlüssel hinterlegen. Dieser wird verwendet, um neu angelegte Umsätze beim Abrufen von der Bank automatisch zu kategorisieren.

Sie haben die Möglichkeit, einen oder mehrere Begriffe (komma-getrennt) einzugeben (z.B. "Sollzinsen" oder "Edeka, Aldi, Netto"). Dann wird diese Kategorie automatisch neuen Umsätzen zugeordnet, in denen einer der genannten Begriffe im Verwendungszweck auftaucht.

Für komplexere Suchmuster können Sie alternativ sogenannte [reguläre Ausdrücke](http://de.wikipedia.org/wiki/Regul%C3%A4rer_Ausdruck) verwenden.

#### Details { #details }

Grundsatz: 
Ein gezieltes Suchen in einzelnen Feldern ist nicht möglich, aber auch nicht notwendig. Denn alle Felder werden zusammen nach dem gesuchten Text durchsucht.
Wenn der Begriff in einem der Felder enthalten ist, wird der Umsatz der Kategorie zugeordnet.

Durchsuchte Felder: Gegenkontoinhaber Gegenkontonummer Verwendungszweck

Es gibt zwei Arten von Suchbegriffen: <'normaler' Suchbegriff> bzw. &lt;Suchbegriff ist ein regulärer Ausdruck>

##### Die Suche mit normalem Suchbegriff... { #die_suche_mit_normalem_suchbegriff }

- ignoriert Groß-/Kleinschreibung
- duch Komma "," getrennte Begriffe werden alle getrennt und einzeln gesucht: "Aldi, Lidl" findet: "Aldi" ODER "Lidl"
- kann nicht nach Kommas "," suchen. → Tipp: Hierzu regulären Ausdruck verwenden.
- sucht den Text nur in einem beliebigen Datenfeld, aber nicht über mehrere Felder hinweg. → regulärer Ausdruck
- kann keine Platzhalterzeichen (z.B: "Verein\*trag").  → regulärer Ausdruck

##### Die Suche nach regulärem Ausdruck... { #die_suche_nach_regulaerem_ausdruck }

- muss jeweils aktiviert werden: \[✔\] Suchbegriff ist reg. Ausdruck
- ignoriert Groß-/Kleinschreibung
- sucht über mehrere Felder hinweg<br>

**Beispiele**

<table markdown>
<tr markdown>
<th markdown="span" colspan="2" style="text-align:left">Suche über zwei Daten-Feldern hinweg:</th>
</tr>
<tr markdown>
<td markdown="span" style="text-align:left">regulärer Ausdruck</td>
<td markdown="span">`(.*?Finanzamt Hamburg.*?12345.*?EINK\.ST.*?)`</td>
</tr>
<tr markdown>
<td markdown="span">findet im Gegenkonto-Inhaber</td>
<td markdown="span" style="text-align:left">`FINANZAMT HAMBURG`</td>
</tr>
<tr markdown>
<td markdown="span" style="text-align:left">und im Verwendungszweck</td>
<td markdown="span" style="text-align:left">`12345/11111 EINK.ST 2012`</td>
</tr>
</table>

<table markdown>
<tr markdown>
<th markdown="span" colspan="2" style="text-align:left">Suche nach Text mit Punkt "." und Komma ",":</th>
</tr>
<tr markdown>
<td markdown="span" style="text-align:left">regulärer Ausdruck</td>
<td markdown="span" style="text-align:left">`(.*?DR\. Meier, Zahnarzt, Hamburg.*?)`</td>
</tr>
<tr markdown>
<td markdown="span" style="text-align:left">findet in:</td>
<td markdown="span" style="text-align:left">`Dr. Meier, Zahnarzt, Hamburg`</td>
</tr>
</table>

<table markdown>
<tr markdown>
<th markdown="span" colspan="2" style="text-align:left">Suche nach Text A oder Text B mit Punkt "." und Leerzeichen " ":</th>
</tr>
<tr markdown>
<td markdown="span" style="text-align:left">regulärer Ausdruck</td>
<td markdown="span">`(.*?mcdonalds.*?|.*?takeaway\.com.*?|.*?burger king.*?)`</td>
</tr>
<tr markdown>
<td markdown="span" style="text-align:left">findet z.B.:</td>
<td markdown="span">`BELASTUNG 01105 MCDONALDS und PP. TAKEAWAY.COM PAY und BELASTUNG BURGER KING KARLSRUHE`</td>
</tr>
</table>

**Tipps zum reg. Ausdruck**<br>
`\.` Sucht nach einem Punkt<br>
`.*?` Sucht nach mehreren oder keinem beliebigem Zeichen. (Wie \* bei Windows)<br>
`|` Entspricht oder. Suche nach A oder B. (.\*?A.\*?|.\*?B.\*?)<br>

### Manuelle Zuordnung von Kategorien { #manuelle_zuordnung_von_kategorien }

[![](../media/handbuch/kategorien-zuordnen.png){ width="70" align=right }](../media/handbuch/kategorien-zuordnen.png)
Neben der automatischen Zuordnung von Kategorien zu Buchungen, wie oben beschrieben, haben Sie selbstverständlich auch die Möglichkeit Umsätzen manuell Kategorien zu zuordnen. 
Zum einen können Sie, wenn Sie sich im Bereich "Auswertungen" → "Kontoauszüge" befinden, eine Umsatzbuchung mit der rechten Maustaste anklicken. Aus dem sich öffnenden Menü wählen Sie "Umsatz-Kategorie zuordnen...". In dem öffnenden Dialog haben Sie nun die Möglichkeit eine Kategorie auszuwählen. 

!!! note ""

    Beachten Sie an dieser Stelle nochmal den Hinweis, bei Einnahme-Buchung erhalten Sie nur Einnahme- und "Egal"-Kategorien angezeigt, jedoch keine Ausgaben-Kategorien.

[![](../media/handbuch/umsatz-nach-kategorien.png){ width="70" align=right }](../media/handbuch/umsatz-nach-kategorien.png)
Eine weitere Möglichkeit zum Kategorisieren bietet sich im Bereich "Auswertungen" → "Umsätze nach Kategorien". Hier können Sie auch gleich schön übersichtlich sehen, welchen Buchungen noch keine Kategorien zugeordnet sind. Die nicht zugeordneten Umsätze erscheinen hier unter "Nicht zugeordnet". Ein Rechtsklick auf eine Buchung bringt Sie auch hier wieder zum Auswahlmenü und dem Eintrag "Umsatz-Kategorie zuordnen...".
