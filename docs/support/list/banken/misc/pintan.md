---
title: "1822direkt: PIN/TAN"
---

### 1822direkt: PIN/TAN { #direktpin_tan }

| Name | Wert |
| --- | --- |
| Bezeichnung | frei wählbar |
| Kontonummer | entnehmen Sie Ihren Bankunterlagen |
| Bankleitzahl | gemäß IBAN |
| Kundenkennung | von der Bank mitgeteilte oder selbst festgelegte Online-Kennung |
| URL der Bank | fints.1822direkt.com/fints/hbci |
| TCP-Port des Bank-Servers | 443 |
| Filter für Übertragung | Base64 |
| HBCI-Version | FinTS 3.0 |

### akf Bank: PIN/TAN { #akf_bankpin_tan }

| Name | Wert |
| --- | --- |
| Bezeichnung | frei wählbar |
| Kontonummer | entnehmen Sie Ihren Bankunterlagen |
| Bankleitzahl | 33020000 |
| Benutzerkennung | Teilnehmer-ID (aus HBCI-Zugangsdaten) |
| Kundennummer | Kundenkennung (aus HBCI-Zugangsdaten) |
| URL der Bank | hbci.akf24.de |
| TCP-Port des Bank-Servers | 443 |
| Filter für Übertragung | Base64 |
| HBCI-Version | FinTS 3.0 |

Hinweis: Die Teilnehmer-ID für den Web-Zugang unterscheidet sich von der Benutzerkennung für den HBCI-Zugang.
Die PIN ist für den Zugang per Web und HBCI identisch.

### apo Bank: PIN/TAN { #apo_bankpin_tan }

| Name | Wert |
| --- | --- |
| Bezeichnung | frei wählbar |
| Bankleitzahl | ausschließlich die der Zentrale: 30060601 |
| Benutzerkennung | Haupt-VRKennung (Haupt-apoKennung) bzw. Alias) |
| Kundennummer | wie Benutzerkennung |
| URL der Bank | fints.apobank.de/FinTs30PinTanHttpGate |
| TCP-Port des Bank-Servers | 443 |
| Filter für Übertragung | Base64 |
| HBCI-Version | FinTS 3.0 |

### Baader Bank: PIN/TAN { #baader_bankpin_tan }

| Name | Wert |
| --- | --- |
| Bezeichnung | frei wählbar |
| Kontonummer | entnehmen Sie Ihren Bankunterlagen |
| Bankleitzahl | 70033100 |
| Benutzerkennung | siebenstellige Kundennummer |
| Kundenkennung | siebenstellige Kundennummer |
| URL der Bank | fints.baaderbank.de |
| TCP-Port des Bank-Servers | 443 |
| Filter für Übertragung | Base64 |
| HBCI-Version | FinTS 3.0 |

Der FinTS-Zugang muss durch den Kundenservice freigeschaltet werden, dies kann telefonisch veranlasst werden.

### BBBank eG: PIN/TAN { #bbbank_egpin_tan }

| Name | Wert |
| --- | --- |
| Bezeichnung | frei wählbar |
| Bankleitzahl | 66090800 |
| Benutzerkennung | VR-NetKey-Nummer oder Online-Alias-Name |
| Kundenkennung | VR-NetKey-Nummer oder Online-Alias-Name |
| URL des Bankservers | fints2.atruvia.de/cgi-bin/hbciservlet |
| TCP-Port des Bank-Servers | 443 |
| Filter für Übertragung | Base64 |
| HBCI-Version | FinTS 3.0 |

Vormaliger Name: Badische Beamten-Bank

### Bank11: PIN/TAN { #bank11pin_tan }

| Name | Wert |
| --- | --- |
| Bezeichnung | frei wählbar |
| Kontonummer | entnehmen Sie Ihren Bankunterlagen |
| Bankleitzahl | 30530500 |
| Benutzerkennung | Bank-11 Kennung (unter /Banking/Service/Online-Banking/Alias) |
| Kundenkennung | Bank-11 Kennung (unter /Banking/Service/Online-Banking/Alias) |
| URL der Bank | fints1.atruvia.de/cgi-bin/hbciservlet |
| TCP-Port des Bank-Servers | 443 |
| Filter für Übertragung | Base64 |
| HBCI-Version | FinTS 3.0 |

### BW-Bank: PIN/TAN { #bw-bankpin_tan }

| Name | Wert |
| --- | --- |
| Bezeichnung | frei wählbar |
| Bankleitzahl | 60050101 |
| Benutzerkennung | Anmeldename (wie im Web, kann unter <https://banking.bw-bank.de/> ermittelt werden) |
| Kundenkennung | Kontonummer |
| URL der Bank | banking-li4.s-fints-pt-li.de/fints30 |
| TCP-Port des Bank-Servers | 443 |
| Filter für Übertragung | Base64 |
| HBCI-Version | FinTS 3.0 |

Ggf. ist es nötig, das Konto manuell anzulegen, statt es nach der Einrichtung der PIN/TAN-Konfiguration automatisch von Hibiscus anlegen zu lassen. Ein User berichtete, dass die Verbindung nur dann fehlerfrei funktionierte, wenn er das Konto manuell anlegt.

ACHTUNG: (Zitat von <https://meine.bw-bank.de/faqs/wie-lauten-die-neuen-hbci-zugangsdaten-fuer-meine-online-banking-software-zahlungsverkehrsprogramme>):

> Aus Sicherheitsgründen ist die TAN-Erzeugung nur noch mit Taste 1 des TAN-Generators möglich. Deshalb ist die Eingabe der letzten zehn Stellen der Empfängerkontonummer erforderlich. Zur TAN-Freigabe von Überweisungen war es bisher ausreichend, auf dem TAN-Generator die Taste 2 auszuwählen.

### ComDirect: PIN/TAN { #comdirectpin_tan }

| Name | Wert |
| --- | --- |
| Bezeichnung | frei wählbar |
| Bankleitzahl | Wie von comdirect angegeben unter: Verwaltung > Meine Daten > Kundendaten |
| Kontonummern | Kontonummer + Unterkonto (siehe unten) |
| Benutzerkennung | Zugangsnummer |
| Kundenkennung | hier nichts eintragen |
| URL der Bank | fints.comdirect.de/fints |
| TCP-Port des Bank-Servers | 443 |
| Filter für Übertragung | Base64 |
| HBCI-Version | FinTS 3.0 |

Die Unterkontonummern sind für Tagesgeld PLUS "05", für Verrechnungskonten (VEK) oder Wertpapierkredit "40". Wenn das VEK Hauptkonto ist, hat es wie das Girokonto die "00".

Die Zugangsnummer ist eine achtstellige Nummer, die der siebenstelligen Kontonummer sehr ähnlich sein kann, aber häufig auch komplett davon abweicht.

Mit der falschen BLZ (z.B. aus dem Impressum) kommt die Meldung "Fehler beim Ermitteln einer neuen System-ID"

### Commerzbank: PIN/TAN { #commerzbankpin_tan }

| Name | Wert |
| --- | --- |
| Bezeichnung | frei wählbar |
| Bankleitzahl | 20080000 |
| Benutzerkennung | Benutzerkennung (10-stellig mit führenden Nullen auffüllen) |
| Kundenkennung | wie Benutzerkennung |
| URL der Bank | fints.commerzbank.de/fints |
| TCP-Port des Bank-Servers | 443 |
| Filter für Übertragung | Base64 |
| HBCI-Version | FinTS 3.0 |

Der FinTS-Zugang per PIN/TAN muss erst auf der Webseite der Bank eingerichtet und aktiviert werden. Auf der Webseite der Bank findet sich hierzu eine [Kurzanleitung](https://www.commerzbank.de/service/wie-kann-ich-das-pin-tan-verfahren-fuer-hbci-einrichten/). Im [Forum](https://homebanking-hilfe.de/forum/topic.php?p=170235#real170235) gibt es außerdem einen Thread dazu.

### Consors: PIN/TAN { #consorspin_tan }

| Name | Wert |
| --- | --- |
| Bezeichnung | optional |
| Kontonummer | entnehmen Sie Ihren Bankunterlagen |
| Bankleitzahl | 76030080 |
| Benutzerkennung | 10-stellige Kontonummer + 001 (Kontonummer auf 10 Stellen vorn mit Nullen auffüllen und hinten "001" anhängen - ohne das "+"). Also z.Bsp. 0001234567001 |
| Kundenkennung | wie Benutzerkennung |
| URL der Bank | wird automatisch bezogen (<https://brokerage-hbci.consorsbank.de/hbci>) |
| TCP-Port des Bank-Servers | 443 |
| Filter für Übertragung | Base64 |
| HBCI-Version | FinTS 3.0 |

Anmerkung: Klappt sowohl mit dem Verrechnungskonto, Girokonto und Tagesgeldkonto, wobei die Kundennummer immer die Kontonummer des Verrechnungkontos oder Girokontos + 001 (meist) ist, die Kontonummer des Tagesgeldkontos ist eine andere.
Abrufen oder erstellen von Daueraufträgen funktioniert nicht.

TAN-Verfahren:

- [SecurePlus TAN-Generator](https://www.consorsbank.de/web/Service/SecurePlus)
- Push-TAN oder [manuell generierte TAN](https://homebanking-hilfe.de/forum/topic.php?p=186192#real186192) per [Consorsbank App](https://www.consorsbank.de/web/Service-Beratung/Mobile-App/App#start)

### Cronbank: PIN/TAN { #cronbankpin_tan }

(Anmerkung: Dies könnte auch mit Volksbank/Raiffeisenbank (VR Bank) gehen, der Privatkey bei der Cronbank heißt VRNetKey bei den VR Banken; die URL zum Onlinebanking hält Ihre VR Bank auf deren Homepage bereit).

Die Nutzung von Hibiscus mit der Cronbank im PIN/TAN Verfahren ist recht einfach, das Sicherheitsmedium PIN/Tan wird folgendermaßen konfiguriert:

| Name | Wert |
| --- | --- |
| Bezeichnung | optional |
| Bankleitzahl | entnehmen Sie Ihren Bankunterlagen |
| Benutzerkennung | Ihr Privatkey |
| Kundenkennung | leer lassen, wird bei der 1. Transaktion automatisch ermittelt |
| URL der Bank | entnehmen Sie Ihren Homebanking-Unterlagen |
| TCP-Port des Bank-Servers | 443 |
| Filter für Übertragung | Base64 |
| HBCI-Version | FinTS 3.0 |

Bevor HBCI genutzt werden kann muss allerdings einmal bei der Cronbank im Webinterface die PIN geändert werden. Wenn die Fehlermeldung bei "Saldo und Umsätze abrufen" in Hibiscus lautet "HKSAL 004 nicht erlaubt. Nur PIN-Aendern" ist dies der Fall. Besuchen Sie die Seite der [http://www.cronbank.de/](http://www.cronbank.de/) und loggen Sie sich im Onlinebanking ein. Ändern Sie nun ihre PIN. Mit der neuen PIN ist Hibiscus jetzt ohne Fehlermeldung nutzbar.

Lastschrifteinzugsaufträge sind bei der Cronbank nur über den Punkt Sammellast möglich. Einzeleinzugsaufträge werden vom HBCI der Cronbank nicht entgegengenommen!

### Deutsche Bank / maxblue { #deutsche_bank_maxblue }

| Name | Wert |
| --- | --- |
| Bezeichnung | optional |
| Bankleitzahl | Gib die BLZ ein, die du selbst auch verwendest |
| Benutzerkennung | Deutsche Bank ID |
| Kundenkennung | Deutsche Bank ID |
| URL der Bank | fints.deutsche-bank.de |
| TCP-Port des Bank-Servers | 443 |
| Filter für Übertragung | Base64 |
| HBCI-Version | FinTS 3.0 |

HBCI Status prüfen bzw. freischalten: Dies ist im OnlineBanking (via Web Browser) möglich unter "Services → Online SelfServices → Services nutzen → TelefonBanking PIN bestellen und HBCI+ Freischaltung → HBCI Plus-Nutzung aktivieren".

Eine TAN wird abgefordert. Die Aktivierung kann einige Stunden dauern.

Weitere Informationen: <https://www.deutsche-bank.de/pk/service-und-kontakt/services/neues-banking.html>

**2025-08-25 Hinweis zur Migration der Deutschen Bank**: Die Bank hat am Wochenende zum 25.08.2025 eine Migration durchgeführt. In dem Zusammenhang wurde die "Deutsche Bank ID" als Benutzerkennung eingeführt. Wenn dein PIN/TAN-Bankzugang noch die alte Benutzer- und Kundenkennung (Filiale(3-stellig) + Konto(7-stellig) + Unterkonto(2-stellig)) enthält, dann gehe wie folgt vor:

- Öffne die Detail-Ansicht des Bank-Zugangs (links in der Navigation auf "Bank-Zugänge" und dann Doppelklick auf den Bank-Zugang) und passe dort im Absatz "Benutzerdaten" die Benutzerkennung und Kundenkennung an. Klicke anschließend unten auf "Speichern" und danach auf "Synchronisieren" (wichtig!).
- Ggf. werden deine Konten hierbei doppelt angelegt. Folge in dem Fall dieser [Anleitung](../../../faq.md#konten_doppelt_vorhanden), um die bestehenden Konten weiterverwenden zu können.
- Wechsle anschließend in die Kontodetails (links in der Navigation auf "Konten" und dann Doppelklick auf das Konto) und dann im Reiter "Zugangsdaten":
    - Prüfe, dass im Feld "Kundenkennung" ebenfalls die neue "Deutsche Bank ID" eingetragen ist. Wenn nicht, trage sie dort ein.
    - Prüfe, dass die Kontonummer im Feld direkt unter der Kundenkennung 10-stellig ist. Falls sie 9-stellig ist, dann trage eine führende "0" ein (Beispiel: aus "123456789" wird "01234356789").
    - Prüfe, ob im Feld **Unterkontonummer** "**EUR**" steht.
    - Prüfe, dass die korrekte BIC eingetragen ist. Falls hier eine Platzhalter-BIC eingetragen ist, die auf "XX" endet, dann gib die korrekte BIC ein. Die falsche BIC kann dazu führen, dass zwar Umsatzabrufe funktionieren, das Ausführen von Zahlungsaufträgen (Übeerweisungen/Lastschriften) aber nicht.
    - Klicke anschließend auf "Speichern".

### DKB AG: PIN/TAN { #dkb_agpin_tan }

| Name | Wert |
| --- | --- |
| Bezeichnung | optional |
| Bankleitzahl | entnehmen Sie Ihren Bankunterlagen (meist 12030000) |
| Benutzerkennung | Anmeldename (Internet-KontoNr) |
| Kundenkennung | Anmeldename (Internet-KontoNr) |
| Unterkontonummer | leer lassen bzw. einen evtl. bei der Neuanlage automatisch eingetragenen Wert löschen |
| URL der Bank | fints.dkb.de/fints |
| TCP-Port des Bank-Servers | 443 |
| Filter für Übertragung | Base64 |
| HBCI-Version | FinTS 3.0 |

!!! note ""

    **Hinweis** Bitte beachte auch die [Hinweise zur Migration vom 23./24.11.2024](../../../../dkb-migration.md)

!!! note ""

    **Hinweis zu VISA-Konten** Auch wenn die VISA-Konten beim automatischen Ermitteln der Konten ggf. mit angezeigt werden, können sie in Hibiscus leider nicht genutzt werden. Die DKB nutzt hierzu HBCI-Geschäftsvorfälle, die von Hibiscus nicht unterstützt werden. Sie können ggf. über [Erweiterungsplugins](../scripting.md) abgefragt werden.

### Deutsche Handelsbank (vormals Sofort-Bank) { #deutsche_handelsbank_vormals_sofort-bank }

| Name | Wert |
| --- | --- |
| Bezeichnung | frei wählbar |
| Bankleitzahl | 70011110 |
| Benutzerkennung | gemäß Zugangsdaten-Brief, dort genannt "Benutzerkennung" (Nummerierung erfolgt kontounabhängig) |
| Kundenkennung | gemäß Zugangsdaten-Brief, dort genannt "HBCI-Kunden-ID" (Nummerierung erfolgt Kontounabhängig) |
| URL der Bank | hbci.handelsbank.com (bis 14.11.2014: hbci.sofort-bank.com) |
| TCP-Port des Bank-Servers | 443 |
| Filter für Übertragung | Base64 |
| HBCI-Version | FinTS 3.0 |

**Wichtiger Hinweis:**
Vor der ersten Nutzung muss der HBCI-Zugang erst via Browser "aktiviert" werden. Rufe hierzu die Seite <https://banking.handelsbank.com/freischalten> auf. Trage dort die zugesandten HBCI-Zugangsdaten incl. "Erst-PIN" ein und vergib anschließend eine eigene 5-stellige HBCI-PIN. Erst danach kann der Zugang in einem Banking-Programm verwendet werden.

Siehe hierzu auch <https://www.handelsbank.com/de/geschaeftskunden/kontakt-services/fragen-antworten/hbci.html>

### Dresdner Bank: PIN/TAN { #dresdner_bankpin_tan }

| Name | Wert |
| --- | --- |
| Bezeichnung | frei wählbar |
| Bankleitzahl | 50080000 (Dresdner Bank Frankfurt) NICHT BLZ der Konto-führenden Filiale (funktioniert bei mir nur so mit Konto bei Dresdner Bank Berlin (10080000) (Stand: 31.3.08) |
| Benutzerkennung | 8-stellige Banking-ID |
| Kundenkennung | kann leer gelassen werden |
| Kontonummer | 10-stellige Kontonummer (ohne Bereichsnummer, mit Nullen vorn auffüllen) |
| Unterkontonummer | leer lassen |
| URL der Bank | hbci.dresdner-bank.de |
| TCP-Port des Bank-Servers | 443 |
| Filter für Übertragung | Base64 |
| HBCI-Version | FinTS 3.0 |

### Fyrst: PIN/TAN { #fyrstpin_tan }

Fyrst-Kunden erhalten eine Postbank-ID. Weitere Infos siehe [Postbank PIN/TAN](#postbankpin_tan)

### GLS Gemeinschaftsbank (BLZ 43060967): PIN/TAN { #gls_gemeinschaftsbank_blz_43060967pin_tan }

Umfangreiche Informationen siehe hier: [Einige Hinweise zu den Einstellungsparametern der einzelnen Institute siehe auch:](../vrb.md)
Nutzbar nach Änderung der Start-PIN im Browserbanking (PIN-Vergabe eigene PIN/Passwort, max. 20 Stellen)

| Name | Wert |
| --- | --- |
| Bezeichnung | frei wählbar |
| Bankleitzahl | 43060967 |
| Benutzerkennung | VR-NetKey oder Alias ohne Sonderzeichen |
| Kundenkennung | frei lassen |
| URL der Bank | <https://fints1.atruvia.de/cgi-bin/hbciservlet> |
| TCP-Port des Bank-Servers | 443 |
| Filter für Übertragung | Base64 |
| HBCI-Version | FinTS 3.0 |

### DONNER & REUSCHEL (BLZ 20030300): PIN/TAN { #donner_reuschel_blz_20030300pin_tan }

| Name | Wert |
| --- | --- |
| Bezeichnung | frei wählbar |
| Bankleitzahl | 20030300 |
| Benutzerkennung | VR-Kennung (inkl. der 3 Großbuchstaben) |
| Kundenkennung | wie Benutzerkennung |
| URL der Bank | fints1.atruvia.de/cgi-bin/hbciservlet |
| TCP-Port des Bank-Servers | 443 |
| Filter für Übertragung | Base64 |
| HBCI-Version | FinTS 3.0 |

### HypoVereinsbank Bank: PIN/TAN { #hypovereinsbank_bankpin_tan }

| Name | Wert |
| --- | --- |
| Bezeichnung | frei wählbar |
| Bankleitzahl | der Zentrale (kann anders als kontoführende Stelle sein!: 70020270 ​ |
| Benutzerkennung | Benutzerkennung |
| Kundenkennung | Kundenkennung |
| URL der Bank | hbci-01.hypovereinsbank.de/bank/hbci |
| TCP-Port des Bank-Servers | 443 |
| Filter für Übertragung | Base64 |
| HBCI-Version | FinTS 3.0 |

Prüfe nach der Erstellung des Bankzugangs und dem automatischen Anlegen der Konten, dass die BIC in den Konten keine Platzhalter-"X" am Ende enthält. Ersetze die BIC ggf. gegen die tatsächliche BIC der Bank. Siehe auch <https://homebanking-hilfe.de/forum/topic.php?p=113814#real113814>

### IKB: PIN/TAN { #ikbpin_tan }

| Name | Wert |
| --- | --- |
| Bezeichnung | frei wählbar |
| Bankleitzahl | 30010444 ​ |
| Benutzerkennung | Kundennummer (10-stellig) |
| Kundenkennung | Kundennummer (10-stellig) |
| URL der Bank | banking.ikb.de/eBankingFinTS/ |
| TCP-Port des Bank-Servers | 443 |
| Filter für Übertragung | Base64 |
| HBCI-Version | FinTS 3.0 |

Die Benutzerkennung und Kundenkennung muß 10-stellig sein, sonst funktioniert es nicht. Also gegenendenfalls führende Nullen hinzufügen.
Hibiscus meldet in der Version 2.10.20 noch, dass die URL korrigiert werden muß. Dies ist falsch und er fügt dadurch ein Leerzeichen vor der URL ein und dann funktioniert es nicht mehr. Diese Meldung also vorerst ignorieren.
Hier handelt es sich um den IKB Privatkundenzugang. Den anderen (BLZ 30010400) wurde bisher nicht getestet.
Außerdem muß man sich in regelmäßigen Abständen über die Webseite einloggen, damit der Zugriff über Hibiscus weiter funktioniert.

### ING: PIN/TAN { #ingpin_tan }

| Name | Wert |
| --- | --- |
| Kundenkennung | Kontonummer oder selbstgewählter mind. 8-stelliger Benutzername |
| Benutzerkennung | Wie Kundenkennung |
| Bankleitzahl | 50010517 |
| URL der Bank | fints.ing.de/fints |
| TCP-Port des Bank-Servers | 443 |
| Filter für Übertragung | Base64 |
| HBCI-Version | FinTS3 |

**Wichtig**
Die Bank hat es als einzige deutsche Bank bis heute nicht geschafft, ihre Systeme für die seit dem 14.09.2019 geltenden neuen EU-weiten [PSD2-Anforderungen](../../../../psd2.md) fit zu machen. Ausführliche Informationen zu PSD2 finden sich auf der [PSD2-Infoseite](../../../../psd2.md) des Wikis. Die Bank hat weder ein aktuelles TAN-Verfahren wie ChipTAN, smsTAN oder AppTAN per FinTS umsetzen können, sondern verwendet immer noch das für Zahlungsverkehrskonten nicht mehr zulässige iTAN per FinTS. Noch hat sie es geschafft, die von der EU geforderte starke Kundenauthentifizierung in FinTS umzusetzen. Daher können für Girokonten seither nur noch HBCI-Geschäftsvorfälle ausgeführt werden, die nicht TAN-pflichtig sind, also nur der Umsatzabruf. Da jedoch auch hier alle 90 Tage eine starke Kundenauthentifizierung notwendig ist, muss sich der Benutzer innerhalb dieses Zeitraumes immer wieder zusätzlich auf der Webseite der Bank anmelden und dort die starke Kundenauthentifizierung per TAN/App-Freigabe durchführen. Hierbei wird der FinTS-Zugang wieder für 90 Tage freigeschaltet.

Weitere Informationen zur PSD2-Problematik der ING in der [PSD-FAQ](../../../../psd2.md#ing).

**Hinweise**

- Zugang per ING-Webseite freischalten, falls noch kein Zugang zu Internetbanking + Brokerage vorhanden ist. Wenn Sie bereits einen Zugang zum Internetbanking + Brokerage der ING haben, ist die Nutzung HBCI automatisch und ohne zusätzliche Kosten möglich.
- Bei der Benutzerkennung muss die Kontonummer 10 stellig sein. Lautet die Kontonummer also z.Bsp. "123456789", so muss als Benutzerkennung "0123456789" eingegeben werden.
- Beim Login mit Zugangsnummer und Internetbanking PIN besteht diese aus 5-10 Zeichen, beim Login mit Benutzername und Passwort besteht dieses aus mindestens 8 Zeichen.
- Während der Einrichtung des PIN/TAN-Bankzugangs muss als HBCI-Version "HBCI 2.2" eingestellt werden. Nachdem der Zugang erfolgreich getestet wurde, kann er auf "FinTS 3.0" umgestellt werden. Grund: Bei FinTS 3.0 verwendet Hibiscus den PSD2-Modus - den die ING aber nicht unterstützt.
- Wenn der Zugang nicht funktioniert, kann es helfen, sich einmal auf der Webseite der Bank anzumelden (incl. TAN-Eingabe dort). Durch die TAN-Eingabe wird dann auch der FinTS-Zugang wieder freigeschaltet.
- Ein weiteres Zugangshindernis kann die fehlende Eingabe der Mobilfunknummer zu Sicherheitsverfahren sein (wird direkt nach dem Login auf der Webseite drauf hingewiesen). Diese Nummer muss zwingend angegeben werden, damit der Zugang funktioniert. Wenn es danach immer noch nicht funktioniert, sollte der Onlinebankingzugang in den Einstellungen auf der Webseite einmal gesperrt werden. Danach neu anmelden und den Zugang mit der App wieder freischalten. Dann kann man wie oben beschrieben den Zugang einrichten, muss allerdings trotzdem **zweimal** auf "Synchronisieren" klicken! (Siehe <https://homebanking-hilfe.de/forum/topic.php?p=165577#real165577>)
- Seit Anfang 2026 funktionieren die klassische Benutzerkennung und die PIN nicht mehr. Stattdessen muss man auch in Hibiscus den Benutzernamen und das Passwort verwenden.

### J&T BANKA: PIN/TAN { #j_t_bankapin_tan }

| Name | Wert |
| --- | --- |
| Bezeichnung | frei wählbar |
| Kontonummer | entnehmen Sie Ihren Bankunterlagen |
| Bankleitzahl | 50015001 |
| Benutzerkennung | selber Name/Alias wie beim Einloggen im Webinterface |
| Kundenkennung | wie Benutzerkennung |
| URL der Bank | fints1.atruvia.de/cgi-bin/hbciservlet |
| TCP-Port des Bank-Servers | 443 |
| Filter für Übertragung | Base64 |
| HBCI-Version | FinTS 3.0 |

TAN nur über die App "SecureGo plus"<br>
<https://www.jtdirektbank.de> <br>
BIC (Swift-Code): JTBPDEFFXXX

### KD-Bank { #kd-bank }

| Name | Wert |
| --- | --- |
| Bezeichnung | optional |
| Bankleitzahl | 35060190 |
| Benutzerkennung | Kontonummer **ohne** die letzten 3 Ziffern (sie bestimmen die Kontoart) |
| Kundenkennung | Kontonummer (also incl. der letzten 3 Ziffern) |
| URL der Bank | fints1.atruvia.de/cgi-bin/hbciservlet |
| TCP-Port des Bank-Servers | 443 |
| Filter für Übertragung | Base64 |
| HBCI-Version | FinTS 3.0 |

**Hinweis**: Falls das automatisch Anlegen der Konten nicht funktioniert, dann beim manuellen Anlegen des Kontos bitte beachten, dass dort im Feld "Kundennummer" die Benutzerkennung angegeben werden muss (also Kontonummer **ohne** die letzten 3 Ziffern).

**Update**: Bei fehlerhafter Verbindung mit o.g. Benutzerkennung bzw. Kundenkennung für beide Eingaben die 16-stellige VRK-Nr. "VRKxxx..." verwenden.

### MLP Bank: PIN/TAN { #mlp_bankpin_tan }

| Name | Wert |
| --- | --- |
| Bezeichnung | frei wählbar |
| Bankleitzahl | entnehmen Sie Ihren Bankunterlagen = 67230000 |
| Benutzerkennung | Kundennummer |
| Kundenkennung | Kundennummer |
| URL der Bank | wird automatisch eingetragen (<https://fints2.atruvia.de/cgi-bin/hbciservlet>) |
| TCP-Port des Bank-Servers | 443 |
| Filter für Übertragung | Base64 |
| HBCI-Version | FinTS 3.0 |

### National-Bank: PIN/TAN { #national-bankpin_tan }

| Name | Wert |
| --- | --- |
| Bezeichnung | frei wählbar |
| Kontonummer | entnehmen Sie Ihren Bankunterlagen |
| Bankleitzahl | 36020030 |
| Benutzerkennung | entnehmen Sie Ihren Unterlagen |
| Kundennummer | entnehmen Sie Ihren Unterlagen |
| URL der Bank | <http://www.bv-activebanking.de/hbciTunnel/hbciTransfer.jsp> |
| TCP-Port des Bank-Servers | 443 |
| Filter für Übertragung | Base64 |
| HBCI-Version | FinTS 3.0 |

### Netbank AG: PIN/TAN { #netbank_agpin_tan }

| Name | Wert |
| --- | --- |
| Bezeichnung | optional |
| Bankleitzahl | 20090500 |
| Benutzerkennung | Loginkennung (wurde vor dem 9.10.17 neu generiert und per Post versendet) |
| Kundenkennung | gleich der Benutzerkennung |
| URL der Bank | <https://banking.aab.de/hbci> (neu seit 09.10.2017 - siehe <https://www.aab.de/aabweb/aab-vor-ort/services/rund-ums-banking>) |
| TCP-Port des Bank-Servers | 443 |
| Filter für Übertragung | Base64 |
| HBCI-Version | FinTS 3.0 |
| Kontonummer | mit führenden Nullen auf 10 Stellen füllen |

- Für das Netbank Tagesgeldkonto ist als Benutzerkennung und Kundenkennung die selbe Nummer zu verwenden. (Die Kontonummer war bei mir bereits 10-stellig. Wenn diese kürzer ist, eventuell auch auf mit führenden Nullen auf 10 Stellen erweitern)
- Nach einem Systemupdate am 18.10.2017 bei der Bank funktioniert die Übertragung des Gegenkontos wieder. Die fehlerhaft übertragenen Umsätze werden erneut übertragen. Die alten ohne Gegenkonto müssen manuell gelöscht werden.

### NIBC Bank: PIN/TAN { #nibc_bankpin_tan }

| Name | Wert |
| --- | --- |
| Bezeichnung | frei wählbar |
| Bankleitzahl | 51210700 |
| Benutzerkennung | NIBCode oder Alias |
| Kundenkennung | wie Benutzerkennung |
| URL der Bank | fints2.atruvia.de/cgi-bin/hbciservlet (wird automatisch eingetragen) |
| TCP-Port des Bank-Servers | 443 |
| Filter für Übertragung | Base64 |
| HBCI-Version | FinTS 3.0 |

### Norisbank { #norisbank }

| Name | Wert |
| --- | --- |
| Bezeichnung | frei wählbar |
| Bankleitzahl | 76026000 (Filialnr. 430) bzw. 10077777 (Filialnr. 431) |
| URL der Bank | fints.norisbank.de |

Alle weiteren Einstellungen siehe weiter oben bei [Deutsche Bank](#deutsche_bank_maxblue).

### PSA Bank Deutschland GmbH: PIN/TAN { #psa_bank_deutschland_gmbhpin_tan }

| Name | Wert |
| --- | --- |
| Bezeichnung | frei wählbar |
| Bankleitzahl | 50030010 |
| Benutzerkennung | Benutzername oder Alias |
| Kundenkennung | wie Benutzerkennung |
| URL der Bank | fints2.atruvia.de/cgi-bin/hbciservlet |
| TCP-Port des Bank-Servers | 443 |
| Filter für Übertragung | Base64 |
| HBCI-Version | FinTS 3.0 |

### Postbank: PIN/TAN { #postbankpin_tan }

| Name | Wert |
| --- | --- |
| Bezeichnung | frei wählbar |
| Bankleitzahl | BLZ Ihrer Bank (normalerweise 10010010) |
| Benutzerkennung | Postbank ID |
| Kundenkennung | Postbank ID |
| URL der Bank | hbci.postbank.de/banking/hbci.do |
| TCP-Port des Bank-Servers | 443 |
| Filter für Übertragung | Base64 |
| HBCI-Version | FinTS 3.0 |

**Wichtige Hinweise**

- Für den Abruf der Umsätze ist es ggf. erforderlich, in der Detailansicht des Kontos im Reiter "Zugangsdaten" als Unterkontonummer den Text "EUR" einzugeben. Wenn ein Konto durch einen neuen Bankzugang automatisch neu angelegt wurde, wird der Wert dort i.d.R. bereits automatisch eingetragen. Wenn das Konto jedoch bereits existierte, fehlt der Wert u.U.
- Die PIN ist identisch mit der Online-Banking-PIN und muss seit der Migrationin 06/2023 mindestens 8-stellig sein. Ggf. muss die PIN also vorher noch auf der Webseite der Bank geändert werden, wenn sie derzeit kürzer ist.
- **BestSign und SealOne**: Die Bezeichnung findet man im Webinterface der Postbank, wenn man oben rechts auf das User-Icon klickt und dann auf Sicherheitsverfahren. Dann erscheint eine Liste der Tanverfahren. Nutzt man BestSign, sollte es in der Liste einen Eintrag dazu geben. Die Bezeichnung steht in der oberen Zeile des Eintrages, darunter die SealOne-ID. Als Bezeichung ist der Wert der oberen Zeile zu nutzen (\*nicht\* die Sealone-ID). In Hibiscus muss man also im Dialog "Auswahl des PIN/TAN-Verfahrens" den Wert "\[920\] BestSign" auswählen. Dann im folgenden Dialog zur Eingabe der TAN-Medienbezeichnung den oben genannten Wert. Also z.Bsp. "BestSignApp". Der BestSign-Gerätename darf kein Leerzeichen enthalten. Ändere die Bezeichnung daher ggf. auf der Webseite der Bank. Der Präfix "SO:" ist mit der Migration der Postbank zur Deutschen Bank zum Jahreswechsel 2022/2023 weggefallen.
- **chipTAN**: "cT:Kartenname". Auf der Postbankseite eingeloggt ist oben rechts ein Personensymbol. Angeklickt findet sich dort der Menüpunkt "Sicherheitsverfahren". Dahinter findet sich eine Liste, wo sich unter dem Label chipTAN die Bezeichnung (=Kartenname) befindet.
- Falls die Fehlermeldung "9210 - Keine gültige Kontoverbindung., 9160 - Nicht belegt" auftritt: Eventuell ist der durch mehrmalige Falsch-Eingabe der PIN gesperrt.
- Bei der Fehlermeldung "9210" und zwei verschiedenen Postbank Konten (mit verschiedenen Namen bzw. unterschiedliche Personen), muss ein zweiter Bankzugang eingerichtet werden. Im Bankzugang ist die Benutzerkennung hinterlegt. Mann kann mit einem Bankzugang nur die Konten abfragen, die man auch im Onlinezugang sehen kann!
- Falls Überweisungen bei der Postbank fehlschlagen, kann das auch an einem nicht definierten oder zu niedrigen Überweisungslimit seitens der Postbank liegen. Siehe auch [http://www.postbank.de/pbde_pk_home/pbde_pk_produkteundpreise/pbde_pk_hilfe/pbde_pk_hilfe_faq_verteiler/pbde_pk_faq_online-banking/pbde_ge_faq_online_banking_43.html](http://www.postbank.de/pbde_pk_home/pbde_pk_produkteundpreise/pbde_pk_hilfe/pbde_pk_hilfe_faq_verteiler/pbde_pk_faq_online-banking/pbde_ge_faq_online_banking_43.html)
- Lies bitte auch die Hinweise zu den [TAN-Verfahren](../../tan-verfahren.md#smstan)

### PSD Bank: PIN/TAN { #psd_bankpin_tan }

| Name | Wert |
| --- | --- |
| Bezeichnung | optional |
| Bankleitzahl | BLZ ihrer Zweigstelle |
| Benutzerkennung | PSD-Key (ohne Nullen am Anfang) |
| Kundenkennung | PSD-Key (ohne Nullen am Anfang) |
| URL der Bank | fints2.atruvia.de/cgi-bin/hbciservlet (**ACHTUNG** - neue URL!) |
| TCP-Port des Bank-Servers | 443 |
| Filter für Übertragung | Base64 |
| HBCI-Version | FinTS 3.0 |

### Renault Bank Direkt: PIN/TAN { #renault_bank_direktpin_tan }

Seit 01.04.2014 ist bei der Renault Bank Direkt auch ein Zugriff per HBCI möglich
(vgl. <http://download.lexware.de/pub/service/quicken/faq/Renault_HBCI.pdf> )

| Name | Wert |
| --- | --- |
| Bezeichnung | frei wählbar |
| Kontonummer | entnehmen Sie Ihren Bankunterlagen |
| Bankleitzahl | 30520037 |
| Benutzerkennung | selber Name/Alias wie beim Einloggen im Webinterface |
| Kundenkennung | wie Benutzerkennung |
| URL der Bank | fints1.atruvia.de/cgi-bin/hbciservlet |
| TCP-Port des Bank-Servers | 443 |
| Filter für Übertragung | Base64 |
| HBCI-Version | FinTS 3.0 |

Wenn als TAN Medium SecureGo plus verwendet wird, kann eine Überweisung auf das Referenzkonto mit der SecureGo plus App freigeben werden. Bei der TAN abfrage in Hibiscus dann 111111 (6x Eins) eingeben.

### Sberbank Direct { #sberbank_direct }

| Name | Wert |
| --- | --- |
| Bezeichnung | frei wählbar |
| Kontonummer | entnehmen Sie Ihren Bankunterlagen |
| Bankleitzahl | 50020000 |
| Benutzerkennung | Benutzername/Kennung (beginnt mit "VRK...") |
| Kundenkennung | wie Benutzerkennung |
| URL der Bank | fints1.atruvia.de/cgi-bin/hbciservlet |
| TCP-Port des Bank-Servers | 443 |
| Filter für Übertragung | Base64 |
| HBCI-Version | FinTS 3.0 |

Hinweise:

- Der Benutzernamen (beginnt mit "VRK...") findet sich in der Willkommensemail oder im Onlinebanking unter "Service & Verwaltung - Benutzername verwalten".

### Sofort-Bank: PIN/TAN { #sofort-bankpin_tan }

Siehe [Deutsche Handelsbank](#deutsche_handelsbank_vormals_sofort-bank)

### Sparda Bank: PIN/TAN { #sparda_bankpin_tan }

**Achtung**
Die folgenden Banken haben zum Rechenzentrum der Fiducia gewechselt und verwenden daher andere Zugangsdaten (siehe folgender Absatz).

- Sparda Südwest
- Sparda Hamburg
- Sparda Hannover
- Sparda Berlin

**Hinweis**: Die PIN muss mindestens 8-stellig sein! Siehe <https://www.sparda-m.de/banking-und-vertraege/digitales-banking/onlinebanking/faq-onlinebanking.html>

| Name | Wert |
| --- | --- |
| Bezeichnung | frei wählbar |
| Bankleitzahl | Blz. Ihrer Bank |
| Benutzerkennung | Kontonummer |
| Kundenkennung | Kontonummer |
| URL der Bank | fints.bankingonline.de/fints/FinTs30PinTanHttpGate |
| TCP-Port des Bank-Servers | 443 |
| Filter für Übertragung | Base64 |
| HBCI-Version | FinTS 3.0 |

### Sparda Fiducia: PIN/TAN { #sparda_fiduciapin_tan }

**Achtung**
Die folgenden Zugangsdaten gelten nur für folgenden Banken:

- Sparda Südwest
- Sparda Hamburg
- Sparda Hannover
- Sparda Berlin
- Sparda Hessen (Seit 24.3.2025)

| Name | Wert |
| --- | --- |
| Bezeichnung | frei wählbar |
| Bankleitzahl | Blz. Ihrer Bank |
| Benutzerkennung | Alias (ist initial aus Kontonummer und Geburtsdatum zusammensetzt, kann aber über die Webseite der Bank geändert werden) Hessen: SBH&lt;Kundennummer>&lt;Gebutsdatum> |
| Kundenkennung | identisch zu Benutzerkennung |
| URL der Bank | fints2.atruvia.de/cgi-bin/hbciservlet |
| TCP-Port des Bank-Servers | 443 |
| Filter für Übertragung | Base64 |
| HBCI-Version | FinTS 3.0 |

Weitere Informationen finden sich auch auf der Hilfeseite der Sparda Südwest unter <https://www.sparda-sw.de/hilfe-und-service/fragen-und-antworten.html>

### Sparkasse: PIN/TAN { #sparkassepin_tan }

[siehe hier](../spk.md)

### Targobank: PIN/TAN { #targobankpin_tan }

| Name | Wert |
| --- | --- |
| Kontonummer | entnehmen Sie Ihren Bankunterlagen |
| Bankleitzahl | 30020900 |
| Kundenkennung und Benutzerkennung | Identisch zu Internet-Login |
| URL der Bank | fints.targobank.de/travicretail_fints30pintanbroker/FinTs30PinTanHttpGate |
| TCP-Port des Bank-Servers | 443 |
| Filter für Übertragung | Base64 |
| HBCI-Version | FinTS 3.0 |

Das mTAN-Verfahren wird zum 01. Dezember 2025 eingestellt. Danach funktionieren nur noch PhotoTAN (mit separaten Gerät)  und die Freigabe per App.

### Targobank VISA-Karte: PIN/TAN { #targobank_visa-kartepin_tan }

**Bankzugang**

| Name | Wert |
| --- | --- |
| Bankleitzahl | 30020900 |
| URL des Bank-Servers | fints.targobank.de/travicretail_fints30pintanbroker/FinTs30PinTanHttpGate |
| TCP-Port des Bank-Servers | 443 |
| Filter für Übertragung | Base64 |
| HBCI-Version | FinTS 3.0 |
| Benutzerkennung | Identisch zu Internet-Login |
| Kundenkennung | Identisch zu Internet-Login |

**Kontoeinstellungen**

| Name | Wert |
| --- | --- |
| Kundenkennung | Identisch zu Internet-Login |
| Kontonummer | 16stellige Kreditkartennummer |
| Bankleitzahl | 30020900 |
| Unterkontonummer | leer lassen |
| IBAN | "DE0000" + 16stellige Kreditkartennummer |
| BIC | CMCIDEDDXXX |
| Zugangsweg | FinTS/HBCI |
| Verfahren | PIN/TAN |

### Triodos Bank: PIN/TAN { #triodos_bankpin_tan }

| Name | Wert |
| --- | --- |
| Bezeichnung | frei wählbar |
| Kontonummer | entnehmen Sie Ihren Bankunterlagen |
| Bankleitzahl | 50031000 |
| Kundenkennung und Benutzerkennung | Triodos Zugang |
| URL der Bank | fints2.atruvia.de/cgi-bin/hbciservlet |
| TCP-Port des Bank-Servers | 443 |
| Filter für Übertragung | Base64 |
| HBCI-Version | FinTS 3.0 |

Hinweise:

- PIN: min. 5 Stellen, max. 20 Stellen
    - nur Groß- und Kleinbuchstaben, sowie Ziffern für die PIN verwenden, ansonsten klappt’s zwar ggf. im Webportal der Triodos Bank, aber nicht mit Hibiscus

### Umweltbank: PIN/TAN { #umweltbankpin_tan }

| Name | Wert |
| --- | --- |
| Bezeichnung | frei wählbar |
| Bankleitzahl | 76035000 |
| Benutzerkennung | Benutzername |
| Kundenkennung | wie Benutzerkennung |
| URL der Bank | fints2.atruvia.de/cgi-bin/hbciservlet |
| TCP-Port des Bank-Servers | 443 |
| Filter für Übertragung | Base64 |
| HBCI-Version | FinTS 3.0 |

TAN nur über die App "SecureGo plus". Es empfiehlt sich, SecureGo als TAN-Verfahren auszuwählen. <br>
Der Prüfsummentest für Kontonummern und Bankleitzahlen muss in den Hibiscus-Einstellugen deaktiviert werden bzw. das Konto dem Adressbuch hinzugefügt werden und der Test für Bankverbindungen des Adressbuchs deaktiviert werden.

### Volksbank: PIN/TAN { #volksbankpin_tan }

[siehe hier](../vrb.md)

### VTB Direktbank: PIN/TAN { #vtb_direktbankpin_tan }

| Name | Wert |
| --- | --- |
| Bezeichnung | frei wählbar |
| Kontonummer | entnehmen Sie Ihren Bankunterlagen |
| Bankleitzahl | 50123400 |
| Benutzerkennung | Kundennummer, entspricht der Kontonummer ohne die letzten beiden Ziffern |
| Kundennummer | Kontonummer |
| URL der Bank | fints1.atruvia.de/cgi-bin/hbciservlet |
| TCP-Port des Bank-Servers | 443 |
| Filter für Übertragung | Base64 |
| HBCI-Version | FinTS 3.0 |

### Wüstenrot Bausparkasse (Tagesgeld) { #wuestenrot_bausparkasse_tagesgeld }

Gestrichen. Der Server fints.wuestenrot.de existiert nicht mehr.

### Wüstenrot Pfandbriefbank (Giro-Konto) { #wuestenrot_pfandbriefbank_giro-konto }

| Name | Wert |
| --- | --- |
| Bezeichnung | frei wählbar |
| Bankleitzahl | 60420020 |
| Benutzerkennung | Wüstenrot-Key |
| Kundenkennung | wie Benutzerkennung |
| URL der Bank | fints1.atruvia.de/cgi-bin/hbciservlet |
| TCP-Port des Bank-Servers | 443 |
| Filter für Übertragung | Base64 |
| HBCI-Version | FinTS 3.0 |

### Ziraat-Bank: PIN/TAN { #ziraat-bankpin_tan }

**Hinweis:** 
Die Bank unterstützt leider kein FinTS mehr und kann daher nicht mehr in Hibiscus genutzt werden. Im [Forum](https://homebanking-hilfe.de/forum/topic.php?p=175594#real175594) findet sich hierzu ein Thread.
