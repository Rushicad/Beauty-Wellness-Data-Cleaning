from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
RAW=ROOT/"data/raw/beauty_wellness_sample.csv"
TABLES=ROOT/"outputs/tables"; FIGS=ROOT/"outputs/figures"
def run_eda():
    TABLES.mkdir(parents=True,exist_ok=True); FIGS.mkdir(parents=True,exist_ok=True)
    df=pd.read_csv(RAW,parse_dates=["visit_date"])
    quality=pd.DataFrame({"dtype":df.dtypes.astype(str),"missing_count":df.isna().sum(),
      "missing_percent":(df.isna().mean()*100).round(2),"unique_values":df.nunique()})
    quality.to_csv(TABLES/"data_quality_report.csv")
    df.describe(include="all").transpose().to_csv(TABLES/"overall_summary.csv")
    df.select_dtypes("number").describe().transpose().to_csv(TABLES/"numeric_summary.csv")
    for col in ["service","membership","booking_channel"]:
        s=df.groupby(col,dropna=False).agg(appointments=("appointment_id","count"),
          average_spend=("amount_paid","mean"),total_revenue=("amount_paid","sum")).reset_index()
        s.to_csv(TABLES/f"{col}_summary.csv",index=False)
    corr=df.select_dtypes("number").corr()
    corr.to_csv(TABLES/"correlation_matrix.csv")
    plt.figure(figsize=(8,5))
    plt.hist(df["amount_paid"].dropna(),bins=24,edgecolor="black")
    plt.title("Distribution of Amount Paid"); plt.xlabel("Amount paid"); plt.ylabel("Frequency")
    plt.tight_layout(); plt.savefig(FIGS/"revenue_distribution.png",dpi=140); plt.close()
    means=df.groupby("service")["amount_paid"].mean().sort_values()
    plt.figure(figsize=(8,5)); plt.bar(means.index,means.values)
    plt.title("Average Spend by Service"); plt.xlabel("Service"); plt.ylabel("Average amount paid")
    plt.xticks(rotation=20); plt.tight_layout(); plt.savefig(FIGS/"revenue_by_service.png",dpi=140); plt.close()
    monthly=df.assign(month=df.visit_date.dt.to_period("M").astype(str)).groupby("month").amount_paid.sum().reset_index()
    monthly.to_csv(TABLES/"monthly_revenue.csv",index=False)
    plt.figure(figsize=(9,5)); plt.plot(monthly["month"],monthly["amount_paid"],marker="o")
    plt.title("Monthly Revenue Trend – Simulated Data"); plt.xlabel("Month"); plt.ylabel("Total amount paid")
    plt.xticks(rotation=45); plt.tight_layout(); plt.savefig(FIGS/"monthly_revenue_trend.png",dpi=140); plt.close()
    plt.figure(figsize=(8,6)); plt.imshow(corr,aspect="auto",vmin=-1,vmax=1)
    plt.colorbar(label="Correlation"); plt.xticks(range(len(corr.columns)),corr.columns,rotation=75,ha="right")
    plt.yticks(range(len(corr.index)),corr.index); plt.title("Correlation Heatmap")
    plt.tight_layout(); plt.savefig(FIGS/"correlation_heatmap.png",dpi=140); plt.close()
    print(f"EDA completed: {len(df)} rows, {len(df.columns)} columns")
    print("Missing values:",df.isna().sum().to_dict())
if __name__=="__main__": run_eda()
