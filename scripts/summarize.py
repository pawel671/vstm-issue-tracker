import csv
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSV_PATH = ROOT / "data" / "tracker.csv"
OUT_MD = ROOT / "SUMMARY.md"


def main() -> None:
    with CSV_PATH.open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))

    total = len(rows)
    by_priority = Counter((r.get("Priorytet") or "Brak").strip() or "Brak" for r in rows)
    by_status = Counter((r.get("Status") or "Brak").strip() or "Brak" for r in rows)
    by_layer = Counter((r.get("Warstwa główna") or "Brak").strip() or "Brak" for r in rows)

    p0 = by_priority.get("P0 – krytyczny", 0)
    p1 = by_priority.get("P1 – wysoki", 0)
    closed = by_status.get("Zamknięty", 0)
    opened = sum(1 for r in rows if (r.get("ID") or "").strip() and (r.get("Status") or "").strip() != "Zamknięty")
    client_reports = sum(1 for r in rows if (r.get("Typ wpisu") or "").strip() == "Zgłoszenie klienta")
    client_no_reply = sum(1 for r in rows if (r.get("Odpowiedź klientowi") or "").strip() == "Nie")

    lines = [
        "# ELOstopTime / VSTM – Podsumowanie trackera",
        "",
        "> Plik generowany automatycznie przez `scripts/summarize.py` na podstawie `data/tracker.csv`.",
        "",
        "## Kluczowe wskaźniki",
        "",
        "| Wskaźnik | Wartość |",
        "| :--- | ---: |",
        f"| Liczba wszystkich wpisów | {total} |",
        f"| P0 – krytyczne | {p0} |",
        f"| P1 – wysokie | {p1} |",
        f"| Otwarte | {opened} |",
        f"| Zamknięte | {closed} |",
        f"| Zgłoszenia klientów | {client_reports} |",
        f"| Klient bez odpowiedzi | {client_no_reply} |",
        "",
        "## Rozkład według priorytetu",
        "",
        "| Priorytet | Liczba | Udział |",
        "| :--- | ---: | ---: |",
    ]
    for prio in ["P0 – krytyczny", "P1 – wysoki", "P2 – średni", "P3 – niski", "Do ustalenia"]:
        cnt = by_priority.get(prio, 0)
        if cnt > 0 or prio != "Do ustalenia":
            pct = (cnt / total * 100) if total else 0.0
            lines.append(f"| {prio} | {cnt} | {pct:.1f}% |")

    lines += [
        "",
        "## Rozkład według statusu",
        "",
        "| Status | Liczba |",
        "| :--- | ---: |",
    ]
    for status, cnt in by_status.most_common():
        lines.append(f"| {status} | {cnt} |")

    lines += [
        "",
        "## Rozkład według warstwy głównej",
        "",
        "| Warstwa główna | Liczba |",
        "| :--- | ---: |",
    ]
    for layer, cnt in by_layer.most_common():
        lines.append(f"| {layer} | {cnt} |")

    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wygenerowano {OUT_MD} ({total} wpisów).")


if __name__ == "__main__":
    main()
