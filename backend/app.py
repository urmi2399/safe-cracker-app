from flask import Flask, request, jsonify
from flask_cors import CORS
from crack_safe import crack_safe

app = Flask(__name__)
CORS(app)


def validate_combo(value):
    if not isinstance(value, str):
        return "actual_combination must be a string"
    if len(value) != 10:
        return "actual_combination must be exactly 10 digits long"
    if not value.isdigit():
        return "actual_combination must contain only digits (0-9)"
    return None


@app.get("/health")
def health():
    return jsonify({"ok": True})


@app.post("/api/crack_safe/")
def api_crack_safe():
    data = request.get_json(silent=True) or {}
    actual = data.get("actual_combination")

    err = validate_combo(actual)
    if err:
        return jsonify({"error": err}), 400

    attempts, time_taken = crack_safe(actual)

    return jsonify({
        "attempts": int(attempts),
        "time_taken": round(float(time_taken), 6),
        "time_taken_ms": round(float(time_taken) * 1000, 3)
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
