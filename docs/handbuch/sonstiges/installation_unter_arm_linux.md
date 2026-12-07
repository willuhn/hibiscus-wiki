# Installation unter ARM Linux { #installation_unter_arm_linux }

Die folgende Anleitung bezieht sich primär auf die ARMv7-Plattform bzw. 32Bit-ARM-Plattformen. ARM64/AARCH64-Linux wird von Jameica offiziell unterstützt. Auf der [Downloadseite](https://www.willuhn.de/products/jameica/download.php) finden sich entsprechende Versionen.
Nach dieser Anleitung auch lauffähig auf einem Raspberry Pi 4 mit 32-Bit-System.

## Allgemeine Hinweise { #allgemeine_hinweise }

Die Installation von Jameica/Hibiscus wird nicht auf Plattformen unterstützt, für die es keine offiziellen Releases der SWT-Bibliothek (<http://www.eclipse.org/swt>) gibt.
In diesen Fällen ist es aber relativ leicht möglich, selbst lauffähige Versionen zu erstellen. In diesem Mini-HOWTO wird beschrieben, wie das am leichtesten geht.

## Voraussetzungen { #voraussetzungen }

- ein laufendes, kompatibles Java Runtime Environment
- die aktuelle SWT-Bibliothek (als .jar file) fuer die jeweilige Platform
- aktuelles Release oder Nightly jameica.zip und hibiscus.zip (aber nicht den Quellcode)
- zip-Programm und Texteditor
- Paket "libswt-cairo-gtk-4-jni" muss installiert sein

Im Falle von Linux bietet sich an, die Paketquellen der jeweiligen Distribution zu nutzen (obwohl das swt.jar file distributionsunabhängig ist). "libswt-gtk-4-java" ist im Paketmanager Synaptic zu finden oder über die Befehlszeile mit "apt install" einfach zu installieren. Ich habe verwendet: Debian Jessie auf ARMv7 mit Standardpaketen, insbesondere mit <https://packages.debian.org/jessie/java/libswt-gtk-4-java>

## Einrichtung und Anpassung { #einrichtung_und_anpassung }

[Nightly-Builds](../../support/faq.md#nightly-builds_nutzen) von Jameica und Hibiscus herunterladen. Die ZIP-Datei von Jameica in einem Verzeichnis deiner Wahl entpacken und anschließend die ZIP-Datei von Hibiscus im Ordner "jameica/plugins" entpacken.

!!! warning ""

    **Wichtig** <br> Verwende die Nightly-Builds, nicht die Releases von Jameica und Hibiscus. Die in den folgenden Schritten beschriebene Änderung der Datei "MANIFEST.MF" funktioniert nicht in den Releases, da diese digital signiert sind und hierbei die Signatur ungültig wird, was dazu führt, dass Jameica anschließend nicht mehr gestartet werden kann.

Dann:

1. die Datei jameica-linux.jar als .zip Datei öffnen (oder entpacken)
1. die darin enthaltene Datei META-INF/MANIFEST.MF im Texteditor öffnen
1. den Ausdruck "lib/swt/linux/swt.jar" ersetzen durch den absoluten Pfad zu der lokalen, richtigen swt.jar Datei. Alles andere unverändert lassen. Ich habe verwendet (ohne Anführungszeichen): "/usr/lib/java/swt-gtk-4.6.2.jar"
1. META-INF/MANIFEST.MF speichern und die .zip Datei speichern (bzw. Dateien wieder einpacken und damit jameica-linux.jar überschreiben)
1. die Datei "jameica.sh" in einem Texteditor öffnen und den Teil "-Xss64m" in der letzten Zeile entfernen (beim Start des Programms kommt es sonst zu einem OutOfMemoryError - siehe <https://www.homebanking-hilfe.de/forum/topic.php?t=21788>)
1. Fertig. Jameica kann jetzt wie gewohnt durch den Aufruf von jameica.sh gestartet werden.

!!! note ""

    **Hinweis** <br> Soll die Installation auf mehreren Platformen genutzt werden, muss analog zur obigen Anleitung eine Kopie von jameica-linux.jar mit anderem Namen erstellt werden und jameica.sh so angepasst werden, dass sie im richtigen Fall aufgerufen wird.

## Kompatibilitaet { #kompatibilitaet }

[![](../../media/handbuch/install/linux-arm/cyberjack_in_use_small.jpeg){ width="200" align=right }](../../media/handbuch/install/linux-arm/cyberjack_in_use_small.jpeg)
Seit Hibiscus PC/SC-Kartenleser unterstützt, funktioniert dieses Setup auch wunderbar mit Kartenlesern, die über den pcscd angesprochen werden können.
Getestet mit Reiner SCT Cyberjack RFID comfort und Sparkassen DDV-Karte (wird bei "Kartenleser suchen" in Hibiscus-Einstellungen automatisch konfiguriert.
