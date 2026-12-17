
from pathlib import Path

import pandas as pd
from flask import Flask, jsonify, render_template, request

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


@app.route("/api/monthly")
def monthly():
    """Return healthcare statistics for a selected month."""
    data = load_healthcare_data()
    selected_month = request.args.get("month", "").strip()

    month_data = data[
        data["month"].str.lower() == selected_month.lower()
    ]

    if month_data.empty:
        return jsonify({
            "error": "Please provide a valid month from January to December."
        }), 400

    row = month_data.iloc[0]

    return jsonify({
        "month": row["month"],
        "total_visits": int(row["total_visits"]),
        "emergency_visits": int(row["emergency_visits"]),
        "average_wait_minutes": int(row["avg_wait_minutes"]),
        "readmission_rate": float(row["readmission_rate"]),
        "satisfaction_score": int(row["satisfaction_score"]),
    })


@app.route("/api/insights")
def insights():
    """Identify notable monthly healthcare measurements."""
    data = load_healthcare_data()

    highest_satisfaction = data.loc[
        data["satisfaction_score"].idxmax()
    ]

    longest_wait = data.loc[
        data["avg_wait_minutes"].idxmax()
    ]

    highest_readmission = data.loc[
        data["readmission_rate"].idxmax()
    ]

    return jsonify({
        "highest_satisfaction": {
            "month": highest_satisfaction["month"],
            "value": int(highest_satisfaction["satisfaction_score"]),
        },
        "longest_wait": {
            "month": longest_wait["month"],
            "value": int(longest_wait["avg_wait_minutes"]),
        },
        "highest_readmission": {
            "month": highest_readmission["month"],
            "value": float(highest_readmission["readmission_rate"]),
        },
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
