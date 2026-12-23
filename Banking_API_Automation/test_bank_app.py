"""API tests for bank_app.py. Start the app first:  python bank_app.py
Then run:  python -m pytest test_bank_app.py -v
"""
import pytest
import requests

BASE_URL = "http://127.0.0.1:5001/api"
HEADERS = {"Authorization": "Bearer demo-token-123"}


def get(path, headers=HEADERS):
    return requests.get(BASE_URL + path, headers=headers, timeout=5)


def post(path, body=None, headers=HEADERS, **kwargs):
    return requests.post(BASE_URL + path, json=body, headers=headers,
                         timeout=5, **kwargs)


def current_balance():
    return get("/accounts/101/balance").json()["balance"]


@pytest.fixture
def beneficiary_id():
    response = post("/beneficiaries",
                    {"name": "Priya", "account_number": "1234567890"})
    assert response.status_code == 201
    new_id = response.json()["id"]
    yield new_id
    requests.delete(f"{BASE_URL}/beneficiaries/{new_id}",
                    headers=HEADERS, timeout=5)


# ---------- GET balance (your original check) ----------
def test_get_balance():
    response = get("/accounts/101/balance")
    assert response.status_code == 200
    data = response.json()
    assert data["account_id"] == 101
    assert data["currency"] == "INR"
    assert isinstance(data["balance"], (int, float))


# ---------- POST /login ----------
def test_login_success():
    response = post("/login", {"username": "rahul", "password": "rahul123"},
                    headers={})
    assert response.status_code == 200
    assert response.json()["token"] == "demo-token-123"


@pytest.mark.parametrize("body", [
    {"username": "rahul", "password": "wrong"},
    {},
    [1, 2],
])
def test_login_rejected(body):
    assert post("/login", body, headers={}).status_code == 401


def test_login_non_json_body():
    response = requests.post(BASE_URL + "/login", data="hello", timeout=5)
    assert response.status_code == 401


# ---------- POST /beneficiaries ----------
def test_add_beneficiary(beneficiary_id):
    saved = get("/beneficiaries").json()["data"]
    assert any(b["id"] == beneficiary_id for b in saved)


def test_add_beneficiary_missing_details():
    assert post("/beneficiaries", {"name": "Priya"}).status_code == 400


def test_add_beneficiary_unauthorized():
    response = post("/beneficiaries",
                    {"name": "Priya", "account_number": "1"}, headers={})
    assert response.status_code == 401


def test_beneficiary_ids_stay_unique_after_delete():
    def add():
        return post("/beneficiaries",
                    {"name": "T", "account_number": "1"}).json()["id"]

    def delete(i):
        requests.delete(f"{BASE_URL}/beneficiaries/{i}",
                        headers=HEADERS, timeout=5)

    first, second = add(), add()
    delete(first)
    third = add()
    assert third != second
    delete(second)
    delete(third)


# ---------- POST /transfers ----------
def test_transfer_success(beneficiary_id):
    before = current_balance()
    response = post("/transfers",
                    {"beneficiary_id": beneficiary_id, "amount": 100})
    assert response.status_code == 201
    assert response.json()["status"] == "SUCCESS"
    assert current_balance() == before - 100


@pytest.mark.parametrize("amount", ["0", "-5", '"100"', "true",
                                    "NaN", "Infinity"])
def test_transfer_invalid_amount(beneficiary_id, amount):
    before = current_balance()
    # Raw JSON, because requests refuses to encode NaN and Infinity
    body = f'{{"beneficiary_id": {beneficiary_id}, "amount": {amount}}}'
    response = requests.post(
        BASE_URL + "/transfers", data=body, timeout=5,
        headers={**HEADERS, "Content-Type": "application/json"})
    assert response.status_code == 400
    assert current_balance() == before


def test_transfer_insufficient_balance(beneficiary_id):
    before = current_balance()
    response = post("/transfers", {"beneficiary_id": beneficiary_id,
                                   "amount": before + 1})
    assert response.status_code == 400
    assert current_balance() == before


@pytest.mark.parametrize("bad_id", [999999, True, "1"])
def test_transfer_unknown_beneficiary(bad_id):
    response = post("/transfers", {"beneficiary_id": bad_id, "amount": 10})
    assert response.status_code == 404
