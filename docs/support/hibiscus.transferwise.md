# Support-Ende { #support-ende }

Wise hat den Support für den Abruf von Umsätzen über die Schnittstelle leider eingestellt. Das TransferWise-Plugin kann daher bis auf weiteres leider nicht mehr verwendet werden.

Auf der Wise-Webseite findet auf der Seite zum Verwalten der öffentlichen Schlüssel (<https://wise.com/settings/public-keys>) folgender Hinweis:

![](../media/support/screenshot_2024-03-15_092251.png){ width="600" }

Du kannst das Plugin "hibiscus.transferwise" daher deinstallieren.

# Hibiscus: TransferWise { #hibiscustransferwise }

![](../media/support/transferwise/transferwise-large.png){ align=left }

TransferWise ist ursprünglich ein Geldtransfer-Dienst für Fremdwährungen ([Wikipedia](https://de.wikipedia.org/wiki/TransferWise)).
Inzwischen kann man dort jedoch auch ein Multi-Währungskonto (Borderless Account) führen und erhält hierbei auch eine Mastercard-Debitkarte, die auch in [Google Pay](https://transferwise.com/de/blog/google-pay-ist-da) für die kontaktlose Zahlung verwendet werden kann. Das Konto besitzt für den EUR-Raum eine belgische IBAN sowie zusätzlich internationale Bankverbindungen für die jeweils genutzten Währungen.

TransferWise bietet eine REST-basierte [Webservice-Schnittstelle](https://api-docs.transferwise.com/), die vom Plugin "hibiscus.transferwise" verwendet wird. Die folgende Anleitung beschreibt die Installation und Einrichtung des Plugins.

# Schritt 1: Hibiscus-Addon installieren { #schritt_1hibiscus-addon_installieren }

1. Starte Hibiscus.
1. Klicke oben im Menü auf "Datei→Plugins online suchen...".
1. Klicke auf den Reiter "Verfügbare Plugins".
1. Klicke im Absatz "hibiscus.transferwise" auf den Button "Installieren...".
1. Bestätige die Sicherheitsabfragen und starte Hibiscus neu.

![](../media/support/transferwise/transferwise-03.png)

# Schritt 2: Hibiscus-Addon konfigurieren { #schritt_2hibiscus-addon_konfigurieren }

1. Starte Hibiscus.
1. Klicke links in der Navigation im Absatz "Start→Hibiscus" auf "Konten", um die Liste der Konten zu öffnen.
1. Klicke auf den Button "Konto manuell anlegen".
1. Gib deinen Namen im Feld "Kontoinhaber" ein.
1. Klicke auf den Reiter "Zugangsdaten".
1. Befülle die Pflichtfelder Kundenkennung, Kontonummer und Bankleitzahl mit beliebigen Werten. Der Inhalt der Felder wird nicht benötigt. Z.Bsp.:
    - Kundenkennung: 1234567890
    - Kontonummer: 1234567890
    - BLZ: 12345678
1. Gib deine Transferwise-IBAN ein. Sie wird dir unter <https://transferwise.com/borderless-account/dashboard> angezeigt, wenn du die Detail-Ansicht des Euro-Konto öffnest. Die IBAN beginnt mit "BE86".
1. Aktiviere **nicht** die Option "Offline-Konto"
1. Wähle in der Auswahlbox "Zugangsweg" die Option "Transferwise".
1. Klicke auf "Speichern".
1. Hierbei erscheint ein Fenster, welches dich auffordert, die Konfiguration des Kontos zu vervollständigen. Klicke auf "Ja" und folge den Anweisungen des Assistenten.

![](../media/support/transferwise/transferwise-04.png)

# Schritt 3: API-Key erstellen { #schritt_3api-key_erstellen }

Der oben genannte Assistent wird dich auffordern, einen API-Key einzugeben. Führe folgende Schritte aus, um einen neuen API-Key auf der TransferWise-Webseite zu erstellen.

1. Melde dich hierzu  auf <https://transferwise.com/> an. (Hinweis: Wenn es sich um ein zweites Geschäftskonto handelt, muss das Login mit der dazugehörigen Mailadresse erfolgen).
1. Klicke nach dem Login oben rechts auf deinen Namen und anschließend auf "Einstellungen".
1. Klicke auf den Absatz "API-Tokens" und danach auf den Button "Neuen Token hinzufügen".
    - Gib dem Tocken einen beliebigen Namen - z.Bsp. "Hibiscus".
    - Als Token-Berechtigung genügt "Schreibgeschützt", da das Hibiscus-Addon derzeit nur Umsatzbuchungen abrufen kann. Ein Schreibzugriff ist daher nicht erforderlich.
    - Klicke auf "Token erstellen".
1. Klicke auf "Schlüssel anzeigen".
1. Kopiere den Schlüssel in die Zwischenablage und klicke oben rechts auf das Kreuz-Symbol, um die Bearbeitung des Schlüssels abzuschließen. Verlasse **nicht** die Webseite, du brauchst sie gleich nochmal.
1. Füge den Schlüssel in Schritt 2 des Assistenten (API-Key) in das Eingabefeld mit der Beschriftung "Bitte geben Sie hier den API-Key ein" ein. Klicke auf "Weiter", um den Assistenten forzusetzen.

![](../media/support/transferwise/transferwise-01.png)

---

![](../media/support/transferwise/transferwise-02.png)

---

![](../media/support/transferwise/transferwise-05.png)

# Schritt 4: Schlüsselpaar hochladen { #schritt_4schluesselpaar_hochladen }

Seit 01.10.2020 ist für den Zugriff auf das TransferWise-Konto eine starke Kundenauthentifizierung (SCA) erforderlich. Der oben genannte Assistent erstellt für dich ein neues Schlüsselpaar.

1. Klicke in Schritt 3 des Assistenten (Schlüsselpaar) auf "Neues Schlüsselpaar erstellen...".
1. Speichere die Schlüsseldatei ab, wenn der Assistent dich dazu auffordert.
1. Wenn du die Webseite <https://transferwise.com/> bereits geschlossen hast, öffne sie erneut, melde dich an und wechsle auf den Absatz "API-Tokens" wie oben beschrieben.
1. Klicke auf den Button "Öffentliche Schlüssel verwalten".
1. Klicke auf "Add new key". TransferWise wird dir im folgenden Dialog eine SMS schicken. Gib den Code ein.
1. Gib eine Bezeichnung für den Schlüssel ein und lade die Schlüsseldatei "transferwise-pubkey.pem" hoch.
1. Aktiviere die Starke Kundenauthentifizierung (SCA) durch Klick auf "Turn on SCA".

![](../media/support/transferwise/transferwise-06.png)

---

:support:transferwise:transferwise-07.png

---

![](../media/support/transferwise/transferwise-08.png)

---

![](../media/support/transferwise/transferwise-09.png)

# Fertig { #fertig }

Das Konto kann nun wie gewohnt synchronisiert werden. Falls du mehrere Benutzerprofile (z.Bsp. ein privates Profil und ein Geschäftsprofil) bei Transferwise verwendest, wird dir bei der ersten Synchronisierung ein Auswahldialog angezeigt, in dem du das zu verwendende Profil auswählst. Das Addon speichert die Auswahl permanent. Das Addon wählt anschließend automatisch das zur IBAN passende Konto aus deinem Transferwise-Zugang.

Du kannst den Assistenten zur Einrichtung des TransferWise-Zugangs später jederzeit erneut starten, indem du mit der rechten Maustaste auf Konto klickst und im Kontextmenü die Option "TransferWise-Einrichtung starten..." wählst.
