
import requests
import pandas as pd

API_URL = "http://127.0.0.1:8000/countries"


def fetch_countries():

    response = requests.get(API_URL, timeout=30)

    response.raise_for_status()

    return response.json()


def export_countries():

    data = fetch_countries()

    df = pd.DataFrame(data)

    print("\nCOUNTRY DATA")
    print("=" * 60)

    print(df.to_string(index=False))

    df.to_csv(
        "exported_countries.csv",
        index=False
    )

    print("\nCSV exported successfully!")

    return df


if __name__ == "__main__":

    export_countries()

import matplotlib.pyplot as plt


def create_scatter_plot(df):

    plt.figure(figsize=(10, 6))

    plt.scatter(
        df["population"],
        df["area"],
        color="royalblue",
        alpha=0.7,
        edgecolors="black"
    )

    plt.title(
        "Population vs Area of Countries",
        fontsize=16
    )

    plt.xlabel(
        "Population",
        fontsize=12
    )

    plt.ylabel(
        "Area (sq. km)",
        fontsize=12
    )

    plt.grid(
        True,
        linestyle="--",
        alpha=0.5
    )

    plt.tight_layout()

    plt.savefig(
        "population_vs_area.png",
        dpi=300
    )

    plt.show()

    print("Scatter plot saved successfully!")


if __name__ == "__main__":

    df = export_countries()

    create_scatter_plot(df)
