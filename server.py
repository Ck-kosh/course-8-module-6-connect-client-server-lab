from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# In-memory event storage for the lab
events = [
    {"id": 1, "title": "Community Meetup"},
    {"id": 2, "title": "Coding Workshop"},
]


@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "Welcome to the event catalog"})


@app.route("/events", methods=["GET"])
def get_events():
    return jsonify(events)


@app.route("/events", methods=["POST"])
def create_event():
    data = request.get_json(silent=True) or {}
    title = data.get("title")

    if not title:
        return jsonify({"error": "Title is required"}), 400

    new_event = {"id": len(events) + 1, "title": title}
    events.append(new_event)
    return jsonify(new_event), 201


if __name__ == "__main__":
    app.run(debug=True)
