W pliku `number_converter_tester.py` przygotowano testy czarnoskrzynkowe
funkcji `convert_to_polish_name` z użyciem biblioteki `pytest`.

Sprawdzane są następujące przypadki:

- liczba `0`,
- liczby jednocyfrowe od `1` do `9`,
- wybrane liczby naście-: `10`, `14`, `15`, `16`, `19`,
- pełne dziesiątki oraz liczba złożona `21`,
- wybrane liczby setne: `100`, `101`, `200`, `300`, `500`,
- liczby tysięczne: `1000`, `1001`, `2000`, `5000`,
- większe liczby: `10000` i `100000`,
- maksymalna obsługiwana liczba `999999`,
- niepoprawne wartości spoza zakresu, czyli `-1` i `1000000`.

Dla poprawnych danych test porównuje zwróconą polską nazwę liczby
z oczekiwanym napisem. Dla wartości spoza zakresu sprawdza, czy funkcja
zgłasza wyjątek `ValueError`.

## Poprawki testów i pokrycie kodu

### Poprawki

Plik z testami zawierał pustą zaślepkę `convert_to_polish_name` (`pass`, zwraca `None`), więc testy nie sprawdzały prawdziwej funkcji. Implementację przeniesiono z `tests/black_box/number_converted.py` do `tests/zadanie1/number_converted.py` i zaimportowano ją w `number_converter_tester.py` zamiast zaślepki. Nowych testów nie dopisano.

**Uruchomienie:**

```bash
COVERAGE_CORE=ctrace uv run pytest tests/zadanie1/number_converter_tester.py --noconftest \
  --cov=tests/zadanie1 --cov-branch --cov-context=test --cov-report=term-missing
```

- `--noconftest`: pomija `tests/conftest.py` projektu Mealie, który nie jest potrzebny w tym zadaniu.
- `COVERAGE_CORE=ctrace`: na Pythonie 3.14 domyślny tryb `coverage` nie obsługuje pokrycia osobno dla każdego przypadku (`--cov-context=test`).

**Wynik testów:** 36 przypadków, 34 PASS, 2 FAIL.

| Przypadek | Oczekiwane | Rzeczywiste |
|---|---|---|
| `1000` | `tysiąc` | `jeden tysiąc` |
| `1001` | `tysiąc jeden` | `jeden tysiąc jeden` |

To błąd w implementacji (linia 55 dopisuje „jeden” przed „tysiąc”), nie w testach, dlatego testów nie zmieniano.

### Osiągnięte pokrycie

| Miara | Wynik |
|---|---|
| Linie (`number_converted.py`) | 36 / 37 (97%) |
| Gałęzie | 21 / 22 |
| Niewykonana linia | 25 |

### Przypadek z największym pokryciem

**`999999`**: wykonuje 30 linii, bo przechodzi przez setki, dziesiątki i jedności zarówno w części tysięcy, jak i w reszcie. Najmniej pokrywają `-1` i `1000000` (2 linie, kończą się od razu wyjątkiem) oraz `0` (8 linii).

### Niewykonane linie

Linia 25 (`return ""` w `three_digits_to_words`, gdy `n == 0`) nie została wykonana. **Żaden przypadek testowy jej nie pokryje**: funkcja pomocnicza jest wywoływana tylko dla `thousands > 0` albo `remainder > 0`, więc nigdy nie dostaje zera. To martwy kod, który można usunąć.

Pokrycie linii i gałęzi nie sprawdza części warunku `not (12 <= thousands % 100 <= 14)` w linii 56. Testy nie mają liczby z 12–14 tysiącami, więc warto by dodać np. `12000` → `dwanaście tysięcy` oraz `22000` → `dwadzieścia dwa tysiące`.

### Wnioski

- Testy pokrywają prawie cały kod (97% linii, 21 z 22 gałęzi). Jedyna niepokryta linia jest nieosiągalna.
- Mimo wysokiego pokrycia testy wykryły błąd (`1000` → `jeden tysiąc`). Pokrycie mówi, które linie zostały wykonane, a nie czy wynik jest poprawny.
- Pokrycie linii i gałęzi nie wystarcza dla złożonych warunków: przypadek 12–14 tysięcy przechodzi przez wykonaną gałąź, ale jego część warunku nie jest sprawdzona żadnym testem.
