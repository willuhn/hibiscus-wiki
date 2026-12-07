Folgendes ist unter Debian Jessie mit dem SCR335 getestet, sollte aber auch auf neueren Ubuntus und Mints funktionieren und für andere Leser anpassbar sein. Grundlegender Umgang mit der Kommandozeile wird vorausgesetzt:

- sudo apt-get install git build-essential libpcsclite-dev libpcsclite1 pcsc-tools pcscd jameica
- git clone <https://github.com/sixtyfive/pcsc-ctapi-wrapper.git>
- cd pcsc-ctapi-wrapper
- make
- sudo make install

Nun Jameica öffnen (wenn es noch nicht im Menü auffindbar ist: &lt;Alt>-&lt;F2>, "jameica", &lt;Enter>) und das Plugin "Hibiscus" installieren. Danach Jameica neustarten und zu Start>Hibiscus>Bank-Zugänge navigieren. Dort "Neuer Bank-Zugang" anklicken, "Chipkartenleser" auswählen, "Übernehmen". Das folgende Formular muss ausgefüllt werden wie folgt:

- Kartenleser: "CTAPI: PC/SC Kartenleser via pcsc-ctapi-wrapper"
- CTAPI Treiber Datei: "/usr/local/lib/pcsc-ctapi-wrapper.so"
- Identifier des PC/SC-Kartenlesers: &lt;leer lassen>
- Port des Lesers: "COM/USB"
- Index des Lesers: "0"
- HBCI-Version: "HBCI 2.1"
- Index des HBCI-Zugangs: "1"
- Alias-Name: "default"
- Tastatur des PCs zur PIN-Eingabe verwenden: &lt;Häkchen setzen>

Sind alle Einstellungen gemacht, kann "Konfiguration testen" angeklickt werden. Im Idealfall funktioniert alles und es wird automatisch ein Konto zu dem Zugang angelegt. Sollte es Probleme mit dem Wrapper geben, kann gerne auf GitHub ein Ticket angelegt werden.
