#!/usr/bin/env python3
"""Baut aus quelle/*.txt die fertigen Listen. Mit --check wird nur geprueft, ob sie aktuell sind."""
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DOMAIN = re.compile(r"(?=.{4,253}$)([a-z0-9]([a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z][a-z0-9-]{0,61}[a-z0-9]")
# Schutz vor Tippfehlern: so eine Sperre wuerde bei allen Nutzern viel kaputt machen.
NIE_SPERREN = {
    "akamai.net", "akamaized.net", "amazon.com", "amazonaws.com", "apple.com", "azureedge.net", "cloudflare.com",
    "cloudflare.net", "cloudfront.net", "facebook.com", "fastly.net", "github.com", "githubusercontent.com",
    "google.com", "googleapis.com", "gstatic.com", "icloud.com", "microsoft.com", "unity3d.com", "youtube.com",
}


def lies_domains():
    gefunden, fehler = {}, []
    for datei in sorted((ROOT / "quelle").glob("*.txt")):
        for nr, zeile in enumerate(datei.read_text(encoding="utf-8").splitlines(), 1):
            domain = zeile.split("#", 1)[0].strip().lower()
            if not domain:
                continue
            ort = f"{datei.name}:{nr}"
            if not DOMAIN.fullmatch(domain):
                fehler.append(f"{ort}: keine gueltige Domain: {domain}")
            elif domain in NIE_SPERREN:
                fehler.append(f"{ort}: {domain} wird nie gesperrt")
            elif domain in gefunden:
                fehler.append(f"{ort}: {domain} steht schon in {gefunden[domain]}")
            else:
                gefunden[domain] = ort
    for domain in gefunden:
        teile = domain.split(".")
        for i in range(1, len(teile) - 1):
            if ".".join(teile[i:]) in gefunden:
                fehler.append(f"{gefunden[domain]}: {domain} ist durch {'.'.join(teile[i:])} schon abgedeckt")
    if fehler:
        sys.exit("\n".join(fehler))
    return sorted(gefunden)


def regeln(text):
    return [z for z in text.splitlines() if z and z[0] not in "!#"]


def main():
    domains = lies_domains()
    adguard = [f"||{d}^" for d in domains]
    ziele = {
        ROOT / "adguard.txt": (adguard, "!"),
        ROOT / "domains.txt": (domains, "#"),
    }
    for pfad, (zeilen, k) in ziele.items():
        alt = pfad.read_text(encoding="utf-8") if pfad.exists() else ""
        if regeln(alt) == zeilen:
            continue
        if "--check" in sys.argv:
            sys.exit(f"{pfad.name} ist veraltet, bitte python3 build.py ausfuehren")
        kopf = [
            f"{k} Title: DNS_BLOCK",
            f"{k} Description: Werbe- und Tracking-Domains aus Apps und Spielen",
            f"{k} Homepage: https://github.com/gajebald/DNS_BLOCK",
            f"{k} Expires: 1 day",
            f"{k} Version: {date.today().isoformat()}",
            f"{k} Eintraege: {len(zeilen)}",
            "",
        ]
        pfad.write_text("\n".join(kopf + zeilen) + "\n", encoding="utf-8")
        print(f"{pfad.name} geschrieben")
    print(f"{len(domains)} Domains, alles in Ordnung")


if __name__ == "__main__":
    main()
