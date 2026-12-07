# Hibiscus: Paypal { #hibiscuspaypal }

![](../media/support/paypal/paypal-large.png){ align=left }

Paypal bietet eine REST-basierte [Webservice-Schnittstelle](https://developer.paypal.com/api/rest/), die vom Plugin "hibiscus.paypal" verwendet wird. Die folgende Anleitung beschreibt die Installation und Einrichtung des Plugins.

# Schritt 1: Business-Konto aktivieren { #schritt_1business-konto_aktivieren }

Falls das Paypal-Konto noch nicht als Business-Konto bzw. Geschäftskonto eingerichtet ist, führe die folgenden Schritte aus. Die Umstellung ist kostenlos:

**Hinweis:**
Möglicherweise funktioniert die Einrichtung auch ohne die Umstellung auf ein Business-Konto. Zumindest bei meinem (dem Autor des Plugins) eigenen Paypal-Account war die Umstellung **nicht** erforderlich. Wahrscheinlich hat Paypal hier aber eine Änderung vorgenommen, sodass sich die API für neue User jetzt nur noch für Business-Konten einrichten lässt. Sollte die Einrichtung ohne Business-Konto bei dir funktionieren, gib mir gern [Bescheid](https://www.willuhn.de/contact_us.php).

1. Melde dich auf <https://paypal.com> an
1. Klicke oben auf das Zahnrad-Symbol (links neben "AUSLOGGEN").
1. Klicke im Absatz "Kontoeinstellungen" auf "Auf Geschäftskonto hochstufen"
1. Folge den Anweisungen des Assistenten
    1. Wähle "Geschäftskonto eröffnen", um \*zusätzlich\* zum existierenden privaten Paypal-Konto ein Geschäftskonto einzurichten. Du benötigst hierfür eine zweite Mailadresse
        1. Wähle alternativ "Konto hochstufen", um das existierende private Paypal-Konto auf ein Geschäftskonto umzustellen.

# Schritt 2: API-Zugangsdaten erstellen { #schritt_2api-zugangsdaten_erstellen }

Öffne <https://developer.paypal.com> - stelle sicher, dass du angemeldet bist und klicke auf "Get API Credentials"

1. Stelle sicher, dass die Zugangsdaten nicht für "Sandbox" (das ist das Testsystem) erstellt werden sondern für "Live" (das ist das System mit den echten Daten). Klicke ggf. auf "Live"
1. Klicke anschließend auf "Create App"
1. Vergib einen frei gewählten Namen für die App. Zum Beispiel "Hibiscus"
1. Klicke auf "Create App"
1. Klicke anschließend links in der Navigation auf "My Apps & Credentials" ...
1. ... und danach auf "Live". Die neu erstellte App sollte nun angezeigt werden.
1. Klicke auf den Namen der App, um die Zugangsdaten anzuzeigen.
1. Kopiere den Wert im Feld "Client ID". Der Wert wird später in Hibiscus als "API Client-ID" benötigt. Beachte, dass der Text ggf. umgebrochen angezeigt wird. Kopiere in dem Fall auch den Rest auf der zweiten Zeile und stelle sicher, dass die Client-ID anschließend keine Zeilenumbrüche oder Leerzeichen enthält.
1. Klicke im Feld "Secret" auf "show", um das API-Secret anzuzeigen. Kopiere den Text ebenfalls. Er wird später in Hibiscus als "API Secret" benötigt. Achte auch hier wieder auf Zeilenumbrüche
1. Stelle sicher, dass der Status des Secret "Enabled" ist. Ist dies nicht der Fall, klicke auf das Symbol "..." in der Spalte "Action" und aktiviere das Secret.
1. Scrolle auf der Seite nach unten zum Absatz "Live App Settings". Aktiviere die Option "Transaction Search"
1. klicke danach auf "Save".

[![](../media/support/paypal/paypal-setup-02.png){ width="600" }](../media/support/paypal/paypal-setup-02.png)

[![](../media/support/paypal/paypal-setup-03.png){ width="600" }](../media/support/paypal/paypal-setup-03.png)

[![](../media/support/paypal/paypal-setup-04.png){ width="600" }](../media/support/paypal/paypal-setup-04.png)

[![](../media/support/paypal/paypal-setup-05.png){ width="600" }](../media/support/paypal/paypal-setup-05.png)

[![](../media/support/paypal/paypal-setup-06.png){ width="600" }](../media/support/paypal/paypal-setup-06.png)

[![](../media/support/paypal/paypal-setup-07.png){ width="600" }](../media/support/paypal/paypal-setup-07.png)

**Es kann eine gewisse Zeit dauern, bis der API-Token von Paypal freigeschaltet wird. Es kann also etwas Geduld erforderlich sein, wenn die Abfrage mit dem frisch erstellten Token erst mal mit Authentifizierungsproblemen abgelehnt wird.**

# Schritt 3: Hibiscus-Addon installieren { #schritt_3hibiscus-addon_installieren }

1. Starte Hibiscus.
1. Klicke oben im Menü auf "Datei→Plugins online suchen...".
1. Klicke auf den Reiter "Verfügbare Plugins".
1. Klicke im Absatz "hibiscus.paypal" auf den Button "Installieren...".
1. Bestätige die Sicherheitsabfragen und starte Hibiscus neu.

[![](../media/support/paypal/paypal-install-01.png){ width="600" }](../media/support/paypal/paypal-install-01.png)

# Schritt 4: Hibiscus-Addon konfigurieren { #schritt_4hibiscus-addon_konfigurieren }

1. Starte Hibiscus.
1. Klicke links in der Navigation im Absatz "Start→Hibiscus" auf "Konten", um die Liste der Konten zu öffnen.
1. Klicke auf den Button "Konto manuell anlegen".
1. Gib im Feld "Bezeichnung des Kontos" einen beliebigen Text ein, z.Bsp.: "Paypal".
1. Gib im Feld "Kontoinhaber" deinen Namen ein.
1. Klicke auf den Reiter "Zugangsdaten".
1. Befülle die Pflichtfelder Kundenkennung, Kontonummer und Bankleitzahl mit beliebigen Werten. Der Inhalt der Felder wird nicht benötigt. Z.Bsp.:
    - Kundenkennung: 1234567890
    - Kontonummer: 1234567890
    - BLZ: 12345678
1. Aktiviere **nicht** die Option "Offline-Konto"
1. Wähle in der Auswahlbox "Zugangsweg" die Option "Paypal".
1. Klicke auf "Speichern".
1. Hierbei erscheint ein Fenster, welches dich auffordert, die Konfiguration des Kontos zu vervollständigen. Klicke auf "Ja" und folge den Anweisungen des Assistenten.
1. Die BIC von Paypal wird automatisch vervollständigt. Klicke auf "Weiter".
1. Gib die "API Client-ID" aus "Schritt 2: API-Zugangsdaten erstellen" ein. Beachte dabei, keine Leerzeichen oder Zeilenumbrüche einzufügen.
1. Klicke auf "Weiter".
1. Gib das "API Secret" aus "Schritt 2: API-Zugangsdaten erstellen" ein. Achte hier ebenfalls darauf, keine Leerzeichen oder Zeilenumbrüche einzufügen.
1. Klicke auf "Fertigstellen"
1. Die Einrichtung ist abgeschlossen. Du kannst nun die Umsätze und Salden abrufen oder die Synchronisierungsoptionen konfigurieren. Das Paypal-Addon unterstützt derzeit nur das Abrufen der Salden und Umsätze.

[![](../media/support/paypal/paypal-setup-01.png){ width="600" }](../media/support/paypal/paypal-setup-01.png)
[![](../media/support/paypal/paypal-setup-08.png){ width="600" }](../media/support/paypal/paypal-setup-08.png)
[![](../media/support/paypal/paypal-setup-09.png){ width="600" }](../media/support/paypal/paypal-setup-09.png)
[![](../media/support/paypal/paypal-setup-10.png){ width="600" }](../media/support/paypal/paypal-setup-10.png)
[![](../media/support/paypal/paypal-setup-11.png){ width="600" }](../media/support/paypal/paypal-setup-11.png)
[![](../media/support/paypal/paypal-setup-12.png){ width="600" }](../media/support/paypal/paypal-setup-12.png)

# Fertig { #fertig }

Das Konto kann nun wie gewohnt synchronisiert werden. Falls du mehrere Paypal-Konten besitzt, kannst du die Anleitung für jedes Konto wiederholen.

Du kannst den Assistenten zur Einrichtung des Paypal-Zugangs später jederzeit erneut starten, indem du mit der rechten Maustaste auf Konto klickst und im Kontextmenü die Option "Paypal-Einrichtung starten..." wählst. Darüber hinaus kannst du die "API Client-ID" sowie das "API Secret" jederzeit in den Synchronisierungsoptionen des Kontos einsehen und ändern.
