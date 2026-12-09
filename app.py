import streamlit as st
import pandas as pd
from sqlalchemy import create_engine

# Configure page layout
st.set_page_config(page_title="Customer Churn Prediction System", layout="wide")
st.title("Customer Churn Prediction Dashboard (PostgreSQL + ML)")