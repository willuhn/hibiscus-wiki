# XML-RPC: Konten { #xml-rpckonten }

- Name des Service: **hibiscus.xmlrpc.konto**

## Schlüssel-Namen { #schluessel-namen }

| Bezeichnung | Beschreibung |
| --- | --- |
| kontonummer | Kontonummer |
| unterkonto | Unterkontonummer (i.d.R. leer) |
| blz | Bankleitzahl |
| name | Name des Kontoinhabers |
| bezeichnung | Bezeichnung des Kontos |
| kundennummer | Kundennummer |
| kommentar | Kommentar (Freitext) |
| bic | BIC-Nummer (EU-BLZ) |
| iban | IBAN-Nummer (EU-Kontonummer) |
| waehrung | Währungsbezeichnung (EUR) |
| saldo | aktueller Saldo des Kontos im Locale-spezifischen Format des Systems |
| saldo_available | verfügbarer Saldo (incl. Dispo) im Locale-spezifischen Format des Systems oder "", falls die Bank das nicht unterstützt |
| saldo_datum | Datum des Saldos im Format dd.mm.yyyy |

## Verfügbare Funktionen { #verfuegbare_funktionen }

### Liste der Konten ermitteln { #liste_der_konten_ermitteln }

```java
public List<Map<String,String>> find() throws RemoteException;
```

- Name der Funktion: **find**
- Liste der Parameter &lt;keine>
- Rückgabe-Wert: **array&lt;struct>** (Liste mit "struct"-Elementen)<br> Liste der Konten. Jedes Element der Liste enthält ein Konto in Form eines Struct mit den o.g. Schlüsseln

#### Code-Beispiele { #code-beispiele }

##### Java { #java }

```java
import java.util.Map;

Object[] list = (Object[]) client.execute("hibiscus.xmlrpc.konto.find",(Object[]) null);
for (Object o:list)
{
  Map konto = (Map) o;
  System.out.println("ID  : " + konto.get("id"));
  System.out.println("Name: " + konto.get("name"));
  System.out.println("Nr. : " + konto.get("kontonummer"));
  System.out.println("BLZ : " + konto.get("blz"));
}
```

##### PHP { #php }

```php
$msg = new xmlrpcmsg("hibiscus.xmlrpc.konto.find");
$response = $client->send($msg);
$value = $response->value();

for ($i=0;$i<$value->arraySize();$i++)
{
  $konto = $value->arrayMem($i);
  print("ID  : ".$konto->structMem("id")->scalarVal()."\n");
  print("Name: ".$konto->structMem("name")->scalarVal()."\n");
  print("Nr. : ".$konto->structMem("kontonummer")->scalarVal()."\n");
  print("BLZ : ".$konto->structMem("blz")->scalarVal()."\n");
}
```

### Liste der Konten ermitteln (veraltet) { #liste_der_konten_ermitteln_veraltet }

!!! note ""

    **deprecated** Diese Funktion existiert aus Gründen der Abwärtskompatibilität weiterhin. <br> Verwende künftig jedoch bitte die Funktion **[find](#liste_der_konten_ermitteln)** - die neue Funktion liefert zudem detailliertere Rückgabe-Werte.

```java
public String[] list() throws RemoteException; //deprecated
```

- Name der Funktion: **list**
- Liste der Parameter &lt;keine>
- Rückgabe-Werte: **array&lt;string>** (Liste mit "String"-Elementen) <br> Liste der Konten. Die Werte in jeder Zeile sind durch Doppelpunkte getrennt.<br> <br> Aufbau der Zeilen `<ID>:<kontonummer>:<blz>:<bezeichnung>:<kundennummer>:<name>:<saldo>:<saldo_datum>`

#### Code-Beispiele { #code-beispiele1 }

##### Java { #java1 }

```java
Object[] list = (Object[]) client.execute("hibiscus.xmlrpc.konto.list",(Object[]) null);
for (Object o:list)
{
  System.out.println(o);
}
```

##### PHP { #php1 }

```php
$msg = new xmlrpcmsg("hibiscus.xmlrpc.konto.list");
$response = $client->send($msg);
$value = $response->value();

for ($i=0;$i<$value->arraySize();$i++)
{
  print($value->arrayMem($i)->scalarVal()."\n");
}
```

### Bankverbindung prüfen { #bankverbindung_pruefen }

```java
public boolean checkAccountCRC(String blz, String kontonummer) throws RemoteException;
```

- Name der Funktion: **checkAccountCRC**
- Beschreibung: Prüfung einer Kontonummer-/BLZ-Kombination auf Plausibilität; Prüfsummen-Check der Kontonummer
- Liste der Parameter
    1. **String** Bankleitzahl
    1. **String** Kontonummer
- Rückgabe-Wert: **boolean** *TRUE*, wenn die Konto-/BLZ-Kombination korrekt ist, sonst *FALSE*

#### Code-Beispiele { #code-beispiele2 }

##### Java { #java2 }

```java
Object result = client.execute("hibiscus.xmlrpc.konto.checkAccountCRC",new String[]{"12345678","1234567890"});
System.out.println(result);
```

##### PHP { #php2 }

```php
$msg = new xmlrpcmsg("hibiscus.xmlrpc.konto.checkAccountCRC",array(new xmlrpcval("12345678","string"),new xmlrpcval("1234567890","string")));
$response = $client->send($msg);
$value = $response->value();
print($value->scalarVal()."\n");
```

### Name des Kreditinstitutes zur BLZ ermitteln { #name_des_kreditinstitutes_zur_blz_ermitteln }

```java
  public String getBankname(String blz) throws RemoteException;
```

- Name der Funktion: **getBankname**
- Verwendung: Ermitteln des Namens des Kreditinstituts zu einer BLZ
- Liste der Parameter
    1. **String** BLZ
- Rückgabe-Wert: **String** Name des Kreditinstituts oder ein Leer-String, wenn zu dieser BLZ kein Kreditinstitut gefunden wurde

#### Code-Beispiele { #code-beispiele3 }

##### Java { #java3 }

```java
Object result = client.execute("hibiscus.xmlrpc.konto.getBankname",new String[]{"10000000"});
System.out.println(result);
```

##### PHP { #php3 }

```php
$msg = new xmlrpcmsg("hibiscus.xmlrpc.konto.getBankname",array(new xmlrpcval("10000000","string")));
$response = $client->send($msg);
$value = $response->value();
print($value->scalarVal()."\n");
```
