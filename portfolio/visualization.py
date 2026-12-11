from decimal import Decimal

import matplotlib.pyplot as plt
import pandas as pd


def plot_holdings(holdings: dict[str, Decimal]) -> None:
    df = pd.DataFrame(
        list(holdings.items()),
        columns=["Asset", "Shares"],
    )

    df["Shares"] = pd.to_numeric(df["Shares"])

    df.plot(
        kind="bar",
        x="Asset",
        y="Shares",
        legend=False,
        title="Portfolio Holdings",
    )

    plt.ylabel("Shares")
    plt.tight_layout()
    plt.show()
