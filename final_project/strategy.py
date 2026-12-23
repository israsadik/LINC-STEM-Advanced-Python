"""Algo trading hackathon: strategy skeleton.

Put this file in the same folder as evaluation.py, train.csv and open_validation.csv, then run:

    pip install polars numpy matplotlib
    python strategy.py
"""

import polars as pl

import evaluation as ev

DATE = ev.DATE  # "AsOfDate"

#Loading and organising the data
#This function reads a CSV file and rearranges the data 
#into a more convenient mathematical structure
def load_prices(path: str) -> pl.DataFrame:
    """Reads a long csv (date, asset, open, high, low, close, volume) and returns
    the format evaluation.py wants: AsOfDate + one close-price column per asset."""
    bars = pl.read_csv(path, try_parse_dates=True)
    prices = bars.pivot(on="asset", index="date", values="close").rename({"date": DATE})
    return prices.with_columns(pl.col(DATE).cast(pl.Date)).sort(DATE)


def my_strategy(prices: pl.DataFrame) -> pl.DataFrame:

    assets = [c for c in prices.columns if c != DATE]
# Calculate daily returns and price changes
    r = pl.col("A11").log().diff()
    dP = pl.col("A11").diff()
# Normalise and clip the momentum signal
    return_vol = r.rolling_std(60).shift(1)

    signal = (
        r / return_vol.clip(lower_bound=1e-8)
    ).clip(-1, 1)
# Use short-term and long-term volatility estimates
    vol10 = dP.rolling_std(10)
    vol60 = dP.rolling_std(60)

    sigma = pl.max_horizontal(vol10, vol60)
# Adjust position size according to volatility
    position = signal / sigma.clip(lower_bound=1e-8)

    return prices.select(
        DATE,
        *[
            position.fill_nan(0).fill_null(0).alias(a)
            if a == "A11"
            else pl.lit(0.0).alias(a)
            for a in assets
        ]
    )

if __name__ == "__main__":
    train = load_prices("train.csv")
    val = load_prices("open_validation.csv")
    full = pl.concat([train, val])
    val_start = val[DATE][0]

    print("Train:", ev.calc_key_figures(my_strategy(train), train))

    val_positions = my_strategy(full).filter(pl.col(DATE) >= val_start)
    print("Open validation:", ev.calc_key_figures(val_positions, full))

    ev.plot_key_figures(
        val_positions.select(DATE, "A11"),
        full.select(DATE, "A11")
    ).savefig("dashboard.png")