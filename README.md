# solo-habit-app

A web app to track four daily habits (coding, workout, reading, meditation) for 90 days.

## Features

- Tick habits for each day and save them
- Pie chart of completed and remaining habits
- Line chart of the total for each day

## How it works

1. Flask shows the 90-day table in the browser.
2. Saving the form sends the ticked boxes to the server.
3. Pandas writes them to `habit_data.csv`.
4. Chart.js draws the charts from the saved data.

## Run it

```
git clone https://github.com/suresh-c-dev/solo-habit-app.git
cd solo-habit-app
pip install -r requirements.txt
python app.py
```

Open http://localhost:5000

## Known bug

Ticks are saved on the wrong day. Fix pending.

## Limitations

- One user only, with no login
- Data is in a CSV file, not a database
- Runs in debug mode, so use it only on your own computer

## Built with

Python, Flask, Pandas, Chart.js
