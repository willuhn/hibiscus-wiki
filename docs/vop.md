# FAQ zu VoP (Verification of Payee) { #faq_zu_vop_verification_of_payee }

!!! note ""

    **Update 29.10.2025** Hibiscus unterstützt dies ab Version 2.12.0. Hierfür ist auch ein Update von Jameica auf Version 2.12.0 erforderlich.

### Was ist VoP? { #was_ist_vop }

VoP ist eine neue EU-Verordnung, die vorschreibt, dass bei allen Überweisungen (egal ob per Bankwebseite oder Bankingprogramm) ab ca. 05.10.2025 eine Überprüfung des Empfängernamens stattfinden muss. Beim Einreichen des Auftrages an die Bank muss diese prüfen, ob er im Auftrag angegebene Empfängername mit dem Kontoinhaber der Empfänger-IBAN übereinstimmt. Stimmen diese nicht überein, muss das dem Überweisenden angezeigt werden. Dann kann er entscheiden, ob er den Vorgang abbricht oder die Überweisung dennoch ausführen möchte.

### Unterstützt Hibiscus VoP? { #unterstuetzt_hibiscus_vop }

Hibiscus unterstützt VoP ab Version 2.12.0.

### Was ist alles betroffen? { #was_ist_alles_betroffen }

VoP betrifft das Senden von Geld. Also Einzel- und Sammelüberweisungen, Echtzeitüberweisungen, Umbuchungen, Termin-Überweisungen, Anlegen und Ändern von Daueraufträgen.
Das Einreichen von Lastschriften ist nicht betroffen. Das Abrufen der Umsätze und Kontoauszüge ebenfalls nicht.

### Was ist mit Geschäftskunden? { #was_ist_mit_geschaeftskunden }

Geschäftskonten sind ebenfalls betroffen. Es gibt zwar ein sog. Opt-Out. Damit kann die Empfängerprüfung aber nicht umgangen werden - sie läuft nur etwas anders ab.

### Wie kann ich meine Überweisungen mit älteren Hibiscus-Versionen ausführen, die kein VoP unterstützen? { #wie_kann_ich_meine_ueberweisungen_mit_aelteren_hibiscus-versionen_ausfuehren_die_kein_vop_unterstuetzen }

Wenn du eine Hibiscus-Version verwendest, die älter als 2.12.0 ist:

Exportiere die Überweisungen aus Hibiscus im SEPA-XML-Format. Das ist das EU-weit einheitliche Dateiformat.

- Klicke hierzu in der Liste der Überweisungen mit der rechten Maustaste auf den Auftrag und wähle "Exportieren...".
- Wähle anschließend das Format "SEPA-XML" und gib den Speicher-Ort der Datei an
- Wähle bei der zu verwendenden SEPA XML-Version "pain.001.001.03.xsd" (die neueren Versionen "pain.001.001.09.xml" und "pain.001.001.11.xml" werden von vielen Banken noch nicht unterstützt und die Versionen "pain.001.002.\*" bzw. "pain.001.003.\* sind sind älter (trotz der höheren Versionsnummer).
- Melde dich dann auf der Webseite deiner Bank an, lade dort die SEPA-Datei hoch und führe die Überweisung von dort aus.

### Die VoP-Prüfung funktioniert auch in Hibiscus 2.12.0 nicht { #die_vop-pruefung_funktioniert_auch_in_hibiscus_2120_nicht }

Wenn es weiterhin zur Fehlermeldung "Namensabgleich notwendig" kommt, dann hast du den Bank-Zugang vermutlich noch nicht neu synchronisiert. Die Synchronisierung ist i.d.R. einmalig notwendig, damit Hibiscus die für diese Bank nötigen Parameter zur Durchführung des Namensabgleichs abruft.

Klicke links im Menü auf "Bank-Zugänge" und öffne die gewünschte PIN/TAN-Konfiguration durch Doppelklick auf den entsprechenden Eintrag in der Baumansicht unterhalb des Absatzes "PIN/TAN". Klicke anschließend auf den Button "Synchronisieren" (nicht "Konfiguration testen"). 

### Der Empfängername der Überweisung weicht ab, mir wird aber nicht der korrigierte Name angeboten { #der_empfaengername_der_ueberweisung_weicht_ab_mir_wird_aber_nicht_der_korrigierte_name_angeboten }

Bei der Überprüfung des Empfängernamens teilt die Bank den tatsächlichen Namen des Empfängerkontos nur dann mit, wenn zumindest eine gewisse Ähnlichkeit zum angegebenen Namen existiert (CLOSE_MATCH). Wenn der Name völlig anders ist (NO_MATCH), darf die Bank den tatsächlichen Namen aus Datenschutzgründen nicht mitteilen, weil man sonst allein anhand der IBAN die Kontoinhaber von fremdem Konten ermitteln könnte.

### An wen kann ich mich bei Fragen wenden? { #an_wen_kann_ich_mich_bei_fragen_wenden }

Ich entwickle Hibiscus allein und privat in meiner Freizeit (tagsüber arbeite ich in einem gewöhnlichen Vollzeit-Job wie ihr auch). Ich gehe davon aus, dass mit Einführung von VoP eine hohe Belastung auf mich zukommt (Anbieter anderer Banking-Anwendungen haben aufgrund dieser EU-Verordnung bereits das "Handtuch geworfen" und stellen ihre Software ein). **Bitte schreibe mir daher keine Anfragen per E-Mail**. Ich werde insbesondere in den Wochen vor und nach der Einführung nicht mehr dazu kommen, all die Mails zu beantworten.

Wende dich stattdessen bitte an das Forum unter [https://homebanking-hilfe.de/forum/index.php?f=33](https://homebanking-hilfe.de/forum/index.php?f=33)

### Wie kann ich helfen? { #wie_kann_ich_helfen }

Vielen Dank für deine Hilfsbereitschaft. Die größte Hilfe wäre Unterstützung bei der Implementierung. FinTS und VoP sind komplexe Themen. Es wäre toll, wenn sich neben mir noch weitere Unterstützer finden, die an dem Thema mitarbeiten könnten.

Unter [https://github.com/hbci4j/hbci4java/](https://github.com/hbci4j/hbci4java/) findet ihr den Quellcode von HBCI4Java. Das ist die eigentliche FinTS-Protokoll-Implementierung, in der die meiste Arbeit zu tun ist. Unter [https://www.fints.org/de/spezifikation](https://www.fints.org/de/spezifikation) findet ihr die FinTS-Spezifikation. Unter [https://github.com/willuhn/hibiscus](https://github.com/willuhn/hibiscus) findet ihr den Quellcode von Hibiscus.
