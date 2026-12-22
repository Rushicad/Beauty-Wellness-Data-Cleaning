from src.generate_data import generate_dataset,RAW
from src.eda import run_eda
from src.feature_engineering import create_features
def main():
    RAW.parent.mkdir(parents=True,exist_ok=True)
    generate_dataset().to_csv(RAW,index=False)
    print("1/3 Dataset generated")
    run_eda()
    print("2/3 EDA completed")
    create_features()
    print("3/3 Feature engineering completed")
if __name__=="__main__": main()
