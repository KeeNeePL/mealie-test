# Zajęcia 8 — Zadanie 1: Modyfikacja i sprawdzenie poprawy jakości

**Autor:** Kacper M.  
**Data:** 07.12.2026  
**Badany system:** Mealie (aplikacja do przepisów i list zakupów, backend w Pythonie / FastAPI)  
**Gałąź z poprawką:** `fix/br-01-empty-ingredient-parser` (wersja sprzed poprawki: gałąź `mealie-next`, commit `05f0ce042`)  
**Plik z testami:** [`test_br01_fix.py`](test_br01_fix.py)

---

## 1. Wybrany problem jakościowy (BR-01)

### O co chodzi (krótkie wprowadzenie)
W Mealie działa **parser składników** — mechanizm, który zamienia tekst wpisany przez użytkownika (np. `"2 cups flour"`) na osobne pola: ilość (`2`), jednostkę (`cup`) i nazwę produktu (`flour`). W aplikacji dostępny jest m.in. prosty parser o nazwie `brute`, z którego można korzystać przez API na dwa sposoby:
- wysłać **jeden składnik** na adres `POST /api/parser/ingredient`,
- wysłać **całą listę składników** naraz na adres `POST /api/parser/ingredients`.

### Opis problemu
Gdy do parsera `brute` trafił **pusty tekst (`""`)** albo **same spacje (`"   "`)**, aplikacja nie odrzucała go normalnym komunikatem o błędzie danych (**HTTP 422**), tylko **wywalała się awarią serwera (HTTP 500)** z wyjątkiem `IndexError`.

Dlaczego tak się działo?
1. **Przyjmowanie pojedynczego składnika w API (`POST /api/parser/ingredient`):** model `IngredientRequest` sprawdzał tylko, czy pole `ingredient` jest tekstem, ale pozwalał na tekst całkowicie pusty (`""` albo `"   "`), przez co przepuszczał błędne dane dalej do parsera.
2. **Przetwarzanie listy składników w samym parserze (`POST /api/parser/ingredients` → funkcja `parse()`):** gdy użytkownik uruchamia parsowanie listy składników przepisu, na której znajduje się choć jeden pusty wiersz (np. puste okienko dodane przyciskiem „Dodaj składnik”, wyczyszczone pole lub pusta pozycja wysłana bezpośrednio przez API), każdy wiersz trafia po kolei do funkcji `parse()`. Funkcja dzieliła wiersz na słowa (`tokens = ing_str.split()`). Dla pustego wiersza lista słów była pusta (`[]`), a kod w kolejnej linijce próbował pobrać pierwsze słowo (`tokens[0]`). Ponieważ nie było tam żadnego słowa, Python rzucał `IndexError` i przerywał parsowanie całej listy błędem `HTTP 500`.
3. **Bezpośrednie wywołanie funkcji pomocniczej `parse_amount()` (przypadek `B-05` z testów jednostkowych):** funkcja wyciągająca liczbę z początku tekstu próbowała odczytać pierwszą literę (`ing_str[0]`) bez sprawdzenia, czy napis ma chociaż jeden znak — dla pustego tekstu `""` również kończyło się to `IndexError`.

### Jak wykryliśmy ten problem (KM1 i analiza przyczyny)
Błąd został wykryty w **KM1** w trzech kolejnych etapach testowania:
- **Testy jednostkowe czarnoskrzynkowe** ([`tests/black_box/basia.md`](../black_box/basia.md)): przypadek **`B-05`** (`parse_amount("")`) zakończył się błędem `IndexError`.
- **Ręczne testy integracyjne** ([`tests/integracja/basia.md`](../integracja/basia.md)): przypadek **`1b-krok2`**, opisany jako błąd **`BR-01`** (`POST /api/parser/ingredient` z pustym tekstem `""` zwrócił `HTTP 500`).
- **Automatyczne testy integracyjne** ([`tests/integracja/automatyzacja/test_integracja_automatyczna.py`](../integracja/automatyzacja/test_integracja_automatyczna.py)): automatyczna wersja tego samego przypadku `1b-krok2` (`test_1b_krok2_pusty_tekst_zwraca_blad_walidacji`) kończyła się statusem `XFAIL` (znany błąd `BR-01`).

Podczas analizy kodu pod naprawę `BR-01` okazało się dodatkowo, że ta sama przyczyna w `parse()` (odczyt `tokens[0]` z pustej listy) wywala błędem `HTTP 500` również endpoint do parsowania **całej listy składników** (`POST /api/parser/ingredients`), gdy w liście znajduje się choć jeden pusty wiersz. Potwierdziliśmy to dodatkowym testem przed wprowadzeniem poprawki.

### Wpływ na użytkownika i system
- **Na użytkownika (pojedynczy składnik):** przy wysłaniu pustego pola do `POST /api/parser/ingredient` zamiast informacji, że wpis jest pusty (`422`), użytkownik dostawał ogólny błąd serwera (`500`).
- **Na użytkownika (lista składników):** gdy na liście składników przepisu znalazł się choć jeden pusty wiersz (np. niewypełnione okienko po kliknięciu „Dodaj składnik”, wyczyszczone pole lub pusta pozycja z API), kliknięcie „Parsuj” (`POST /api/parser/ingredients`) przerywało parsowanie całej listy błędem `500` — użytkownik tracił sparsowanie wszystkich poprawnych składników.
- **Na system (niezawodność kodu):** błędne dane od użytkownika generowały po stronie serwera nieobsłużone wyjątki krytyczne (`5xx`), a sama funkcja pomocnicza `parse_amount("")` nie była odporna na pusty napis (rzucała `IndexError` dla każdego fragmentu systemu lub testu, który wywołał ją bezpośrednio).

### Dowód stanu przed poprawą
Wynik uruchomienia naszych testów z [`test_br01_fix.py`](test_br01_fix.py) na gałęzi `mealie-next` (commit `05f0ce042`), **przed** zmianami w kodzie — wszystkie 5 testów nie przeszło:

```text
tests/zajecia8/test_br01_fix.py::test_parse_amount_pusty_tekst_zwraca_pusta_krotke FAILED [ 20%]
tests/zajecia8/test_br01_fix.py::test_parser_ingredient_odrzuca_pusty_i_bialy_tekst[pusty-string] FAILED [ 40%]
tests/zajecia8/test_br01_fix.py::test_parser_ingredient_odrzuca_pusty_i_bialy_tekst[same-spacje] FAILED [ 60%]
tests/zajecia8/test_br01_fix.py::test_parser_ingredient_odrzuca_pusty_i_bialy_tekst[biale-znaki] FAILED [ 80%]
tests/zajecia8/test_br01_fix.py::test_parser_ingredients_nie_wywala_500_dla_pustej_linii FAILED [100%]

mealie\services\parser_services\brute\process.py:66: IndexError: string index out of range
AssertionError: Oczekiwano 422, otrzymano 500: Internal Server Error
AssertionError: Oczekiwano 200, otrzymano 500: Internal Server Error
============================== 5 failed in 1.40s ==============================
```

---

## 2. Planowana zmiana i kryterium akceptacji

### Co zaplanowaliśmy zmienić
Zabezpieczyć wszystkie trzy ścieżki, którymi pusty tekst może trafić do parsera:
1. **Na wejściu API dla jednego składnika (`IngredientRequest`)** — dodać sprawdzanie (walidator), które odrzuca pusty napis i same spacje kodem **`HTTP 422`**.
2. **W funkcji `parse()` (parser `brute`)** — jeśli po pocięciu na słowa lista jest pusta, zamiast sięgać po pierwszy element, zwrócić bezpieczny pusty wynik. Dzięki temu jedna pusta linijka w liście składników (`POST /api/parser/ingredients`) nie psuje reszty listy.
3. **W funkcji `parse_amount()`** — jeśli dostanie pusty napis albo same spacje, od razu zwraca `(0.0, "", "")` zamiast odczytywać pierwszą literę i rzucać `IndexError`.

### Mierzalne kryterium akceptacji
Poprawkę uznajemy za zaliczoną, gdy spełnione są wszystkie poniższe warunki:
1. Wysłanie `""`, `"   "` lub `"\t\n"` na `POST /api/parser/ingredient` zwraca **HTTP 422** z komunikatem błędu walidacji (0 błędów `500`).
2. Wysłanie listy `["2 cups flour", "", "   ", "1 tsp salt"]` na `POST /api/parser/ingredients` zwraca **HTTP 200** i poprawnie rozpoznaje mąkę oraz sól mimo pustych linijek.
3. Wywołanie `parse_amount("")` zwraca `(0.0, "", "")` bez wyjątku `IndexError`.
4. Wszystkie **5/5** testów w [`test_br01_fix.py`](test_br01_fix.py) przechodzi (`PASSED`), a wcześniejsze testy z KM1 (`test_1b_krok2` oraz `B-05`) przechodzą ze statusem `PASSED`.

---

## 3. Wprowadzona poprawka w kodzie

Zmiany wprowadzono w dwóch plikach (łącznie 13 nowych linijek kodu):

### Plik 1: `mealie/schema/recipe/recipe_ingredient.py`
Dodano walidator w klasie `IngredientRequest`. `@field_validator("ingredient")` to mechanizm biblioteki Pydantic, który uruchamia się automatycznie zanim zadziała kod endpointu (`@classmethod` jest wymagane przez Pydantic, bo sprawdzanie odbywa się jeszcze przed utworzeniem obiektu). Gdy tekst po usunięciu spacji (`value.strip()`) jest pusty, rzucany jest `ValueError`, który FastAPI zamienia na odpowiedź `HTTP 422`:

```python
class IngredientRequest(MealieModel):
    parser: RegisteredParser = RegisteredParser.nlp
    ingredient: str

    @field_validator("ingredient")
    @classmethod
    def validate_ingredient_not_empty(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("ingredient must not be empty or whitespace")
        return value
```

### Plik 2: `mealie/services/parser_services/brute/process.py`
W funkcji `parse_amount()` dodano warunek na początku — dla pustego napisu lub samych spacji funkcja od razu zwraca domyślne puste wartości `(0.0, "", "")` i nie dochodzi do `ing_str[0]`:

```python
    amount = 0.0
    unit = ""
    note = ""

    if not ing_str or not ing_str.strip():
        return amount, unit, note
```

W funkcji `parse()` dodano sprawdzenie, czy lista słów `tokens` jest pusta. Jeśli tak, funkcja od razu zwraca pusty obiekt `BruteParsedIngredient` (dalszy kod w Mealie odczytuje z niego pola `food`, `unit`, `amount`, `note`, więc musi dostać pusty obiekt zamiast `None`):

```python
    tokens = ing_str.split()

    if not tokens:
        return BruteParsedIngredient(food="", note="", amount=0.0, unit="")
```

---

## 4. Porównanie wersji przed i po poprawie (Git)

Obie wersje są zachowane w systemie kontroli wersji **Git**:
- **Przed poprawką:** gałąź `mealie-next` (commit `05f0ce042`).
- **Po poprawce:** gałąź `fix/br-01-empty-ingredient-parser`.

Komendy do porównania obu wersji:
```powershell
# Podgląd dokładnych zmian w kodzie aplikacji:
git diff mealie-next -- mealie/

# Przełączenie na wersję przed poprawką (testy nie przechodzą):
git switch mealie-next

# Przełączenie na wersję poprawioną (testy przechodzą):
git switch fix/br-01-empty-ingredient-parser
```

---

## 5. Automatyczne testy sprawdzające poprawkę

W pliku [`tests/zajecia8/test_br01_fix.py`](test_br01_fix.py) przygotowano 3 funkcje testowe (razem **5 przypadków testowych**):
1. `test_parse_amount_pusty_tekst_zwraca_pusta_krotke` — wywołuje bezpośrednio `parse_amount("")` i sprawdza, że zwraca `(0.0, "", "")`.
2. `test_parser_ingredient_odrzuca_pusty_i_bialy_tekst` (3 przypadki: `""`, `"   "`, `"\t\n"`) — wysyła puste/białe dane na `POST /api/parser/ingredient` i sprawdza odpowiedź `HTTP 422` wraz z komunikatem walidacji.
3. `test_parser_ingredients_nie_wywala_500_dla_pustej_linii` — wysyła listę `["2 cups flour", "", "   ", "1 tsp salt"]` na `POST /api/parser/ingredients` i sprawdza kod `HTTP 200`, poprawne rozpoznanie mąki i soli oraz ilość `0` dla pustych linijek.

Przed wprowadzeniem poprawki wszystkie **5 testów kończyło się błędem (`FAILED`)**, a po wprowadzeniu poprawki wszystkie **5 przechodzi (`PASSED`)**.

---

## 6. Sposób uruchomienia testów, wyniki, skutki uboczne i ograniczenia

### Jak uruchomić testy
Z głównego folderu projektu (Windows, PowerShell, środowisko `.venv`):

```powershell
# Uruchomienie testów poprawki BR-01:
.venv\Scripts\python -m pytest tests\zajecia8\test_br01_fix.py -vv

# Alternatywnie przez uv (bez przeinstalowywania paczek):
uv run --no-sync pytest tests/zajecia8/test_br01_fix.py -vv

# Sprawdzenie poprawności stylu kodu (linter Ruff):
uv run --no-sync ruff check mealie/schema/recipe/recipe_ingredient.py mealie/services/parser_services/brute/process.py tests/zajecia8/test_br01_fix.py
```

### Uzyskane wyniki (przed poprawą vs po poprawie)

| Test | Przed poprawką (`mealie-next`) | Po poprawce (`fix/br-01-...`) |
|---|---|---|
| `test_parse_amount_pusty_tekst_zwraca_pusta_krotke` | **FAILED** (`IndexError`) | **PASSED** |
| `test_parser_ingredient_odrzuca_pusty_i_bialy_tekst[pusty-string]` | **FAILED** (`HTTP 500`) | **PASSED** (`HTTP 422`) |
| `test_parser_ingredient_odrzuca_pusty_i_bialy_tekst[same-spacje]` | **FAILED** (`HTTP 500`) | **PASSED** (`HTTP 422`) |
| `test_parser_ingredient_odrzuca_pusty_i_bialy_tekst[biale-znaki]` | **FAILED** (`HTTP 500`) | **PASSED** (`HTTP 422`) |
| `test_parser_ingredients_nie_wywala_500_dla_pustej_linii` | **FAILED** (`HTTP 500`) | **PASSED** (`HTTP 200`) |
| Stary test integracyjny `test_1b_krok2` (`test_integracja_automatyczna.py`) | **XFAIL** (`HTTP 500`) | **PASSED** (`HTTP 422`) |
| Stary test czarnoskrzynkowy `B-05` (`test_basia.py`) | **FAILED** (`IndexError`) | **PASSED** |
| Linter `ruff check` | — | **All checks passed!** |

Fragment wyniku `pytest` po poprawce:
```text
tests/zajecia8/test_br01_fix.py::test_parse_amount_pusty_tekst_zwraca_pusta_krotke PASSED [ 20%]
tests/zajecia8/test_br01_fix.py::test_parser_ingredient_odrzuca_pusty_i_bialy_tekst[pusty-string] PASSED [ 40%]
tests/zajecia8/test_br01_fix.py::test_parser_ingredient_odrzuca_pusty_i_bialy_tekst[same-spacje] PASSED [ 60%]
tests/zajecia8/test_br01_fix.py::test_parser_ingredient_odrzuca_pusty_i_bialy_tekst[biale-znaki] PASSED [ 80%]
tests/zajecia8/test_br01_fix.py::test_parser_ingredients_nie_wywala_500_dla_pustej_linii PASSED [100%]
```

### Możliwe skutki uboczne
- Każdy klient (np. przeglądarka lub zewnętrzny skrypt), który wyśle pusty tekst na `POST /api/parser/ingredient`, dostanie teraz kod `422` zamiast `500` — jest to zmiana pożądana, zgodna ze standardem HTTP dla błędnych danych.
- Przy wysyłaniu listy składników (`POST /api/parser/ingredients`) puste linijki nie są usuwane, tylko zwracają pusty element z ilością `0` — dzięki temu liczba wyników zawsze zgadza się 1:1 z liczbą wysłanych linijek.
- Typ pola `ingredient` nadal pozostaje zwykłym tekstem (`string`), więc zmiana nie psuje wygenerowanych typów TypeScript po stronie frontendu.

### Ograniczenia rozwiązania
- Zabezpieczenie w `process.py` dotyczy tylko parsera **`brute`**. Pozostałe dwa parsery w Mealie (`nlp` i `openai`) są chronione na pojedynczym endpoincie przez `IngredientRequest`, ale nie sprawdzano ich zachowania przy pustych liniach w `POST /api/parser/ingredients`.
- Poprawka naprawia przypadek `B-05` (`parse_amount("")`), ale nie zmienia zachowania przypadków `B-01..B-04` z testów czarnoskrzynkowych `test_basia.py` (wynikały one z tego, że funkcja wewnętrzna `parse_amount` jest projektowana pod pojedyncze słowo, a nie cały składnik).
- Drugi błąd wykryty w KM1 (**BR-02** — zapisywanie nieistniejącej jednostki na liście zakupów) nie był przedmiotem tej poprawki i pozostaje nierozwiązany.
