# Jameica/Hibiscus Wiki

Quellen der Dokumentation unter https://wiki.willuhn.de/.
Die Seiten liegen als Markdown in `docs/` und werden bei jedem Push auf `main`
per GitHub Action mit [MkDocs Material](https://squidfunk.github.io/mkdocs-material/)
gebaut und auf GitHub Pages veröffentlicht.

## Mitmachen

Auf jeder Seite gibt es oben rechts einen Stift ("Diese Seite bearbeiten").
Damit lässt sich die Seite direkt im Browser ändern; GitHub erstellt daraus
automatisch einen Pull Request.

## Domain wiki.willuhn.de

- DNS: `wiki.willuhn.de` als CNAME auf `<github-user>.github.io` eintragen.
- GitHub: Settings → Pages → Source „GitHub Actions“, Custom domain
  `wiki.willuhn.de` eintragen und „Enforce HTTPS“ aktivieren, sobald das
  Zertifikat da ist. (Bei Deployment per Action wird keine `CNAME`-Datei benötigt.)

## Lokal ansehen

```powershell
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt
.venv\Scripts\mkdocs serve
```

Danach ist die Doku unter http://127.0.0.1:8000/ erreichbar.

## Aufbau

- `docs/` – Seiten. Ordner entsprechen den früheren DokuWiki-Namespaces,
  `index.md` ist jeweils die Namespace-Seite.
- `docs/media/` – Bilder und Downloads.
- `docs/**/.pages` – Reihenfolge der Navigation ([awesome-pages](https://github.com/lukasgeiter/mkdocs-awesome-pages-plugin)).
  Nicht aufgeführte Seiten erscheinen alphabetisch an der Stelle von `...`.
- Überschriften tragen feste IDs (`{ #anker }`), die denen des alten Wikis
  entsprechen, damit alte Links mit `#anker` weiter funktionieren. Bitte beim
  Umbenennen einer Überschrift die ID stehen lassen.

## Migration aus DokuWiki

`tools/dw2md.py` konvertiert ein DokuWiki-`data`-Verzeichnis in dieses Projekt
und erzeugt die Weiterleitungen für den alten Server:

```powershell
.venv\Scripts\python tools\dw2md.py --data C:\pfad\zum\dokuwiki\data
```

**Achtung:** Das Skript erzeugt `docs/` neu (nur `docs/stylesheets` bleibt).
Nach dem endgültigen Umzug also nicht mehr ausführen.

### Weiterleitungen auf www.willuhn.de

Der Inhalt von `redirects/wiki/` ersetzt das bisherige DokuWiki-Verzeichnis
`/wiki/` auf dem Webserver. Er leitet per HTTP 301 um:

| alte URL | neues Ziel |
| --- | --- |
| `/wiki/doku.php?id=ns:seite#anker` | entsprechende Seite inkl. Anker |
| `/wiki/doku.php/ns:seite`, `/wiki/ns:seite` | entsprechende Seite |
| `/wiki/lib/exe/fetch.php?media=ns:bild.png`, `/wiki/_media/...` | Bild/Datei |
| `/wiki/doku.php?do=search&q=...` | Suche |
| unbekannte oder gelöschte Seiten | nächsthöhere Ebene bzw. Startseite |

Die Ziel-Adresse steht in `tools/redirect.php` (`NEW_BASE`). Die `.htaccess`
benötigt `AllowOverride FileInfo` (für `ErrorDocument`).
