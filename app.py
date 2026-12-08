import os
from flask import Flask, jsonify, request
from jobfeed.feed import load, search

app = Flask(__name__)
JOBS = load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "jobs.json"))

@app.get("/jobs")
def jobs():
    return jsonify(search(JOBS, city=request.args.get("city"), role_contains=request.args.get("q")))

if __name__ == "__main__":
    app.run(port=5000)
