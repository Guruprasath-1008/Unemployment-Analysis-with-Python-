"""
CodeAlpha Task 2: Unemployment Analysis with Python
Run: python main.py
Outputs are saved in the outputs/ directory.
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
DATA_PATH = ROOT / "data" / "Unemployment_in_India.csv"
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

def load_and_clean(path):
    df = pd.read_csv(path)
    df.columns = df.columns.str.strip()
    df = df.dropna(how="all").copy()

    required = [
        "Region", "Date", "Estimated Unemployment Rate (%)",
        "Estimated Employed", "Estimated Labour Participation Rate (%)", "Area"
    ]
    missing = [col for col in required if col not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    df["Region"] = df["Region"].astype("string").str.strip()
    df["Area"] = df["Area"].astype("string").str.strip()
    df["Date"] = pd.to_datetime(
        df["Date"].astype("string").str.strip(), dayfirst=True, errors="coerce"
    )
    numeric_cols = [
        "Estimated Unemployment Rate (%)",
        "Estimated Employed",
        "Estimated Labour Participation Rate (%)"
    ]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Remove completely blank rows and rows missing essential analysis fields.
    df = df.dropna(subset=[
        "Region", "Date", "Estimated Unemployment Rate (%)", "Area"
    ])
    df = df.drop_duplicates()
    df["Period"] = df["Date"].dt.to_period("M").dt.to_timestamp()
    df["COVID Period"] = df["Date"].apply(
        lambda d: "COVID-19 period (Mar 2020 onward)"
        if d >= pd.Timestamp("2020-03-01") else "Pre-COVID period"
    )
    return df.sort_values("Date")

def save_plot(path):
    plt.tight_layout()
    plt.savefig(OUT / path, dpi=160, bbox_inches="tight")
    plt.close()


def analyze(df):

    # 1. Monthly Unemployment Trend
    monthly = df.groupby(df["Date"].dt.to_period("M"))[
        "Estimated Unemployment Rate (%)"
    ].mean()

    monthly.to_csv(OUT / "monthly_unemployment_average.csv")

    plt.figure(figsize=(12, 6))
    plt.plot(monthly.index.astype(str), monthly.values,
             marker="o", linewidth=2, label="Unemployment Rate")

    plt.axvline(
        x=list(monthly.index.astype(str)).index("2020-03")
        if "2020-03" in list(monthly.index.astype(str)) else 0,
        color="red", linestyle="--", label="COVID-19 Period"
    )

    plt.title("Monthly Unemployment Trend in India")
    plt.xlabel("Month")
    plt.ylabel("Unemployment Rate (%)")
    plt.xticks(rotation=45)
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.savefig(OUT / "01_monthly_unemployment_trend.png")

    # 2. Rural vs Urban Comparison
    area = df.groupby("Area")[
        "Estimated Unemployment Rate (%)"
    ].mean()

    plt.figure(figsize=(8, 5))
    plt.bar(area.index, area.values)
    plt.title("Rural vs Urban Unemployment")
    plt.xlabel("Area")
    plt.ylabel("Unemployment Rate (%)")
    plt.grid(axis="y")
    plt.tight_layout()
    plt.savefig(OUT / "02_rural_urban_comparison.png")

    # 3. COVID-19 Impact
    covid = df.groupby("COVID Period")[
        "Estimated Unemployment Rate (%)"
    ].mean()

    plt.figure(figsize=(8, 5))
    plt.bar(covid.index, covid.values)
    plt.title("COVID-19 Impact on Unemployment")
    plt.xlabel("Period")
    plt.ylabel("Unemployment Rate (%)")
    plt.xticks(rotation=10)
    plt.grid(axis="y")
    plt.tight_layout()
    plt.savefig(OUT / "03_covid_comparison.png")

    # 4. Top 10 Regions
    regions = df.groupby("Region")[
        "Estimated Unemployment Rate (%)"
    ].mean().sort_values(ascending=False).head(10)

    plt.figure(figsize=(10, 6))
    plt.barh(regions.index, regions.values)
    plt.title("Top 10 Regions with Highest Unemployment")
    plt.xlabel("Unemployment Rate (%)")
    plt.ylabel("Region")
    plt.grid(axis="x")
    plt.tight_layout()
    plt.savefig(OUT / "04_top_regions.png")

    # Display all four Matplotlib charts
    plt.show()




def main():
    df = load_and_clean(DATA_PATH)
    df.to_csv(OUT / "cleaned_unemployment_data.csv", index=False)
    analyze(df)

    print("\n" + "=" * 55)
    print("       UNEMPLOYMENT ANALYSIS - INDIA")
    print("=" * 55)

    print("\n1. DATASET INFORMATION")
    print("-" * 40)
    print(f"Total Records       : {len(df)}")
    print(f"Total Regions       : {df['Region'].nunique()}")
    print(f"Date Range          : {df['Date'].min().date()} to {df['Date'].max().date()}")

    print("\n2. OVERALL STATISTICS")
    print("-" * 40)
    print(df["Estimated Unemployment Rate (%)"].describe().round(2))

    print("\n3. COVID-19 IMPACT")
    print("-" * 40)
    print(df.groupby("COVID Period")[
        "Estimated Unemployment Rate (%)"
    ].mean().round(2))

    print("\n4. RURAL VS URBAN UNEMPLOYMENT")
    print("-" * 40)
    print(df.groupby("Area")[
        "Estimated Unemployment Rate (%)"
    ].mean().round(2))

    print("\n5. TOP 10 REGIONS WITH HIGHEST UNEMPLOYMENT")
    print("-" * 40)
    print(df.groupby("Region")[
        "Estimated Unemployment Rate (%)"
    ].mean().sort_values(ascending=False).head(10).round(2))

    print("\n6. MONTHLY UNEMPLOYMENT TREND")
    print("-" * 40)
    monthly = df.groupby(df["Date"].dt.to_period("M"))[
        "Estimated Unemployment Rate (%)"
    ].mean()
    print(monthly.round(2).to_string())

    print("\n" + "=" * 55)
    print("Analysis completed successfully!")
    print("Charts and CSV files saved in the outputs folder.")
    print("=" * 55)
    

    print("\nAll analysis completed successfully!")
    print("Detailed charts are also saved in the outputs folder.")


if __name__ == "__main__":
    main()


