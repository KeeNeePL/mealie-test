# Zajęcia 8 — Zadanie 2: Weryfikacja poprawy jakości (BR-01)

**Autor:** Kacper S.  
**Data:** 07.12.2026  
**Badany system:** Mealie (backend FastAPI, Python)  
**Sprawdzana poprawka:** BR-01, gałąź `fix/br-01-empty-ingredient-parser` (opis poprawki: [`zadanie1.md`](zadanie1.md))  
**Wersja przed poprawką:** gałąź `mealie-next`, commit `05f0ce042`

---

## 0. Środowisko i sposób weryfikacji

| Element | Wartość |
|---|---|
| System operacyjny | Windows 11 |
| Python / pytest | 3.14.5 / 9.1.1 (środowisko `.venv`) |
| Baza danych w testach | SQLite, tymczasowa (tworzona od zera przez `tests/conftest.py`) |
| Wersja „po” | `fix/br-01-empty-ingredient-parser`, commit `2b6fb595d` |
| Wersja „przed” | ta sama gałąź, ale dwa zmienione pliki aplikacji przywrócone z commita `05f0ce042` |

**Jak powstały wyniki „przed”.** Plik `tests/zajecia8/test_br01_fix.py` nie istnieje na `mealie-next`, więc żeby uruchomić **te same testy** na starym kodzie, na chwilę przywróciłem tylko dwa pliki aplikacji zmienione w poprawce, a po testach wróciłem do wersji poprawionej:

```powershell
git checkout 05f0ce042 -- mealie/schema/recipe/recipe_ingredient.py mealie/services/parser_services/brute/process.py
# ... uruchomienie testów (wersja PRZED) ...
git checkout HEAD -- mealie/schema/recipe/recipe_ingredient.py mealie/services/parser_services/brute/process.py
```

Pozostałe pliki (testy, konfiguracja, reszta aplikacji) były w obu przebiegach identyczne, więc różnica w wynikach wynika wyłącznie z poprawki.

**Uwaga o środowisku (`python-ldap`).** Na moim komputerze nie ma kompilatora C++, więc pakiet `python-ldap` (wymagany przez `mealie/core/security/providers/ldap_provider.py`) nie jest zainstalowany i `tests/conftest.py` nie ładował się (`ModuleNotFoundError: No module named 'ldap'`). Do uruchomienia testów użyłem atrapy modułu `ldap` podłączonej przez `PYTHONPATH` spoza repozytorium (kod aplikacji nie był zmieniany). Logowanie przez LDAP nie bierze udziału w żadnej ze sprawdzanych ścieżek (parser składników, lista zakupów), więc atrapa nie wpływa na wyniki.

---

## 1. Ponowne uruchomienie testów, które wcześniej wykryły problem

Uruchomione komendy (z głównego folderu projektu):

```powershell
.venv\Scripts\python -m pytest tests\black_box\test_basia.py -vv
.venv\Scripts\python -m pytest tests\integracja\automatyzacja\test_integracja_automatyczna.py -vv
.venv\Scripts\python -m pytest tests\zajecia8\test_br01_fix.py -vv
```

### 1a. Testy czarnoskrzynkowe z KM1 (`test_basia.py`), wersja po poprawce

```text
tests/black_box/test_basia.py::test_parse_amount[B-01] FAILED            [  6%]
tests/black_box/test_basia.py::test_parse_amount[B-02] FAILED            [ 13%]
tests/black_box/test_basia.py::test_parse_amount[B-03] FAILED            [ 20%]
tests/black_box/test_basia.py::test_parse_amount[B-04] FAILED            [ 26%]
tests/black_box/test_basia.py::test_parse_amount[B-05] PASSED            [ 33%]
tests/black_box/test_basia.py::test_can_convert[B-06] PASSED             [ 40%]
...
tests/black_box/test_basia.py::test_convert_invalid[B-15] PASSED         [100%]
======================== 4 failed, 11 passed in 3.38s =========================
```

Przypadek **`B-05`** (`parse_amount("")`), który w KM1 kończył się `IndexError`, teraz przechodzi. `B-01..B-04` nie przechodzą tak samo jak przed poprawką (wyjaśnienie w punkcie 3).

### 1b. Automatyczne testy integracyjne z KM1 (`test_integracja_automatyczna.py`), wersja po poprawce

```text
test_1a_parser_dopasowuje_jednostke_i_produkt_z_bazy[1a-krok1] PASSED [ 14%]
test_1a_parser_dopasowuje_jednostke_i_produkt_z_bazy[1a-krok2] PASSED [ 28%]
test_1b_krok1_produkt_spoza_bazy_nie_dostaje_id PASSED [ 42%]
test_1b_krok2_pusty_tekst_zwraca_blad_walidacji PASSED [ 57%]
test_2a_zgodne_jednostki_sa_laczone_z_przeliczeniem PASSED [ 71%]
test_2b_jednostki_nieprzeliczalne_daja_osobne_pozycje PASSED [ 85%]
test_2c_nieistniejaca_jednostka_jest_odrzucana XFAIL [100%]
XFAIL ...test_2c_nieistniejaca_jednostka_jest_odrzucana - BR-02: oczekiwano 404/422, otrzymano 201 Created
======================== 6 passed, 1 xfailed in 9.48s =========================
```

Test **`test_1b_krok2`** (pusty tekst na `POST /api/parser/ingredient`), który w KM1 był oznaczony jako `XFAIL` z powodu BR-01, teraz ma status `PASSED`. Jedyny `XFAIL` to osobny błąd BR-02.

### 1c. Nowe testy poprawki (`test_br01_fix.py`), wersja po poprawce

```text
tests/zajecia8/test_br01_fix.py::test_parse_amount_pusty_tekst_zwraca_pusta_krotke PASSED [ 20%]
tests/zajecia8/test_br01_fix.py::test_parser_ingredient_odrzuca_pusty_i_bialy_tekst[pusty-string] PASSED [ 40%]
tests/zajecia8/test_br01_fix.py::test_parser_ingredient_odrzuca_pusty_i_bialy_tekst[same-spacje] PASSED [ 60%]
tests/zajecia8/test_br01_fix.py::test_parser_ingredient_odrzuca_pusty_i_bialy_tekst[biale-znaki] PASSED [ 80%]
tests/zajecia8/test_br01_fix.py::test_parser_ingredients_nie_wywala_500_dla_pustej_linii PASSED [100%]
============================== 5 passed in 2.02s ==============================
```

Te same testy na wersji **przed** poprawką (potwierdzenie wyniku z Zadania 1):

```text
FAILED test_parse_amount_pusty_tekst_zwraca_pusta_krotke - IndexError: string index out of range
FAILED test_parser_ingredient_odrzuca_pusty_i_bialy_tekst[pusty-string] - Oczekiwano 422, otrzymano 500
FAILED test_parser_ingredient_odrzuca_pusty_i_bialy_tekst[same-spacje] - Oczekiwano 422, otrzymano 500
FAILED test_parser_ingredient_odrzuca_pusty_i_bialy_tekst[biale-znaki] - Oczekiwano 422, otrzymano 500
FAILED test_parser_ingredients_nie_wywala_500_dla_pustej_linii - Oczekiwano 200, otrzymano 500
============================== 5 failed in 2.40s ==============================
```

---

## 2. Porównanie stanu przed i po poprawie

| Przypadek | Co sprawdza | Przed (`mealie-next`) | Po (`fix/br-01-...`) |
|---|---|---|---|
| `B-05` (`test_basia.py`) | `parse_amount("")` | **FAILED** (`IndexError: string index out of range`) | **PASSED**, zwraca `(0.0, "", "")` |
| `1b-krok2` (`test_integracja_automatyczna.py`) | `POST /api/parser/ingredient` z `""` | **XFAIL** (`HTTP 500`) | **PASSED** (`HTTP 422`) |
| `POST /api/parser/ingredients` z pustą linią (`test_br01_fix.py`) | lista `["2 cups flour", "", "   ", "1 tsp salt"]` | **FAILED** (`HTTP 500`) | **PASSED** (`HTTP 200`, 4 wyniki) |
| `POST /api/parser/ingredient` z `"   "` i `"\t\n"` (`test_br01_fix.py`) | same białe znaki | **FAILED** (`HTTP 500`) | **PASSED** (`HTTP 422`) |
| Wszystkie testy `test_br01_fix.py` | razem | 0/5 PASSED | **5/5 PASSED** |
| Wszystkie testy `test_basia.py` | razem | 10/15 PASSED | **11/15 PASSED** (+1: `B-05`) |
| Wszystkie testy `test_integracja_automatyczna.py` | razem | 5 PASSED, 2 XFAIL | **6 PASSED, 1 XFAIL** (+1: `1b-krok2`) |

**Status: problem BR-01 został usunięty** dla parsera `brute`, a pusty lub biały tekst na `POST /api/parser/ingredient` jest odrzucany kodem `422` niezależnie od wybranego parsera. Poprawka **nie wywołała nowego problemu**: żaden test, który przechodził przed poprawką, nie przestał przechodzić (szczegóły w punkcie 3).

---

## 3. Sprawdzenie braku regresji

### 3a. Oryginalne testy Mealie parsera `brute`

```powershell
.venv\Scripts\python -m pytest tests\unit_tests\services_tests\ingredient_parser\test_brute_parser.py -vv
```

| Wersja | Wynik |
|---|---|
| Przed poprawką | `46 passed in 11.09s` |
| Po poprawce | `46 passed in 10.74s` |

Wszystkie **46/46** oryginalnych testów Mealie dla parsera `brute` przechodzą po poprawce.

### 3b. Wcześniej działające testy z KM1

| Plik | Testy, które działały przed poprawką | Wynik po poprawce |
|---|---|---|
| `test_integracja_automatyczna.py` | `1a-krok1`, `1a-krok2`, `1b-krok1`, `2a`, `2b` | wszystkie **5/5 PASSED** |
| `test_basia.py` | `B-06`..`B-15` | wszystkie **10/10 PASSED** |

Testy `B-01..B-04` z `test_basia.py` nie przechodzą **ani przed, ani po** poprawce, z tymi samymi błędami (`AssertionError: ('cups flour', '') == ('cups', 'flour')` oraz `ValueError` dla `"salt"`). Wynika to z tego, że wewnętrzna funkcja `parse_amount` jest napisana pod jedno słowo, a te przypadki podają jej całe zdanie. Poprawka tego zachowania nie zmienia i nie miała zmieniać.

### 3c. Dodatkowa kontrola: szerszy zestaw oryginalnych testów Mealie

Żeby mieć pewność, że walidator w `IngredientRequest` i zmiany w `process.py` nie zepsuły innych miejsc korzystających z parserów i składników, uruchomiłem szerszy zestaw testów w obu wersjach:

```powershell
.venv\Scripts\python -m pytest tests\unit_tests\services_tests\ingredient_parser tests\unit_tests\ingredient_parser tests\unit_tests\test_recipe_parser.py tests\unit_tests\test_spa_recipe_ingredients.py tests\integration_tests\user_recipe_tests\test_recipe_crud.py -q
```

| Wersja | Passed | Failed | Skipped |
|---|---|---|---|
| Przed poprawką | 202 | 4 | 6 |
| Po poprawce | 202 | 4 | 6 |

Wyniki są **identyczne**. W obu wersjach nie przechodzą te same 4 testy z `test_recipe_crud.py` (`test_create_by_url`, `test_create_by_html_or_json[True/False]`, `test_duplicate`). Przyczyna nie ma związku z poprawką: na Windowsie pliki tłumaczeń JSON są czytane przez `path.read_text()` w domyślnym kodowaniu systemu (`cp1250`), co kończy się błędem dekodowania (`mealie/pkgs/i18n/json_provider.py`, linia 13). 6 pominiętych testów to długie testy API oznaczone w Mealie jako uruchamiane ręcznie.

### 3d. Jakość kodu poprawki (linter)

| Komenda | Wynik |
|---|---|
| `ruff check` (2 zmienione pliki + `test_br01_fix.py`) | `All checks passed!` |
| `ruff format --check` (te same pliki) | `2 files would be reformatted` |

Formater zgłasza tylko, że nowe komentarze w `recipe_ingredient.py` i `process.py` zaczynają się od kolumny 0 zamiast z wcięciem kodu. Na działanie nie ma to wpływu, ale hook pre-commit i `task py:format` zmienią te linie. Warto je poprawić przed ewentualnym PR.

---

## 4. Mierzalne kryteria oceny jakości

| # | Kryterium jakości | Sposób sprawdzenia | Wynik oczekiwany | Wynik rzeczywisty | Status |
|---|---|---|---|---|---|
| K1 | Walidacja pustego tekstu w `POST /api/parser/ingredient` | `pytest tests/zajecia8/test_br01_fix.py -k test_parser_ingredient` (3 przypadki: `""`, `"   "`, `"\t\n"`) | 3/3 odpowiedzi `HTTP 422`, 0 błędów `500` | 3/3 odpowiedzi `HTTP 422` z komunikatem `ingredient must not be empty or whitespace`, 0 × `500` (filtr `-k test_parser_ingredient` wybiera też test listy, więc pytest pokazuje `4 passed, 1 deselected`) | **PASS** |
| K2 | Brak błędu `500` przy pustych linijkach w `POST /api/parser/ingredients` | `pytest tests/zajecia8/test_br01_fix.py -k test_parser_ingredients` | `HTTP 200`, 4 elementy w odpowiedzi, poprawne rozpoznanie mąki i soli | `1 passed, 4 deselected`: `HTTP 200`, 4 elementy, `flour` = 2.0, `salt` = 1.0, puste linie dają ilość `0` | **PASS** |
| K3 | Bezpieczna obsługa `parse_amount("")` (przypadek `B-05`) | `pytest tests/black_box/test_basia.py -k B-05` | `1/1 PASSED`, zwrot `(0.0, "", "")` bez `IndexError` | `1 passed, 14 deselected`: zwrot `(0.0, "", "")`, brak `IndexError` | **PASS** |
| K4 | Brak regresji w parserze `brute` i integracji z bazą | `pytest tests/unit_tests/services_tests/ingredient_parser/test_brute_parser.py` + `tests/integracja/automatyzacja` (`1a`, `1b-krok1`) | 46/46 `PASSED` w `test_brute_parser.py` oraz 3/3 `PASSED` w integracji parsera | `46 passed` w `test_brute_parser.py` oraz `3 passed, 4 deselected` (`1a-krok1`, `1a-krok2`, `1b-krok1`) | **PASS** |

**Wynik: 4/4 kryteria spełnione.**

---

## 5. Końcowa ocena jakości, pozostałe ryzyka i ograniczenia

### Ocena jakości
Badany fragment, czyli obsługa pustego i białego tekstu w parserze `brute`, działa teraz poprawnie i spełnia **4/4 kryteria**. Pusty tekst wysłany na `POST /api/parser/ingredient` kończy się czytelnym błędem walidacji `422` zamiast awarii `500`. Dodatkowo sprawdziłem, że dzieje się tak dla wszystkich trzech parserów (`brute`, `nlp`, `openai`), bo walidator działa przed wyborem parsera. Pusta linijka w liście składników nie przerywa już parsowania całej listy w parserze `brute`. Testy, które wcześniej wykryły błąd (`B-05`, `1b-krok2`), przechodzą. Nie wykryto regresji: 46/46 oryginalnych testów `brute`, wszystkie wcześniej działające testy z KM1 i 202 testy z szerszego zestawu Mealie dają ten sam wynik co przed poprawką.

### Pozostałe ryzyka i ograniczenia
- **Ten sam błąd nadal występuje w domyślnym parserze `nlp` (potwierdzone dodatkowym testem).** `POST /api/parser/ingredients` z `"parser": "nlp"` i listą `["2 cups flour", ""]` lub `["2 cups flour", "   "]` nadal zwraca **`HTTP 500`**, a ta sama lista bez pustej linii zwraca `200`. Przyczyną jest `IndexError: index 0 is out of bounds for axis 0 with size 0` w bibliotece `ingredient-parser-nlp` 2.8.0 (`parse_ingredient("")`). Poprawka w `process.py` chroni tylko parser `brute`, a `nlp` jest **domyślnym** parserem w `IngredientsRequest`, więc to ryzyko dotyczy większości użytkowników. Proponowana dalsza poprawka: pomijać lub zwracać pusty wynik dla pustych linii w `NLPParser.parse_one` albo wspólnie dla wszystkich parserów przed wywołaniem parsera.
- Parser `openai` nie był testowany na pustych liniach w `POST /api/parser/ingredients`, bo wymaga klucza API i zewnętrznej usługi.
- W `test_basia.py` przypadki `B-01..B-04` nadal nie przechodzą (funkcja wewnętrzna `parse_amount` oczekuje jednego słowa, nie całego zdania). Nie jest to skutek poprawki.
- Osobny znany błąd z KM1, **BR-02** (zapis pozycji listy zakupów z nieistniejącą jednostką), nadal nie jest rozwiązany (`XFAIL`).
- Testy uruchamiano na lokalnej, tymczasowej bazie SQLite, bez PostgreSQL i bez testów w przeglądarce (frontend Nuxt nie był sprawdzany).
- Środowisko: zamiast pakietu `python-ldap` użyto atrapy modułu (punkt 0), a 4 testy `test_recipe_crud.py` nie przechodzą na Windowsie z powodu kodowania `cp1250` niezależnie od poprawki. Nowe komentarze w kodzie poprawki nie przechodzą `ruff format --check` (punkt 3d).

---

## Załącznik: dodatkowy test parsera `nlp` (punkt 5)

Uruchomiony jednorazowo, poza repozytorium, z fikstur `tests/conftest.py`:

```python
@pytest.mark.parametrize(
    "lista",
    [
        pytest.param(["2 cups flour", "1 tsp salt"], id="bez-pustych"),
        pytest.param(["2 cups flour", ""], id="pusty-string"),
        pytest.param(["2 cups flour", "   "], id="same-spacje"),
    ],
)
def test_nlp_list(klient, unique_user_fn_scoped, lista):
    r = klient.post(
        api_routes.parser_ingredients,
        json={"parser": "nlp", "ingredients": lista},
        headers=unique_user_fn_scoped.token,
    )
    assert r.status_code == 200
```

```text
NLP ['2 cups flour', '1 tsp salt'] -> 200   PASSED
NLP ['2 cups flour', '']           -> 500   FAILED
NLP ['2 cups flour', '   ']        -> 500   FAILED
```
