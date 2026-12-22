from pathlib import Path
import numpy as np
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
RAW=ROOT/"data/raw/beauty_wellness_sample.csv"
def generate_dataset(n=600,seed=42):
    rng=np.random.default_rng(seed)
    ids=[f"C{i:04d}" for i in range(1,181)]
    services=rng.choice(["Facial","Hair Spa","Manicure","Massage","Haircut"],n,p=[.24,.20,.16,.18,.22])
    prices={"Facial":1500,"Hair Spa":1200,"Manicure":700,"Massage":1800,"Haircut":600}
    durations={"Facial":60,"Hair Spa":50,"Manicure":40,"Massage":75,"Haircut":30}
    dates=pd.Timestamp("2025-01-01")+pd.to_timedelta(rng.integers(0,365,n),unit="D")
    membership=rng.choice(["No Membership","Silver","Gold"],n,p=[.48,.32,.20])
    discount=np.clip(np.select([membership=="Silver",membership=="Gold"],[.05,.10],default=0)+rng.normal(.015,.02,n),0,.20)
    amount=np.maximum(np.array([prices[s] for s in services])*(1-discount)+rng.normal(0,90,n),100).round(2)
    df=pd.DataFrame({"appointment_id":[f"A{i:05d}" for i in range(1,n+1)],
      "customer_id":rng.choice(ids,n),"visit_date":dates,"service":services,
      "duration_minutes":[durations[s] for s in services],"membership":membership,
      "customer_age":rng.integers(18,66,n),
      "booking_channel":rng.choice(["Walk-in","Instagram","Website","Referral"],n,p=[.25,.30,.25,.20]),
      "discount_rate":discount.round(3),"amount_paid":amount,
      "satisfaction_score":np.clip(np.round(rng.normal(4.1,.7,n),1),1,5)})
    miss=rng.choice(df.index,12,replace=False)
    df.loc[miss[:6],"satisfaction_score"]=np.nan
    df.loc[miss[6:],"booking_channel"]=np.nan
    return df
if __name__=="__main__":
    RAW.parent.mkdir(parents=True,exist_ok=True)
    generate_dataset().to_csv(RAW,index=False)
    print("Synthetic dataset generated:",RAW)
