# Honors Program: demand forecasting for inventory optimization

Semester 1: classical forecasting methods and inventory theory. No machine learning.

| Path | Contents |
|---|---|
| `notebooks/01_m5_baseline_forecasts.ipynb` | Computing deliverable: Walmart M5 data, description, ten series, test window, naive / seasonal naive / exponential smoothing (hand-coded from Ch. 20 and checked against `statsmodels`), MAE / MAPE / RMSE |
| `docs/article_cards/` | One-page cards for the three assigned articles |
| `docs/data_sources.md` | One page on three possible data sources |
| `docs/research_question.md` | First attempt at a research question, in one sentence |

## Running the notebook
```
pip install -r requirements.txt
jupyter nbconvert --to notebook --execute --inplace notebooks/01_m5_baseline_forecasts.ipynb
```
It downloads the data (~50 MB) to `data/raw/` on the first run and takes about a minute.

The six hand-solved textbook problems are submitted separately as scans.
