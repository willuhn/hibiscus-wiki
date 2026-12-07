# Installation unter FreeBSD { #installation_unter_freebsd }

Diese Anleitung wurde unter FreeBSD 8.x und 9.x gestestet.

Unter FreeBSD gibt es mehrere Möglichkeiten Software zu installieren. Dieses Wiki beschränkt sich auf Packages.

Als sehr hilfreich erweist sich in vielen Dingen das Wiki von <http://www.bsdforen.de> (<http://wiki.bsdforen.de/>).

### 1. Installieren Sie Java und Standard Widget Toolkit für Java { #installieren_sie_java_und_standard_widget_toolkit_fuer_java }

Es gibt unter FreeBSD die Möglichkeit Diablo Java (JDK/JRE) oder Java unter der GPL version 2 (OpenJDK/OpenJDK-jre) zu nutzen.

Erfahrungsgemäß ist z.Zt. OpenJDK6/OpenJDK6-jre die optimale Wahl. Weitere Details findet man unter <http://wiki.bsdforen.de/howto/java_installation>.

```
pkg_add -r openjdk6
pkg_add -r swt
```

### 2. Installieren Sie Jameica { #installieren_sie_jameica }

Sie benötigen das Paket unzip, sollte dies nicht vorhanden sein, bitte nachinstallieren.

pkg_add -r unzip

Laden Sie die passende Jameica-Version herunter und entpacken Sie die ZIP-Datei in einem Ordner auf dem Sie Rechte besitzen.

Bitte nicht wundern, benutzen Sie unter FreeBSD die OpenBSD-Version von Jameica.

| Betriebssystem | Download |
| --- | --- |
| OpenBSD | <http://www.willuhn.de/products/jameica/releases/current/jameica/jameica-openbsd.zip> |

unzip jameica-openbsd.zip

Danach können Sie die Datei jameica-openbsd.zip löschen.

rm jameica-openbsd.zip

### 3. Installieren Sie Hibiscus { #installieren_sie_hibiscus }

Sie benötigen das Paket unzip, sollte dies nicht vorhanden sein, bitte nachinstallieren.

```
pkg_add -r unzip
```

Laden Sie die aktuelle Hibiscus-Version herunter und entpacken Sie die ZIP-Datei in einem Ordner auf dem Sie Rechte besitzen.

| Betriebssystem | Download |
| --- | --- |
| All | <http://www.willuhn.de/products/hibiscus/releases/current/hibiscus.zip> |

```
unzip hibiscus.zip
```

Danach können Sie die Datei jameica-openbsd.zip löschen.

```
rm hibiscus.zip
```

Kopieren Sie das Hibiscus-Plugin in den Jameica-Plugin-Ordner (foo = Ihr Pfad zum Jameica-Ordner).

```
cp -R hibiscus /foo/jameica/plugins
```

### 4. Starten Sie Jameica/Hibiscus { #starten_sie_jameica_hibiscus }

```
/foo/jameica/plugins/jameica-openbsd.sh
```

Weitere Vorgehensweise [Allgemeine Installationsanleitung](install.md).

### 5. Weiteres { #weiteres }

Kartenleser können mit viel Aufwand betrieben werden, laufen subotpimal und wenn dann nur über serieller Schnittstelle, daß ist zumindest meine Erfahrung.

Über das Pin/Tan-Verfahren läuft alles optimal.
