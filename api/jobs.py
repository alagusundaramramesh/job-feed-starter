from pathlib import Path
from flask import Flask, jsonify, request, send_file
from jobfeed.feed import load, search

app = Flask(__name__)
ROOT = Path(__file__).resolve().parent.parent
JOBS_PATH = ROOT / "data" / "jobs.json"

@app.get("/")
def home():
    return send_file(ROOT / "index.html")

@app.get("/jobs")
@app.get("/api/jobs")
def jobs_endpoint():
    jobs = load(JOBS_PATH)
    city = request.args.get("city")
    q = request.args.get("q")
    return jsonify(search(jobs, city=city, role_contains=q))
