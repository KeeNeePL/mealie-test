"""
Zajęcia 8 — Zadanie 1: testy automatyczne weryfikujące poprawkę błędu BR-01.

Błąd BR-01 (wykryty w KM1 jako B-05 w testach czarnoskrzynkowych oraz 1b-krok2
w testach integracyjnych):
- wysłanie pustego tekstu ("") lub samych białych znaków do parsera `brute`
  powodowało nieobsłużony wyjątek IndexError (HTTP 500 Internal Server Error),
- jedna pusta linia w liście składników (POST /api/parser/ingredients) wywalała
  całe żądanie błędem HTTP 500,
- funkcja `parse_amount("")` rzucała IndexError zamiast zwrócić (0.0, "", "").

Na wersji PRZED poprawką wszystkie poniższe testy nie przechodzą (FAILED).
Na wersji PO poprawce wszystkie testy przechodzą (PASSED).

Uruchomienie:
    .venv\\Scripts\\python -m pytest tests\\zajecia8\\test_br01_fix.py -vv
"""

import pytest
from fastapi.testclient import TestClient

from mealie.app import app
from mealie.services.parser_services.brute.process import parse_amount
from tests.utils import api_routes
from tests.utils.fixture_schemas import TestUser


@pytest.fixture()
def klient_http(api_client: TestClient) -> TestClient:
    """Klient HTTP zwracający odpowiedź 500 zamiast rzucać wyjątek Pythona w teście."""
    return TestClient(app, raise_server_exceptions=False)


def test_parse_amount_pusty_tekst_zwraca_pusta_krotke():
    """Jednostkowy test funkcji parse_amount('') — przypadek B-05 z KM1."""
    wynik = parse_amount("")
    assert wynik == (0.0, "", "")


@pytest.mark.parametrize(
    "tekst",
    [
        pytest.param("", id="pusty-string"),
        pytest.param("   ", id="same-spacje"),
        pytest.param("\t\n", id="biale-znaki"),
    ],
)
def test_parser_ingredient_odrzuca_pusty_i_bialy_tekst(
    klient_http: TestClient,
    unique_user_fn_scoped: TestUser,
    tekst: str,
):
    """
    POST /api/parser/ingredient z pustym lub białym tekstem powinien zwrócić
    HTTP 422 (błąd walidacji), a nie HTTP 500 (IndexError).
    """
    r = klient_http.post(
        api_routes.parser_ingredient,
        json={"parser": "brute", "ingredient": tekst},
        headers=unique_user_fn_scoped.token,
    )

    assert r.status_code == 422, f"Oczekiwano 422, otrzymano {r.status_code}: {r.text}"
    assert "ingredient must not be empty or whitespace" in r.text


def test_parser_ingredients_nie_wywala_500_dla_pustej_linii(
    klient_http: TestClient,
    unique_user_fn_scoped: TestUser,
):
    """
    POST /api/parser/ingredients z pustą linią wśród poprawnych składników
    nie powinien przerywać parsowania błędem 500.
    """
    r = klient_http.post(
        api_routes.parser_ingredients,
        json={
            "parser": "brute",
            "ingredients": ["2 cups flour", "", "   ", "1 tsp salt"],
        },
        headers=unique_user_fn_scoped.token,
    )

    assert r.status_code == 200, f"Oczekiwano 200, otrzymano {r.status_code}: {r.text}"
    wyniki = r.json()
    assert len(wyniki) == 4

    # Poprawne składniki zostały rozpoznane (ilość, jednostka i produkt)
    assert wyniki[0]["ingredient"]["quantity"] == pytest.approx(2.0)
    assert wyniki[0]["ingredient"]["unit"]["name"] == "cups"
    assert wyniki[0]["ingredient"]["food"]["name"] == "flour"
    assert wyniki[3]["ingredient"]["quantity"] == pytest.approx(1.0)
    assert wyniki[3]["ingredient"]["unit"]["name"] == "tsp"
    assert wyniki[3]["ingredient"]["food"]["name"] == "salt"

    # Puste linie zwróciły bezpieczny pusty wynik (quantity == 0) bez awarii
    for idx in (1, 2):
        assert wyniki[idx]["ingredient"]["quantity"] == pytest.approx(0.0)
