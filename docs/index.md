---
title: "Startseite"
---

## Wichtige Hinweise zu Empfängerprüfung / VoP (Verification of Payee) { #wichtige_hinweise_zu_empfaengerpruefung_vop_verification_of_payee }

!!! warning ""

    **Wichtiger Hinweis:** Am 05.10.2025 ist eine neue EU-Verordnung in Kraft getreten, die dazu verpflichtet, beim Versand von Zahlungen den Empfängernamen zur IBAN zu prüfen. Hibiscus unterstützt dies ab Version 2.12.0. Hierfür ist auch ein Update von Jameica auf Version 2.12.0 erforderlich.

    Weitere Informationen findet ihr auf der [FAQ-Seite](vop.md).

## Sparda-Banken - Umstellung auf neue Server-Adresse { #sparda-banken_-_umstellung_auf_neue_server-adresse }

Weitere Sparda-Banken (Nürnberg und BW) sind in das Atruvia-Rechenzentrum umgezogen.

Lies bitte diese [Anleitung](atruvia-migration.md) für die Umstellung.

# News { #news }

- 05.05.2026: [Hibiscus 2.12.4 veröffentlicht](hibiscus_2.12.md#hibiscus_2124_05052026)
- 04.05.2026: [Hibiscus 2.12.3 veröffentlicht](hibiscus_2.12.md#hibiscus_2123_04052026) (zurückgezogen wegen eines [Fehlers](https://homebanking-hilfe.de/forum/topic.php?t=28272))
- 16.01.2026: [Hibiscus 2.12.2 veröffentlicht](hibiscus_2.12.md#hibiscus_2122_16012026)
- 20.11.2025: [Hibiscus 2.12.1 veröffentlicht](hibiscus_2.12.md#hibiscus_2121_20112025)
- 29.10.2025: [Hibiscus 2.12.0 veröffentlicht](hibiscus_2.12.md#hibiscus_2120_29102025)
- 29.10.2025: [Jameica 2.12.0 veröffentlicht](hibiscus_2.12.md#jameica_2120_29102025)
- 31.07.2025: [Hibiscus 2.10.27 veröffentlicht](hibiscus_2.10.md#hibiscus_21027_31072025)
- 11.02.2025: [Jameica 2.10.5 veröffentlicht](hibiscus_2.10.md#jameica_2105_11022025)

# Für Benutzer { #fuer_benutzer }

- [Bezugsquellen - Wo kann ich Hibiscus herunterladen?](support/bezugsquellen.md)

## Kompatibilitätsmatrix { #kompatibilitaetsmatrix }

Die aktuellen Releases sind fett gedruckt.

<table markdown>
<tr markdown>
<th markdown="span">Release-Datum</th>
<th markdown="span">Jameica-Version</th>
<th markdown="span">passende Hibiscus-Versionen</th>
<th markdown="span" style="text-align:left">passende Java-Version</th>
</tr>
<tr markdown>
<td markdown="span" style="text-align:left">2025-07-31</td>
<td markdown="span" style="text-align:left">Jameica 2.10.5</td>
<td markdown="span" style="text-align:left">[Hibiscus 2.10.27](hibiscus_2.10.md)</td>
<td markdown="span" rowspan="6">Java 17 oder höher</td>
</tr>
<tr markdown>
<td markdown="span" style="text-align:left">2025-10-29</td>
<td markdown="span" style="text-align:left">Jameica 2.12.0</td>
<td markdown="span" style="text-align:left">[Hibiscus 2.12.0](hibiscus_2.12.md)</td>
</tr>
<tr markdown>
<td markdown="span" style="text-align:left">2025-11-20</td>
<td markdown="span" style="text-align:left">Jameica 2.12.0</td>
<td markdown="span" style="text-align:left">[Hibiscus 2.12.1](hibiscus_2.12.md)</td>
</tr>
<tr markdown>
<td markdown="span" style="text-align:left">2026-01-16</td>
<td markdown="span" style="text-align:left">Jameica 2.12.0</td>
<td markdown="span" style="text-align:left">[Hibiscus 2.12.2](hibiscus_2.12.md)</td>
</tr>
<tr markdown>
<td markdown="span" style="text-align:left">2026-05-04</td>
<td markdown="span" style="text-align:left">Jameica 2.12.0</td>
<td markdown="span" style="text-align:left">[Hibiscus 2.12.3](hibiscus_2.12.md)</td>
</tr>
<tr markdown>
<td markdown="span" style="text-align:left">2026-05-05</td>
<td markdown="span" style="text-align:left">**Jameica 2.12.0**</td>
<td markdown="span">**[Hibiscus 2.12.4](hibiscus_2.12.md)**</td>
</tr>
<tr markdown>
<td markdown="span" style="text-align:left">n/a</td>
<td markdown="span">Jameica 2.13 (Nightly-Build)</td>
<td markdown="span" style="text-align:left">Hibiscus 2.13 (Nightly-Build)</td>
<td markdown="span">Java 17 oder höher</td>
</tr>
</table>

## Dokumentation { #dokumentation }

### allgemein { #allgemein }

- **[Handbuch](handbuch/index.md)**
- **[Installation](handbuch/sonstiges/install.md)**
- **[Update](support/update.md)**

- [Fragen und Antworten zu PSD2](psd2.md)
- [FAQ](support/faq.md)
- [Java-FAQ](support/javafaq.md)
- [Fehler melden](support/fehlermelden.md)
- [Backup erstellen](support/backup.md)

### Banken und Zugangsverfahren { #banken_und_zugangsverfahren }

- [Getestete Kartenleser](support/list/kartenleser/index.md)
- [Getestete Banken und Einstellungsparameter](support/list/banken/index.md)
- [Banken via Plugin-Support](support/list/banken/scripting.md)

- [TAN-Verfahren](support/list/tan-verfahren.md)

### Bank-spezifische Migrationsanleitungen { #bank-spezifische_migrationsanleitungen }

- [2024-11 - Umstellung der DKB](dkb-migration.md)
- [2024-03 - Umstellung der GAD/Fiducia-Bankzugänge auf Atruvia](atruvia-migration.md)
- [2022-09 - Raiffeisenbank Oldenburg: Migration auf das System Volksbank Oldenburg eG](raiffeisenbank-oldenburg.md)
- [08-2021 - Sparkasse: Bankzugang von Chipkarte auf PIN/TAN umstellen](media/support/spk-pintan-migration.pdf)
- [2019-04 - Hamburger Sparkasse: Migration auf Systeme der Finanzinformatik](haspa-migration.md)
- [2016-11 - Sparkasse: Umstellung auf FinTS 3.0](spk-fints3.md)

# Alle bekannten Jameica-Plugins { #alle_bekannten_jameica-plugins }

Diese Liste enthält alle bekannten Plugins. Kennst du weitere Plugins? Dann füge sie doch einfach hinzu ;)

<table markdown>
<tr markdown>
<th markdown="span" style="text-align:left">Name</th>
<th markdown="span">benötigt</th>
<th markdown="span" style="text-align:left">Beschreibung</th>
<th markdown="span">Links</th>
</tr>
<tr markdown>
<th markdown="span" colspan="4">Plugins</th>
</tr>
<tr markdown>
<td markdown="span" style="text-align:left">Hibiscus</td>
<td markdown="span" style="text-align:center"></td>
<td markdown="span" style="text-align:left">Homebanking-Anwendung für HBCI</td>
<td markdown="span">[Homepage](https://www.willuhn.de/products/hibiscus) [Download](https://www.willuhn.de/products/hibiscus/download.php) [Installation](handbuch/sonstiges/install.md)</td>
</tr>
<tr markdown>
<td markdown="span" style="text-align:left">JVerein</td>
<td markdown="span">Hibiscus</td>
<td markdown="span" style="text-align:left">Vereinsverwaltung</td>
<td markdown="span">[Homepage](https://openjverein.github.io/) Download über den Jameica-Plugin-Installer [Installation](https://www.jverein.de/wiki/index.php?title=Installation)</td>
</tr>
<tr markdown>
<td markdown="span" style="text-align:left">SynTAX</td>
<td markdown="span">Hibiscus (optional)</td>
<td markdown="span" style="text-align:left">Finanzbuchhaltung für Selbständige mit SKR03/04 Kontenrahmen</td>
<td markdown="span">[Homepage](https://www.willuhn.de/products/syntax) [Download](https://www.willuhn.de/products/syntax/download.php) [Installation](support/install/index.md#installation_zusaetzlicher_plugins)</td>
</tr>
<tr markdown>
<td markdown="span">DataTransfer</td>
<td markdown="span">Hibiscus (optional) Webcam für QR-Code-Scan</td>
<td markdown="span">Hibiscus-Addon; Erstellt autom. Überweisungen per QR-Code oder OCR-Texterkennung</td>
<td markdown="span">[Homepage](https://github.com/istra711/DataTransfer/) [Download](https://github.com/istra711/DataTransfer/releases/) [Installation](https://github.com/istra711/DataTransfer/blob/master/README.md/)</td>
</tr>
<tr markdown>
<td markdown="span" style="text-align:left">Depot-Viewer</td>
<td markdown="span">Hibiscus</td>
<td markdown="span" style="text-align:left">Hibiscus-Addon zur Anzeige von Depots</td>
<td markdown="span">[Homepage](https://github.com/littleyoda/hibiscus.depotviewer) Download über den Jameica Plugin-Manager [Installation](https://github.com/littleyoda/hibiscus.depotviewer)</td>
</tr>
<tr markdown>
<td markdown="span" style="text-align:left">LY-Tools // hibiscus.ly.reports</td>
<td markdown="span">Hibiscus</td>
<td markdown="span">Hibiscus-Addon zur Anzeige von Sankey-Diagrammen sowie selbsterstelten Reports, Bereitstellung einer MCP-Schnittstelle für KI-Systeme und einer Automatisierungsschnittstelle außerdem Duplikationserkennung von Umsätzen</td>
<td markdown="span">[Homepage](https://github.com/littleyoda/hibiscus.ly.reports) Download über den Jameica Plugin-Manager</td>
</tr>
<tr markdown>
<td markdown="span" style="text-align:left">DocManager</td>
<td markdown="span">Hibiscus</td>
<td markdown="span" style="text-align:left">Hibiscus-Addon zum Abruf von Dokumenten</td>
<td markdown="span">[Homepage](https://github.com/faiteanu/hibiscus.docmanager) Download über den Jameica Plugin-Manager [Installation](https://github.com/faiteanu/hibiscus.docmanager)</td>
</tr>
<tr markdown>
<td markdown="span">hibiscus.splittransaction</td>
<td markdown="span">Hibiscus</td>
<td markdown="span" style="text-align:left">Hibiscus-Addon zum Aufteilen einer Buchung in mehrere Buchungen</td>
<td markdown="span">[Homepage](https://github.com/ds10git/hibiscus.splittransaction) Download über den Jameica Plugin-Manager [Installation](https://github.com/ds10git/hibiscus.splittransaction)</td>
</tr>
<tr markdown>
<td markdown="span" style="text-align:left">hibiscus.paypal</td>
<td markdown="span">Hibiscus</td>
<td markdown="span" style="text-align:left">Hibiscus-Addon für Paypal</td>
<td markdown="span">Download über den Jameica Plugin-Manager [Installation](support/hibiscus.paypal.md)</td>
</tr>
<tr markdown>
<td markdown="span" style="text-align:left">Energie</td>
<td markdown="span" style="text-align:center"></td>
<td markdown="span" style="text-align:left">Verwaltung von Strom-, Gas- und Wasserzählern und deren Abschläge</td>
<td markdown="span">[https://github.com/christophritterbach/StromWasserGas](https://github.com/christophritterbach/StromWasserGas) Download zum Compilieren</td>
</tr>
<tr markdown>
<td markdown="span" style="text-align:left">jameica.ca</td>
<td markdown="span" style="text-align:center"></td>
<td markdown="span" style="text-align:left">Tool zum Erstellen und Verwalten von SSL-Zertifikaten</td>
<td markdown="span">[Homepage](https://www.willuhn.de/products/jameica/extensions.php) [Download](https://www.willuhn.de/products/jameica/download_ext.php#nightly) [Installation](support/install/index.md#installation_zusaetzlicher_plugins)</td>
</tr>
<tr markdown>
<td markdown="span" style="text-align:left">hibiscus.server</td>
<td markdown="span">jameica.webadmin, jameica.soap, jameica.xmlrpc, hibiscus.xmlrpc, hibiscus.soap, hibiscus, jameica.sensors</td>
<td markdown="span">Hibiscus Payment-Server</td>
<td markdown="span">[Homepage](https://www.willuhn.de/products/hibiscus-server) [Download](https://www.willuhn.de/products/hibiscus-server/download.php) [Installation](support/install/index.md#installation_zusaetzlicher_plugins)</td>
</tr>
</table>

Übersicht über Erweiterungen für Hibiscus, die es ermöglichen Nicht-Fints/HBCI-Konten abzurufen: [Unterstützte Banken via Scripting bzw. Hibiscus-Addons](support/list/banken/scripting.md)

<table markdown>
<tr markdown>
<th markdown="span" colspan="4">Plattform-Erweiterungen (das sind Plugins, die i.d.R. keine eigenständige Anwendung darstellen sondern andere Plugins um Features erweitern</th>
</tr>
<tr markdown>
<td markdown="span" style="text-align:left">jameica.ical</td>
<td markdown="span" style="text-align:center"></td>
<td markdown="span" style="text-align:left">Exportiert Termine aus Hibiscus und JVerein im Icalendar-Format</td>
<td markdown="span">[Homepage](https://www.willuhn.de/products/jameica/extensions.php) [Download](https://www.willuhn.de/products/jameica/download_ext.php#nightly) [Installation](support/install/jameica.ical.md)</td>
</tr>
<tr markdown>
<td markdown="span">jameica.messaging</td>
<td markdown="span" style="text-align:center"></td>
<td markdown="span" style="text-align:left">Archivierungs-Framework</td>
<td markdown="span">[Homepage](https://www.willuhn.de/products/jameica/extensions.php#jameica.messaging) [Download](https://www.willuhn.de/products/jameica/download_ext.php#nightly) [Installation](support/install/index.md#installation_zusaetzlicher_plugins)</td>
</tr>
<tr markdown>
<td markdown="span" style="text-align:left">jameica.sensors</td>
<td markdown="span" style="text-align:center"></td>
<td markdown="span" style="text-align:left">Monitoring-Framework zur Überwachung von Messwerten</td>
<td markdown="span">[Homepage](https://www.willuhn.de/products/jameica/extensions.php#jameica.sensors) [Download](https://www.willuhn.de/products/jameica/download_ext.php#nightly) [Installation](https://github.com/willuhn/jameica.sensors/blob/master/build/README.TXT)</td>
</tr>
<tr markdown>
<td markdown="span" style="text-align:left">jameica.webadmin</td>
<td markdown="span" style="text-align:center"></td>
<td markdown="span" style="text-align:left">Web-Frontend für Jameica</td>
<td markdown="span">[Homepage](https://www.willuhn.de/products/jameica/extensions.php#jameica.webadmin) [Download](https://www.willuhn.de/products/jameica/download_ext.php#nightly) [Installation](support/install/index.md#installation_zusaetzlicher_plugins) [REST-Services](plugin/webadmin/rest.md)</td>
</tr>
<tr markdown>
<td markdown="span" style="text-align:left">jameica.soap</td>
<td markdown="span">jameica.webadmin</td>
<td markdown="span" style="text-align:left">SOAP-Connector für Jameica</td>
<td markdown="span">[Homepage](https://www.willuhn.de/products/jameica/extensions.php#jameica.soap) [Download](https://www.willuhn.de/products/jameica/download_ext.php#nightly) [Installation](support/install/index.md#installation_zusaetzlicher_plugins)</td>
</tr>
<tr markdown>
<td markdown="span" style="text-align:left">jameica.xmlrpc</td>
<td markdown="span" style="text-align:left">jameica.webadmin</td>
<td markdown="span" style="text-align:left">XML-RPC-Connector für Jameica</td>
<td markdown="span">[Homepage](https://www.willuhn.de/products/jameica/extensions.php#jameica.xmlrpc) [Download](https://www.willuhn.de/products/jameica/download_ext.php#nightly) [Installation](support/install/index.md#installation_zusaetzlicher_plugins)</td>
</tr>
<tr markdown>
<td markdown="span" style="text-align:left">hibiscus.xmlrpc</td>
<td markdown="span">jameica.webadmin, jameica.xmlrpc, hibiscus</td>
<td markdown="span">XML-RPC-Connector für Hibiscus</td>
<td markdown="span">[Homepage](https://www.willuhn.de/products/hibiscus) [Download](https://www.willuhn.de/products/hibiscus/download_ext.php#nightly) [Installation](support/install/index.md#installation_zusaetzlicher_plugins)</td>
</tr>
<tr markdown>
<td markdown="span" style="text-align:left">hibiscus.soap</td>
<td markdown="span">jameica.webadmin, jameica.soap, hibiscus</td>
<td markdown="span">SOAP-Connector für Hibiscus</td>
<td markdown="span">[Homepage](https://www.willuhn.de/products/hibiscus) [Download](https://www.willuhn.de/products/hibiscus/download_ext.php#nightly) [Installation](support/install/index.md#installation_zusaetzlicher_plugins)</td>
</tr>
</table>

## Tutorials { #tutorials }

- Hibiscus
    - [Maria/MySQL-Datenbank einrichten](support/mysql.md)
    - [MySQL-Datenbank mit SSL absichern](support/mysql-ssl.md)

- SynTAX
    - [Automatische Buchungsübernahme aus Hibiscus](support/syntax/import.md)
    - [Steuersätze anpassen](support/syntax/steuersaetze.md)

- Sonstige
    - [Termine via jameica.ical in Thunderbird anzeigen](support/install/jameica.ical.md)
    - [Paypal Business-Konto einrichten](support/hibiscus.paypal.md)

### Von Dritt-Anbietern / anderen Usern { #von_dritt-anbietern_anderen_usern }

- [Anbindung an OpenERP](https://sites.google.com/a/big-consulting.net/hibiscus/home)
- [Anbindung an Tryton ERP](https://gitlab.com/m9s/account_banking_import_hibiscus)
- [einfacher Berichtsgenerator für den Hibiscus Payment-Server](https://www.zephyrsoft.org/hibiscus-watcher) (mit XML-RPC umgesetzt)
- [Hibiscus Payment-Server mit Kartenleserzugriff auf Proxmox](https://homebanking-hilfe.de/forum/topic.php?t=13340)
- Einrichtung auf Terminalserver: [https://dieseyer.de/tip/ClearOS_4_JVerein.html](https://dieseyer.de/tip/ClearOS_4_JVerein.html), [https://dieseyer.de/tip/freenx_ubuntu10.4.html](https://dieseyer.de/tip/freenx_ubuntu10.4.html)

# Für Entwickler { #fuer_entwickler }

- [Hinweise für Paket-Maintainer](develop/releasenotes.md)
- [Monitore mit hoher Pixeldichte korrekt berücksichtigen (HiDPI)](develop/highdpi.md)

- [Hibiscus: XML-RPC Tutorial](develop/xmlrpc/index.md)
- [Hibiscus: Externe Adressbücher einbinden](develop/addressbook.md)
- [Hibiscus: Scripting-Plugin erstellen](develop/scripting-plugin.md)

- [Jameica: In Eclipse einrichten](develop/eclipse.md)
- [Jameica: Der objektrelationale Mapper von Jameica](develop/datasource.md)
- [Jameica: FAQ für Plugin-Entwickler](develop/jameica/faq.md)
- [Jameica: Aufbau der plugin.xml](develop/plugin.xml.md)
- [Jameica: Aufbau eines Online-Repositories für Jameica-Plugins](develop/repository.md)

- [Hibiscus: Gesammelte Infos rund um SEPA](develop/sepa.md)
