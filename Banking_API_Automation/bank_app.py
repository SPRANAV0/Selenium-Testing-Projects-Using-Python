import math

from flask import Flask, request, jsonify

app = Flask(__name__)

# Demo customer
USERNAME = "rahul"
PASSWORD = "rahul123"
TOKEN = "demo-token-123"

# Demo account
account = {
    "account_id": 101,
    "customer": "Rahul",
    "balance": 50000
}

beneficiaries = []
transactions = []
next_beneficiary_id = 1

# Authentication check
def authenticate():
    auth = request.headers.get("Authorization")
    return auth == "Bearer " + TOKEN


# Request body as a dict; anything else (bad JSON, list, text) becomes {}
def json_body():
    data = request.get_json(silent=True)
    return data if isinstance(data, dict) else {}


# 1. LOGIN API
@app.route("/api/login", methods=["POST"])
def login():

    data = json_body()

    if (data.get("username") == USERNAME and
            data.get("password") == PASSWORD):

        return jsonify({
            "message": "Login successful",
            "token": TOKEN
        }), 200

    return jsonify({
        "message": "Invalid username or password"
    }), 401


# 2. ACCOUNT BALANCE API
@app.route("/api/accounts/<int:account_id>/balance",
           methods=["GET"])
def balance(account_id):

    if not authenticate():
        return jsonify({"message": "Unauthorized"}), 401

    if account_id != account["account_id"]:
        return jsonify({"message": "Account not found"}), 404

    return jsonify({
        "account_id": account_id,
        "balance": account["balance"],
        "currency": "INR"
    }), 200


# 3. ADD BENEFICIARY API
@app.route("/api/beneficiaries", methods=["POST"])
def add_beneficiary():

    if not authenticate():
        return jsonify({"message": "Unauthorized"}), 401

    data = json_body()

    if not data.get("name") or not data.get("account_number"):
        return jsonify({"message": "Missing beneficiary details"}), 400

    global next_beneficiary_id

    beneficiary = {
        "id": next_beneficiary_id,
        "name": data["name"],
        "account_number": data["account_number"]
    }

    beneficiaries.append(beneficiary)
    next_beneficiary_id += 1

    return jsonify(beneficiary), 201


# 4. VIEW BENEFICIARIES API
@app.route("/api/beneficiaries", methods=["GET"])
def get_beneficiaries():

    if not authenticate():
        return jsonify({"message": "Unauthorized"}), 401

    return jsonify({"data": beneficiaries}), 200


# 5. MONEY TRANSFER API
@app.route("/api/transfers", methods=["POST"])
def transfer():

    if not authenticate():
        return jsonify({"message": "Unauthorized"}), 401

    data = json_body()

    beneficiary_id = data.get("beneficiary_id")
    amount = data.get("amount")

    if beneficiary_id is None or amount is None:
        return jsonify({"message": "Missing transfer details"}), 400

    # type() also rejects booleans; NaN and Infinity are floats, so check them
    if (type(amount) not in (int, float)
            or (type(amount) is float and not math.isfinite(amount))
            or amount <= 0):
        return jsonify({"message": "Invalid amount"}), 400

    if type(beneficiary_id) is not int or not any(
            b["id"] == beneficiary_id for b in beneficiaries):
        return jsonify({"message": "Beneficiary not found"}), 404

    if amount > account["balance"]:
        return jsonify({"message": "Insufficient balance"}), 400

    account["balance"] -= amount

    transaction = {
        "transaction_id": len(transactions) + 1,
        "beneficiary_id": beneficiary_id,
        "amount": amount,
        "status": "SUCCESS"
    }

    transactions.append(transaction)

    return jsonify(transaction), 201


# 6. TRANSACTION HISTORY API
@app.route("/api/transactions", methods=["GET"])
def get_transactions():

    if not authenticate():
        return jsonify({"message": "Unauthorized"}), 401

    return jsonify({"data": transactions}), 200


# 7. DELETE BENEFICIARY API
@app.route("/api/beneficiaries/<int:beneficiary_id>",
           methods=["DELETE"])
def delete_beneficiary(beneficiary_id):

    if not authenticate():
        return jsonify({"message": "Unauthorized"}), 401

    for beneficiary in beneficiaries:
        if beneficiary["id"] == beneficiary_id:
            beneficiaries.remove(beneficiary)
            return jsonify({"message": "Beneficiary deleted"}), 200

    return jsonify({"message": "Beneficiary not found"}), 404


if __name__ == "__main__":
    app.run(debug=True, port=5001)