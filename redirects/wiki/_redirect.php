<?php
/**
 * Leitet alle URLs des alten DokuWiki (https://www.willuhn.de/wiki/...) per 301
 * auf die neue Dokumentation um. Anker (#abschnitt) bleiben erhalten, weil der
 * Browser sie bei Weiterleitungen automatisch mitnimmt und die Anker-IDs der
 * neuen Seiten denen von DokuWiki entsprechen.
 *
 * Unterstützte alte URL-Formen:
 *   /wiki/                                   -> Startseite
 *   /wiki/doku.php?id=ns:seite               -> Seite
 *   /wiki/doku.php/ns:seite                  -> Seite
 *   /wiki/ns:seite, /wiki/ns/seite           -> Seite
 *   /wiki/doku.php?do=search&q=...           -> Suche
 *   /wiki/lib/exe/fetch.php?media=ns:datei   -> Mediendatei
 *   /wiki/lib/exe/detail.php?media=ns:datei  -> Mediendatei
 *   /wiki/_media/ns:datei, /wiki/_detail/... -> Mediendatei
 *
 * Kopiert von tools/redirect.php - Änderungen bitte dort vornehmen.
 */

// Ziel-URL der neuen Doku (mit abschließendem Slash)
const NEW_BASE = 'https://wiki.willuhn.de/';
// Pfad, unter dem das alte Wiki lag
const OLD_BASE = '/wiki/';

$map = require __DIR__ . '/_map.php';

function clean_id($id)
{
  $id = mb_strtolower(trim(rawurldecode($id)), 'UTF-8');
  $id = strtr($id, ['ä' => 'ae', 'ö' => 'oe', 'ü' => 'ue', 'ß' => 'ss', ';' => ':', '/' => ':']);
  $id = preg_replace('/[^a-z0-9:._\-]+/', '_', $id);
  $id = preg_replace('/_+/', '_', $id);
  $id = preg_replace('/:+/', ':', $id);
  $id = trim($id, ':._-');
  $id = preg_replace('/:[:._\-]+/', ':', $id);
  $id = preg_replace('/[:._\-]+:/', ':', $id);
  return $id;
}

function go($path)
{
  header('Location: ' . NEW_BASE . $path, true, 301);
  header('Cache-Control: max-age=86400');
  exit;
}

function page($map, $id)
{
  $id = clean_id($id);
  if ($id === '' || $id === 'start')
    return '';
  // exakter Treffer, sonst den nächsthöheren Namespace nehmen
  while ($id !== '') {
    if (isset($map['pages'][$id]))
      return $map['pages'][$id];
    if (isset($map['pages']["talk:$id"]))
      return $map['pages']["talk:$id"];
    $pos = strrpos($id, ':');
    $id = $pos === false ? '' : substr($id, 0, $pos);
  }
  return '';
}

$uri   = $_SERVER['REQUEST_URI'] ?? OLD_BASE;
$path  = parse_url($uri, PHP_URL_PATH) ?: OLD_BASE;
$query = [];
parse_str((string) parse_url($uri, PHP_URL_QUERY), $query);

$rest = strpos($path, OLD_BASE) === 0 ? substr($path, strlen(OLD_BASE)) : ltrim($path, '/');

// Mediendateien
$media = null;
if (preg_match('#^lib/exe/(fetch|detail)\.php#', $rest) && isset($query['media']))
  $media = $query['media'];
elseif (preg_match('#^_(media|detail)/(.+)$#', $rest, $m))
  $media = $m[2];
if ($media !== null) {
  $mid = clean_id($media);
  if (isset($map['media'][$mid]))
    go($map['media'][$mid]);
  go('');
}

// Suche
if (($query['do'] ?? '') === 'search' && !empty($query['q']))
  go('?q=' . rawurlencode($query['q']));

// Seiten
if (isset($query['id']))
  go(page($map, $query['id']));
if (preg_match('#^doku\.php/(.+)$#', $rest, $m))
  go(page($map, $m[1]));
if (!preg_match('#^(doku|index|feed)\.php$#', $rest) && $rest !== '')
  go(page($map, $rest));
go('');
