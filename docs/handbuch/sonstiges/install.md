---
title: "Allgemeine Installationsanleitung"
---

# Hibiscus Benutzer-Handbuch { #hibiscus_benutzer-handbuch }

## Allgemeine Installationsanleitung { #allgemeine_installationsanleitung }

### 1. Installiere Java { #installiere_java }

Auf Windows und MacOS kann dieser Schritt übersprungen werden. Die aktuelle Jameica-Version enthält bereits Java. Wenn du Linux verwendest, dann suche im Paketmanager einfach nach "OpenJDK", "Java", "Adoptium" oder "JRE". Alternativ kann Java auch von [https://adoptium.net/de](https://adoptium.net/de) heruntergeladen werden.

### 2. Installiere Jameica { #installiere_jameica }

Lade die passende Jameica-Version herunter und entpacke die ZIP-Datei in einem beliebigen Ordner.
Wenn schon eine vorherige Version installiert ist, dann lösche einfach den bisherigen Programm-Ordner. Deine Benutzerdaten gehen hierbei nicht verloren. 

| Betriebssystem | Download |
| --- | --- |
| Linux 64 Bit | <https://www.willuhn.de/products/jameica/releases/current/jameica/jameica-linux64.zip> |
| Windows 64 Bit | <https://www.willuhn.de/products/jameica/releases/current/jameica/jameica-win64.zip> |
| Apple OS X 10.5 (oder höher) | <https://www.willuhn.de/products/jameica/releases/current/jameica/jameica-macos64.zip> |
| Andere (OpenBSD, Solaris,...) | <https://www.willuhn.de/products/jameica/releases/current/jameica/jameica.zip> |

### 3. Starte Jameica { #starte_jameica }

Starte Jameica mit ...

<table markdown>
<tr markdown>
<td markdown="span" style="text-align:left">Linux</td>
<td markdown="span" style="text-align:left">./jameica.sh</td>
</tr>
<tr markdown>
<td markdown="span" style="text-align:left">Windows</td>
<td markdown="span">jameica-win64.exe</td>
</tr>
<tr markdown>
<td markdown="span" style="text-align:left">Apple OS X</td>
<td markdown="span" style="text-align:left">Doppelklick auf das Jameica-Symbol</td>
</tr>
</table>

Wenn du Hibiscus bereits installiert hattest, dann gib dein bisheriges Master-Passwort ein. Gib andernfalls ein neues Passwort ein.

[![](../../media/handbuch/install/01.png){ width="350" }](../../media/handbuch/install/01.png)

### 4. Installiere Hibiscus { #installiere_hibiscus }

Starte Jameica und klicke oben im Menu auf "Datei→Plugins online suchen...".  Bestätige ggf. das SSL-Zertifikat. Wähle die gewünschte Hibiscus-Version aus und klicke auf "Herunterladen und installieren...".
Hibiscus-Versionen, die nicht kompatibel zur verwendeten Jameica-Version sind, werden in grauer Text-Farbe angezeigt.

Alternativ kannst du Hibiscus auch manuell von [https://www.willuhn.de/products/hibiscus/releases/current/hibiscus.zip](https://www.willuhn.de/products/hibiscus/releases/current/hibiscus.zip) herunterladen. Speichere die ZIP-Datei. Klicke in Jameica auf "Neues Plugin installieren..." und wähle die Datei "hibiscus.zip" aus. Du findest den Plugin-Manager alternativ auch unter "Datei→Einstellungen→Plugins".

[![](../../media/handbuch/install/02.png){ width="350" }](../../media/handbuch/install/02.png)

Starte anschließend Jameica neu. 

[![](../../media/handbuch/install/03.png){ width="350" }](../../media/handbuch/install/03.png)

### 5. Bank-Zugang einrichten { #bank-zugang_einrichten }

Wenn du Hibiscus zum ersten Mal benutzt, dann klicke auf "Bank-Zugang einrichten....". Entnimm die Zugangsdaten bitte deinen Bank-Unterlagen.

[![](../../media/handbuch/install/04.png){ width="350" }](../../media/handbuch/install/04.png)

Weiterführende, jedoch zum Teil veraltete Installationsanleitungen:

- [Installation unter OS X 10.5 oder höher](installation_unter_os_x_10.9.md)
- [Installation unter Linux (für Experten)](installation_unter_linux_fuer_experten.md)
- [Installation unter Ubuntu 15.10](installation_unter_ubuntu_10.04.md)
- [Installation unter FreeBSD](installation_unter_freebsd.md) (nicht mehr aktuell - s. unten zu GhostBSD)
- [Installation unter ARM Linux](installation_unter_arm_linux.md)
- [Jameica/Hibiscus unter GhostBSD/FreeBSD](installation_unter_ghostbsd_26.1r15.0.md)
