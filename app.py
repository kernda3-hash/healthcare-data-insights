from pathlib import Path

import pandas as pd
from flask import Flask, jsonify, render_template

app = Flask(__name__, template_folder="app/templates", static_folder="app/static")

DATA_FILE = Path(__file__).parent / "app" / "data" / "healthcare_data.csv"


def load_healthcare_data():
    """Load the synthetic healthcare dataset."""
    return pd.read_csv(DATA_FILE)


def calculate_summary(data):
    """Calculate summary statistics for the dashboard."""
    return {
        "total_visits": int(data["total_visits"].sum()),
        "total_emergency_visits": int(data["emergency_visits"].sum()),
        "average_wait_minutes": round(float(data["avg_wait_minutes"].mean()), 1),
        "average_readmission_rate": round(float(data["readmission_rate"].mean()), 1),
        "average_satisfaction": round(float(data["satisfaction_score"].mean()), 1),
    }


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/summary")
def summary():
    data = load_healthcare_data()
    return jsonify(calculate_summary(data))


@app.route("/api/trends")
def trends():
    data = load_healthcare_data()

    return jsonify({
        "months": data["month"].tolist(),
        "total_visits": data["total_visits"].tolist(),
        "emergency_visits": data["emergency_visits"].tolist(),
        "average_wait_minutes": data["avg_wait_minutes"].tolist(),
        "readmission_rate": data["readmission_rate"].tolist(),
        "satisfaction_score": data["satisfaction_score"].tolist(),
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

