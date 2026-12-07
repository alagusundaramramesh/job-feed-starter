from pathlib import Path
from flask import Flask, jsonify, request
from jobfeed.feed import load, search

app = Flask(__name__)
JOBS_PATH = Path(__file__).resolve().parent.parent / "data" / "jobs.json"

@app.route("/", defaults={"path": ""})
@app.route("/<path:path>")
def jobs_endpoint(path):
    jobs = load(JOBS_PATH)
    city = request.args.get("city")
    q = request.args.get("q")
    return jsonify(search(jobs, city=city, role_contains=q))