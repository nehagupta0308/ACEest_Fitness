from flask import Flask, request, jsonify

app = Flask(__name__)

# In-memory storage for workouts
workouts = []

@app.route("/", methods=["GET"])
def home():
    return {"message": "Welcome to ACEest Fitness and Gym!"}

@app.route("/add_workout", methods=["POST"])
def add_workout():
    data = request.get_json() or {}
    workout = data.get("workout")
    duration = data.get("duration")

    if not workout or duration is None:
        return jsonify({"error": "Workout and duration are required"}), 400

    try:
        duration = int(duration)
        if duration <= 0:
            return jsonify({"error": "Duration must be a positive number"}), 400
        workouts.append({"workout": workout, "duration": duration})
        return jsonify({"message": f"{workout} added successfully!"}), 201
    except (ValueError, TypeError):
        return jsonify({"error": "Duration must be a number"}), 400

@app.route("/workouts", methods=["GET"])
def view_workouts():
    if not workouts:
        return jsonify({"message": "No workouts logged yet"}), 200
    return jsonify({"workouts": workouts}), 200

if __name__ == "__main__":
    # Bind to all interfaces for Docker, default port 5000
    app.run(host="0.0.0.0", port=5000, debug=True)
