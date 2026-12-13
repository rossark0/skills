#!/usr/bin/env python3
"""Checks length limits and repeated words in the app's store metadata.

Usage:
    python3 check_metadata.py <version.json> [other-localization.json ...]

The first file is the one being checked. The others, optional, are the final
metadata of other localizations that count in App Store search in the same
countries; the script points out words repeated between them.

Exits with code 1 if any field is over its limit, and 0 otherwise.
"""

import json
import re
import sys
import unicodedata

LIMITS = {
    "app_store": {
        "name": ("characters", 30),
        "subtitle": ("characters", 30),
        "keywords": ("bytes", 100),
        "promotional_text": ("characters", 170),
        "description": ("characters", 4000),
    },
    "google_play": {
        "title": ("characters", 30),
        "short_description": ("characters", 80),
        "full_description": ("characters", 4000),
    },
}

# Japanese, Chinese and Thai don't separate words with spaces.
NO_SPACES = re.compile(r"[぀-ヿ㐀-䶿一-鿿฀-๿]")
# In these scripts (and in Korean), two-character words are common and valid.
DENSE_SCRIPT = re.compile(r"[぀-ヿ㐀-䶿一-鿿가-힯฀-๿]")


def normalize(text):
    decomposed = unicodedata.normalize("NFKD", text or "")
    return "".join(c for c in decomposed if not unicodedata.combining(c)).casefold()


def words(text):
    return {w for w in re.split(r"[\W_]+", normalize(text)) if w}


def load(path):
    try:
        with open(path, encoding="utf-8") as file:
            return json.load(file)
    except (OSError, json.JSONDecodeError) as error:
        sys.exit(f"Could not read {path}: {error}")


def check_limits(data):
    over = 0
    for store, fields in LIMITS.items():
        block = data.get(store)
        if not block:
            continue
        print(f"\n[{store}]")
        for field, (unit, limit) in fields.items():
            if field not in block:
                continue
            text = block[field] or ""
            n_characters = len(text)
            n_bytes = len(text.encode("utf-8"))
            measure = n_bytes if unit == "bytes" else n_characters
            if measure <= limit:
                state = f"ok, {limit - measure} left"
            else:
                state = f"OVER THE LIMIT by {measure - limit}"
                over += 1
            print(f"  {field}: {n_characters} characters, {n_bytes} bytes "
                  f"(limit of {limit} {unit}) -> {state}")
    return over


def check_keywords(ios):
    field = ios.get("keywords")
    if field is None:
        return 0
    warnings = []
    if re.search(r",\s|\s,", field):
        warnings.append("there is a space next to a comma; that space uses up the limit for nothing")
    terms = [t.strip() for t in field.split(",")]
    if "" in terms:
        warnings.append("there is an extra comma (empty term)")
    terms = [t for t in terms if t]
    short = [t for t in terms if len(t) <= 2 and not DENSE_SCRIPT.search(t)]
    if short:
        warnings.append("Apple asks for keywords longer than two characters: "
                        + ", ".join(short))
    seen, repeated = set(), []
    for term in terms:
        key = normalize(term)
        if key in seen:
            repeated.append(term)
        seen.add(key)
    if repeated:
        warnings.append("terms repeated within the field: " + ", ".join(repeated))
    in_name_or_subtitle = words(ios.get("name")) | words(ios.get("subtitle"))
    already_used = sorted(words(field) & in_name_or_subtitle)
    if already_used:
        warnings.append("words already in the name or subtitle: " + ", ".join(already_used))
    print("\n[App Store keywords]")
    for warning in warnings:
        print(f"  - {warning}")
    if not warnings:
        print("  no warnings")
    return len(warnings)


def indexed_words(ios, include_name=True):
    fields = ["subtitle", "keywords"] + (["name"] if include_name else [])
    total = set()
    for field in fields:
        total |= words(ios.get(field))
    return total


def check_other_localizations(ios, paths):
    if not paths:
        return 0
    # Words in the name (the brand, for example) are left out: repeating the brand is expected.
    mine = indexed_words(ios, include_name=False) - words(ios.get("name"))
    warnings = 0
    print("\n[repeats with other localizations that count in the same countries]")
    for path in paths:
        other = load(path)
        label = other.get("market") or path
        shared = sorted(mine & indexed_words(other.get("app_store") or {}))
        if shared:
            warnings += 1
            print(f"  - also in {label}: " + ", ".join(shared))
        else:
            print(f"  - {label}: no repeats")
    return warnings


def main():
    # On Windows, the console may use an encoding without support for Japanese, Chinese, etc.
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    data = load(sys.argv[1])
    print(f"Checking {sys.argv[1]} (market: {data.get('market', 'not given')})")
    over = check_limits(data)
    ios = data.get("app_store") or {}
    warnings = 0
    if ios:
        warnings += check_keywords(ios)
        warnings += check_other_localizations(ios, sys.argv[2:])
    if NO_SPACES.search(json.dumps(data, ensure_ascii=False)):
        print("\nNote: in languages without spaces between words, such as Japanese, Chinese "
              "and Thai, the repeat check is approximate.")
    print(f"\nResult: {over} field(s) over the limit, {warnings} warning(s).")
    sys.exit(1 if over else 0)


if __name__ == "__main__":
    main()
