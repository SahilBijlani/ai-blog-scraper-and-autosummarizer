# src/api/app.py
import os
from flask import (
    Flask,
    jsonify,
    render_template,
    abort,
    redirect,
    url_for,
)

from src.publisher.sqlite_publisher import get_summary, list_summaries

app = Flask(__name__, template_folder="templates")

# --------------------------------------------------
# Load environment variables (Render / Prod friendly)
# --------------------------------------------------
app.config.from_prefixed_env()

# Absolute base URL (CRITICAL for email links)
app.config["BASE_URL"] = os.getenv(
    "BASE_URL", "http://127.0.0.1:8000"
)

app.secret_key = os.getenv("FLASK_SECRET_KEY", "dev_secret")


# --------------------------------------------------
# Health check
# --------------------------------------------------
@app.route("/health")
def health():
    return jsonify({"status": "ok"})


# --------------------------------------------------
# Home / Recent summaries
# --------------------------------------------------
@app.route("/")
def index():
    items = list_summaries(limit=50)
    return render_template(
        "index.html",
        items=items,
        base_url=app.config["BASE_URL"],
    )


# --------------------------------------------------
# Canonical public link for sharing all blogs
# --------------------------------------------------
@app.route("/share/all")
@app.route("/recent-blogs")
def share_all():
    return redirect(url_for("index", _external=True))


# --------------------------------------------------
# Single summary page
# --------------------------------------------------
@app.route("/summaries/<doc_id>")
def summary_page(doc_id):
    doc = get_summary(doc_id)
    if not doc:
        abort(404)
    return render_template(
        "summary.html",
        data=doc,
        base_url=app.config["BASE_URL"],
    )


# --------------------------------------------------
# Run (local only)
# --------------------------------------------------
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
