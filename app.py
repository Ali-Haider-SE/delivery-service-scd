from flask import Flask, request, jsonify
from fee import calculate_fee

app = Flask(__name__)

# API Key
API_KEY = "scd-secret-key"

# In-memory quote storage
quotes = []
next_id = 1


@app.route("/quotes", methods=["POST"])
def create_quote():
    global next_id

    # Check API Key
    provided_key = request.headers.get("X-API-Key")

    if provided_key != API_KEY:
        return jsonify({"error": "Unauthorized: Invalid or missing API key"}), 401

    # Get JSON data
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "JSON body is required"}), 400

    kind = data.get("kind")
    quantity = data.get("quantity")

    # Validate quantity
    if isinstance(quantity, bool) or not isinstance(quantity, int) or quantity <= 0:
        return jsonify({"error": "Quantity must be a positive integer"}), 400

    # Calculate fee using Question 1 function
    try:
        total_fee = calculate_fee(kind, quantity)
    except ValueError as error:
        return jsonify({"error": str(error)}), 400

    # Save quote in memory
    quote = {
        "id": next_id,
        "kind": kind,
        "quantity": quantity,
        "fee": total_fee
    }

    quotes.append(quote)
    next_id += 1

    return jsonify(quote), 201


@app.route("/quotes", methods=["GET"])
def get_quotes():
    return jsonify(quotes), 200


if __name__ == "__main__":
    app.run(debug=True)