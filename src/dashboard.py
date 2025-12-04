import streamlit as st
import pandas as pd
from database import fetch_all_transactions, insert_transaction, create_database
from data_cleaner import DataCleaner
from insights import Insights
from categorizer import Categorizer
from predictor import Predictor
from anomaly_detector import AnomalyDetector

# Ensure DB exists
create_database()

st.set_page_config(page_title="Smart Personal Finance Analyzer", layout="wide")

st.title("💰 Smart Personal Finance & Expense Analyzer")

menu = st.sidebar.selectbox(
    "Menu",
    ["Add Transaction", "View Data", "Insights", "Predict Spending", "Anomaly Detection"]
)

# Load DB into dataframe
def load_df():
    data = fetch_all_transactions()
    return pd.DataFrame(data, columns=["id", "date", "description", "amount", "category"])

cleaner = DataCleaner()

# -----------------------------
# ADD TRANSACTION
# -----------------------------
if menu == "Add Transaction":
    st.subheader("➕ Add a new expense")

    date = st.date_input("Date")
    description = st.text_input("Description")
    amount = st.number_input("Amount", min_value=1.0, step=1.0)
    category = st.text_input("Category")

    if st.button("Add"):
        insert_transaction(str(date), description, amount, category)
        st.success("Transaction added successfully!")


# -----------------------------
# VIEW DATA
# -----------------------------
elif menu == "View Data":
    st.subheader("📄 All Transactions")
    df = load_df()
    st.dataframe(df, use_container_width=True)


# -----------------------------
# INSIGHTS
# -----------------------------
elif menu == "Insights":
    st.subheader("📊 Financial Insights")

    df = load_df()
    if len(df) == 0:
        st.warning("No data available!")
    else:
        df = cleaner.clean(df)

        insight = Insights(df)

        st.metric("Total Spending", f"₹{insight.total_spending():,.2f}")

        category_spend = insight.category_wise_spending()
        st.bar_chart(category_spend)

        high_cat, high_value = insight.highest_spending_category()
        st.info(f"Highest spending category: **{high_cat}** (₹{high_value})")

        health_score = insight.generate_financial_health_score()
        st.metric("Financial Health Score", health_score)


# -----------------------------
# PREDICT SPENDING
# -----------------------------
elif menu == "Predict Spending":
    st.subheader("📈 Predict Next Month's Spending")

    df = load_df()
    if len(df) < 5:
        st.warning("Add more data for prediction.")
    else:
        df = cleaner.clean(df)

        predictor = Predictor()
        predictor.train(df)

        prediction = predictor.predict_next_month_total()

        st.success(f"Predicted next month's total spending: ₹{round(prediction, 2)}")


# -----------------------------
# ANOMALY DETECTION
# -----------------------------
elif menu == "Anomaly Detection":
    st.subheader("🚨 Unusual Spending Alerts")

    df = load_df()
    if len(df) < 5:
        st.warning("Not enough data to detect anomalies.")
    else:
        df = cleaner.clean(df)

        ad = AnomalyDetector()
        ad.train(df)

        anomalies = ad.detect(df)

        if len(anomalies) == 0:
            st.success("No unusual transactions detected!")
        else:
            st.warning("Unusual transactions found!")
            st.dataframe(anomalies, use_container_width=True)