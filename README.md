# Moving average of daily prices

A small Python application that calculates the moving average of daily prices
for two instruments. You choose the instrument and the window size in days, and
get the result from the command line, on a web page or from a REST API.

![Daily prices with a moving average](moving_average.png)

## Setup

Requires Python 3.11 or newer (tested with 3.11.2).

```
git clone https://github.com/leakaktusz/moving-average.git
cd moving-average
python -m pip install -r requirements.txt
```

This installs NumPy, Matplotlib, FastAPI and Uvicorn. Run all commands from the
project folder.

## How to use it

### Command line

Give the instrument (`Inst1` or `Inst2`) and the number of days:

```
python calculate.py Inst2 50
```

This prints the rows that were skipped, opens the plot in a window and saves it
as `moving_average.png`.

### Web page

```
python -m uvicorn main:app
```

Open http://localhost:8000 and choose the instrument and the number of days.
The "Save plot" button downloads the plot.

### REST API

The same server also has these addresses:

| Address | Returns |
|---|---|
| `/instruments/Inst1/moving-average?window=20` | Dates and averages as JSON |
| `/instruments/Inst1/plot?window=20` | The plot as a PNG image |
| `/docs` | A page for testing the API |

The first two results of the first address:

```
{"date": "2023-04-07", "moving_average": 99.49199999999999}
{"date": "2023-04-10", "moving_average": 99.2735}
```

The window is 20 if you leave it out. An unknown instrument returns error 404, a
window larger than the number of prices 400, and a window that is not a whole
number of at least 1 returns 422.

## Assumptions

- "Moving average" means a simple trailing average: the price of that day and the
  prices before it, all with the same weight.
  
## Files

- `calculate.py`: reads and cleans the data, calculates the moving average, draws
  the plot, and contains the command-line version
- `main.py`: the REST API, which also serves the web page
- `index.html`: the web page
- `data/input_data.json`: the prices



## Unfinished work and next steps

1. Add unit tests for the cleaning and the moving average, and run them with
   GitHub Actions on every push.
2. Read the instrument names from the file. They are written in the code now, so
   a third instrument would need a code change.
4. Show the skipped rows on the web page and in the API, not only in the terminal.
5. Clean the data once when the server starts instead of on every request.

## Tools

- **Python** for all data processing
- **NumPy** for the moving average (`np.convolve`)
- **Matplotlib** for the plots
- **FastAPI** for the REST API and for checking its input, and **Uvicorn** to run it
- **HTML and JavaScript** for the web page, without a framework
- **Claude Code** (AI assistant) to generate the index.html, comments, and most of this README. 
