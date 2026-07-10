import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress


def draw_plot():
    # Read data
    df = pd.read_csv("epa-sea-level.csv")

    # Create scatter plot
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.scatter(df["Year"], df["CSIRO Adjusted Sea Level"])

    # First line of best fit (1880-present)
    res = linregress(df["Year"], df["CSIRO Adjusted Sea Level"])

    years = pd.Series(range(1880, 2051))

    ax.plot(
        years,
        res.slope * years + res.intercept,
        color="red"
    )

    # Second line of best fit (2000-present)
    recent = df[df["Year"] >= 2000]

    res2 = linregress(
        recent["Year"],
        recent["CSIRO Adjusted Sea Level"]
    )

    years2 = pd.Series(range(2000, 2051))

    ax.plot(
        years2,
        res2.slope * years2 + res2.intercept,
        color="green"
    )

    # Labels
    ax.set_xlabel("Year")
    ax.set_ylabel("Sea Level (inches)")
    ax.set_title("Rise in Sea Level")

    # Save plot
    fig.savefig("sea_level_plot.png")

    return plt.gca()