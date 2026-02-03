from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Allows frontend to connect

@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Voter Eligibility API is running"
    })


@app.route("/check_eligibility", methods=["POST"])
def check_eligibility():
    data = request.get_json()

    name = data.get("name")
    age = data.get("age")
    citizenship = data.get("citizenship")

    if not name or not age or not citizenship:
        return jsonify({
            "status": "error",
            "message": "Missing required fields"
        }), 400

    if age >= 18 and citizenship.lower() == "indian":
        return jsonify({
            "status": "success",
            "eligible": True,
            "message": f"{name} is eligible to vote"
        })
    else:
        return jsonify({
            "status": "success",
            "eligible": False,
            "message": f"{name} is NOT eligible to vote"
        })


if __name__ == "__main__":
    app.run(debug=True)
