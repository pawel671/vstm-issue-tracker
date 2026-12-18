# ELOstopTime / VSTM – Tracker problemów

Repozytorium oparte na podejściu hybrydowym: źródłem prawdy jest `data/tracker.csv` oraz słowniki w `data/dictionaries.json`, a GitHub Actions automatycznie waliduje dane i aktualizuje `SUMMARY.md`.

## Struktura

- `data/tracker.csv` – pełna baza wpisów (`VSTM-001` – `VSTM-056`, 28 kolumn).
- `data/dictionaries.json` – dopuszczalne wartości pól słownikowych.
- `docs/INSTRUKCJA.md` – zasady prowadzenia trackera (numeracja od `VSTM-057`, priorytety `P0–P3`).
- `scripts/validate.py` – walidator spójności danych uruchamiany w CI.
- `scripts/summarize.py` – generator raportu `SUMMARY.md`.
- `.github/workflows/` – automatyzacja walidacji i podsumowania.
- `.github/ISSUE_TEMPLATE/vstm-entry.yml` – formularz nowego zgłoszenia w GitHub Issues.

## Szybkie uruchomienie lokalne

```bash
python scripts/validate.py
python scripts/summarize.py
```

## Następny krok

1. Utwórz **prywatne** repozytorium na GitHubie (ze względu na dane zgłoszeń).
2. Wypchnij zawartość tego katalogu na gałąź `main`.
3. Włącz uprawnienia `Read and write permissions` dla GitHub Actions (`Settings → Actions → General`), aby workflow `Build Summary` mógł aktualizować `SUMMARY.md`.
