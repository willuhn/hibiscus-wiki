# Hinweise zur Verwendung von PC/SC unter FreeBSD { #hinweise_zur_verwendung_von_pc_sc_unter_freebsd }

Das Startscript jameica-&lt;version>.sh muss um das System-Property "-Dsun.security.smartcardio.library=/pfad/zu/libpcsclite.so" erweitert werden, damit die Java-Installation pcsc-lite findet. Etwa so:

```
java -Xmx256m -Dsun.security.smartcardio.library=/usr/local/lib/libpcsclite.so -jar jameica-<version>.jar $@
```
