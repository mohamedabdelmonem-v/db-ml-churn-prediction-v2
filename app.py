import streamlit as st
import pandas as pd
from sqlalchemy import create_engine

# Configure page layout
st.set_page_config(page_title="Customer Churn Prediction System", layout="wide")
st.title("Customer Churn Prediction Dashboard (PostgreSQL + ML)")

# Connect to PostgreSQL
engine = create_engine('postgresql+psycopg://postgres:YOUR_PASSWORD@localhost:5432/churn_db')

# Execute SQL JOIN query to combine customer details with ML predictions
query = """
SELECT * FROM (