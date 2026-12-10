# Instrukcja dla Osoby 2 — Zajęcia 8, Zadanie 2

## Co zostało zrobione w Zadaniu 1 (krótko i po ludzku)
Naprawiliśmy błąd **BR-01** z KM1. W Mealie jest **parser składników** (`brute`), który z tekstu typu `"2 cups flour"` wyciąga ilość (`2`), jednostkę (`cup`) i produkt (`flour`). Wcześniej wysłanie do niego **pustego tekstu `""`** albo **samych spacji `"   "`** powodowało awarię serwera (**HTTP 500**, `IndexError`), a jedna pusta linijka w liście składników psuła parsowanie całej listy.

**Co zmieniliśmy w kodzie (na branchu `fix/br-01-empty-ingredient-parser`):**
1. `mealie/schema/recipe/recipe_ingredient.py` — dodany walidator w `IngredientRequest`, który odrzuca pusty napis / same spacje na `POST /api/parser/ingredient` kodem **`HTTP 422`** (zamiast `500`).
2. `mealie/services/parser_services/brute/process.py` — dodane zabezpieczenia w `parse()` i `parse_amount()`, żeby pusty napis nie wywoływał `IndexError` (naprawia parsowanie list z pustymi liniami oraz stary test `B-05`).

Opis Zadania 1 i nowe testy są w `tests/zajecia8/zadanie1.md` i `tests/zajecia8/test_br01_fix.py`.

---

## Krok 0: Pobierz gałąź z poprawką
```powershell
git fetch origin
git switch fix/br-01-empty-ingredient-parser
```
Żeby podejrzeć dokładnie, co zostało zmienione w kodzie Mealie:
```powershell
git diff mealie-next -- mealie/
```

---

## Twoja część: stwórz plik `tests/zajecia8/zadanie2.md` (5 punktów z polecenia)

Nie musisz zmieniać żadnego kodu aplikacji — Twoim zadaniem jest **niezależnie sprawdzić u siebie**, czy poprawka działa, czy nic innego nie zepsuła, i opisać wyniki w `tests/zajecia8/zadanie2.md`.

### Punkt 1: Uruchom ponownie testy, które wcześniej wykryły problem
Wpisz u siebie w PowerShellu (z głównego folderu projektu):

```powershell
# 1) Stare testy czarnoskrzynkowe z KM1 (zobacz wynik przypadku B-05):
.venv\Scripts\python -m pytest tests\black_box\test_basia.py -vv

# 2) Stare automatyczne testy integracyjne z KM1 (zobacz test_1b_krok2):
.venv\Scripts\python -m pytest tests\integracja\automatyzacja\test_integracja_automatyczna.py -vv

# 3) Nowe testy poprawki BR-01:
.venv\Scripts\python -m pytest tests\zajecia8\test_br01_fix.py -vv
```
Zapisz w raporcie, jakie wyniki uzyskałeś (np. wklej krótkie podsumowania z terminala).

### Punkt 2: Porównaj stan przed i po poprawie
Zrób krótką tabelkę porównującą wynik przed poprawką (`mealie-next`) i po poprawce (`fix/br-01-empty-ingredient-parser`) dla:
- `B-05` (`parse_amount("")`): było `FAILED (IndexError)` → jest `PASSED`,
- `1b-krok2` (`POST /api/parser/ingredient` z `""`): było `XFAIL (HTTP 500)` → jest `PASSED (HTTP 422)`,
- `POST /api/parser/ingredients` z pustą linią: było `HTTP 500` → jest `HTTP 200`.

Na końcu tego punktu napisz wyraźnie status z polecenia: problem został **usunięty** (i nie wywołał nowego problemu).

### Punkt 3: Sprawdź brak regresji (czy nic innego się nie zepsuło)
Odpal oryginalne testy Mealie dla parsera `brute` (46 testów):
```powershell
.venv\Scripts\python -m pytest tests\unit_tests\services_tests\ingredient_parser\test_brute_parser.py -vv
```
Opisz w raporcie:
- czy wszystkie **46/46** oryginalnych testów Mealie przeszło (`PASSED`),
- czy w `test_integracja_automatyczna.py` pozostałe działające wcześniej testy (`1a-krok1`, `1a-krok2`, `1b-krok1`, `2a`, `2b`) nadal przechodzą,
- czy w `test_basia.py` wcześniej działające testy (`B-06..B-15`) nadal przechodzą.

### Punkt 4: 4 mierzalne kryteria oceny jakości
Wklej poniższą tabelę do `zadanie2.md` i uzupełnij dwie ostatnie kolumny na podstawie własnego uruchomienia testów:

| # | Kryterium jakości | Sposób sprawdzenia | Wynik oczekiwany | Wynik rzeczywisty | Status |
|---|---|---|---|---|---|
| K1 | Walidacja pustego tekstu w `POST /api/parser/ingredient` | `pytest tests/zajecia8/test_br01_fix.py -k test_parser_ingredient` (3 przypadki: `""`, `"   "`, `"\t\n"`) | 3/3 odpowiedzi `HTTP 422`, 0 błędów `500` | *(wpisz swój wynik)* | PASS / FAIL |
| K2 | Brak błędu `500` przy pustych linijkach w `POST /api/parser/ingredients` | `pytest tests/zajecia8/test_br01_fix.py -k test_parser_ingredients` | `HTTP 200`, 4 elementy w odpowiedzi, poprawne rozpoznanie mąki i soli | *(wpisz swój wynik)* | PASS / FAIL |
| K3 | Bezpieczna obsługa `parse_amount("")` (przypadek `B-05`) | `pytest tests/black_box/test_basia.py -k B-05` | `1/1 PASSED`, zwrot `(0.0, "", "")` bez `IndexError` | *(wpisz swój wynik)* | PASS / FAIL |
| K4 | Brak regresji w parserze `brute` i integracji z bazą | `pytest tests/unit_tests/services_tests/ingredient_parser/test_brute_parser.py` + `tests/integracja/automatyzacja` (`1a`, `1b-krok1`) | 46/46 `PASSED` w `test_brute_parser.py` oraz 3/3 `PASSED` w integracji parsera | *(wpisz swój wynik)* | PASS / FAIL |

### Punkt 5: Końcowa ocena jakości + pozostałe ryzyka i ograniczenia
Napisz krótkie podsumowanie (5–8 zdań):
- **Ocena jakości:** czy badany fragment (obsługa pustych/białych danych w parserze `brute`) działa teraz poprawnie i spełnia 4/4 kryteria.
- **Pozostałe ryzyka i ograniczenia:**
  - poprawka w `process.py` dotyczy tylko parsera `brute` (parsery `nlp` i `openai` nie były testowane na pustych liniach w `/api/parser/ingredients`),
  - w `test_basia.py` przypadki `B-01..B-04` nadal nie przechodzą (funkcja wewnętrzna `parse_amount` oczekuje jednego słowa, nie całego zdania),
  - osobny znany błąd z KM1 (`BR-02` w liście zakupów) nadal pozostaje nierozwiązany (`XFAIL`),
  - testy uruchamiano na lokalnej bazie SQLite, bez testów na PostgreSQL ani z poziomu interfejsu w przeglądarce.

---

## Na sam koniec (zapisanie zmian)
Gdy skończysz `tests/zajecia8/zadanie2.md`, możesz usunąć ten plik pomocniczy (`instrukcja_dla_osoby_2.md`) i wypchnąć zmiany na ten sam branch:
```powershell
git add tests/zajecia8/
git commit -m "docs: add Zajecia 8 Zadanie 2 verification report"
git push
```
