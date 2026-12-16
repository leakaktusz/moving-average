import json
import numpy as np
from datetime import datetime


def read_json():
    data=""
    with open("data/input_data.json", encoding= "utf-8") as f:
        data=json.load(f)
    #print(data)
    return data
    
def get_days():
    n= int(input("Enter a number: "))

    return n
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


# Runs only with "python calculate.py", not when main.py imports this file
if __name__ == "__main__":
    import matplotlib.pyplot as plt 
    days = get_days()
    data = read_json()
    rows = get_clean_rows(data, "Inst1")
    dates = [row["date"] for row in rows]
    prices = [row["price"] for row in rows]
    ma = calc_moving_avg(days, prices)

    plt.figure(figsize=(10, 6))
    plt.plot(dates, prices, label="Price")
    plt.plot(dates[days - 1:], ma, label=f"{days}-day moving average")

    label_dates = dates[::100]
    plt.xticks(label_dates, [d.strftime("%Y-%m-%d") for d in label_dates], rotation=90, fontsize=8)

    plt.xlabel("Date")
    plt.ylabel("Price")
    plt.legend()
    plt.tight_layout()
    plt.savefig("moving_average.png")
    plt.show()


