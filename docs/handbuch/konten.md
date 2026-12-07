---
title: "Konten"
---

# Hibiscus Benutzer-Handbuch { #hibiscus_benutzer-handbuch }

## Konten { #konten }

In Hibiscus können sie mehrere Konten und Depots, Punkte-Konten, sowie viele weitere Kontotypen, verwalten. 

Zur Auszahl stehen folgende Kontotypen:

- Kontokorrent- / Girokonto
- Sparkonto
- Festgeldkonto (Termineinlagen)
- Kredit- / Darlehenskonto
- Kreditkartenkonto
- Fond-Depot bei einer Kapitalanlagegesellschaft
- Bausparvertrag
- Versicherungsvertrag
- Sonstige (nicht zuordenbar)

Weitere Kontotypen sind via AddOns verfügbar. Beliebte AddOns sind Mahoe (Schwäbisch Hall Bausparkasse, uva.) und Mashup (Paypal, uva.).

AddOns:

[Unterstützte Banken via Scripting bzw. Hibiscus-Addons](../support/list/banken/scripting.md)
<https://www.willuhn.de/wiki/doku.php?id=support:list:punkte:scripting>

Sie haben die Möglichkeit die Konten online- und offline zu führen.

### Online Konten { #online_konten }

Online-Konten können Sie mit einer Bank abgleichen. Hierfür ist es notwendig die Zugangsdaten unter Start / Hibiscus / Bank-Zugänge anzulegen. Wenn Sie mit der Anlage der Bankzugangsdaten beginnen, können Sie anschließend bequem viele Daten in die Konto-Anlage übernehmen. Einfach unter Start / Hibiscus / Konten auf "Konten über den Bank-Zugang importieren.." klicken. Es ist aber auch möglich zunächst ein Konto manuell anzulegen, die Bankzugangsdaten anschließend einzugeben und diese dem Konto zuzuordnen (umständlicher).

### Offline Konten { #offline_konten }

Offline-Konten sind nur lokal vorhanden - es erfolgt kein Abgleich mit einer Bank.

Um ein Offline-Konto zu verwenden, aktiviere auf der Registerkarte "Zugangsdaten" unter dem Feld "BIC" die Option "Offline-Konto". Da die Felder Kundenkennung, Kontonummer und Bankleitzahl Pflichtfelder sind, gib dort einen beliebigen Wert (z.B. "0") ein.

Behalten Sie mehr Überblick durch Offline-Konten:

- Wie viel Geld haben Sie an Familie, Freunde und Bekannte verliehen?
- Wie viel Geld ist in der Mannschaftskasse?
- Welche Umsätze hatte mein bereits gekündigtes (nicht mehr bei der Bank existierendes) Konto?
- Welche Umsätze sind auf dem Konto, welches bei meiner Bank nicht per HBCI/FinTS/Web abrufbar ist (z.B. VISA-Karte bei der DKB)?
- Wie viel Geschäftsanteile habe ich bei der MünchenerHyp? (Voraussetzung für ein Darlehen, nicht online abrufbar)
- und vieles mehr

Offline Konten können unter anderem hilfreich sein, wenn Sie z.B. für die Steuererklärung historische Daten benötigen oder Langzeit-Statistiken wünschen, die selbst ein Kreditinstitutswechsel überstehen. Kreditkarten sind nur relativ kurz gültig, teilweise geht mit der neuen Kreditkarte auch eine neue Kreditkartennummer einher, wollen Sie alle Umsätze seit der ersten Kreditkarte auswerten macht es Sinn für jede alte Karte ein Offline Konto anzulegen. 

## Konten anlegen { #konten_anlegen }

### Konten aus Sicherheitsmedium importieren { #konten_aus_sicherheitsmedium_importieren }

[![](../media/handbuch/konten_aus_sicherheitsmedium_erste_start.png){ width="70" align=right }](../media/handbuch/konten_aus_sicherheitsmedium_erste_start.png)
In diesem Kapitel behandeln wir die Verwaltung der Konten. Im ersten Beispiel erfolgt die Kontoerfassung automatisch aus dem Schlüssel. Der Import der Konten ist sehr einfach, da der Schlüssel ja bereits angelegt ist. Ist der Schlüssel vom Bankinstitut freigeschaltet worden, wird er jetzt zum ersten mal eingesetzt.Zuerst bitte den USB-Stick am PC einstecken und anschließend Öffnen Sie dazu Hibiscus, es wird sich das Begrüßungsfenster öffnen. Hier wählen [![](../media/handbuch/konten_aus_sicherheitsmedium.png){ width="70" align=right }](../media/handbuch/konten_aus_sicherheitsmedium.png)Sie bitte im linken Register "Konten" dadurch wird sich ein neues Fenster öffnen.

Das neue Fenster bietet die Möglichkeit die Konten aus dem Schlüssel zu importieren. Hier können Sie komfortabel "Konten aus Sicherheitsmedium ermitteln" auswählen. Bitte halten Sie ihr Passwort für den Schlüssel bereit.

[![](../media/handbuch/auswahl_des_sicherheitsmediums.png){ width="70" align=right }](../media/handbuch/auswahl_des_sicherheitsmediums.png) 
Durch die Auswahl wird Hibiscus nach dem Schlüsselformat fragen. Es wird jetzt in dem kleinen Auswahlfenster das Format des Schlüssels gewählt. Es ist bereits "Schlüsseldiskette (RDH)" markiert. Sie können hier mit "Übernehmen" die Auswahl beenden. 

!!! note ""

    Hinweis: Bewahren sie das Passwort nicht neben dem PC auf!

[![](../media/handbuch/auswahl_des_sicherheitsmediums_import.png){ width="70" align=right }](../media/handbuch/auswahl_des_sicherheitsmediums_import.png)Im neuen Fenster werden Sie dazu aufgefordert das Passwort für die Schlüsseldatei einzugeben. Nach dem das Geschehen ist nur noch mit "OK" bestätigen. Das Fenster wird sich danach schließen und die Konten sind in Hibiscus eingefügt. Sie werden dann in dem neuen Fenster "Konten" angezeigt.
[![](../media/handbuch/konten_angelegt.png){ width="70" align=right }](../media/handbuch/konten_angelegt.png)

Es ist geschafft jetzt wird sich das Fenster "Konten" wieder zeigen und alle Konten werden dort angezeigt. Im Beispielbild sind einmal 3 Konten dem Schlüssel zugeordnet worden. In der unteren Zeile zeigt Hibiscus eine Meldung in grün "Konten erfolgreich angelegt"

[![](../media/handbuch/konten_aktualisieren.png){ width="70" align=right }](../media/handbuch/konten_aktualisieren.png)
Nachdem Sie die Konten erfolgreich angelegt haben schließen sie bitte Hibiscus.

Hibiscus wird jetzt neu gestartet und es wird sich ein neues Begrüßungsfenster zeigen. Bitte stecken Sie den 
USB-Stick am PC ein. Hibiscus verfügt jetzt über 
[![](../media/handbuch/konten_aus_sicherheitsmedium_aktuakisieren.png){ width="50" align=right }](../media/handbuch/konten_aus_sicherheitsmedium_aktuakisieren.png)Bankdaten und zeigt das diese nicht aktuell sind. Sie können sich durch ein Klick am Ende der Zeile "Konten" alle eingetragenen Konten anzeigen lassen. Klicken Sie bitte auf "Konten Synchronisieren" Hibiscus wird wieder nach dem Passwort für den Schlüssel fragen. Im Anschluß nach der Eingabe wird Hibiscus sofort die Aktion ausführen. Im Beispielbild sind einmal 3 Konten angelegt. 

### Konten manuell anlegen mit Schlüsseldiskette { #konten_manuell_anlegen_mit_schluesseldiskette }

[![](../media/handbuch/konten_manuell_anlegen.png){ width="70" align=right }](../media/handbuch/konten_manuell_anlegen.png)
Einige Banken unterstützen das Anlegen der Konten aus dem Schlüssel nicht, daher werden in diesem Fall die Konten manuell angelegt. Das manuelle Anlegen der Konten geht auch sehr einfach. Nach dem Sie Hibiscus gestartet haben, bitte im linken Register "Konten" wählen. Bitte klicken Sie dann auf die Auswahl "Neues Konto".

[![](../media/handbuch/konten_daten_eingeben.png){ width="70" align=right }](../media/handbuch/konten_daten_eingeben.png)
Im aktuellen Fenster können Sie die Benutzerdaten in die entsprechenden farblich unterlegten Felder eingeben. In der Zeile "Sicherheitsmedium" wählen Sie bitte "Schlüsseldiskette (RDH)" Als Benutzerdaten sind erforderlich:

!!! note ""

    Eine Bezeichnung des Kontos; Ein Kontoinhaber; Eine Kundennummer / Benutzerkennung; Eine Kontonummer; Eine Bankleitzahl! Diese Daten bekommen Sie vom Bankinstitut.

[![](../media/handbuch/konten_manuell_eingegeben.png){ width="70" align=right }](../media/handbuch/konten_manuell_eingegeben.png)
Nach Ihrer Eingabe wird das wie im Beispielbild aussehen. Wenn alle Eintragungen vorgenommen sind klicken Sie bitte auf "speichern". Jetzt bitte den USB-Stick am PC einstecken. Um das Konto zu aktivieren klicken Sie bitte auf  "Saldo und Umsätze abrufen". Hibiscus wird das erste mal Ihre Daten vom Bankinstitut aktualisieren.

[![](../media/handbuch/konten_manuell_angelegt.png){ width="70" align=right }](../media/handbuch/konten_manuell_angelegt.png)
Im unteren Bereich können Sie beobachten wie Hibiscus arbeitet. nach erfolgter Aktion zeigt Hibiscus eine Meldung in grüner Schrift "HBCI-Übertragung erfolgreich beendet". Sofort sehen Sie neben der Zeile "Saldo" Ihren aktuellen Kontostand und rechts das Datum und Uhrzeit der Aktion.
