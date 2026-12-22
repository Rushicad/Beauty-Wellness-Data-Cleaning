# Week 4 – Exploratory Data Analysis and Feature Engineering

This project demonstrates EDA and feature engineering using a **synthetic Beauty & Wellness salon dataset**. The data is simulated for learning; it is not real customer or market data.

## Run (Windows / VS Code)
```powershell
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
py main.py
```
The workflow generates sample data, performs EDA, saves charts and summary tables, and creates an engineered dataset.

## Structure
- `data/raw/`: generated sample CSV
- `data/processed/`: feature-engineered CSV
- `src/`: dataset generation, EDA, feature engineering
- `outputs/figures/`: visualizations
- `outputs/tables/`: data quality, summaries, correlations and monthly revenue
- `docs/learning_notes.md`: concepts and cautions

## Features created
Calendar features, age bands, spend per minute, customer visit frequency, repeat-customer flag, and one-hot encoded service, membership and booking channel.

## Important
Replace the synthetic sample with your authorized preprocessed internship dataset before interpreting actual business patterns. Do not present simulated findings as real market research.
