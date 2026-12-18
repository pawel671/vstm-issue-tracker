import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DICT_PATH = ROOT / "data" / "dictionaries.json"
CSV_PATH = ROOT / "data" / "tracker.csv"


def main() -> int:
    if not DICT_PATH.exists() or not CSV_PATH.exists():
        print("ERROR: Brak pliku data/dictionaries.json lub data/tracker.csv")
        return 1

    dicts = json.loads(DICT_PATH.read_text(encoding="utf-8"))
    errors = []
    warnings = []
    seen_ids = set()

    with CSV_PATH.open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))

    dict_checks = [
        ("Typ wpisu", "typ_wpisu"),
        ("Wpływ", "wplyw"),
        ("Warstwa główna", "warstwa"),
        ("Warstwa współodpowiedzialna", "warstwa"),
        ("Priorytet", "priorytet"),
        ("Status", "status"),
        ("Odpowiedź klientowi", "odpowiedz_klientowi"),
        ("Decyzja biznesowa", "decyzja_biznesowa"),
    ]

    for i, r in enumerate(rows, start=2):
        entry_id = (r.get("ID") or "").strip()
        if not re.fullmatch(r"VSTM-\d{3,}", entry_id):
            errors.append(f"Wiersz {i}: niepoprawne ID '{entry_id}' (oczekiwano VSTM-NNN)")
        if entry_id in seen_ids:
            errors.append(f"Wiersz {i}: zduplikowane ID '{entry_id}'")
        seen_ids.add(entry_id)

        for col, dict_key in dict_checks:
            val = (r.get(col) or "").strip()
            if val and val not in dicts.get(dict_key, []):
                errors.append(f"{entry_id}: wartość '{val}' w kolumnie '{col}' spoza słownika '{dict_key}'")

        status = (r.get("Status") or "").strip()
        if status == "Zamknięty":
            if not (r.get("Wersja wdrożenia") or "").strip():
                warnings.append(f"{entry_id}: status 'Zamknięty' bez pola 'Wersja wdrożenia'")
            if not (r.get("Test akceptacyjny / kryterium zamknięcia") or "").strip():
                warnings.append(f"{entry_id}: status 'Zamknięty' bez 'Test akceptacyjny / kryterium zamknięcia'")

        if (r.get("Typ wpisu") or "").strip() == "Zgłoszenie klienta":
            if (r.get("Odpowiedź klientowi") or "").strip() == "Nie":
                warnings.append(f"{entry_id}: zgłoszenie klienta bez odpowiedzi")

    for w in warnings:
        print(f"WARN: {w}")
    for e in errors:
        print(f"ERROR: {e}")

    print(f"Sprawdzono {len(rows)} wpisów: {len(errors)} błędów, {len(warnings)} ostrzeżeń.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
