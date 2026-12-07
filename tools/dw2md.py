#!/usr/bin/env python3
"""
Konvertiert die DokuWiki-Daten des Jameica/Hibiscus-Wikis in ein MkDocs-Projekt.

Aufruf:
    python tools/dw2md.py --data <pfad/zu/dokuwiki/data> [--out .]

Erzeugt:
    docs/                 Markdown-Seiten + Navigation (.pages)
    docs/media/           alle Mediendateien aus data/media
    redirects/wiki/       PHP-Weiterleitungen für den alten Server (/wiki/)
    migration-report.txt  Hinweise auf Stellen, die von Hand geprüft werden sollten

Das Skript ist idempotent: docs/ (außer docs/assets) und redirects/ werden bei
jedem Lauf neu erzeugt. Es kann also bis zur Abschaltung des alten Wikis
beliebig oft erneut laufen.
"""
import argparse
import json
import os
import re
import shutil
import sys
import unicodedata
from pathlib import Path, PurePosixPath

# DokuWiki-Standardseiten bzw. Spielwiese: werden nicht übernommen
SKIP_PAGES = {"wiki:dokuwiki", "wiki:syntax", "wiki:welcome", "playground:playground"}
# Werden übernommen, erscheinen aber nicht in der Navigation
HIDDEN_NAMESPACES = {"talk", "wiki"}

IMAGE_EXT = {"png", "jpg", "jpeg", "gif", "svg", "webp"}

INTERWIKI = {}  # wird aus conf/interwiki.conf geladen

GERMAN = {"ä": "ae", "ö": "oe", "ü": "ue", "ß": "ss", "æ": "ae", "ø": "oe", "å": "aa"}


# --------------------------------------------------------------------------
# DokuWiki-IDs
# --------------------------------------------------------------------------
def deaccent(s: str) -> str:
    s = "".join(GERMAN.get(c, c) for c in s)
    s = unicodedata.normalize("NFKD", s)
    return "".join(c for c in s if not unicodedata.combining(c))


def clean_id(raw: str) -> str:
    """Nachbildung von DokuWikis cleanID() (deaccent=1, useslash=0, sepchar=_)."""
    s = raw.strip().lower()
    s = s.replace(";", ":").replace("/", "_")
    s = deaccent(s)
    s = re.sub(r"[^a-z0-9:._\-]", "_", s)
    s = re.sub(r"_+", "_", s)
    s = re.sub(r":+", ":", s)
    s = s.strip(":._-")
    s = re.sub(r":[:._\-]+", ":", s)
    s = re.sub(r"[:._\-]+:", ":", s)
    return s


def section_id(title: str, seen: dict) -> str:
    """Nachbildung von DokuWikis sectionID() - damit alte #anker weiter passen."""
    t = clean_id(title).replace(":", "").replace(".", "")
    new = t.lstrip("0123456789_-")
    t = new if new else "section" + re.sub(r"[^0-9]+", "", t)
    if t in seen:
        seen[t] += 1
        t = f"{t}{seen[t]}"
    else:
        seen[t] = 0
    return t


# --------------------------------------------------------------------------
# Markdown-Hilfen
# --------------------------------------------------------------------------
def esc(t: str) -> str:
    """Escaped normalen Text für Python-Markdown."""
    t = t.replace("\\", "\\\\")
    t = re.sub(r"([`*\[\]])", r"\\\1", t)
    t = re.sub(r"(?<![A-Za-z0-9])_|_(?![A-Za-z0-9])", r"\\_", t)
    t = re.sub(r"&(?=#?[A-Za-z0-9]+;)", "&amp;", t)
    t = re.sub(r"<(?=[A-Za-z/!?])", "&lt;", t)
    return t


def url_quote(u: str) -> str:
    return u.replace(" ", "%20").replace("(", "%28").replace(")", "%29")


def code_span(s: str) -> str:
    s = s.strip()
    if not s:
        return ""
    ticks = "``" if "`" in s else "`"
    pad = " " if s.startswith("`") or s.endswith("`") else ""
    return f"{ticks}{pad}{s}{pad}{ticks}"


ENTITIES = [("<->", "↔"), ("<=>", "⇔"), ("->", "→"), ("<-", "←"), ("=>", "⇒")]

INLINE = re.compile(
    r"""
     (?P<nowiki>%%(?P<nw>.*?)%%)
    |(?P<nowiki2><nowiki>(?P<nw2>.*?)</nowiki>)
    |(?P<code><(?:code|file)(?:[\s:][^>]*)?>(?P<co>.*?)</(?:code|file)>)
    |(?P<mono>''(?P<mo>.+?)'')
    |(?P<link>\[\[(?P<li>.+?)\]\](?!\]))
    |(?P<media>\{\{(?P<me>.+?)\}\})
    |(?P<fn>\(\((?P<fno>.+?)\)\))
    |(?P<bold>\*\*(?P<bo>.+?)\*\*)
    |(?P<ital>(?<![:/])//(?P<it>.+?)(?<![:/])//)
    |(?P<under>__(?P<un>.+?)__)
    |(?P<tag><(?P<tg>del|sub|sup)>(?P<tgc>.*?)</(?P=tg)>)
    |(?P<br>\\\\(?=\s|$))
    |(?P<url>\b(?:https?|ftp)://[^\s<>"\[\]{}|]+|\bwww\.[a-z0-9-]+\.[^\s<>"\[\]{}|]+)
    |(?P<email><(?P<em>[\w.+-]+@[\w-]+(?:\.[\w-]+)+)>)
    |(?P<ent><->|<=>|->|<-|=>)
    |(?P<macro>~~[A-Z]+(?::[^~]*)?~~)
    """,
    re.X | re.S | re.I,
)


# --------------------------------------------------------------------------
# Konverter
# --------------------------------------------------------------------------
class Wiki:
    def __init__(self, data: Path):
        self.data = data
        self.pages = {}       # id -> Pfad der .txt
        self.media = {}       # id -> Pfad der Datei
        self.titles = {}      # id -> erste Überschrift
        self.warnings = []
        self.missing_pages = {}
        self.missing_media = {}

        for p in sorted((data / "pages").rglob("*.txt")):
            pid = p.relative_to(data / "pages").with_suffix("").as_posix().replace("/", ":")
            if pid in SKIP_PAGES:
                continue
            self.pages[pid] = p
        for p in sorted((data / "media").rglob("*")):
            if p.is_file():
                mid = p.relative_to(data / "media").as_posix().replace("/", ":")
                self.media[mid] = p

        self.namespaces = set()
        for pid in self.pages:
            parts = pid.split(":")
            for i in range(1, len(parts)):
                self.namespaces.add(":".join(parts[:i]))

        # Seitentitel: erste Überschrift, die nicht dem Titel einer übergeordneten
        # Seite entspricht. Viele Handbuch-Seiten beginnen z.B. alle mit
        # "Hibiscus Benutzer-Handbuch" und dann dem Kapitelnamen.
        headings = {}
        for pid, p in self.pages.items():
            headings[pid] = [m.group(1) for m in re.finditer(
                r"^\s*={2,}\s*(.+?)\s*={2,}\s*$", p.read_text("utf-8"), re.M)]
        for pid in sorted(self.pages, key=lambda x: x.count(":")):
            parts = pid.split(":")
            ancestors = {self.titles.get(":".join(parts[:i])) for i in range(1, len(parts))}
            if pid != "start":
                ancestors.add(self.titles.get("start"))
            cands = [h for h in headings[pid] if h not in ancestors]
            if cands:
                self.titles[pid] = cands[0]
            elif headings[pid]:
                self.titles[pid] = headings[pid][0]
        if "start" in self.pages:
            self.titles["start"] = "Startseite"

    # ---- Pfade ----------------------------------------------------------
    def md_path(self, pid: str) -> str:
        if pid == "start":
            return "index.md"
        if pid in self.namespaces:
            return pid.replace(":", "/") + "/index.md"
        return pid.replace(":", "/") + ".md"

    def url_path(self, pid: str) -> str:
        """URL relativ zur Site-Wurzel (use_directory_urls)."""
        p = self.md_path(pid)
        if p == "index.md":
            return ""
        if p.endswith("/index.md"):
            return p[: -len("index.md")]
        return p[:-3] + "/"

    def media_path(self, mid: str) -> str:
        return "media/" + mid.replace(":", "/")

    # ---- Auflösung ------------------------------------------------------
    @staticmethod
    def _absolute(link: str, cur: str) -> str:
        ns = cur.rsplit(":", 1)[0] if ":" in cur else ""
        if link.startswith("."):
            out = ns.split(":") if ns else []
            for seg in link.split(":"):
                if seg == "..":
                    out = out[:-1]
                elif seg in (".", ""):
                    continue
                else:
                    out.append(seg.lstrip("."))
            return ":".join(out) + (":" if link.endswith(":") else "")
        if link.startswith(":"):
            return link[1:]
        if ":" not in link:
            return f"{ns}:{link}" if ns else link
        return link

    def resolve_page(self, link: str, cur: str):
        link = link.strip()
        if link == "":
            return cur
        absid = self._absolute(link, cur)
        pid = clean_id(absid)
        if pid in self.pages:
            return pid
        if absid.endswith(":") or pid in self.namespaces or pid == "":
            last = pid.split(":")[-1]
            for cand in (f"{pid}:start" if pid else "start", pid, f"{pid}:{last}"):
                if cand in self.pages:
                    return cand
        # Komfort: relativer Link ohne Treffer im aktuellen Namespace -> Wurzel versuchen
        if ":" not in link.strip(":") and not link.startswith((".", ":")):
            if clean_id(link) in self.pages:
                return clean_id(link)
        return None

    def resolve_media(self, link: str, cur: str):
        mid = clean_id(self._absolute(link.strip(), cur))
        return mid if mid in self.media else None


class Page:
    def __init__(self, wiki: Wiki, pid: str):
        self.w = wiki
        self.pid = pid
        self.mdfile = wiki.md_path(pid)
        self.footnotes = []
        self.seen_ids = {}

    def warn(self, msg):
        self.w.warnings.append(f"{self.pid}: {msg}")

    def rel(self, target: str) -> str:
        """Relativer Pfad von dieser Seite zu target (beides relativ zu docs/)."""
        base = PurePosixPath(self.mdfile).parent
        return os.path.relpath(target, base if str(base) != "." else ".").replace("\\", "/")

    # ---- Inline ---------------------------------------------------------
    def inline(self, text: str) -> str:
        out, pos = [], 0
        for m in INLINE.finditer(text):
            out.append(self.plain(text[pos:m.start()]))
            out.append(self.token(m))
            pos = m.end()
        out.append(self.plain(text[pos:]))
        return "".join(out)

    def plain(self, t: str) -> str:
        if "<code" in t or "<file" in t:
            self.warn("nicht geschlossener <code>/<file>-Tag im Fließtext")
        return esc(t)

    def token(self, m) -> str:
        k = m.lastgroup
        g = m.group
        if g("nowiki") is not None:
            return esc(g("nw"))
        if g("nowiki2") is not None:
            return esc(g("nw2"))
        if g("code") is not None:
            return code_span(g("co"))
        if g("mono") is not None:
            inner = g("mo")
            if "[[" in inner or "**" in inner:
                return f"<code>{self.inline(inner)}</code>"
            inner = re.sub(r"%%(.*?)%%", r"\1", inner)
            inner = re.sub(r"</?nowiki>", "", inner)
            return code_span(inner)
        if g("link") is not None:
            return self.link(g("li"))
        if g("media") is not None:
            return self.media(g("me"))
        if g("fn") is not None:
            self.footnotes.append(self.inline(g("fno")))
            return f"[^{len(self.footnotes)}]"
        if g("bold") is not None:
            return f"**{self.inline(g('bo'))}**"
        if g("ital") is not None:
            return f"*{self.inline(g('it'))}*"
        if g("under") is not None:
            return f"<u>{self.inline(g('un'))}</u>"
        if g("tag") is not None:
            return f"<{g('tg')}>{self.inline(g('tgc'))}</{g('tg')}>"
        if g("br") is not None:
            return "<br>"
        if g("url") is not None:
            return self.bare_url(g("url"))
        if g("email") is not None:
            return f"<{g('em')}>"
        if g("ent") is not None:
            return dict(ENTITIES)[g("ent")]
        if g("macro") is not None:
            return ""
        raise AssertionError(k)

    def bare_url(self, u: str) -> str:
        trail = ""
        while u and u[-1] in ".,;:!?'\"" or (u.endswith(")") and u.count("(") < u.count(")")):
            trail = u[-1] + trail
            u = u[:-1]
        full = u if "://" in u else "http://" + u
        internal = self.internalize(full)
        if internal:
            return f"[{internal[1]}]({internal[0]}){esc(trail)}"
        return f"<{full}>{esc(trail)}"

    def internalize(self, url: str):
        """Absolute Links auf das alte Wiki werden zu internen Links."""
        m = re.match(r"^https?://(?:www\.)?willuhn\.de/wiki/?(?:doku\.php)?(?:\?id=([^#&]*)[^#]*)?(#.*)?$", url, re.I)
        if not m:
            return None
        pid = self.w.resolve_page(":" + (m.group(1) or "start"), self.pid)
        if not pid:
            return None
        label = esc(self.w.titles.get(pid, pid.split(":")[-1]))
        return url_quote(self.rel(self.w.md_path(pid))) + (m.group(2) or ""), label

    def link(self, inner: str) -> str:
        target, _, text = inner.partition("|")
        target = target.strip()
        label = self.inline(text.strip()) if text.strip() else None

        if re.match(r"^[a-z][a-z0-9+.\-]*://", target, re.I) or target.lower().startswith("www."):
            url = target if "://" in target else "http://" + target
            internal = self.internalize(url)
            if internal:
                return f"[{label or internal[1]}]({internal[0]})"
            return f"[{label or esc(target)}]({url_quote(url)})"
        if target.lower().startswith("mailto:"):
            target = target[7:]
        if re.fullmatch(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+", target):
            return f"[{label or esc(target)}](mailto:{target})"
        if target.startswith("\\\\"):
            self.warn(f"Windows-Freigabe-Link nicht übernommen: {target}")
            return label or esc(target)
        m = re.match(r"^([a-zA-Z0-9.\-_]+)>(.*)$", target)
        if m:
            key, ref = m.group(1).lower(), m.group(2)
            tpl = INTERWIKI.get(key)
            if not tpl:
                self.warn(f"unbekannter Interwiki-Link: {target}")
                return label or esc(ref)
            if "{NAME}" in tpl or "{URL}" in tpl:
                url = tpl.replace("{NAME}", ref).replace("{URL}", ref)
            else:
                url = tpl + ref
            return f"[{label or esc(ref)}]({url_quote(url)})"

        page, _, anchor = target.partition("#")
        pid = self.w.resolve_page(page, self.pid)
        if pid is None:
            self.w.missing_pages.setdefault(clean_id(self.w._absolute(page, self.pid)), set()).add(self.pid)
            return label or esc(page)
        anchor = f"#{clean_id(anchor).replace(':', '').replace('.', '')}" if anchor else ""
        if not label:
            label = esc(self.w.titles.get(pid, pid.split(":")[-1]))
        if pid == self.pid and anchor:
            return f"[{label}]({anchor})"
        return f"[{label}]({url_quote(self.rel(self.w.md_path(pid)))}{anchor})"

    def media(self, inner: str) -> str:
        raw, _, title = inner.partition("|")
        title = title.strip()
        lpad, rpad = raw.startswith(" "), raw.endswith(" ")
        src, _, params = raw.strip().partition("?")

        if src.lower().startswith("rss>"):
            feed = src[4:].split()[0]
            return f"[RSS-Feed: {esc(feed)}]({url_quote(feed)})"

        width = height = None
        linkonly = False
        nolink = "nolink" in params.split("&")
        for p in params.split("&"):
            mm = re.fullmatch(r"(\d+)(?:x(\d+))?", p.strip())
            if mm:
                width, height = mm.group(1), mm.group(2)
            elif p.strip() == "linkonly":
                linkonly = True

        if re.match(r"^[a-z]+://", src, re.I):
            url = src
            name = src.rsplit("/", 1)[-1]
        else:
            mid = self.w.resolve_media(src, self.pid)
            if mid is None:
                self.w.missing_media.setdefault(clean_id(self.w._absolute(src, self.pid)), set()).add(self.pid)
                return esc(title or src)
            url = self.rel(self.w.media_path(mid))
            name = mid.split(":")[-1]
        ext = name.rsplit(".", 1)[-1].lower() if "." in name else ""

        if ext not in IMAGE_EXT or linkonly:
            return f"[{self.inline(title) if title else esc(name)}]({url_quote(url)})"

        attrs = []
        if width:
            attrs.append(f'width="{width}"')
        if height:
            attrs.append(f'height="{height}"')
        if lpad and not rpad:
            attrs.append("align=right")
        elif rpad and not lpad:
            attrs.append("align=left")
        attr = "{ " + " ".join(attrs) + " }" if attrs else ""
        img = f"![{esc(title)}]({url_quote(url)}){attr}"
        # Vorschaubilder verlinken - wie in DokuWiki - auf das Original
        if (width or height) and not nolink:
            return f"[{img}]({url_quote(url)})"
        return img

    # ---- Blöcke ---------------------------------------------------------
    def convert(self, text: str) -> str:
        lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
        blocks = []
        para = []
        first_h1 = None

        def flush():
            if para:
                md = self.inline("\n".join(para))
                fixed = []
                for ln in md.split("\n"):
                    ln = ln.lstrip()
                    if re.match(r"^(#|>|[+\-] |\d+[.)] |=+\s*$)", ln):
                        ln = re.sub(r"^(\d+)([.)])", r"\1\\\2", ln) if ln[0].isdigit() else "\\" + ln
                    fixed.append(ln)
                blocks.append("\n".join(fixed))
                para.clear()

        i = 0
        n = len(lines)
        while i < n:
            line = lines[i]

            # <code>/<file>-Block
            m = re.match(r"^\s*<(code|file)((?:[\s:][^>]*)?)>(.*)$", line)
            if m and f"</{m.group(1)}>" not in m.group(3):
                flush()
                tag, attrs, rest = m.groups()
                body = [rest] if rest.strip() else []
                i += 1
                while i < n and f"</{tag}>" not in lines[i]:
                    body.append(lines[i])
                    i += 1
                if i < n:
                    before = lines[i].split(f"</{tag}>")[0]
                    if before.strip():
                        body.append(before)
                else:
                    self.warn(f"<{tag}> ohne schließendes Tag")
                i += 1
                blocks.append(self.fence(body, attrs))
                continue

            # Überschrift
            m = re.match(r"^\s*(={2,})\s*(.+?)\s*(={2,})\s*$", line)
            if m:
                flush()
                level = max(1, min(6, 7 - len(m.group(1))))
                title = m.group(2)
                hid = section_id(title, self.seen_ids)
                if level == 1 and first_h1 is None:
                    first_h1 = title
                blocks.append(f"{'#' * level} {esc(title)} {{ #{hid} }}")
                i += 1
                continue

            # Trennlinie
            if re.match(r"^\s*-{4,}\s*$", line):
                flush()
                blocks.append("---")
                i += 1
                continue

            # Tabelle
            if line.startswith(("|", "^")):
                flush()
                rows = []
                while i < n and lines[i].startswith(("|", "^")):
                    rows.append(lines[i])
                    i += 1
                blocks.append(self.table(rows))
                continue

            # Liste
            if re.match(r"^( {2,}|\t+)[*\-]", line):
                flush()
                items = []
                while i < n and re.match(r"^( {2,}|\t+)[*\-]", lines[i]):
                    mm = re.match(r"^((?: |\t)+)([*\-])\s?(.*)$", lines[i])
                    width = len(mm.group(1).replace("\t", "  "))
                    items.append((max(1, width // 2), mm.group(2), mm.group(3)))
                    i += 1
                blocks.append(self.listing(items))
                continue

            # Zitat
            if line.startswith(">"):
                flush()
                q = []
                while i < n and lines[i].startswith(">"):
                    mm = re.match(r"^(>+)\s?(.*)$", lines[i])
                    q.append("> " * len(mm.group(1)) + self.inline(mm.group(2)))
                    i += 1
                blocks.append("\n".join(q))
                continue

            # Vorformatierter Text (2 Leerzeichen oder Tab)
            if re.match(r"^( {2,}|\t)\S", line):
                flush()
                body = []
                while i < n:
                    if re.match(r"^( {2,}|\t)", lines[i]) and not re.match(r"^( {2,}|\t+)[*\-]", lines[i]):
                        body.append(re.sub(r"^(  |\t)", "", lines[i]))
                        i += 1
                        continue
                    # Leerzeilen innerhalb des Blocks mitnehmen, wenn er danach weitergeht
                    j = i
                    while j < n and lines[j].strip() == "":
                        j += 1
                    if j > i and j < n and re.match(r"^( {2,}|\t)\S", lines[j]) and not re.match(r"^( {2,}|\t+)[*\-]", lines[j]):
                        body.extend([""] * (j - i))
                        i = j
                        continue
                    break
                blocks.append(self.fence(body, ""))
                continue

            if line.strip() == "":
                flush()
            else:
                para.append(line)
            i += 1
        flush()

        md = "\n\n".join(b for b in blocks if b.strip()) + "\n"
        if self.footnotes:
            md += "\n" + "\n".join(f"[^{k}]: {t}" for k, t in enumerate(self.footnotes, 1)) + "\n"
        title = self.w.titles.get(self.pid)
        if title and title != first_h1:
            md = f"---\ntitle: {json.dumps(title, ensure_ascii=False)}\n---\n\n" + md
        return md

    @staticmethod
    def fence(body, attrs: str) -> str:
        lang = ""
        a = attrs.strip().lstrip(":").strip()
        mm = re.search(r'class="([^"]+)"', a)
        if mm:
            lang = mm.group(1).split()[0]
        elif a:
            lang = a.split()[0]
        if lang == "-":
            lang = ""
        while body and not body[0].strip():
            body = body[1:]
        while body and not body[-1].strip():
            body = body[:-1]
        content = "\n".join(body)
        fence = "```"
        while fence in content:
            fence += "`"
        return f"{fence}{lang}\n{content}\n{fence}"

    def listing(self, items) -> str:
        out = []
        prev = 0
        for level, typ, txt in items:
            level = min(level, prev + 1)
            prev = level
            marker = "-" if typ == "*" else "1."
            out.append("    " * (level - 1) + f"{marker} {self.inline(txt.strip())}")
        return "\n".join(out)

    def table(self, rows) -> str:
        grid = []  # Liste von Zeilen; Zelle = dict(header, text, colspan, rowspan, align, col)
        for row in rows:
            cells = []
            tokens = re.finditer(r"\[\[.*?\]\]|\{\{.*?\}\}|%%.*?%%|<nowiki>.*?</nowiki>|''.*?''|[|^]", row)
            seps = [t for t in tokens if t.group() in ("|", "^")]
            for a, b in zip(seps, seps[1:]):
                raw = row[a.end():b.start()]
                header = a.group() == "^"
                if raw == "" and cells:
                    cells[-1]["colspan"] += 1
                    continue
                l = len(raw) - len(raw.lstrip(" "))
                r = len(raw) - len(raw.rstrip(" "))
                align = "center" if l >= 2 and r >= 2 else "right" if l >= 2 else "left" if r >= 2 else None
                cells.append(dict(header=header, text=raw.strip(), colspan=1, rowspan=1, align=align, span=False))
            col = 0
            for c in cells:
                c["col"] = col
                col += c["colspan"]
            grid.append(cells)

        # Rowspans (:::)
        for ri, cells in enumerate(grid):
            for c in cells:
                if c["text"] == ":::":
                    c["span"] = True
                    for up in range(ri - 1, -1, -1):
                        above = next((x for x in grid[up] if x["col"] == c["col"]), None)
                        if above and not above["span"]:
                            above["rowspan"] += 1
                            break

        # Einzellige Tabellen dienen im Wiki als Hinweiskasten -> Admonition
        if len(grid) == 1 and len(grid[0]) == 1:
            text = self.inline(grid[0][0]["text"])
            text = re.sub(r"(\s*<br>\s*){2,}", "\n\n", text)
            text = re.sub(r"^\s*<br>\s*|\s*<br>\s*$", "", text)
            kind = "warning" if re.search(r"wichtig|achtung|warnung|vorsicht", text[:60], re.I) else "note"
            body = "\n".join(("    " + ln) if ln.strip() else "" for ln in text.split("\n"))
            return f'!!! {kind} ""\n\n{body}'

        simple = (
            grid
            and all(c["header"] for c in grid[0])
            and all(not c["header"] for row in grid[1:] for c in row)
            and all(c["colspan"] == 1 and c["rowspan"] == 1 and not c["span"] for row in grid for c in row)
            and len({len(r) for r in grid}) == 1
        )
        if simple:
            def cell(c):
                return self.inline(c["text"]).replace("|", "\\|") or " "
            lines = ["| " + " | ".join(cell(c) for c in grid[0]) + " |",
                     "| " + " | ".join("---" for _ in grid[0]) + " |"]
            for row in grid[1:]:
                lines.append("| " + " | ".join(cell(c) for c in row) + " |")
            return "\n".join(lines)

        out = ["<table markdown>"]
        for row in grid:
            out.append("<tr markdown>")
            for c in row:
                if c["span"]:
                    continue
                tag = "th" if c["header"] else "td"
                attrs = ' markdown="span"'
                if c["colspan"] > 1:
                    attrs += f' colspan="{c["colspan"]}"'
                if c["rowspan"] > 1:
                    attrs += f' rowspan="{c["rowspan"]}"'
                if c["align"]:
                    attrs += f' style="text-align:{c["align"]}"'
                out.append(f"<{tag}{attrs}>{self.inline(c['text'])}</{tag}>")
            out.append("</tr>")
        out.append("</table>")
        return "\n".join(out)


# --------------------------------------------------------------------------
# Navigation (.pages für mkdocs-awesome-pages-plugin)
# --------------------------------------------------------------------------
def version_key(name):
    m = re.match(r"hibiscus_(\d+)\.(\d+)", name)
    return (int(m.group(1)), int(m.group(2))) if m else (0, 0)


def write_nav(wiki: Wiki, docs: Path):
    # Reihenfolge innerhalb eines Namespace = Reihenfolge der Links auf der Namespace-Seite
    for ns in sorted(wiki.namespaces):
        folder = docs / ns.replace(":", "/")
        if not folder.is_dir():
            continue
        lines = []
        if ns in wiki.titles:
            lines.append(f"title: {json.dumps(wiki.titles[ns], ensure_ascii=False)}")
        if ns.split(":")[0] in HIDDEN_NAMESPACES:
            lines.append("hide: true")
        order = []
        if ns in wiki.pages:
            order.append("index.md")
            text = wiki.pages[ns].read_text("utf-8")
            for m in re.finditer(r"\[\[([^\]|#]+)", text):
                pid = wiki.resolve_page(m.group(1), ns)
                if pid and pid.startswith(ns + ":"):
                    child = pid[len(ns) + 1:].split(":")[0]
                    entry = child if (folder / child).is_dir() else child + ".md"
                    if entry not in order and (folder / entry).exists():
                        order.append(entry)
        lines.append("nav:")
        lines += [f"  - {e}" for e in order] + ["  - ..."]
        (folder / ".pages").write_text("\n".join(lines) + "\n", "utf-8")

    # Wurzel: kuratierte Gliederung
    root_pages = [p for p in wiki.pages if ":" not in p and p != "start" and p not in wiki.namespaces]
    releases = sorted([p for p in root_pages if p.startswith("hibiscus_")], key=version_key, reverse=True)
    migr = [p for p in ["vop", "psd2", "dkb-migration", "atruvia-migration", "raiffeisenbank-oldenburg",
                        "haspa-migration", "spk-fints3"] if p in wiki.pages]
    nav = ["nav:", "  - index.md", "  - handbuch", "  - support"]
    nav.append("  - Versionen:")
    nav += [f"    - {p}.md" for p in releases]
    nav.append("  - Hinweise und Umstellungen:")
    nav += [f"    - {p}.md" for p in migr]
    nav += ["  - develop", "  - ..."]
    (docs / ".pages").write_text("\n".join(nav) + "\n", "utf-8")


# --------------------------------------------------------------------------
# Redirects (PHP für den alten Server)
# --------------------------------------------------------------------------
def php_str(s: str) -> str:
    return "'" + s.replace("\\", "\\\\").replace("'", "\\'") + "'"


def write_redirects(wiki: Wiki, out: Path, attic_ids):
    pages = {pid: wiki.url_path(pid) for pid in wiki.pages}
    for ns in wiki.namespaces:
        if ns not in pages:
            pid = wiki.resolve_page(ns + ":", "start")
            if pid:
                pages[ns] = wiki.url_path(pid)
    # Übersprungene Seiten und Diskussionsseiten
    for pid in SKIP_PAGES:
        pages.setdefault(pid, "")
    # Früher gelöschte Seiten: auf den nächsten existierenden Namespace bzw. Start
    for pid in attic_ids:
        if pid in pages:
            continue
        parts = pid.split(":")
        while parts:
            parts = parts[:-1]
            if ":".join(parts) in pages:
                pages[pid] = pages[":".join(parts)]
                break
        else:
            pages[pid] = ""
    media = {mid: wiki.media_path(mid) for mid in wiki.media}

    target = out / "redirects" / "wiki"
    if target.exists():
        shutil.rmtree(target)
    (target / "lib" / "exe").mkdir(parents=True)

    with open(target / "_map.php", "w", encoding="utf-8") as f:
        f.write("<?php\n// Automatisch erzeugt von tools/dw2md.py - nicht von Hand bearbeiten.\nreturn [\n  'pages' => [\n")
        for k in sorted(pages):
            f.write(f"    {php_str(k)} => {php_str(pages[k])},\n")
        f.write("  ],\n  'media' => [\n")
        for k in sorted(media):
            f.write(f"    {php_str(k)} => {php_str(media[k])},\n")
        f.write("  ],\n];\n")

    shutil.copy(Path(__file__).parent / "redirect.php", target / "_redirect.php")
    stub = "<?php require __DIR__ . '{}/_redirect.php';\n"
    for name, up in [("doku.php", ""), ("index.php", ""), ("feed.php", ""),
                     ("lib/exe/fetch.php", "/../.."), ("lib/exe/detail.php", "/../..")]:
        (target / name).write_text(stub.format(up), "utf-8")
    (target / ".htaccess").write_text(
        "# Alles, was es unter /wiki/ nicht (mehr) gibt, landet ebenfalls im Redirect-Skript\n"
        "DirectoryIndex doku.php\n"
        "ErrorDocument 404 /wiki/_redirect.php\n"
        "Options -Indexes\n", "utf-8")
    return len(pages), len(media)


# --------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data", required=True, help="DokuWiki data-Verzeichnis")
    ap.add_argument("--conf", help="DokuWiki conf-Verzeichnis (Standard: <data>/../conf)")
    ap.add_argument("--out", default=".", help="Wurzel des MkDocs-Projekts")
    args = ap.parse_args()

    data = Path(args.data).resolve()
    conf = Path(args.conf).resolve() if args.conf else data.parent / "conf"
    out = Path(args.out).resolve()
    docs = out / "docs"

    iw = conf / "interwiki.conf"
    if iw.exists():
        for ln in iw.read_text("utf-8").splitlines():
            ln = ln.split("#", 1)[0].strip()
            if ln:
                k, _, v = ln.partition(" ")
                INTERWIKI[k.lower()] = v.strip().replace("&amp;", "&")
    INTERWIKI.setdefault("doku", "https://www.dokuwiki.org/")

    wiki = Wiki(data)

    # docs/ neu aufbauen (assets und eigene Dateien wie stylesheets bleiben erhalten)
    keep = {"assets", "stylesheets", "overrides"}
    if docs.exists():
        for child in docs.iterdir():
            if child.name in keep:
                continue
            shutil.rmtree(child) if child.is_dir() else child.unlink()
    docs.mkdir(parents=True, exist_ok=True)

    for pid, src in wiki.pages.items():
        page = Page(wiki, pid)
        md = page.convert(src.read_text("utf-8"))
        dst = docs / page.mdfile
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text(md, "utf-8", newline="\n")

    for mid, src in wiki.media.items():
        dst = docs / wiki.media_path(mid)
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)

    write_nav(wiki, docs)

    attic_ids = set()
    attic = data / "attic"
    if attic.exists():
        for p in attic.rglob("*.txt.gz"):
            rel = p.relative_to(attic).as_posix()
            attic_ids.add(re.sub(r"\.\d+\.txt\.gz$", "", rel).replace("/", ":"))
    np, nm = write_redirects(wiki, out, attic_ids)

    with open(out / "migration-report.txt", "w", encoding="utf-8") as f:
        f.write(f"Seiten: {len(wiki.pages)}, Medien: {len(wiki.media)}, Redirect-Einträge: {np} Seiten / {nm} Medien\n")
        f.write(f"Nicht übernommen: {', '.join(sorted(SKIP_PAGES))}\n\n")
        f.write("Links auf nicht existierende Seiten (im alten Wiki ebenfalls rot):\n")
        for k in sorted(wiki.missing_pages):
            f.write(f"  {k}  <- {', '.join(sorted(wiki.missing_pages[k]))}\n")
        f.write("\nFehlende Mediendateien:\n")
        for k in sorted(wiki.missing_media):
            f.write(f"  {k}  <- {', '.join(sorted(wiki.missing_media[k]))}\n")
        f.write("\nSonstige Hinweise:\n")
        for w in sorted(set(wiki.warnings)):
            f.write(f"  {w}\n")

    print(f"{len(wiki.pages)} Seiten, {len(wiki.media)} Medien konvertiert. "
          f"{len(wiki.missing_pages)} tote Seiten-Links, {len(wiki.missing_media)} fehlende Medien. "
          f"Details: migration-report.txt")


if __name__ == "__main__":
    sys.exit(main())
