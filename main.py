"""Run the Beauty & Wellness data cleaning pipeline."""
from pathlib import Path
import json
import sys
import pandas as pd
import matplotlib.pyplot as plt

PROJECT_DIR = Path(__file__).resolve().parent
RAW_FILE = PROJECT_DIR / "data" / "raw" / "salon_raw_data.csv"
OUTPUT_DIR = PROJECT_DIR / "outputs"
REPORT_DIR = PROJECT_DIR / "reports"
OUTPUT_DIR.mkdir(exist_ok=True)
REPORT_DIR.mkdir(exist_ok=True)

# Allow imports from the src folder.
sys.path.insert(0, str(PROJECT_DIR / "src"))
from cleaning import load_data, clean_data

def main():
    print("Beauty & Wellness – Week 3 Data Cleaning")
    print("----------------------------------------")

    raw_df = load_data(RAW_FILE)
    print(f"Raw data shape: {raw_df.shape}")
    print("\nMissing values before cleaning:")
    print(raw_df.isna().sum())

    cleaned_df, summary = clean_data(raw_df)

    cleaned_file = OUTPUT_DIR / "salon_cleaned_data.csv"
    cleaned_df.to_csv(cleaned_file, index=False, date_format="%Y-%m-%d")

    summary_file = REPORT_DIR / "cleaning_summary.json"
    summary_file.write_text(json.dumps(summary, indent=4), encoding="utf-8")

    # Save a readable text log.
    log_file = REPORT_DIR / "cleaning_log.txt"
    lines = [
        "BEAUTY & WELLNESS – CLEANING LOG",
        "================================",
        f"Rows before cleaning: {summary['rows_before_cleaning']}",
        f"Exact duplicate rows removed: {summary['exact_duplicate_rows_removed']}",
        f"Rows after cleaning: {summary['rows_after_cleaning']}",
        f"Invalid price flags: {summary['invalid_price_flags']}",
        f"Invalid rating flags: {summary['invalid_rating_flags']}",
        f"Unusual duration flags: {summary['unusual_duration_flags']}",
        f"Price IQR outlier flags: {summary['price_iqr_outlier_flags']}",
        "",
        "Missing values after cleaning:"
    ]
    lines.extend([f"- {k}: {v}" for k, v in summary["missing_values_after_cleaning"].items()])
    lines.extend(["", "Notes:"] + [f"- {n}" for n in summary["notes"]])
    log_file.write_text("\n".join(lines), encoding="utf-8")

    # Save a price boxplot if there are numeric prices to plot.
    prices = cleaned_df["price"].dropna()
    if not prices.empty:
        plt.figure(figsize=(7, 4))
        plt.boxplot(prices)
        plt.title("Service Price – Outlier Review")
        plt.ylabel("Price")
        plt.tight_layout()
        plt.savefig(OUTPUT_DIR / "price_outlier_boxplot.png", dpi=150)
        plt.close()

    print("\nCleaning completed.")
    print(f"Cleaned CSV: {cleaned_file}")
    print(f"Summary JSON: {summary_file}")
    print(f"Cleaning log: {log_file}")
    print(f"Graph: {OUTPUT_DIR / 'price_outlier_boxplot.png'}")
    print("\nFinal data preview:")
    print(cleaned_df.head())

if __name__ == "__main__":
    main()
