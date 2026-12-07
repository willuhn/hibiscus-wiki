---
title: "REST-Services des Moduls \"jameica.webadmin\""
---

## REST-Services des Moduls "jameica.webadmin" { #rest-services_des_moduls_jameicawebadmin }

### Einleitung { #einleitung }

Nach Installation des Plugins "jameica.webadmin" stehen neben dem Webfrontend auch folgende REST-Services zur Verfügung:

```
$URL = https://<server>:8080/webadmin/rest
```

| URL | Beschreibung |
| --- | --- |
| $URL/system/uptime | Anzeige der System-Uptime |
| $URL/system/config | Anzeige der System-Konfiguration |
| $URL/rest/system/welcome | Anzeige evtl. vorhandener Boot-System-Messages |
| $URL/rest/certs/list | Anzeige der installierten Zertifikate |
| $URL/rest/log/last/100 | Letzte X Zeilen des Logs (im Beispiel die letzten 100) |
| $URL/rest/plugins/list | Liste aller installierten Plugins |
| $URL/rest/plugins/hibiscus/services/list | Liste der Services des Plugins (im Beispiel Hibiscus) |
| $URL/rest/plugins/hibiscus/services/database/status | Liefert den Status eines Service (im Beispiel der Status des DB-Service von Hibiscus) |
| $URL/rest/plugins/hibiscus/services/database/start | Startet einen Service (im Beispiel den DB-Service von Hibiscus) |
| $URL/rest/plugins/hibiscus/services/database/stop | Stoppt den Service |

Die aktuellen Nightly-Builds von "jameica.webadmin" liefern unter https://&lt;server>:8080/webadmin/rest eine Übersichtsseite über alle verfügbaren REST-Services incl. Dokumentation.
