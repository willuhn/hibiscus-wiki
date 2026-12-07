# XML-RPC: Sammel-Aufträge { #xml-rpcsammel-auftraege }

- Namen der Services
    - **hibiscus.xmlrpc.sepasammelüberweisung** Für den Zugriff auf SEPA-Sammel-Überweisungen
    - **hibiscus.xmlrpc.sepasammellastschrift** Für den Zugriff auf SEPA-Sammel-Lastschriften

Die Funktionen für Sammel-Überweisungen und -Lastschriften sind identisch, lediglich die Service-Namen unterscheiden sich. 

## Schlüssel-Namen des Auftragskopfes { #schluessel-namen_des_auftragskopfes }

<table markdown>
<tr markdown>
<th markdown="span" style="text-align:left">Bezeichnung</th>
<th markdown="span" style="text-align:left">Beschreibung</th>
</tr>
<tr markdown>
<td markdown="span" style="text-align:left">name</td>
<td markdown="span">Bezeichnung des Sammelauftrages (Freitext)</td>
</tr>
<tr markdown>
<td markdown="span" style="text-align:left">konto</td>
<td markdown="span" style="text-align:left">ID des Kontos</td>
</tr>
<tr markdown>
<td markdown="span" style="text-align:left">termin</td>
<td markdown="span" style="text-align:left">Ausführungstermin im Format dd.mm.yyyy</td>
</tr>
<tr markdown>
<td markdown="span" style="text-align:left">batchbook</td>
<td markdown="span">Legt fest, ob die Buchungen als Einzelaufträge in den Kontoauszügen erscheinen sollen (Werte: null/true/false)</td>
</tr>
<tr markdown>
<td markdown="span" style="text-align:left">buchungen</td>
<td markdown="span" style="text-align:left">Liste der enthaltenden Buchungen (Array)</td>
</tr>
<tr markdown>
<td markdown="span" colspan="2"></td>
</tr>
<tr markdown>
<td markdown="span" colspan="2">**Schlüssel-Namen der enthaltenen Buchungen**</td>
</tr>
<tr markdown>
<td markdown="span" style="text-align:left">betrag</td>
<td markdown="span">Betrag der Buchung im Locale-spezifischen Format des Systems</td>
</tr>
<tr markdown>
<td markdown="span" style="text-align:left">blz</td>
<td markdown="span" style="text-align:left">BIC des Gegenkontos</td>
</tr>
<tr markdown>
<td markdown="span" style="text-align:left">kontonummer</td>
<td markdown="span" style="text-align:left">IBAN des Gegenkontos</td>
</tr>
<tr markdown>
<td markdown="span" style="text-align:left">name</td>
<td markdown="span" style="text-align:left">Inhaber-Name des Gegenkontos</td>
</tr>
<tr markdown>
<td markdown="span">verwendungszweck</td>
<td markdown="span" style="text-align:left">Verwendungszweck (Array)</td>
</tr>
</table>

Für den Auftragskopf bei SEPA-Sammelüberweisungen existieren zusätzlich noch die folgenden Schlüssel-Namen:

| Bezeichnung | Beschreibung |
| --- | --- |
| pmtinfid | Payment-Information ID (erscheint als KREF im Kontoauszug) |

Für die enthaltenen Buchungen bei SEPA-Sammelüberweisungen existieren zusätzlich noch die folgenden Schlüssel-Namen:

| Bezeichnung | Beschreibung |
| --- | --- |
| endtoendid | Ende-zu-Ende Referenz |
| purposecode | SEPA Purpose Code |

Für den Auftragskopf bei SEPA-Sammellastschriften existieren zusätzlich noch die folgenden Schlüssel-Namen:

| Bezeichnung | Beschreibung |
| --- | --- |
| sequencetype | Sequenz-Typ (FRST,RCUR,FNAL,OOFF) |
| sepatype | Lastschrift-Art (CORE,COR1,B2B) |
| targetdate | Fälligkeitsdatum im Format dd.mm.yyyy (Vorlaufzeit beachten!) |
| pmtinfid | Payment-Information ID (erscheint als KREF im Kontoauszug) |

Für die enthaltenen Buchungen bei SEPA-Sammellastschriften existieren zusätzlich noch die folgenden Schlüssel-Namen:

| Bezeichnung | Beschreibung |
| --- | --- |
| endtoendid | Ende-zu-Ende Referenz |
| purposecode | SEPA Purpose Code |
| mandateid | Mandats-Referenz |
| creditorid | Gläubiger-Identifikation |
| sigdate | Unterschriftsdatum des Mandats im Format dd.mm.yyyy |

Generell gilt bei SEPA-Aufträgen: Nur eine Zeile Verwendungszweck mit maximal 140 Zeichen.
Beachte bitte ausserdem, dass ggf. eine extra Vereinbarung mit der Bank nötig ist, um den Parameter "batchbook" mit den Wert "false" (für Einzelbuchung in den Kontoauszügen) verwenden zu dürfen. Normalerweise sollte hier kein Wert eingetragen werden. Das Batchbook-Flag wird dann nicht an die Bank übertragen. Diese entscheidet dann nach ihren Standardvorgaben, wie die Buchungen im Kontoauszug erscheinen.

## Verfügbare Funktionen { #verfuegbare_funktionen }

### Liste der Schlüsselnamen ermitteln { #liste_der_schluesselnamen_ermitteln }

```java
public Map<String,String> createParams() throws RemoteException;
```

- Name der Funktion: **createParams**
- Liste der Parameter &lt;keine>
- Rückgabe-Wert: **struct** Ein leeres Struct, welches lediglich die o.g. Schlüssel, jedoch noch keine Werte enthält. Das Struct kann als Vorlage für neue Aufträge verwendet werden

### Auftrag anlegen { #auftrag_anlegen }

```java
public String create(Map<String,String> auftrag) throws RemoteException;
```

- Name der Funktion: **create**
- Liste der Parameter
    1. **struct** Struct mit den Eigenschaften des Auftrages. Als Schlüssel sind die o.g. Schlüssel-Namen zu verwenden.
- Rückgabe-Wert
    - bei [xmlrpc.supports.null](index.md#null-support_aktivieren_deaktivieren)=true: **OK** = return NULL, **FEHLER** = return Fehlertext
    - bei [xmlrpc.supports.null](index.md#null-support_aktivieren_deaktivieren)=false: **OK** = return ID, **FEHLER** = throws Exception

#### Code-Beispiele { #code-beispiele }

##### Java { #java }

```java
import java.util.Map;
import java.util.HashMap;
import java.util.List;
import java.util.ArrayList;

Map params = new HashMap();
params.put("name","Test");
params.put("termin","15.01.2011");
params.put("konto","1");
        
List buchungen = new ArrayList();

for (....) {
  Map buchung = new HashMap();
  buchung.put("betrag","1,50");
  buchung.put("name","Max Mustermann");
  buchung.put("blz","12345678");
  buchung.put("kontonummer","DE1234567890");

  buchung.put("verwendungszweck","Test");
  buchungen.add(buchung);
}
params.put("buchungen",buchungen);
        
Object result = client.execute("hibiscus.xmlrpc.sepasammelueberweisung.create",new Object[]{params});
// Object result = client.execute("hibiscus.xmlrpc.sepasammellastschrift.create",new Object[]{params});
System.out.println(result);
```

##### PHP { #php }

```php
$buchungen = array();

for (...)
{
  $buchung = new xmlrpcval(array(
               "betrag"           => new xmlrpcval("1,50","string"),
               "name"             => new xmlrpcval("Max Mustermann","string"),
               "blz"              => new xmlrpcval("12345678","string"),
               "kontonummer"      => new xmlrpcval("DE1234567890","string"),
               "verwendungszweck" => new xmlrpcval("Test","string")
             ),"struct");
  array_push($buchungen,$buchung);
}

$params = new xmlrpcval(
  array(
    "name"      => new xmlrpcval("Test","string"),
    "termin"    => new xmlrpcval("15.01.2011","string"),
    "konto"     => new xmlrpcval("1","string"),
    "buchungen" => new xmlrpcval($buchungen,"array"),
  ),"struct");
    
$msg = new xmlrpcmsg("hibiscus.xmlrpc.sepasammelueberweisung.create",array($params));
$response = $client->send($msg);
print($response->faultString());
print($response->value()->scalarval());
```

### Auftrag löschen { #auftrag_loeschen }

```java
public String delete(String id) throws RemoteException;
```

- Name der Funktion: **delete**
- Liste der Parameter
    1. **String** ID des zu löschenden Auftrages
- Rückgabe-Wert
    - bei [xmlrpc.supports.null](index.md#null-support_aktivieren_deaktivieren)=true: **OK** = return NULL, **FEHLER** = return Fehlertext
    - bei [xmlrpc.supports.null](index.md#null-support_aktivieren_deaktivieren)=false: **OK** = return ID, **FEHLER** = throws Exception

#### Code-Beispiele { #code-beispiele1 }

##### Java { #java1 }

```java
Object result = client.execute("hibiscus.xmlrpc.sepasammelueberweisung.delete",new Object[]{"13"});
// Object result = client.execute("hibiscus.xmlrpc.sepasammellastschrift.delete",new Object[]{"13"});
System.out.println(result);
```

##### PHP { #php1 }

```php
$msg = new xmlrpcmsg("hibiscus.xmlrpc.sepasammelueberweisung.delete",array(new xmlrpcval("13","string")));
// $msg = new xmlrpcmsg("hibiscus.xmlrpc.sepasammellastschrift.delete",array(new xmlrpcval("13","string")));
$response = $client->send($msg);
print($response->value()->scalarval());
```
