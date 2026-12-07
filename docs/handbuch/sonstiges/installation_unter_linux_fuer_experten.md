# Installation unter Linux (für Experten) { #installation_unter_linux_fuer_experten }

## Aktuelles Release { #aktuelles_release }

```
ARCH=`uname -m | grep -o '64'`

cd /tmp
wget http://www.willuhn.de/products/jameica/releases/current/jameica/jameica-linux${ARCH}.zip
wget http://www.willuhn.de/products/hibiscus/releases/current/hibiscus.zip
cd /opt
sudo rm -rf /opt/jameica
sudo unzip /tmp/jameica-linux${ARCH}.zip
cd jameica/plugins
sudo unzip /tmp/hibiscus.zip
rm /tmp/jameica-linux${ARCH}.zip
rm /tmp/hibiscus.zip
```

## Nightly-Build { #nightly-build }

```
ARCH=`uname -m | grep -o '64'`
JAMEICAVERSION=`wget -q -O - http://www.willuhn.de/products/jameica/releases/version-nightly`
HIBISCUSVERSION=`wget -q -O - http://www.willuhn.de/products/hibiscus/releases/version-nightly`
JAMEICAFILENAME=jameica-linux${ARCH}-${JAMEICAVERSION}-nightly.zip
HIBISCUSFILENAME=hibiscus-${HIBISCUSVERSION}-nightly.zip

cd /tmp
wget http://www.willuhn.de/products/jameica/releases/nightly/${JAMEICAFILENAME}
wget http://www.willuhn.de/products/hibiscus/releases/nightly/${HIBISCUSFILENAME}
cd /opt
sudo rm -rf /opt/jameica
sudo unzip /tmp/${JAMEICAFILENAME}
cd jameica/plugins
sudo unzip /tmp/${HIBISCUSFILENAME}
rm /tmp/${JAMEICAFILENAME}
rm /tmp/${HIBISCUSFILENAME}
```

## Menüeintrag anlegen { #menueeintrag_anlegen }

```
echo -e "[Desktop Entry]\n"\
"Name=Hibiscus\n"\
"Comment=Hibiscus die freie Homebanking-Anwendung\n"\
"Exec=/opt/jameica/jameica.sh\n"\
"Terminal=false\n"\
"Encoding=UTF-8\n"\
"Type=Application\n"\
"Icon=/opt/jameica/jameica-icon.png\n"\
"Categories=Office,Finance\n"\
| sudo tee  /usr/share/applications/Hibiscus.desktop
```
