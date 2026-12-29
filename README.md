# USD/EUR Exchange Rate Forecasting Using Machine Learning

An educational Data Science project exploring next-observation exchange-rate forecasting using historical Forex data and machine learning.

## Project Overview

This project investigates whether machine learning models can forecast the next observed USD-per-EUR exchange rate using historical exchange-rate data.

The project covers the complete Data Science workflow, including exploratory data analysis, feature engineering, model development, validation, and final testing.

## Dataset

- **Source:** Kaggle historical Forex dataset
- **Original observations:** 514,618
- **Selected currency pair:** USD against EUR
- **Selected observations:** 6,108
- **Historical period:** September 2004 – December 2026
- **Usable engineered observations:** 6,077

The exchange-rate values represent US dollars per 1 euro.

## Methodology

### 1. Exploratory Data Analysis
- Historical exchange-rate visualization.
- Distribution analysis.
- Daily percentage changes.
- Rolling statistics.
- Data-quality and missing-observation checks.

### 2. Feature Engineering
- Historical lag features.
- Rolling averages.
- Rolling standard deviations.
- Next-observation forecasting target.

### 3. Model Development

Five approaches were investigated:

1. Naive Persistence Baseline
2. Linear Regression
3. Random Forest
4. Gradient Boosting
5. XGBoost

Chronological training, validation, and test splits were used to preserve the time-series structure.

## Final Test Results

| Model | MAE | RMSE | R² |
|---|---:|---:|---:|
| Naive Persistence Baseline | 0.002757 | 0.004204 | 0.991269 |
| Linear Regression | 0.002825 | 0.004223 | 0.991190 |

**Main finding:** The Naive Persistence Baseline outperformed Linear Regression and the other investigated machine learning models in our experiments.

The results suggest strong persistence in historical exchange-rate levels. A high R² score should not be interpreted as evidence of accurate exchange-rate direction forecasting.

## Repository Contents

| File | Description |
|---|---|
| `app.py` | Streamlit application prototype |
| `forex-prediction.ipynb` | Research notebook and experiments |
| `forex-prediction.png` | Research infographic generated using NotebookLM |
| `forex_model.pkl` | Exported Linear Regression model and preprocessing objects |
| `requirements.txt` | Python dependencies |
| `README.md` | Project documentation |

## Running the Application Locally

The application is a local Streamlit prototype and has not been deployed.

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd forex-exchange-rate-forecasting
```

### Step 2: Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**Linux / macOS**
```bash
source .venv/bin/activate
```

**Windows PowerShell**
```powershell
.venv\Scripts\Activate.ps1
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Generate the model artifact

Run the model-export cell at the end of the Jupyter Notebook to generate `forex_model.pkl` and `requirements.txt`.

Make sure the generated model file is in the same directory as `app.py`.

### Step 5: Launch the application

```bash
streamlit run app.py
```

The application will open in your browser.

Users can upload a CSV file or paste CSV data containing `date` and `exchange_rate` columns. The application displays the historical exchange-rate chart and a next-observation forecast.

## Limitations and Future Work

- The application currently uses Linear Regression for its displayed machine-learning forecast.
- The Naive Persistence Baseline is included as a comparison.
- The project focuses on next-observation forecasting rather than directional prediction.
- Future research could investigate exchange-rate returns and external macroeconomic variables.
- Further testing and deployment work would be required before making the application publicly accessible.

## Disclaimer

This is an educational research project. It is not designed or validated for real-world trading or financial decision-making.
