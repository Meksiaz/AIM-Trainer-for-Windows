# AIM Trainer for Windows

Lekki, offline'owy aim trainer do ćwiczenia refleksu i celności. To samodzielna gra treningowa — nie łączy się z Minecraftem, Counter-Strike, Fortnite ani innymi grami.

## Pobieranie

Na stronie projektu kliknij **Pobierz dla Windows (.exe)**. Plik pojawi się po opublikowaniu pierwszego wydania GitHub Release. Wydania będą dostępne pod adresem:

`https://github.com/Meksiaz/AIM-Trainer-for-Windows/releases/latest/download/AIM-Trainer.exe`

## Funkcje

- 30-sekundowe rundy treningowe,
- losowo pojawiające się cele i stopniowo malejący rozmiar,
- wynik, liczba strzałów i celność,
- działa lokalnie i offline; ESC zamyka aplikację.

## Uruchomienie ze źródeł

Wymagany Python 3.12 lub nowszy:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
```

## Budowanie i publikowanie

GitHub Actions buduje plik Windows `.exe` po każdym pushu do `main` i udostępnia go jako artifact workflow. Aby utworzyć publiczne wydanie, dodaj i wypchnij tag w formacie `v1.0.0`:

```bash
git tag v1.0.0
git push origin v1.0.0
```

Workflow zbuduje `AIM-Trainer.exe` i dołączy go do GitHub Release. Przycisk na stronie wskazuje na najnowszy release.

Aby opublikować stronę: w repozytorium otwórz **Settings → Pages**, wybierz **GitHub Actions** jako źródło wdrożenia. Workflow `Deploy website to GitHub Pages` publikuje stronę po zmianach w `main`.

## Licencja

MIT — zobacz plik [LICENSE](LICENSE).
