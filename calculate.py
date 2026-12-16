import argparse
import json
import numpy as np
from datetime import datetime


def read_json():
    data=""
    with open("data/input_data.json", encoding= "utf-8") as f:
        data=json.load(f)
    #print(data)
    return data
    
# Reads the instrument and the days from the command, e.g. "python calculate.py Inst2 50"
def get_arguments():
    parser = argparse.ArgumentParser(description="Plot daily prices with a moving average")
    parser.add_argument("instrument", choices=["Inst1", "Inst2"])
    parser.add_argument("days", type=int, help="window size of the moving average")
    return parser.parse_args()

def calc_moving_avg(days, data):
    return np.convolve(data, np.ones(days)/days, mode="valid")

def parse_dates(rows):
    good = []
    for row in rows:
        if row["price"] is None:
            print("Skipped missing price:", row)
            continue
        try:
            date = datetime.strptime(row["date"], "%Y-%m-%d")
        except ValueError:
            print("Skipped invalid date:", row)
            continue
        good.append({"date": date, "price": row["price"]})
    return good

def get_clean_rows(data, instrument):
    rows = parse_dates(data[instrument])
    return sorted(rows, key=lambda row: row["date"])

# Draws the plot on an empty figure. Used by the command line and by the API
def draw_plot(fig, rows, days):
    dates = [row["date"] for row in rows]
    prices = [row["price"] for row in rows]
    ma = calc_moving_avg(days, prices)

    ax = fig.subplots()
    ax.plot(dates, prices, label="Price")
    ax.plot(dates[days - 1:], ma, label=f"{days}-day moving average")

    label_dates = dates[::100]
    ax.set_xticks(label_dates, [d.strftime("%Y-%m-%d") for d in label_dates], rotation=90, fontsize=8)

    ax.set_xlabel("Date")
    ax.set_ylabel("Price")
    ax.legend()
    fig.tight_layout()


# Runs only with "python calculate.py", not when main.py imports this file
if __name__ == "__main__":
    import matplotlib.pyplot as plt
    args = get_arguments()
    data = read_json()
    rows = get_clean_rows(data, args.instrument)
    if args.days < 1 or args.days > len(rows):
        raise SystemExit(f"Days must be between 1 and {len(rows)}")

    fig = plt.figure(figsize=(10, 6))
    draw_plot(fig, rows, args.days)
    plt.savefig("moving_average.png")
    plt.show()


