# Smart Personal Finance & Expense Analyzer

A Python project to track expenses, generate insights, predict next month spending, and detect anomalies.

## Features

- Add and view expenses
- Category prediction (ML)
- Monthly spending prediction
- Anomaly detection
- Visual insights using Streamlit

## Installation

```bash
git clone <repo_url>
cd <repo_name>
python -m venv venv
source venv/bin/activate   # or venv\Scripts\activate
pip install -r requirements.txt

## Run
python src/train_models.py
streamlit run src/dashboard.py
