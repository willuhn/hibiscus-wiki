# Unterstützte Banken via Scripting bzw. Hibiscus-Addons { #unterstuetzte_banken_via_scripting_bzw_hibiscus-addons }

Hibiscus unterstützt von Haus aus nur Banken, die eine HBCI-Schnittstelle anbieten. Via Scripting-Support sowie alternative [Synchronize-Backends](https://github.com/willuhn/hibiscus.sync.example) ist es jedoch möglich, auch andere Banken oder Institute anzubinden.

#### Voraussetzungen { #voraussetzungen }

- Aktuelle Versionen von Jameica und Hibiscus
- ein passendes Plugin (oder Script) für die jeweilige Bank

Bisher existieren für folgende Banken/Konten Hibiscus-Addons:

| Bank / Konto | Anleitung/Download | Hinweis |
| --- | --- | --- |
| **[BBVA](https://mobile.bbva.de/#/login)**<br> (Girokonto) | [<https://github.com/gnampf1/SyncusGnampfus>](https://github.com/gnampf1/SyncusGnampfus) | funktioniert, Stand 02/2026 |
| **[Hanseatic Bank](https://www.hanseaticbank.de/)**<br> (Kreditkarten) | [<https://github.com/gnampf1/SyncusGnampfus>](https://github.com/gnampf1/SyncusGnampfus) | funktioniert, Stand 02/2026 |
| **[PayPal](https://www.paypal.de)** | [[Startseite](../../../index.md)](../../hibiscus.paypal.md) | Implementierung von Olaf Willuhn (für Business-Konten) <br> für private Paypal-Konten siehe hibiscus.ly.psd2 |
| **[Scalable Capital](https://de.scalable.capital/)** | [<https://github.com/gnampf1/SyncusGnampfus>](https://github.com/gnampf1/SyncusGnampfus) | funktioniert, Stand 04/2026 <br> Für das Depot wird das Plugin depotviewer benötigt |
| **[Trade Republic](https://www.traderepublic.de)**<br> (Girokonto) | [https://github.com/NorthTommy/hibiscus.syncNorthTommy](https://github.com/NorthTommy/hibiscus.syncNorthTommy) | Stand Mitte April 2026: ok |
| Diverse andere Depots | [https://github.com/littleyoda/hibiscus.depotviewer](https://github.com/littleyoda/hibiscus.depotviewer) |   |
| Diverse Konten | [https://github.com/littleyoda/hibiscus.ly.psd2](https://github.com/littleyoda/hibiscus.ly.psd2) | Nutzt die PSD2-Kontenabrufschnittstelle von [EnableBanking](https://enablebanking.com/), die für private Konten kostenlos nutzbar ist. [Vollständige Liste der unterstützen Konten](https://enablebanking.com/open-banking-apis) |

Mashup: Seit Anfang 2025 reagiert der Entwickler von Mashup nicht auf Bugreports, so dass mehr und mehr Banken nicht mehr funktionieren. Aus diesem Grund ist dieses Plugin nicht mehr gelistet.

**Wende dich bei Problemen mit einem dieser Scripts bitte nicht an den Hibiscus-Autor direkt sondern an den Autor/Maintainer des entsprechenden Scripts.** Kontaktmöglichkeiten findest du unter den o.g. URLs. 
