from pathlib import Path
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
RAW=ROOT/"data/raw/beauty_wellness_sample.csv"
OUT=ROOT/"data/processed/beauty_wellness_features.csv"
def create_features():
    df=pd.read_csv(RAW,parse_dates=["visit_date"])
    df["booking_channel"]=df.booking_channel.fillna("Unknown")
    df["satisfaction_score"]=df.satisfaction_score.fillna(df.satisfaction_score.median())
    df["visit_month"]=df.visit_date.dt.month
    df["visit_quarter"]=df.visit_date.dt.quarter
    df["visit_day_of_week"]=df.visit_date.dt.dayofweek
    df["is_weekend"]=df.visit_day_of_week.isin([5,6]).astype(int)
    df["customer_age_group"]=pd.cut(df.customer_age,[17,25,35,45,55,100],
       labels=["18-25","26-35","36-45","46-55","56+"]).astype(str)
    df["spend_per_minute"]=(df.amount_paid/df.duration_minutes.replace(0,pd.NA)).round(2)
    visits=df.groupby("customer_id").appointment_id.transform("count")
    df["customer_visit_count"]=visits
    df["repeat_customer"]=(visits>1).astype(int)
    df=pd.get_dummies(df,columns=["service","membership","booking_channel"],
       prefix=["service","membership","channel"],dtype=int)
    OUT.parent.mkdir(parents=True,exist_ok=True); df.to_csv(OUT,index=False)
    print("Feature dataset saved:",OUT,"shape:",df.shape)
    return df
if __name__=="__main__": create_features()
