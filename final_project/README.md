# Algorithmic Trading Project

LINC-STEM Advanced Python Workshop, Lund University

## Authors
Isra Sadik Mustafa & Verena Sophia Feuerhahn

## About the project

The aim of this project was to develop a trading
strategy for 15 anonymised assets and evaluate its
performance using the Sharpe ratio.

We were interested in applying concepts from
time-series analysis, mathematical statistics and
machine learning to financial data.

## Our approach

We started by exploring the data and investigating
stationarity, autocorrelation and volatility.

We then tested several approaches:

- Short-term and long-term momentum
- Autoregressive prediction
- Multivariate ridge regression
- Signal clipping and smoothing
- Adaptive and EWMA volatility estimation
- Portfolio diversification and position limits

Interestingly, the more complex prediction models
did not outperform our simpler momentum strategy.

## Final strategy

Our final strategy focuses on asset A11, which showed
promising lag-2 autocorrelation during our analysis.

We use daily log returns to generate a momentum signal,
clip the signal between -1 and 1, and adjust our
position size using 10-day and 60-day volatility
estimates.

## Testing

We divided the training data into a modelling period
(2015–2020) and an internal validation period
(2021–2022).

We compared our strategies using the Sharpe ratio,
kurtosis and performance after trading costs.

We also checked that removing future observations
did not change previously generated trading positions.

## Results

| Metric | Training | Open validation |
|---|---:|---:|
| Sharpe ratio | 1.82 | 1.23 |
| Adjusted Sharpe | -4.59 | 1.25 |
| Kurtosis | 32.78 | 5.05 |

## What we learned

Improving risk management was more beneficial than
increasing the complexity of our prediction models.

Adaptive volatility estimation helped reduce extreme
historical outcomes while maintaining promising
validation performance.

## Limitations

The strategy depends on a single asset, and its
predictive behaviour may change over time. Training
kurtosis also remains relatively high.

We evaluated two versions on the open validation
data. The hidden period remains our unseen test.

## Files

- strategy.py: Final trading strategy
- evaluation.py: Evaluation framework provided by
  the workshop
- exploration.ipynb: Our analysis and experiments

The datasets are not included in this repository.

## How to run

Place the course-provided CSV files in the project
folder and install the dependencies:

    pip install polars numpy matplotlib

Then run:

    python strategy.py

For the exploration notebook, SciPy and Statsmodels
are also required.
