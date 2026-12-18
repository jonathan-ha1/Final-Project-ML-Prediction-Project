# Forecasting Next Week's S&P 500 Volatility

**ECON 3916 Applied Machine Learning for Economists · Final Project · Jonathan Ha**

| | |
|---|---|
| **Live dashboard** | https://final-project-ml-prediction-project-fvrba7mjyqxzdgshcscaun.streamlit.app/ |
| **Video (3 min)** | https://youtu.be/d2zoWf74lj4 |
| **Report and AI appendix** | Submitted as PDFs on Canvas |

## The Question

How well can next week's realized volatility of the S&P 500 be predicted from this week's realized volatility and the VIX, and is that forecast good enough for a portfolio manager to act on when deciding how much stock risk to hold?

Realized volatility is how much the market moved during a week, written as a yearly percent, and the VIX is the market's own guess of how much stocks will move over the next month, based on options prices. This is a prediction question and not a causal one, so the project forecasts weeks that have not happened yet and makes no claim that the VIX causes the market to move.

## Headline Result

| Model | CV RMSE | CV SD | Test RMSE | 95% interval |
|---|---|---|---|---|
| **Linear regression (chosen)** | 0.471 | 0.050 | **0.498** | **0.462 to 0.529** |
| Random forest | 0.491 | 0.054 | 0.532 | 0.495 to 0.568 |

Errors are RMSE on the log of volatility, where lower is better. Each forecast comes with a 90 percent range that runs from about 0.38 to 2.38 times the prediction, and on held-out test weeks real volatility landed inside that range 95.2 percent of the time.

**Recommendation:** cut stock exposure when the forecast for next week rises above about 18 percent, which is higher than three out of four weeks since 1990, and return to normal once it drops back below. The forecast should always be read with its range.

**When it fails:** the model reacts late to sudden shocks the VIX does not see coming. In the week after March 6, 2020, real volatility hit 131 percent while the model predicted only about 30. A firm using it should track how often real volatility lands outside the range and retrain the model if that happens much more than 10 percent of the time.

## Data

- **S&P 500 daily closing prices** from Yahoo Finance (ticker `^GSPC`)
- **VIX daily close** from the Federal Reserve Bank of St. Louis FRED database (series `VIXCLS`)

Both were downloaded on December 9, 2026, and cover January 1990 to December 2026. Daily log returns were turned into a weekly standard deviation scaled to a yearly percent, which gives 1,927 weeks. Three weeks were dropped because they could not be computed, which were the week of September 11, 2001, when the market had only one trading day, the week before it, and the last week in the data, which has no next week yet. That leaves 1,924 weeks.

## Method

- **Target:** next week's realized volatility, predicted on the log scale since the raw numbers are heavily skewed
- **Inputs:** this week's realized volatility and this week's average VIX, both logged
- **Split:** by date, training on 1990 to 2018 (1,511 weeks) and testing once on 2019 to 2026 (413 weeks), so the model is always tested on years it never saw
- **Model choice:** five-fold cross-validation on the training years without shuffling, so each fold is one block of consecutive years
- **Intervals:** the test RMSE interval comes from bootstrapping the test weeks 2,000 times, and the dashboard's 90 percent range comes from the model's errors on half of the test weeks, checked on the other half

## Repository Contents

| File | What it is |
|---|---|
| `final_project_starter.ipynb` | The full notebook, covering data, EDA, modeling, intervals and the recommendation |
| `app.py` | The Streamlit dashboard |
| `model.pkl` | The trained linear regression the dashboard loads |
| `app_numbers.json` | The interval and default values the dashboard reads |
| `requirements.txt` | The packages needed to run the notebook and the dashboard |
| `figures/` | The charts used in the notebook and report |

## How to Reproduce

1. Clone the repository and install the packages:
   ```
   git clone https://github.com/jonathan-ha1/market-volatility-forecast.git
   cd market-volatility-forecast
   pip install -r requirements.txt
   ```
2. Open `final_project_starter.ipynb` in Jupyter or Google Colab and run every cell from top to bottom. The final section, "Numbers my report quotes," prints the headline test RMSE of 0.498 and every other number used in the report, video and dashboard.
3. To run the dashboard locally:
   ```
   streamlit run app.py
   ```

The notebook downloads the data fresh each time it runs, so later revisions by Yahoo Finance or FRED could change the numbers slightly.

## AI Use

AI was used as a co-pilot throughout this project, as the course requires. The AI methodology appendix submitted on Canvas lists the P.R.I.M.E. entries showing where AI output was checked and what was changed.
