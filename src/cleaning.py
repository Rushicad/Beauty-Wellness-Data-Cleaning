"""Reusable data cleaning functions for the Beauty & Wellness project."""
from pathlib import Path
import pandas as pd
import numpy as np

EXPECTED_COLUMNS = [
    "appointment_id", "date", "service", "price",
    "duration_min", "rating", "customer_id"
]

def parse_mixed_date(value):
    """Parse known date formats without guessing an unknown/invalid date."""
    if pd.isna(value):
        return pd.NaT
    value = str(value).strip()
    for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%Y/%m/%d"):
        try:
            return pd.to_datetime(value, format=fmt)
        except (ValueError, TypeError):
            pass
    return pd.NaT

def load_data(file_path):
    """Load a CSV file and verify the required columns."""
    df = pd.read_csv(file_path)
    missing_columns = [c for c in EXPECTED_COLUMNS if c not in df.columns]
    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")
    return df

def clean_data(raw_df):
    """
    Clean a copy of the raw data.
    Business validation thresholds below are examples and should be confirmed
    with the actual salon dataset owner before use.
    """
    df = raw_df.copy()
    starting_rows = len(df)

    # 1. Remove exact duplicate rows only.
    exact_duplicates = int(df.duplicated().sum())
    df = df.drop_duplicates().copy()

    # 2. Standardize text.
    df["service"] = df["service"].astype("string").str.strip().str.lower()
    service_map = {
        "hair cut": "Haircut",
        "haircut": "Haircut",
        "facial": "Facial",
        "hair spa": "Hair Spa",
        "manicure": "Manicure",
        "pedicure": "Pedicure",
    }
    df["service"] = df["service"].map(service_map).fillna(
        df["service"].str.title()
    )

    # 3. Parse dates using explicitly supported formats.
    df["date"] = df["date"].apply(parse_mixed_date)

    # 4. Convert numeric columns safely.
    for col in ["price", "duration_min", "rating"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # 5. Create quality flags before modifying invalid values.
    df["invalid_price_flag"] = df["price"] < 0
    df["invalid_rating_flag"] = ~df["rating"].between(1, 5)
    # Example duration bounds only; confirm using actual service definitions.
    df["unusual_duration_flag"] = ~df["duration_min"].between(5, 240)

    # 6. Flag statistical price outliers using IQR; do not automatically delete.
    valid_prices = df["price"].dropna()
    if len(valid_prices) >= 4:
        q1 = valid_prices.quantile(0.25)
        q3 = valid_prices.quantile(0.75)
        iqr = q3 - q1
        lower = q1 - 1.5 * iqr
        upper = q3 + 1.5 * iqr
        df["price_iqr_outlier_flag"] = (
            (df["price"] < lower) | (df["price"] > upper)
        )
    else:
        df["price_iqr_outlier_flag"] = False

    # 7. Set values that violate explicit validation rules to missing.
    # Investigate the original record before making a final business decision.
    df.loc[df["invalid_price_flag"], "price"] = np.nan
    df.loc[df["invalid_rating_flag"], "rating"] = np.nan
    df.loc[df["unusual_duration_flag"], "duration_min"] = np.nan

    # 8. Handle missing optional customer identifiers.
    df["customer_id"] = df["customer_id"].fillna("Unknown")

    # Example imputation: median rating, only if at least one valid rating exists.
    rating_median = df["rating"].median()
    if pd.notna(rating_median):
        df["rating"] = df["rating"].fillna(rating_median)

    # Keep missing dates and prices as missing rather than inventing values.
    # Add a simple standardized date string for readable CSV output.
    df["date"] = pd.to_datetime(df["date"], errors="coerce")

    summary = {
        "rows_before_cleaning": int(starting_rows),
        "exact_duplicate_rows_removed": exact_duplicates,
        "rows_after_cleaning": int(len(df)),
        "missing_values_after_cleaning": {
            k: int(v) for k, v in df.isna().sum().items()
        },
        "invalid_price_flags": int(df["invalid_price_flag"].sum()),
        "invalid_rating_flags": int(df["invalid_rating_flag"].sum()),
        "unusual_duration_flags": int(df["unusual_duration_flag"].sum()),
        "price_iqr_outlier_flags": int(df["price_iqr_outlier_flag"].sum()),
        "notes": [
            "Sample data and validation limits are illustrative.",
            "Price outliers are flagged, not automatically removed.",
            "Missing dates and prices are retained as missing for investigation.",
            "Rating median imputation should be justified for the real dataset."
        ]
    }
    return df, summary
