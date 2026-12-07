import os
from flask import Flask, jsonify, request
from jobfeed.feed import load, search

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "jobs.json")

def create_app(jobs=None):
    app = Flask(__name__)
    all_jobs = jobs if jobs is not None else load(DATA)

    @app.get("/jobs")
    def jobs_endpoint():
        fresher = request.args.get("fresher", "true").strip().lower() not in ("false", "0", "no")
        result = search(all_jobs, city=request.args.get("city"),
                        role_contains=request.args.get("q"), fresher_only=fresher)
        resp = jsonify(result)
        resp.headers["Access-Control-Allow-Origin"] = "*"
        return resp

    @app.get("/")
    def index():
        return jsonify({"endpoints": ["/jobs?city=Pune&q=analyst"]})

    return app

app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8000)))