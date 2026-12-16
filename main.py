from fastapi import FastAPI, HTTPException, Query
from calculate import read_json, get_clean_rows, calc_moving_avg

app = FastAPI()
data = read_json()


@app.get("/instruments/{name}/moving-average")

def moving_average(name: str, window: int = Query(20, ge=1)):
    if name not in ("Inst1", "Inst2"):
        raise HTTPException(404, "Unknown instrument")
    rows = get_clean_rows(data, name)
    if window > len(rows):
        raise HTTPException(400, "Window is larger than the number of prices")
    ma = calc_moving_avg(window, [r["price"] for r in rows]).tolist()
    dates = [r["date"].date() for r in rows[window - 1:]]
    return [{"date": d, "moving_average": m} for d, m in zip(dates, ma)]