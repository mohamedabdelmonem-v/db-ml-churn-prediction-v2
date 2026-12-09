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
 SELECT DISTINCT ON (c.customer_id)
           c.customer_id, c.contract, c.internet_service, c.tenure,
           c.monthly_charges, c.churn AS actual_churn,
           p.predicted_churn, p.churn_probability, p.prediction_date
        FROM customers c
    JOIN churn_predictions p ON c.customer_id = p.customer_id
    ORDER BY c.customer_id, p.prediction_date DESC
) t
ORDER BY churn_probability DESC;
"""

df_results = pd.read_sql(query, engine)

# Display key metrics
col1, col2, col3 = st.columns(3)
col1.metric("Total Evaluated Customers", len(df_results))
col2.metric("High-Risk Churn Predictions", len(df_results[df_results['predicted_churn'] == 'Yes']))
col3.metric("Average Churn Probability", f"{df_results['churn_probability'].mean():.2%}")

# Display data table
st.subheader("Prediction Results Retrieved from PostgreSQL")
st.dataframe(df_results, use_container_width=True)