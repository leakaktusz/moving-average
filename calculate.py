import json
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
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
    
days= get_days()
data=read_json()
rows = parse_dates(data["Inst1"])
rows = sorted(rows, key =lambda row: row["date"])
dates = [row["date"] for row in rows]
prices = [row["price"] for row in rows]
ma = calc_moving_avg(days,prices)

plt.figure(figsize=(10, 6))
plt.plot(dates, prices, label="Price")
plt.plot(dates[days - 1:], ma, label=f"{days}-day moving average")

every_10th = dates[::100]
plt.xticks(every_10th, [d.strftime("%Y-%m-%d") for d in every_10th], rotation=90, fontsize=8)

plt.xlabel("Date")
plt.ylabel("Price")
plt.legend()
plt.tight_layout()
plt.savefig("moving_average.png")
plt.show()