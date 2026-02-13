from flask import Flask, render_template, request
import pandas as pd
import os

app = Flask(__name__)

FILE = "habit_data.csv"

if not os.path.exists(FILE):
    data = {
        "Day": [f"Day {i+1}" for i in range(90)],
        "Coding": [0]*90,
        "Workout": [0]*90,
        "Reading": [0]*90,
        "Meditation": [0]*90
    }
    pd.DataFrame(data).to_csv(FILE, index=False)


@app.route("/", methods=["GET", "POST"])
def index():
    df = pd.read_csv(FILE)

    if request.method == "POST":
        for i in range(90):
            for habit in ["Coding", "Workout", "Reading", "Meditation"]:
                df.loc[i, habit] = 1 if f"{habit}_{i}" in request.form else 0
        df.to_csv(FILE, index=False)

    tables = df.values.tolist()
    columns = df.columns.tolist()

    # Calculate chart data safely
    completed = int(df[["Coding","Workout","Reading","Meditation"]].values.sum())
    total = 90 * 4
    remaining = total - completed

    # Daily totals for line graph
    daily_totals = df[["Coding","Workout","Reading","Meditation"]].sum(axis=1).tolist()
    days = df["Day"].tolist()

    return render_template("index.html",
                           tables=tables,
                           columns=columns,
                           completed=completed,
                           remaining=remaining,
                           daily_totals=daily_totals,
                           days=days)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
