# Beauty & Wellness – Week 3 Data Cleaning Project

## 1. Project purpose
This Python project demonstrates a repeatable data cleaning and preprocessing workflow for a salon/beauty appointment dataset. It covers duplicate removal, text standardization, date parsing, numeric conversion, validation flags, missing-value handling, an IQR outlier flag, and output documentation.

**Important:** `data/raw/salon_raw_data.csv` is a small simulated dataset created for demonstration. It is not actual company data. Replace it with the internship dataset when it is supplied, after keeping a backup of the original file.

## 2. Folder structure

```text
Beauty_Wellness_Data_Cleaning/
│
├── data/
│   └── raw/
│       └── salon_raw_data.csv
│
├── src/
│   └── cleaning.py
│
├── outputs/                 # Generated after running main.py
│
├── reports/                 # Generated after running main.py
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 3. Setup in VS Code

1. Install Python 3.10 or newer.
2. Install Visual Studio Code and its Python extension.
3. Extract this project ZIP.
4. In VS Code, choose **File > Open Folder** and select `Beauty_Wellness_Data_Cleaning`.
5. Open **Terminal > New Terminal**.

Create a virtual environment:

### Windows
```bash
py -m venv .venv
.venv\Scripts\activate
```

### macOS / Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install packages:

```bash
python -m pip install -r requirements.txt
```

## 4. Run the program

From the main project folder, run:

```bash
python main.py
```

On some Windows computers, use:

```bash
py main.py
```

The program reads `data/raw/salon_raw_data.csv` and creates:

- `outputs/salon_cleaned_data.csv`
- `outputs/price_outlier_boxplot.png`
- `reports/cleaning_summary.json`
- `reports/cleaning_log.txt`

## 5. Replace the sample dataset with your internship dataset

1. Keep an unchanged copy of the original internship file.
2. Export or save a working copy as CSV.
3. Put it in `data/raw/`.
4. Either rename it to `salon_raw_data.csv`, or update `RAW_FILE` in `main.py`.
5. Make sure the file contains these columns, or update `EXPECTED_COLUMNS` in `src/cleaning.py` and the code to match your actual column names:

`appointment_id, date, service, price, duration_min, rating, customer_id`

Do not assume these are the exact columns in your internship file. Match the code to the real headers.

## 6. Important cleaning decisions

- Exact duplicate rows are removed. Repeated IDs alone are not automatically removed.
- Service labels are standardized using a mapping of known variants.
- The date parser accepts `YYYY-MM-DD`, `DD/MM/YYYY`, and `YYYY/MM/DD`. Other formats remain missing and need review.
- Negative prices and ratings outside 1–5 are flagged and set to missing in this demonstration.
- Durations outside 5–240 minutes are flagged as an example only. Confirm valid limits with the business.
- Price outliers are flagged using the IQR method, not automatically deleted.
- Missing customer IDs are labelled `Unknown`.
- Missing ratings are filled with the median in this example. Review whether that is suitable for the real dataset.
- Missing dates and prices are not guessed or automatically imputed.

## 7. GitHub upload

1. Create a GitHub account if you do not already have one.
2. Create a new repository, for example `Beauty-Wellness-Data-Cleaning`.
3. Upload the project files and folders. Do not upload private customer information.
4. Copy the repository URL and paste it into the internship form's GitHub URL field.
5. If the dataset contains personal or confidential information, do not publish it. Use only approved sample/anonymized data or upload code without the private dataset.

## 8. What to submit

- Week 3 Word report.
- GitHub repository URL (the form screenshot says it is compulsory for technical tasks).
- If requested, the cleaned CSV and/or notebook. The generated files are in `outputs/` and `reports/`.

## 9. Before final submission

Run the program using the actual permitted dataset, inspect the generated outputs, and update the Word report with real row counts and cleaning results. Do not claim that simulated data represents actual internship data.
