import io

from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import FileResponse, Response
from matplotlib.figure import Figure

from calculate import read_json, get_clean_rows, calc_moving_avg, draw_plot

app = FastAPI()
data = read_json()


# Returns the rows of one instrument, or an error if the input is wrong
def get_rows(name, window):
    if name not in ("Inst1", "Inst2"):
        raise HTTPException(404, "Unknown instrument")
    rows = get_clean_rows(data, name)
    if window > len(rows):
        raise HTTPException(400, "Window is larger than the number of prices")
    return rows


# The web page
@app.get("/", include_in_schema=False)
def home():
    return FileResponse("index.html")


# The moving average as JSON
@app.get("/instruments/{name}/moving-average")
def moving_average(name: str, window: int = Query(20, ge=1)):
    rows = get_rows(name, window)
    ma = calc_moving_avg(window, [r["price"] for r in rows]).tolist()
    dates = [r["date"].date() for r in rows[window - 1:]]
    return [{"date": d, "moving_average": m} for d, m in zip(dates, ma)]


# The plot as a PNG image
@app.get("/instruments/{name}/plot")
def plot(name: str, window: int = Query(20, ge=1)):
    rows = get_rows(name, window)
    fig = Figure(figsize=(10, 6))
    draw_plot(fig, rows, window)
    image = io.BytesIO()
    fig.savefig(image, format="png")
    return Response(image.getvalue(), media_type="image/png")
