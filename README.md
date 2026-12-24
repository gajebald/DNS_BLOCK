# DNS_BLOCK

Kleine DNS-Blockliste für Werbung und Tracking in Apps und Spielen. Sie ergänzt die großen Listen um Adressen, die dort noch fehlen. Sie ersetzt sie nicht.

## Einbinden

**AdGuard Home:** Filter → DNS-Blocklisten → Blockliste hinzufügen → Eigene Liste hinzufügen

```
https://raw.githubusercontent.com/gajebald/DNS_BLOCK/main/adguard.txt
```

**Pi-hole:** Lists → Adresse als Blocklist hinzufügen, danach Gravity aktualisieren

```
https://raw.githubusercontent.com/gajebald/DNS_BLOCK/main/adguard.txt
```

`domains.txt` enthält dieselben Adressen als einfache Liste. Programme, die nur exakte Namen sperren, erfassen damit die Subdomains nicht.

## Was aufgenommen wird

- Die Adresse wurde beim Abruf von Werbung beobachtet.
- Zertifikat, Weiterleitung oder Registrierung sprechen für einen Werbeanbieter.
- Gemeinsam genutzte Adressen großer Anbieter (zum Beispiel `akamaized.net`) werden nicht gesperrt.

Manche Domains tarnen sich mit harmlosen Namen wie `quart-chase-2024.com`. Sie stehen gruppiert in der Quelle, wenn sie sich ein Zertifikat teilen.

## Ändern

1. Domain in `quelle/werbung.txt` eintragen, gern mit kurzer Begründung.
2. `python3 build.py` ausführen. Das prüft die Einträge und schreibt `adguard.txt` und `domains.txt` neu.
3. Alles zusammen einchecken.

## Etwas funktioniert nicht mehr?

Bitte ein Issue mit der betroffenen App oder Seite öffnen. In AdGuard Home hilft bis dahin eine Ausnahme: `@@||domain.example^`

Die Liste kommt ohne Gewähr.
