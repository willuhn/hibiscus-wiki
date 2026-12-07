# Hibiscus im Netzwerk mit MariaDB/MySQL nutzen { #hibiscus_im_netzwerk_mit_mariadb_mysql_nutzen }

### Vorbemerkungen { #vorbemerkungen }

Hibiscus verwendet standardmäßig eine embedded Datenbank ([http://www.h2database.com/](http://www.h2database.com/)) mit integrierter Verschlüsselung, die beim ersten Start automatisch eingerichtet wird. Hibiscus unterstützt jedoch auch MariaDB/MySQL. Somit ist es möglich, eine Hibiscus-Datenbank von mehreren Arbeitsplätzen aus gleichzeitig zu nutzen.

Die gemeinsame Datennutzung umfasst nur die Konten und Umsätze, das Adressbuch und die Aufträge. Die eigentlichen Bank-Zugänge werden aus Sicherheitsgründen nicht in der MariaDB/MySQL-Datenbank gespeichert sondern nur lokal am jeweiligen Arbeitsplatz. Falls vom Arbeitsplatz also die Umsätze, Adressen und Aufträge nicht nur eingesehen und bearbeitet werden sollen sondern auch Kommunikation mit dem Bank-Server stattfinden soll (Abruf neuer Umsätze, Absenden von Überweisungen, ...), dann muss auf jedem dieser Arbeitsplätze auch der Bank-Zugang eingerichtet werden. Diese Trennung hat jedoch den Vorteil, dass Arbeitsplätze mit unterschiedlichen Berechtigungen eingerichtet werden können. So können beispielsweise alle Mitarbeiter-PCs mit Hibiscus-Installation in einer Firma auf die Umsatzdaten zugreifen und neue Überweisungen/Lastschriften erfassen. Das eigentliche Absenden der Aufträge und Abrufen neuer Umsätze ist jedoch nur von dem Computer aus möglich, auf dem zusätzlich auch der Bankzugang eingerichtet ist. Somit kann der Chef/Buchhalter der Firma die abzusendenden Aufträge vorher nochmal kontrollieren.

### Erstellung der MariaDB/MySQL-Datenbank { #erstellung_der_mariadb_mysql-datenbank }

Verwende dein bevorzugtes Administrationswerkzeug (z.Bsp. [PhpMyAdmin](http://www.phpmyadmin.net/) oder [MySQL Administrator](http://dev.mysql.com/downloads/gui-tools/5.0.html)), um eine Datenbank mit dem Namen "hibiscus" sowie einen Benutzer anzulegen oder führe folgende Kommandos aus, um Datenbank und Benutzer mit dem Kommandozeilen-Werkzeug "mysql" ("mysql.exe" unter Windows) anzulegen. Der angelegte Benutzer muss Lese- und Schreibrechte in dieser Datenbank besitzen.

- Als Benutzer root auf der Datenbank anmelden:

Linux:

```
mysql -u root -p
```

Windows: Öffne zuerst eine Eingabeaufforderung ("cmd.exe") und gib dann ein:

```
C:\Programme\mysql\bin\mysql.exe -u root -p
```

- Datenbank anlegen:

```
mysql> CREATE DATABASE hibiscus CHARACTER SET utf8 COLLATE utf8_general_ci;
```

- Benutzer anlegen. Wenn die Datenbank im ganzen LAN erreichbar sein soll, verwende statt "localhost" beispielsweise "192.168.1.%", wenn die IP-Adressen aller PCs in Ihrem LAN mit "192.168.1." beginnen oder "%", wenn keine Einschränkungen gelten sollen.

```
mysql> CREATE USER 'hibiscus'@'localhost' IDENTIFIED BY '<passwort>';
mysql> GRANT ALL PRIVILEGES ON hibiscus.* TO 'hibiscus'@'localhost';
mysql> FLUSH PRIVILEGES;
```

Erstelle nun die von Hibiscus benötigten SQL-Tabellen manuell. Das zugehörige SQL-Script "mysql-create.sql" befindet sich im Hibiscus-Pluginverzeichnis im Unterverzeichnis "sql", also in "jameica/plugins/hibiscus/sql/mysql-create.sql". Je nach Art der Installation kann sich die Datei auch in einem anderen Ordner befindet. Wurde Hibiscus beispielsweise in Ubuntu über den Paketmanager installiert, dann findet sich die Datei in " /usr/share/jameica/plugins/hibiscus/sql/mysql-create.sql". Beispielhafter Aufruf mit dem Kommandozeilen-Werkzeug "mysql":

```
mysql -u hibiscus -p hibiscus < /opt/jameica/plugins/hibiscus/sql/mysql-create.sql
```

oder für Windows:

```
C:\Programme\mysql\bin\mysql.exe -u hibiscus -p hibiscus < C:\Programme\jameica\plugins\hibiscus\sql\mysql-create.sql
```

### Migration existierender Daten { #migration_existierender_daten }

Wenn du Hibiscus bereits genutzt hast (mit der Standard-Embedded-Datenbank), kannst du die Daten in die MariaDB/MySQL-Datenbank migrieren.

1. Starte Hibiscus und wähle oben im Menü "Hibiscus→Erweitert→Datenbankbackup erstellen".
1. Konfiguriere Hibiscus anschließend für den Zugriff auf die Datenbank (siehe folgender Absatz)
1. Starte Hibiscus erneut und wähle im Menü "Hibiscus→Erweitert→Datenbankbackup importieren". Wähle die im ersten Schritt erstellte XML-Datei mit dem Backup aus. Die Daten werden jetzt in die MariaDB/MySQL-Datenbank kopiert.

### Hibiscus konfigurieren { #hibiscus_konfigurieren }

Damit Hibiscus auf eine MariaDB/MySQL-Datenbank zugreifen kann, muss eine Konfigurationsdatei angepasst werden.
Im [Jameica-Benutzerverzeichnis](backup.md#benutzerverzeichnis) findest du im Ordner "cfg" eine Datei mit dem Namen "de.willuhn.jameica.hbci.rmi.HBCIDBService.properties". Öffnen diese mit einem Texteditor und ändere folgende Zeile:

```
database.driver=de.willuhn.jameica.hbci.server.DBSupportH2Impl
```

in

```
database.driver=de.willuhn.jameica.hbci.server.DBSupportMySqlImpl
```

Wenn die Zeile noch nicht existiert, dann füge sie manuell hinzu.

Füge außerdem folgende Zeilen neu hinzu:

```
database.driver.mysql.jdbcurl=jdbc\:mariadb\://<Server-IP>\:3306/hibiscus?useUnicode\=Yes&characterEncoding\=ISO8859_1&serverTimezone\=Europe/Paris
database.driver.mysql.username=<Username des MySQL-Users>
database.driver.mysql.password=<Passwort des MySQL-Users>
```

Ersetze die Werte &lt;Username des MySQL-Users>, &lt;Server-IP> und &lt;Passwort des MySQL-Users> gegen den Hostnamen oder die IP-Adresse des MySQL-Servers sowie Username und Passwort des MySQL-Benutzers. Umschließe die Werte nicht Klammern, Anführungszeichen oder ähnlichem.

#### MariaDB nutzen { #mariadb_nutzen }

Verwende mindestens Jameica 2.10.5 - dort sind passende Treiber für MySQL und MariaDB enthalten und Hibiscus wählt basierend auf der JDBC-URL automatisch den passenden Treiber.

#### Fehler bei Verwendung von MySQL { #fehler_bei_verwendung_von_mysql }

Wenn der Fehler "java.lang.ClassCastException: class java.time.LocalDateTime cannot be cast to class java.util.Date" auftritt, dann verwende als JDBC-URL

```
database.driver.mysql.jdbcurl=jdbc\:mariadb\://....
```

auch dann, wenn du MySQL verwendest. Grund: Der MySQL-Treiber enthält einen Fehler. Bei Verwendung des MariaDB-Treibers (der auch mit einer MySQL-Datenbank verwendet werden kann) tritt dieser Fehler nicht auf. Im [Forum](https://homebanking-hilfe.de/forum/topic.php?t=27051) findet sich hierzu ein Thread.

### Sicherheitshinweise { #sicherheitshinweise }

Nutze MySQL **nur in gesicherten und vertrauenswürdigen Intranets**, da sowohl die Übertragung als auch die Speicherung der Daten von MySQL standardmäßig unverschlüsselt erfolgt. Lies alternativ die MySQL-Dokumentation zu [Grundlegenden SSL-Konzepten](http://dev.mysql.com/doc/refman/5.1/de/secure-basics.html) sowie der Einrichtung von [SSL für MySQL](http://dev.mysql.com/doc/refman/5.1/de/connector-j-reference-using-ssl.html) bzw. dieses [Tutorial](mysql-ssl.md). Die manuelle Erstellung sowie der Import des Server-Zertifikats ist auf den Arbeitsplätzen nicht nötig, da Jameica einen eigenen Keystore verwendet und den Benutzer automatisch bei Bedarf zum Import des Zertifikats auffordert.

**Hinweis**: Bitte beachte, dass Jameica keine [automatischen Backups](backup.md) der MySQL-Datenbank erstellt.
