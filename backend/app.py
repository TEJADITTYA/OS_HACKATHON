from flask import Flask, jsonify, request
from flask_cors import CORS

from process_monitor import get_processes
from scheduler import fcfs, sjf, round_robin

app = Flask(__name__)
CORS(app)


@app.route("/")
def home():
    return {"message": "Process Scheduler API running 🚀"}


@app.route("/processes", methods=["GET"])
def processes():
    return jsonify(get_processes())


@app.route("/schedule", methods=["POST"])
def schedule():
    data = request.json
    processes = data.get("processes", [])
    algorithm = data.get("algorithm", "fcfs")
    quantum = data.get("quantum", 2)

    if algorithm == "fcfs":
        result = fcfs.run(processes)
    elif algorithm == "sjf":
        result = sjf.run(processes)
    elif algorithm == "rr":
        result = round_robin.run(processes, quantum)
    else:
        return {"error": "Invalid algorithm"}, 400

    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True)