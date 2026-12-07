# Installationsanleitung PC/SC-CTAPI Wrapper für Gentoo Linux { #installationsanleitung_pc_sc-ctapi_wrapper_fuer_gentoo_linux }

## pcsc-lite installieren { #pcsc-lite_installieren }

```
$> echo "sys-apps/pcsc-lite usb" >> /etc/portage/package.use
$> emerge ccid
```

## pcsc-ctapi-wrapper installieren { #pcsc-ctapi-wrapper_installieren }

```
$> wget http://sourceforge.net/projects/pcsc-ctapi/files/pcsc-ctapi/0.3/pcsc-ctapi-wrapper-0.3.tar.gz/download
$> tar -xzvf pcsc-ctapi-wrapper-0.3.tar.gz
$> cd pcsc-ctapi-wrapper-0.3
$> make
$> su
<root-passwd>
# cp libpcsc-ctapi-wrapper.so.0.3 /lib
# ldconfig
```

## pcsc-lite Daemon starten { #pcsc-lite_daemon_starten }

```
# /etc/init.d/pcscd restart
```

Mit dem Befehl "rc-config add pcscd default" (als Root) kann der Daemon so konfiguriert werden, dass er automatisch beim Bootvorgang gestartet wird.

## Hibiscus { #hibiscus }

Konfiguriere den Kartenleser in Hibiscus nun wie folgt:

| Name | Wert |
| --- | --- |
| Port des Lesers | COM2/USB2 (ggf. auch COM1/USB) |
| CTAPI Treiber | /lib/libpcsc-ctapi-wrapper.so (oder "/lib64/libpcsc-ctapi-wrapper.so" bei 64Bit-Systemen) |
| Index des Lesers | 0 |
| Index des HBCI Zugangs | meist 1 |
| HBCI Version | FinTS 3.0 |
| Tastatur des PCs verwenden | ja |
