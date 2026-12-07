---
title: "Installation unter Windows 7 / Vista"
---

# Hibiscus Benutzer-Handbuch { #hibiscus_benutzer-handbuch }

## Installation unter Windows 7 / Vista { #installation_unter_windows_7_vista }

Um Jameica und Hibiscus unter Windows nutzen zu können, muss eine Java-Laufzeitumgebung installiert sein.  Diese Laufzeitumgebung (JRE) ist im aktuellen Jameica-Download enthalten.

### Download von Jameica und Hibiscus { #download_von_jameica_und_hibiscus }

Die aktuellen Downloads finden Sie hier:
[![](../../media/handbuch/sonstiges/win-jameica-download.png){ width="70" align=right }](../../media/handbuch/sonstiges/win-jameica-download.png)

- [Jameica](http://www.willuhn.de/products/jameica/download.php)

[![](../../media/handbuch/sonstiges/win-hibiscus-download.png){ width="70" align=right }](../../media/handbuch/sonstiges/win-hibiscus-download.png)

- [Hibiscus](http://www.willuhn.de/products/hibiscus/download.php)

Der Download von Hibiscus ist plattformunabhängig. Für Jameica wird seit Oktober 2025 nur noch die 64-bit Variante weiter entwickelt.

[![](../../media/handbuch/sonstiges/win-entpacken.png){ width="70" align=right }](../../media/handbuch/sonstiges/win-entpacken.png)
Nach dem Download der beiden Zip-Dateien entpacken Sie beide und kopieren den Hibiscus-Ordner in den Plugins-Ordner von Jameica.

Als nächsten Schritt kopieren Sie den Jameica-Ordner nach C:\\Programme\\Jameica. Hierbei ist zu beachten, dass Sie eine Warnmeldung von Windows Vista/7 erhalten werden, welche Sie bestätigen müssen, um Jameica unter C:\\Programme\\Jameica abzulegen.

[![](../../media/handbuch/sonstiges/win-ordner-icon.png){ width="70" align=right }](../../media/handbuch/sonstiges/win-ordner-icon.png)
Als letztes legen Sie sich nun noch ein Desktop-Icon an und verknüpfen es mit der Jameica-EXE-Datei, dann können Sie Hibiscus bequem vom Desktop aus starten.

### Erster Start von Hibiscus unter Windows { #erster_start_von_hibiscus_unter_windows }

[![](../../media/handbuch/sonstiges/win-masterpasswort.png){ width="70" align=right }](../../media/handbuch/sonstiges/win-masterpasswort.png)
Beim ersten Start von Hibiscus unter Windows werden Sie dann zur Festlegung eines Master-Passwortes aufgefordert, danach startet Hibiscus und sie können mit den weiteren Schritten zur [Einrichtung des Bank-Zugänge](../setup/index.md) fortfahren.
[![](../../media/handbuch/sonstiges/win-hibiscus-erster-start.png){ width="70" align=right }](../../media/handbuch/sonstiges/win-hibiscus-erster-start.png)

### Downgrade Grafikbibliothek { #downgrade_grafikbibliothek }

Unter älteren Windows-Versionen wird der Start vermutlich fehlschlagen.  Ein Grund kann eine zu neue Grafik-Bibliothek *swt.jar* sein.  Abhilfe kann ein [manuelles Downgrade](https://homebanking-hilfe.de/forum/topic.php?p=182372#real182372) schaffen.

### Manuelle Java-Installation { #manuelle_java-installation }

[![](../../media/handbuch/sonstiges/java-test.png){ width="70" align=right }](../../media/handbuch/sonstiges/java-test.png)
Im Einzelfall kann es sinnvoll sein, die enthaltene JRE nicht zu verwenden.  
Um zu testen ob die JRE bei Ihnen schon installiert ist, öffnen Sie die Eingabeaufforderung und geben dort folgenden Befehl ein:

!!! note ""

    java -version

Sollte Java nicht antworten, ist vermutlich keines oder nicht die richtige Version installiert. Letzteres passiert gern bei Windows mit 64-bit Betriebssystem. 

[![](../../media/handbuch/sonstiges/java-download.png){ width="70" align=right }](../../media/handbuch/sonstiges/java-download.png)
Eine geeignete Version der Java JRE können Sie unter folgendem Link herunterladen: [https://adoptium.net/de](https://adoptium.net/de) Folgen Sie dem Downloadlink und den Anweisungen des Java-Setups. 

Wenn das Betriebssystem eine 64-bit Variante ist und der Browser nur eine 32-bit Variante, dann ist besondere Umsicht bei der Auswahl der zum Betriebssystem passenden JRE-Variante geboten.
