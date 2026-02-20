import streamlit as st
import pandas as pd
import numpy as np

# Page Config
st.set_page_config(page_title="Fraud Detection System", layout="wide")

st.title("🛡️ Online Fraud Detection System")
st.write("Enter transaction details below to check for fraudulent activity.")

# Input Form
with st.container():
    col1, col2 = st.columns(2)
    with col1:
        amount = st.number_input("Transaction Amount ($)", min_value=0.0, value=100.0)
        oldbalanceOrg = st.number_input("Sender's Old Balance", min_value=0.0, value=1000.0)
    with col2:
        type_trans = st.selectbox("Transaction Type", ["PAYMENT", "TRANSFER", "CASH_OUT", "DEBIT", "CASH_IN"])
        newbalanceDest = st.number_input("Recipient's New Balance", min_value=0.0, value=500.0)

# Detection Button
if st.button("Analyze Transaction"):
    # This is a placeholder for your model's logic
    # In a real project, you'd load a .pkl model here
    if amount > oldbalanceOrg:
        st.error("⚠️ HIGH RISK: Transaction amount exceeds account balance!")
    else:
        st.success("✅ Transaction appears to be LEGITIMATE.")

st.info("Note: Connect your trained Machine Learning model (.pkl) to this dashboard for real-time AI analysis.")