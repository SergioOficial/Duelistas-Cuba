#!/usr/bin/env python3
"""Descarga una copia local del catálogo de cartas desde YGOPRODeck API v7."""
import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

API = "https://db.ygoprodeck.com/api/v7/cardinfo.php"
VERSION_API = "https://db.ygoprodeck.com/api/v7/checkDBVer.php"
USER_AGENT = "DuelistasDeCuba/0.1 (personal fan project)"


def request_json(url: str):
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=90) as response:
        return json.loads(response.read().decode("utf-8"))


def category(card):
    kind = (card.get("type") or "").lower()
    if "spell" in kind: return "spell"
    if "trap" in kind: return "trap"
    for token, key in (("fusion", "fusion"), ("synchro", "synchro"),
                       ("xyz", "xyz"), ("pendulum", "pendulum"),
                       ("link", "link"), ("ritual", "ritual")):
        if token in kind: return key
    if "normal monster" in kind: return "normal"
    if "effect monster" in kind: return "effect"
    if "monster" in kind: return "monster"
    return "other"


def main():
    parser = argparse.ArgumentParser(description="Descarga y clasifica el catálogo de cartas.")
    parser.add_argument("--output", default="assets/data/cards.json")
    args = parser.parse_args()
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)

    print("Consultando versión de la base…")
    try:
        version = request_json(VERSION_API)
    except Exception as exc:
        print(f"No se pudo consultar la versión: {exc}", file=sys.stderr)
        version = {}

    print("Descargando catálogo completo (una sola petición)…")
    try:
        payload = request_json(API)
    except urllib.error.HTTPError as exc:
        print(f"YGOPRODeck respondió HTTP {exc.code}. Inténtalo más tarde.", file=sys.stderr)
        return 1
    except Exception as exc:
        print(f"Error descargando cartas: {exc}", file=sys.stderr)
        return 1

    cards = payload.get("data")
    if not isinstance(cards, list) or not cards:
        print("La respuesta no contiene una lista de cartas válida.", file=sys.stderr)
        return 1

    groups = {}
    for card in cards:
        groups.setdefault(category(card), []).append(card)

    if isinstance(version, list):
        version_info = version[0] if version and isinstance(version[0], dict) else {}
    elif isinstance(version, dict):
        version_info = version
    else:
        version_info = {}

    result = {
        "source": "YGOPRODeck API v7",
        "database_version": version_info.get("database_version") or version_info.get("version"),
        "updated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "total": len(cards),
        "categories": {key: len(value) for key, value in sorted(groups.items())},
        "data": cards
    }
    temp = output.with_suffix(output.suffix + ".tmp")
    temp.write_text(json.dumps(result, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    os.replace(temp, output)
    print(f"Listo: {len(cards):,} cartas guardadas en {output}")
    for key, value in sorted(groups.items()):
        print(f"  {key}: {len(value):,}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
