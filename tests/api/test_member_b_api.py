import json
from pathlib import Path

import pytest

KEYWORDS = json.loads((Path(__file__).parents[2] / "data" / "search_keywords.json").read_text(encoding="utf-8"))


@pytest.mark.api
@pytest.mark.regression
def test_products_list_has_typed_pagination_and_product_fields(api):
    """Goal: validate GET /products response contract.
    Precondition: none. Expected: 200 JSON pagination and typed, usable product fields."""
    response = api.get("/products", params={"page": 1})
    assert response.status == 200, response.text()
    assert "application/json" in response.headers.get("content-type", "")
    body = response.json()
    assert isinstance(body, dict)
    for key in ("current_page", "data", "per_page", "total", "last_page"):
        assert key in body, f"missing {key} in {body}"
    assert isinstance(body["data"], list) and body["data"]
    assert isinstance(body["current_page"], int) and body["current_page"] == 1
    assert isinstance(body["per_page"], int) and body["per_page"] > 0
    for product in body["data"]:
        assert isinstance(product["id"], (int, str))
        assert isinstance(product["name"], str) and product["name"].strip()
        assert isinstance(product["price"], (int, float)) and product["price"] > 0


@pytest.mark.api
@pytest.mark.regression
def test_product_detail_matches_product_list(api):
    """Goal: validate GET /products/{id} and its JSON fields.
    Precondition: a product is available in the catalogue. Expected: its detail has matching id/name and a positive price."""
    listed = api.get("/products", params={"page": 1})
    assert listed.status == 200, listed.text()
    product = listed.json()["data"][0]
    response = api.get(f"/products/{product['id']}")
    assert response.status == 200, response.text()
    detail = response.json()
    assert isinstance(detail, dict)
    assert str(detail["id"]) == str(product["id"])
    assert detail["name"] == product["name"]
    assert isinstance(detail["price"], (float, int)) and detail["price"] > 0


@pytest.mark.api
@pytest.mark.regression
@pytest.mark.parametrize("case", KEYWORDS, ids=[item["keyword"] for item in KEYWORDS])
def test_product_search_returns_names_matching_json_case(api, case):
    """Goal: data-driven GET /products/search query contract.
    Precondition: search cases are loaded from data/search_keywords.json. Expected: every returned product name contains its case term."""
    response = api.get("/products/search", params={"q": case["keyword"]})
    assert response.status == 200, response.text()
    body = response.json()
    assert isinstance(body, dict) and isinstance(body.get("data"), list)
    assert body["data"], f"no results for {case['keyword']}"
    assert all(isinstance(item.get("name"), str) for item in body["data"])
    assert all(case["must_contain"] in item["name"].lower() for item in body["data"])


@pytest.mark.api
@pytest.mark.regression
def test_missing_product_returns_json_404(api):
    """Goal: verify missing product error contract.
    Precondition: none. Expected: GET /products/999999999 returns HTTP 404 with a JSON error object."""
    response = api.get("/products/999999999")
    assert response.status == 404, response.text()
    assert "application/json" in response.headers.get("content-type", "")
    body = response.json()
    assert isinstance(body, dict) and body


@pytest.mark.api
@pytest.mark.regression
def test_register_empty_payload_returns_422_field_errors(api):
    """Goal: validate server-side registration input errors.
    Precondition: none. Expected: empty POST /users/register is rejected with field-level JSON errors."""
    response = api.post("/users/register", data={})
    assert response.status == 422, response.text()
    errors = response.json()
    assert isinstance(errors, dict)
    assert "email" in errors and "password" in errors
    assert all(isinstance(errors[field], list) for field in ("email", "password"))


@pytest.mark.api
@pytest.mark.regression
def test_current_user_requires_bearer_token(api):
    """Goal: verify protected profile rejects unauthenticated access.
    Precondition: no Authorization header. Expected: GET /users/me returns HTTP 401 JSON error."""
    response = api.get("/users/me")
    assert response.status == 401, response.text()
    body = response.json()
    assert isinstance(body, dict) and body


@pytest.mark.api
@pytest.mark.regression
def test_current_user_bearer_token_returns_fixture_account(api, auth_headers, test_user):
    """Goal: verify Bearer auth against a disposable fixture-created account.
    Precondition: test_user fixture registered and logged in the account. Expected: own profile returned with matching email."""
    response = api.get("/users/me", headers=auth_headers)
    assert response.status == 200, response.text()
    body = response.json()
    assert isinstance(body, dict)
    assert body["email"] == test_user["email"]
    assert str(body["id"]) == str(test_user["id"])
