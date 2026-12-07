---
title: "Installation unter OS X 10.5 oder höher"
---

# Hibiscus Benutzer-Handbuch { #hibiscus_benutzer-handbuch }

## Installation unter OS X 10.5 oder höher { #installation_unter_os_x_105_oder_hoeher }

!!! note ""

    Diese Seite befindet sich im Entwurf. Sie dient dazu, die bisherigen Informationen zusammenzutragen. Korrekturen und Ergänzungen sind daher willkommen.

### 1. Installieren Sie Java { #installieren_sie_java }

Laden Sie eine aktuelle Java-Version von <https://adoptopenjdk.net/> herunter und installieren Sie diese.

<u>**Vorsicht:**</u> Es gibt noch ein paar weitere Spezialitäten bezüglich Java ab OS X 10.7, die bei den [Mac-OS-FAQ](../../support/macos.md) beschrieben sind.

### 2. Installieren Sie Jameica { #installieren_sie_jameica }

- Download jameica.zip von [willuhn.de](http://willuhn.de/products/jameica/download.php)
- Das Jameica Icon nach Programme kopieren bzw. verschieben<br> (Wer hier als Nutzer nicht über Admin-Rechte (Computer verwalten) verfügt, muss sich entsprechend authentifizieren.)

### 3. Starten Sie Jameica { #starten_sie_jameica }

Starten Sie Jameica mit einem Doppelklick auf das Jameica-Icon und folgend Sie der [Standard Installationsbeschreibung](install.md#3_starten_sie_jameica) weiter.

<u>**Sicherheit:**</u> Ab OS X 10.8 (Mountain Lion) verhindert der Gatekeeper, dass Anwendungen gestartet werden können, die nicht aus dem App Store bzw. von zertifizierten Entwicklern stammen.

![](../../media/handbuch/install/osx109/01_nicht_verifiziert.png)

Da dies beides für Jameica nicht zutrifft, müssen Sie das Programm <u>einmalig</u> dem System bekannt machen. Dazu gehen Sie wie folgt vor:

- Wählen Sie Jameica mit Ctrl + Klick aus und starten Sie es mit Öffnen aus dem Popup-Menü

![](../../media/handbuch/install/osx109/01-1_popup_oeffnen.png)

- Die Nachfrage bestätigen Sie wiederum mit Öffnen <br> (Wer hier als Nutzer nicht über Admin-Rechte (Computer verwalten) verfügt, muss sich entsprechend authentifizieren.)

![](../../media/handbuch/install/osx109/02_bestaetigen.png)

Diese Freigabe gilt für exakt diese Jameica-Version. D.h. Sie müssen sie bei einem Update wiederholen. Einmal gemacht, kann Jameica dann normal - ohne Rückfrage - gestartet werden.
