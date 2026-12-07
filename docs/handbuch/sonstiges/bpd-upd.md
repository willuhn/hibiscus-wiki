---
title: "Allgemeines"
---

# Hibiscus Benutzer-Handbuch { #hibiscus_benutzer-handbuch }

## Allgemeines { #allgemeines }

Die Bank-Parameter-Daten (BPD) sowie die User-Parameter-Daten (UPD) sind von der Bank angebotene Konfigurationensdaten. Die BPD gelten für alle Kunden der Bank. Die UPD gelten speziell für die Konten des Bankzugangs eines Sicherheitsmedium eines Benutzers. 

Die Bank kann hierin mitteilen, welche FinTS-Geschäftsvorfälle unterstützt werden und welche Einschränkungen bestehen (z.B. Dauerauftragsintervalle). Die verfügbaren Konten sind in den UPD aufgelistet. Daher braucht der Benutzer die Konten nicht manuell anzulegen - dies geschieht automatisch nach der Übertragung UPD bei der Anlage des Bankzugangs.

Hibiscus aktualisiert die BPD/UPD intern regelmäßig alle 7 Tage oder dann, wenn die Bank bei einer FinTS-Übertragung über neue BPD/UPD informiert.

In seltenen Fällen (z.B. Hibiscus-Versionssprung, bankseitige Änderungen, Störungsfall) kann es dennoch notwendig sein, diese Daten manuell zu aktualisieren. Gehe hierzu wie folgt vor.

## BPD/UPD aktualisieren { #bpd_upd_aktualisieren }

Öffne den Bank-Zugang durch Klick auf "Bank-Zugänge" links in der Navigation und anschließend Doppelklick auf den entsprechenden Bank-Zugang. Klicke nun auf die Schaltfläche "Synchronisieren". Hierbei werden diese Daten erneut abgerufen. Insofern das erfolgreich verlief, können neu erkannte Konten automatisch angelegt werden. Klicke hier auf "Ja".

Unter Umständen werden anschließend ein oder mehrere Konten doppelt angezeigt. Wenn das der Fall ist, dann vergleiche deren Eigenschaften und übertrage die Abweichungen von dem neu angelegten Konto auf das bereits existierende. Klicke hierzu doppelt auf die jeweiligen Konten, um deren Detailansicht zu öffnen und prüfe dort insbesondere das Feld "**Kundenkennung**" im  Reiter "Zugangsdaten". Insofern das neu angelegte Konto eine abweichende Kundenkennung besitzt, dann übertrage diese in das existierende Konto. Das neu angelegte doppelte Konto kann anschließend gelöscht werden.
