#!/usr/bin/env python3
"""Descarga el catálogo completo y prepara descripciones en español sin bloquear el APK por fallos aislados."""
import argparse
import concurrent.futures
import json
import os
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

API = "https://db.ygoprodeck.com/api/v7/cardinfo.php"
VERSION_API = "https://db.ygoprodeck.com/api/v7/checkDBVer.php"
TRANSLATE_API = "https://translate.googleapis.com/translate_a/single"
USER_AGENT = "DuelistasDeCuba/1.1 (offline card database)"
CACHE = Path(".cache/translations-es.json")

def request_json(url: str, timeout=120, attempts=4):
    last = None
    for attempt in range(attempts):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
            with urllib.request.urlopen(req, timeout=timeout) as response:
                return json.loads(response.read().decode("utf-8"))
        except Exception as exc:
            last = exc
            if attempt < attempts - 1:
                time.sleep(2 ** attempt)
    raise RuntimeError(str(last))

def category(card):
    kind = (card.get("type") or "").lower()
    if "spell" in kind: return "spell"
    if "trap" in kind: return "trap"
    for token, key in (("fusion", "fusion"), ("synchro", "synchro"), ("xyz", "xyz"),
                       ("pendulum", "pendulum"), ("link", "link"), ("ritual", "ritual")):
        if token in kind: return key
    if "normal monster" in kind: return "normal"
    if "effect monster" in kind: return "effect"
    if "monster" in kind: return "monster"
    return "other"

def translate(text):
    if not text or not text.strip(): return text or ""
    query = urllib.parse.urlencode({"client":"gtx","sl":"en","tl":"es","dt":"t","q":text})
    result = request_json(TRANSLATE_API + "?" + query, timeout=12, attempts=2)
    translated = "".join(part[0] for part in result[0] if part and part[0])
    if not translated.strip():
        raise ValueError("respuesta de traducción vacía")
    return translated

def load_cache():
    try:
        value = json.loads(CACHE.read_text(encoding="utf-8"))
        return value if isinstance(value, dict) else {}
    except Exception:
        return {}

def save_cache(cache):
    CACHE.parent.mkdir(parents=True, exist_ok=True)
    temp = CACHE.with_suffix(".tmp")
    temp.write_text(json.dumps(cache, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    os.replace(temp, CACHE)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="assets/data/cards.json")
    parser.add_argument("--workers", type=int, default=6)
    args = parser.parse_args()
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)

    print("Consultando versión de la base…", flush=True)
    try:
        version = request_json(VERSION_API, timeout=30)
    except Exception as exc:
        print(f"Aviso: no se pudo consultar la versión: {exc}", flush=True)
        version = {}

    print("Descargando catálogo completo…", flush=True)
    payload = request_json(API, timeout=180)
    cards = payload.get("data")
    if not isinstance(cards, list) or not cards:
        raise RuntimeError("La API no devolvió un catálogo válido.")

    unique = list(dict.fromkeys(str(c.get("desc") or "") for c in cards if c.get("desc")))
    translated = load_cache()
    pending = [value for value in unique if value not in translated]
    batch = pending[:300]
    print(f"Catálogo: {len(cards):,} cartas. Traducciones guardadas: {len(unique)-len(pending):,}; pendientes: {len(pending):,}. Se procesarán {len(batch):,} en esta compilación.", flush=True)

    failures = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, min(args.workers, 8))) as pool:
        futures = {pool.submit(translate, value): value for value in batch}
        completed = 0
        for future in concurrent.futures.as_completed(futures):
            source = futures[future]
            completed += 1
            try:
                translated[source] = future.result()
            except Exception as exc:
                failures.append((source, str(exc)))
                # No se cancela el lanzamiento; el texto original será respaldo y se reintentará en la próxima compilación.
            if completed % 100 == 0 or completed == len(futures):
                print(f"Traducciones procesadas: {completed:,}/{len(futures):,} · pendientes sin traducir: {len(failures)}", flush=True)
                save_cache(translated)

    save_cache(translated)
    groups = {}
    for card in cards:
        groups.setdefault(category(card), []).append(card)
        original = str(card.get("desc") or "")
        card["desc_es"] = translated.get(original, original)

    info = version[0] if isinstance(version, list) and version and isinstance(version[0], dict) else (version if isinstance(version, dict) else {})
    result = {
        "source": "YGOPRODeck API v7",
        "database_version": info.get("database_version") or info.get("version"),
        "updated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "total": len(cards),
        "description_language": "es",
        "translation_fallback_count": len(failures),
        "categories": {key: len(value) for key, value in sorted(groups.items())},
        "data": cards
    }
    temp = output.with_suffix(output.suffix + ".tmp")
    temp.write_text(json.dumps(result, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    os.replace(temp, output)
    size = output.stat().st_size / (1024 * 1024)
    print(f"Base lista: {len(cards):,} cartas, {len(unique)-len(failures):,} descripciones traducidas o guardadas, {len(failures):,} con texto original de respaldo, {size:.1f} MB.", flush=True)
    return 0

if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(1)
