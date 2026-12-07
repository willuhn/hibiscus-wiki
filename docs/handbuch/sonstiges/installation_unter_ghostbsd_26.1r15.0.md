# Jameica/Hibiscus unter GhostBSD/FreeBSD { #jameica_hibiscus_unter_ghostbsd_freebsd }

**Stand September 2026 (getestet nur unter GhostBSD):**

1\. Installation von swt und openjdk (erforderlich mindestens in Version 17 für jameica 2.12) über Software-Station oder im Terminal per

`pkg install swt` 

openjdk ist im Pakek von swt als Abhängigkeit in Version 21 eingetragen und wird automatisch mitinstalliert (hier ist bereits openjdk in Version 25 installiert, s. Bild unten)

2\. Download der <u>Linux-Version von Jameica</u> [https://willuhn.de/products/jameica/releases/current/jameica/jameica-linux64.zip](https://willuhn.de/products/jameica/releases/current/jameica/jameica-linux64.zip)

3\. Entpacken von Jameica ins Home-Verzeichnis

4\. Suchen und Kopieren der im System installierten **swt.jar**. Zu finden im Ordner **/usr/local/share/java/classes/**

5\. Die "System-swt.jar" ersetzt die im jameica-Paket mitgelieferte swt.jar (zu finden je nach Installationsort z. B. unter ~/jameica/lib/swt/linux64/swt.jar)

Danach kann Jameica ganz normal über die Datei jameica.sh gestartet werden. Hibiscus kann sodann über den Plugin-Download installiert werden.

[![](../../media/handbuch/sonstiges/jameica-ghostbsd.png){ width="400" }](../../media/handbuch/sonstiges/jameica-ghostbsd.png)

Diese Vorgehensweise sollte nicht nur unter GhostBSD funktionieren, sondern ebenfalls unter FreeBSD (auf dem GhostBSD basiert) mit einem x-beliebigen installierten Desktop.

**Kartenleser unter GhostBSD** (hier Cyberjack RFID Standard):

`usbconfig | grep cyberJack`

`ugen0.5: <cyberJack RFID standard dual interface smartcard reader Reiner SCT Kartensysteme GmbH> at usbus0, cfg=0 md=HOST spd=FULL (12Mbps) pwr=ON (192mA)`

Zu installieren:

`pkg install pcsc-cyberjack pcsc-lite pcsc-tools libchipcard libccid`

Einzutragen in rc.conf:

`pcscd_enable="YES"`
