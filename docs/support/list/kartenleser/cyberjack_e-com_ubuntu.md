# Installationsanleitung für Cyberjack e-com unter neueren Ubuntu Versionen (ohne CTAPI Unterstützung) { #installationsanleitung_fuer_cyberjack_e-com_unter_neueren_ubuntu_versionen_ohne_ctapi_unterstuetzung }

## (getestet mit Ubuntu 11.10 64-Bit) { #getestet_mit_ubuntu_1110_64-bit }

### PC/SC installieren { #pc_sc_installieren }

pcsc Daemon und Tools über die Paketverwaltung installieren:

```
$> sudo apt-get install pcscd pcsc-tools
```

### PC/SC Treiber installieren { #pc_sc_treiber_installieren }

Passende Treiber von der Herstellerseite herunterladen und per

```
$> sudo dpkg -i "datei".deb
```

installieren.

### PC/SC testen { #pc_sc_testen }

```
$> pcsc_scan
```

### PC/SC-CT-API wrapper installieren { #pc_sc-ct-api_wrapper_installieren }

falls nicht vorhanden, benötigte Tools zur Kompilierung installieren:

```
$> sudo apt-get install build-essential
```

zur Kompilierung des wrappers benötigt:

```
$> sudo apt-get install libpcsclite-dev
```

Download des wrapper-Sourcecodes:

```
$> wget http://sourceforge.net/projects/pcsc-ctapi/files/pcsc-ctapi/0.3/pcsc-ctapi-wrapper-0.3.tar.gz
$> tar -xvzf pcsc-ctapi-wrapper-0.3.tar.gz
$> cd pcsc-ctapi-wrapper-0.3/
$> make
$> sudo make install
```

### Kartenleser in Hibiscus konfigurieren { #kartenleser_in_hibiscus_konfigurieren }

zur Sicherheit einmal neustarten und Karte in das Lesegerät einlegen

Eigenschaften des Chipkartenlesers (DDV):

<table markdown>
<tr markdown>
<td markdown="span" style="text-align:left">Port des Lesers</td>
<td markdown="span">COM/USB</td>
</tr>
<tr markdown>
<td markdown="span" style="text-align:left">CTAPI Treiber</td>
<td markdown="span">/usr/local/lib/libpcsc-ctapi-wrapper.so.0.3</td>
</tr>
<tr markdown>
<td markdown="span" style="text-align:left">Index des Lesers</td>
<td markdown="span">0</td>
</tr>
<tr markdown>
<td markdown="span" style="text-align:left">Index des HBCI Zugangs</td>
<td markdown="span">1</td>
</tr>
</table>
