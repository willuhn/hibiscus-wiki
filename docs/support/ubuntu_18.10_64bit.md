# Hibiscus auf Ubuntu 18.10 64bit { #hibiscus_auf_ubuntu_1810_64bit }

## Allgemeine Hinweise zur Installation { #allgemeine_hinweise_zur_installation }

[![](../media/support/hib-18.10-1.png){ width="200" align=right }](../media/support/hib-18.10-1.png)

Die Einrichtung und Verwendung von Hibiscus wird hier aufgezeigt. Die Installation ist als abzuarbeitende Anleitung zu verstehen. Das Interesse dieses WIKI ist, Hibiscus unter Ubuntu 18.10 64bit Cosmic zu erklären, hierbei wird ein neues, frisches, sauberes Ubuntu 18.10 64bit als Grundlage genutzt. Es wurden noch keine Pakete installiert, nur die Updates nach der Neuinstallation. Es besteht auch die Möglichkeit, die Installation sehr komfortabel über eine PPA *"Paketquelle"* durchzuführen. Erläuterungen dazu im Artikel.

Beispielbilder:
Änderungen sind lediglich, das Dock wurde nach unten verlegt und verkleinert!

## 1. Hibiscus: Installation über eine PPA { #hibiscusinstallation_ueber_eine_ppa }

Für die Installation von Hibiscus 2.8.6 steht eine PPA zur Verfügung, diese PPA beinhaltet für 18.10 amd64 2 Pakete.

Zufügen der Softwarequelle, ein Terminal öffnen und die beiden Zeilen, einzeln kopieren und im Terminal einfügen, dann die Enter-Taste drücken, das Passwort eingeben.

1. sudo add-apt-repository ppa:marko-preuss/hibiscus
1. sudo apt-get update

[![](../media/support/hib-18.10-2.png){ width="200" align=right }](../media/support/hib-18.10-2.png)

Die Softwarequelle über *"Ubuntu-Software"* zufügen ist auch möglich. 

Nach dem eintragen der Softwarequelle den Computer neu starten. Dann im Softwarecenter *"Synaptic Package Manager"* suchen und installieren falls er noch nicht vorhanden ist.

!!! note ""

    Hinweise: Ubuntu-Software, kann nicht alle zugefügten Programme anzeigen, daher den *"Synaptic Package Manager"* nutzen.

Es steht das Service Paket "hibiscus-ppa" zur Verfügung, dieses installiert Open-JDK-11, Treiber für HBCI-Kartenleser, Jameica. Es eignet sich bei einer Neuinstallation von Ubuntu, wenn noch kein anderes Java installiert ist.

Den  *"Synaptic Package Manager"* öffnen und nach *"hibiscus-ppa"* suchen, das Paket installieren.

!!! note ""

    Hinweise: Nach der Installation den Computer neu starten, dass alle Treiber geladen werden können.

1. Nur Jameica/Hibiscus

[![](../media/support/hib-18.10-2.png){ width="200" align=right }](../media/support/hib-18.10-2.png)

Es steht das Paket "hibiscus-orig" zur Verfügung, dieses installiert nur Jameica/Hibiscus. Java und Treiber für Geräte müssen nachinstalliert werden

Den  *"Synaptic Package Manager"* öffnen und nach *"hibiscus-orig"* suchen, das Paket installieren.

## 3. Hibiscus: Den ersten Start vorbereiten { #hibiscusden_ersten_start_vorbereiten }

[![](../media/support/hib-18.10-4.png){ width="200" align=right }](../media/support/hib-18.10-4.png)

!!! note ""

    Hinweise: Im weiteren Verlauf dieses WIKI gehen wir von der Installation des Paketes *"hibiscus-ppa"* aus.

Einen Links-Klick auf *"Anwendungen anzeigen"* ausführen. In unserem Fall ganz unten rechts. 

Oben in der Suchzeile "Hibiscus" eingeben, dass Symbol von Hibiscus wird angezeigt.

Einen *"Links-Klick"* auf Hibiscus ausführen. Hibiscus wird starten, der erste Start kann einige Sekunden dauern.

[![](../media/support/hib-18.10-5.png){ width="200" align=right }](../media/support/hib-18.10-5.png)

Es empfiehlt sich einen Starter in der Menüleiste anzulegen. Einen *"Rechts-Klick"* auf das Hibiscus Symbol ausführen, nun hier *"Zu Favoriten hinzufügen"* auswählen. Das Fenster wird geschlossen oben links, durch einen *"Links-Klick"* auf *"Aktivitäten"*.
Nach dem Zufügen in die Menüleiste, den Computer neu starten.

In der weiteren Folge, beziehen sich die Ausführungen auf den kleinen Starter in der Menüleiste.

## 4. Hibiscus: Der erste Start { #hibiscusder_erste_start }

[![](../media/support/hib-18.10-5.png){ width="200" align=right }](../media/support/hib-18.10-5.png)

**Hibiscus starten**

Nach den Hochfahren des Computers einen *"Links-Klick"* auf Hibiscus Symbol in der Menüleiste ausführen.

Hibiscus wird nun starten, der erste Start kann einige Sekunden dauern.

[![](../media/support/hib-18.10-6.png){ width="200" align=right }](../media/support/hib-18.10-6.png)
**Hibiscus starten 1. Eingabe erforderlich**

Hibiscus startet, als erstes wird der *"Benutzerordner angelegt"*, es empfiehlt sich das vorgeschlagene Verzeichnis von Hibiscus anlegen zu lassen. Später bei Updates gehen die Benutzerdaten dann nicht verloren.

Hier das Kästchen mit einem *"Links-Klick"* aktivieren, abschließend auf *"Übernehmen"* einen *"Links-Klick"* ausführen.
[![](../media/support/hib-18.10-7.png){ width="200" align=right }](../media/support/hib-18.10-7.png)
Hibiscus wird den Start fortsetzen.

**Hibiscus starten 2. Eingabe erforderlich**

Hibiscus startet das Grundprogramm *"Jameica"*, dies wird auch in einem kleinen Fenster angezeigt.
Als nächstes wird ein Passwort für Hibiscus vergeben, dieses wird dann bei jedem Programmstart verlangt!

[![](../media/support/hib-18.10-8.png){ width="200" align=right }](../media/support/hib-18.10-8.png)

!!! warning ""

    Hinweise: ACHTUNG! Verwenden Sie ein sicheres Passwort! [WIKI](https://de.wikipedia.org/wiki/Passwort)

Ein Passwort eingeben, dass Passwort wiederholen, abschließend auf *"OK"* einen *"Links-Klick"* ausführen.

Hibiscus wird den Start fortsetzen.

## 5. Hibiscus: Start - Das Begrüßungsfenster { #hibiscusstart_-_das_begruessungsfenster }

[![](../media/support/hib-18.10-9.png){ width="200" align=right }](../media/support/hib-18.10-9.png)
Nach dem ersten Start zeigt Hibiscus das Begrüßungsfenster, in dieser Form wird es nicht wieder geöffnet.
Später startet Hibiscus immer gleich das Anwendungsprogramm.

!!! note ""

    Hinweise: Es empfiehlt sich das Fenster zu maximieren, für beste Ansicht.

Hier sind einige Eingaben erforderlich.

[![](../media/support/hib-18.10-10.png){ width="200" align=right }](../media/support/hib-18.10-10.png)

1\. Im rechten unteren Bereich, einen *"Links-Klick"* auf *"Online-Updates aktivieren"* ausführen. Wenn ein Update zur Verfügung steht kommt beim Start eine Meldung.

2\. Im rechten oberen Bereich, einen *"Links-Klick"* auf *"Plugins Online suchen"* ausführen. Das Fenster von Hibiscus wird sich weiter öffnen

Im rechten Bereich wird das Plugin Hibiscus angezeigt, hier steht auch die aktuelle Version. Im aktuellen Fall ist das die *"2.8.6"*, das Plugin wird durch einen *"Links-Klick"* auf *"Installieren"* auf dem Computer installiert.

[![](../media/support/hib-18.10-11.png){ width="200" align=right }](../media/support/hib-18.10-11.png)
Nach dem *"Links-Klick"* auf *"Installieren"* kommt noch einmal eine Sicherheitsabfrage, hier wird auch die Versionsnummer nochmals angezeigt. Die Installation vom Hibiscus Plugin mit einem *"Links-Klick"* auf *"OK"* ausführen.

Hibiscus wird das Plugin installieren. Nachdem das Plugin Hibiscus installiert ist, Hibiscus schließen. Nun den Computer neu starten, hiermit ist der erste Start von Hibiscus abgeschlossen.

## 6. Hibiscus: Start - Das Anwendungsprogramm { #hibiscusstart_-_das_anwendungsprogramm }

[![](../media/support/hib-18.10-5.png){ width="200" align=right }](../media/support/hib-18.10-5.png)
**Hibiscus starten**

Nach den Hochfahren des Computers einen *"Links-Klick"* auf Hibiscus Symbol in der Menüleiste ausführen.

Hibiscus wird nun starten, der erste Start kann einige Sekunden dauern. Das Fenster öffnet sich, hier muss das Passwort eingegeben werden, dass Passwort welches beim ersten Start von Hibiscus vergeben wurde.

Nach der Eingabe einen *"Links-Klick"* auf *"OK"* ausführen, Hibiscus prüft das Passwort, das Benutzerverzeichnis und wird dann starten.
[![](../media/support/hib-18.10-12.png){ width="200" align=right }](../media/support/hib-18.10-12.png)

Hibiscus öffnet das Anwenderprogramm mit dem Begrüßungsfenster. in dieser Form wird es nicht wieder geöffnet.
Später startet Hibiscus immer gleich die Banking Anwendung.

!!! warning ""

    Hinweise: ACHTUNG! Hibiscus ist hier noch nicht einsatzbereit, weitere Konfiguration ist erforderlich.

# Hibiscus Bankzugang einrichten { #hibiscus_bankzugang_einrichten }

Hibiscus startet das Anwenderprogramm zum ersten mal, hier wird nach dem Bankzugang gefragt.

1\. HBCI-Karte

2\. Schlüsseldiskette

3\. PIN/TAN oder CHIP/TAN 

Am sichersten ist die Verwendung mit einem Bankzugang der das Verfahren HBCI-Karte unterstützt.

!!! warning ""

    Hinweise: ACHTUNG! Sicher heißt auch hier immer, der Umgang mit den Zugangsdaten! Passwörter / HBCI-Karte / Kartenleser

## 1. Zugang mit HBCI-Karte { #zugang_mit_hbci-karte }

Das Verfahren HBCI-Karte ermöglicht nach der Einrichtung einfachen Umgang mit der Banking Anwendung.
Die Einrichtung ist nicht sehr schwer.

**HBCI-Karte Voraussetzungen**

[![](../media/support/18.04-hib-17.png){ width="150" align=right }](../media/support/18.04-hib-17.png)

1\. Eine Bank die das Verfahren HBCI-Karte anbietet z.B. DKB 

2\. Eine HBCI-Karte (wird von der Bank ausgegeben)

3\. Einen HBCI-Kartenleser mit PIN-PAD

!!! warning ""

    Hinweise: ACHTUNG! Der PIN darf nicht falsch eingegeben werden, nach 3 Versuchen ist die HBCI-Karte nicht mehr nutzbar, der PIN kann aus Sicherheitsgründen nicht zurückgesetzt oder erneuert werden. Es muss eine neue HBCI-Karte angeschafft werden.

**HBCI-Kartenleser**

Hier kommen bestimmt Fragen, welchen Kartenleser soll ich denn nehmen?

1\. getstete Kartenleser unter Ubuntu 18.10 Cosmic sind hier aufgelistet:

[Hibiscus WIKI getestete Kartenleser](list/kartenleser/index.md)

[ubuntuusers WIKI HBCI-Kartenleser](https://wiki.ubuntuusers.de/HBCI_Kartenleser/)

[ubuntuusers HBCI-Kartenleser mit Hibiscus](https://wiki.ubuntuusers.de/HBCI_Kartenleser_mit_Hibiscus/)

In der weiteren Folge dieser Anleitung, bezieht es sich auf den Kartenleser von REINER SCT. Andere Kartenleser funktionieren aber nach dem gleichen Prinzip.

## 2. Einen Kartenleser mit HBCI-Karte einrichten { #einen_kartenleser_mit_hbci-karte_einrichten }

Banken geben, aus Sicherheitsgründen, verschieden konfigurierte HBCI-Karten aus. Hierbei erhält man nur die HBCI-Karte auf der z.B. nur der PIN hinterlegt ist.

!!! note ""

    Hinweise: In weiteren Schreiben der Bank erhält man die PIN-Nummer, den Bankservernamen und eine Nummer die als Benutzerkennung verwendet wird. Auch Bankmitarbeiter sind nur Menschen und machen Fehler, [Bankservernamen prüfen](http://www.hbci-zka.de/institute/institut_auswahl.htm).

Somit wird auf dem Postweg alles getrennt versendet.

**HBCI-Kartenleser einrichten**

Nach dem Hochfahren des Computers einen *"Links-Klick"* auf Hibiscus Symbol in der Menüleiste ausführen.

[![](../media/support/hib-18.10-5.png){ width="150" align=right }](../media/support/hib-18.10-5.png)

Hibiscus wird nun starten, der Start kann einige Sekunden dauern. Das Fenster öffnet sich, hier muss das Passwort eingegeben werden, dass Passwort welches beim ersten Start von Hibiscus vergeben wurde.

Nach der Eingabe einen *"Links-Klick"* auf *"OK"* ausführen, Hibiscus prüft das Passwort, das Benutzerverzeichnis und wird dann starten.

[![](../media/support/hib-18.10-13.png){ width="150" align=right }](../media/support/hib-18.10-13.png)

Hibiscus öffnet das Anwenderprogramm mit dem Begrüßungsfenster. in dieser Form wird es nicht wieder geöffnet.
Später startet Hibiscus immer gleich die Banking Anwendung.

Im rechten Bereich einen *"Links-Klick"* auf *"Bank-Zugang einrichten"* ausführen. Hibiscus wird ein weiteres Fenster öffnen, hier mit einen *"Links-Klick"* *"Chipkartenleser"* auswählen, abschließend einen *"Links-Klick"* auf *"Übernehmen"* ausführen.

Hibiscus ist nun für die Verwendung von HBCI-Kartenlesern voreingestellt.

**HBCI-Kartenleser automatisch konfigurieren**

[![](../media/support/hib-18.10-14.png){ width="150" align=right }](../media/support/hib-18.10-14.png)
Hibiscus hat das Fenster für die Konfiguration der HBCI-Kartenleser geöffnet.

Jetzt den o.g. HBCI-Kartenleser an den Computer anschließen. Nachfolgend die HBCI Karte einstecken.

!!! note ""

    Hinweise: Der CHIP der HBCI-Karte zeigt hierbei zur Person, bzw. in Richtung des PIN-PAD.

[![](../media/support/hib-18.10-15.png){ width="150" align=right }](../media/support/hib-18.10-15.png)

Im rechten oberen Bereich einen *"Links-Klick"* auf *"Kartenleser suchen"* ausführen. Hibiscus wird nun nach angeschlossenen HBCI-Kartenlesern suchen. Wenn die Abfrage kommt, ob die HBCI-Karte eingesteckt ist einen *"Links-Klick"* auf *"JA"* ausführen. 

!!! note ""

    Hinweise: Hibiscus unterstützt eine Vielzahl von HBCI-Kartenlesern, die automatische Suche soll nur das erste sein was versucht wird. Sollte ein Kartenleser nicht gefunden werden kann dieser u.U. manuell angelegt werden, dazu weiter unten mehr.

[![](../media/support/hib-18.10-18.png){ width="150" align=right }](../media/support/hib-18.10-18.png) [![](../media/support/hib-18.10-17.png){ width="150" align=right }](../media/support/hib-18.10-17.png) [![](../media/support/hib-18.10-16.png){ width="150" align=right }](../media/support/hib-18.10-16.png) 

Hibiscus wird nun nach HBCI-Kartenlesern suchen, nach einiger Zeit wird die Suche stoppen, der Kartenleser wurde entdeckt. Der o.g. HBCI-Kartenleser blinkt nun rechts gelb, dies zeigt an das der PIN eingegeben werden muss, abschließend auf die grüne Taste drücken um den PIN zu bestätigen.

!!! note ""

    Hinweise: Wurde die HBCI-Karte nicht gefunden, ist davon auszugehen das die HBCI-Karte leer ist!

Hibiscus prüft die Information vom Kartenleser, erkennt das der PIN eingegeben wurde und legt den HBCI-Kartenleser an.

Die Abfolge sei hier einmal gezeigt. Der HBCI-Kartenleser ist nun in Hibiscus eingerichtet.

Nun Hibiscus schließen, abschließend den Computer neu starten.

## 4. Zugang mit HBCI-Karte Bankdaten automatisch anlegen { #zugang_mit_hbci-karte_bankdaten_automatisch_anlegen }

Nach dem Hochfahren des Computers einen *"Links-Klick"* auf Hibiscus Symbol in der Menüleiste ausführen.
[![](../media/support/hib-18.10-19.png){ width="150" align=right }](../media/support/hib-18.10-19.png)

Hibiscus wird nun starten, der Start kann einige Sekunden dauern. Das Fenster öffnet sich, hier muss das Passwort eingegeben werden, dass Passwort welches beim ersten Start von Hibiscus vergeben wurde.

[![](../media/support/hib-18.10-20.png){ width="150" align=right }](../media/support/hib-18.10-20.png)
Nach der Eingabe einen *"Links-Klick"* auf *"OK"* ausführen, Hibiscus prüft das Passwort, das Benutzerverzeichnis und wird dann starten.

Im linken Bereich einen *"Links-Klick"* auf *"Bank-Zugänge"* ausführen, im Vorschaubild einmal rot umrandet. Hibiscus wird das Fenster dafür öffnen. Im rechten Bereich wird der angelegte Bank-Zugang, der o.g. *"HBCI-Kartenleser"* angezeigt.
[![](../media/support/hib-18.10-21.png){ width="150" align=right }](../media/support/hib-18.10-21.png)
Hier einen *"Links-Doppel-Klick"* auf *"die Zeile des Kartenlesers"* ausführen, Hibiscus wird nun das Fenster für den Kartenleser öffnen.

Nachdem das Fenster geöffnet ist nun den Kartenleser, wie schon einmal oben beschrieben, anschließen und die HBCI-Karte zum einstecken bereit halten.

[![](../media/support/hib-18.10-22.png){ width="150" align=right }](../media/support/hib-18.10-22.png)
Jetzt die Konfiguration testen, im rechten, unteren Bereich einen *"Links-Klick"* auf *"Konfiguration testen"* ausführen, Hibiscus wird nun den HBCI-Kartenleser benutzen und die Aufforderung anzeigen die Karte einzustecken. Karte nun einstecken.

Hibiscus testet nun die Konfiguration, für diesen Test ist keine PIN-Eingabe erforderlich. Nach erfolgreichem Test zeigt Hibiscus das Ergebnis an, nun erfolgt die Abfrage *"Test erfolgreich. Konten automatisch anlegen"*.
[![](../media/support/hib-18.10-23.png){ width="150" align=right }](../media/support/hib-18.10-23.png)

Hier nun einen *"Links-Klick"* auf *"JA"* ausführen, Hibiscus wird nun den HBCI-Kartenleser benutzen und von der Bank die Konten abrufen. Die Konten sind bei der Bank auf diese Karte hinterlegt. Auch hier ist keine PIN-Eingabe erforderlich. 

Hibiscus zeigt die empfangenen Konten unten an. 

Hiermit ist der HBCI-Kartenleser in Hibiscus eingerichtet. Hibiscus schließen und den Computer neu starten.
